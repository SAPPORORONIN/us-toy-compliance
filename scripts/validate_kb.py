#!/usr/bin/env python3
"""资料库校验脚本（只用 Python 标准库）。

用法：在仓库根目录运行 `python scripts/validate_kb.py`。
分两级输出：ERROR 使退出码非零；WARNING 只列出，不影响退出码。

检查项：
1. 正文引用的来源编号都在某个来源登记表里存在。
2. 登记表每条来源都有 URL 和访问日期（去敏测试报告原件不公开，没有 URL 属合理例外）。
3. 正文没有指向已删除源文件（下载件、本地路径）的引用。
4. 内部 Markdown 链接指向的文件存在。
5. ❓ 标记与 90_open-questions.md 对应；正文引用的 Q-/L-/P-/D-/U- 编号在 90 中存在。

Q-、L-、P-、D-、U-、R- 是 90 文件的事项编号，不是来源，不参与第 1、2 项。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KB = ROOT / "us-toy-kb"
OPEN_Q = KB / "90_open-questions.md"

SRC_PREFIX = r"(?:ST2|ST|SS|SD|BT|PK|CO|FC|IP|TR|TS|TP|LB|FL|EC|RC|S|B|A)"
Q_PREFIX = r"(?:Q|L|P|D|U)"
SRC_REF = re.compile(r"(?<![A-Za-z0-9\-])(" + SRC_PREFIX + r"-\d{1,3})(?![0-9A-Za-z])")
Q_REF = re.compile(r"(?<![A-Za-z0-9\-])(" + Q_PREFIX + r"-\d{1,3})(?![0-9A-Za-z])")
SRC_ROW = re.compile(r"^\*{0,2}\[?(" + SRC_PREFIX + r"-\d{1,3})\]?\*{0,2}$")
Q_ROW = re.compile(r"^~{0,2}\*{0,2}(" + Q_PREFIX + r"-\d{1,3})\*{0,2}~{0,2}$")
UNUSED = re.compile(r"(" + SRC_PREFIX + r"-\d{1,3})\s*未使用")
URL = re.compile(r"https?://")
DATE = re.compile(r"20\d\d-\d\d(-\d\d)?")
DOWNLOAD_EXT = r"(?:xls|xlsx|xlsm|csv|doc|docx|ppt|pptx|zip|rar|7z)"
DOWNLOAD_NAME = re.compile(r"[^\s`'\"()（）\[\]<>|]+\." + DOWNLOAD_EXT + r"(?![A-Za-z0-9])", re.I)
LOCAL_PATH = re.compile(r"[A-Za-z]:\\|/Users/|Administrator|Desktop[\\/]|本地存档")
MD_LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
CODE_PATH = re.compile(r"`([^`\s]+\.(?:md|py|html|json|yml|yaml|txt))`")
PENDING_URL = re.compile(r"待查|原件不公开")
# 去敏测试报告（如 18 章 TR-）：内容栏写明“已去标识”或“去敏”，位置栏写“原件不公开”
DEIDENTIFIED = re.compile(r"已去标识|去敏")

errors, warnings = [], []


def err(f, n, msg):
    errors.append(f"{f.relative_to(ROOT)}:{n}: {msg}")


def warn(f, n, msg):
    warnings.append(f"{f.relative_to(ROOT)}:{n}: {msg}")


def cells(line):
    s = line.strip()
    if not (s.startswith("|") and s.endswith("|")):
        return None
    return [c.strip() for c in s[1:-1].split("|")]


def is_sep(c):
    return all(re.fullmatch(r":?-{2,}:?", x or "--") for x in c)


def strip_code(text):
    """去掉围栏代码块，保留行号。"""
    out, fence = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
            out.append("")
            continue
        out.append("" if fence else line)
    return out


files = sorted(KB.glob("*.md"))
texts = {f: strip_code(f.read_text(encoding="utf-8")) for f in files}

# ---- 来源登记表 ----
registry = {}          # id -> (file, line)
has_url = set()        # 登记行带官方 URL 的来源编号
declared_unused = set()
for f, lines in texts.items():
    header = None
    for i, line in enumerate(lines, 1):
        for m in UNUSED.finditer(line):
            declared_unused.add(m.group(1))
        c = cells(line)
        if c is None:
            header = None
            continue
        if is_sep(c):
            continue
        m = SRC_ROW.match(c[0])
        if not m:
            if header is None:
                header = c
            continue
        sid = m.group(1)
        if sid in registry and registry[sid][0] != f:
            err(f, i, f"来源编号 {sid} 在 {registry[sid][0].name} 已登记，重复登记")
        registry.setdefault(sid, (f, i))
        # 检查 2：URL
        rest = " | ".join(c[1:])
        if URL.search(rest):
            has_url.add(sid)
        else:
            if DEIDENTIFIED.search(rest) and "原件不公开" in rest and "待查" not in rest:
                pass  # 去敏测试报告：原件本来就不公开，没有链接是合理例外
            elif PENDING_URL.search(rest):
                warn(f, i, f"{sid} 没有官方链接（已标待查或原件不公开）")
            else:
                err(f, i, f"{sid} 没有 URL，也没有标“待查”")
        # 检查 2：访问日期
        hdr = header or []
        date_cols = [k for k, h in enumerate(hdr) if re.search(r"访问|日期", h)]
        if date_cols:
            k = date_cols[0]
            val = c[k] if k < len(c) else ""
            if not DATE.search(val) and not re.search(r"待查|未注明", val):
                err(f, i, f"{sid} 访问日期一栏为空")
        elif not DATE.search(rest):
            warnings.append(("nodate", f, sid))

# 无日期栏的表：按文件汇总为一条警告
nodate = {}
for w in [w for w in warnings if isinstance(w, tuple)]:
    nodate.setdefault(w[1], []).append(w[2])
warnings[:] = [w for w in warnings if not isinstance(w, tuple)]
for f, ids in nodate.items():
    warn(f, 0, f"来源表没有访问日期栏，{len(ids)} 条来源未写访问日期（以本章“截至”日期为准，已登记 90 文件 E6 / Q-61）")

# ---- 90 文件事项编号 ----
q_items = set()
for i, line in enumerate(texts.get(OPEN_Q, []), 1):
    c = cells(line)
    if c and not is_sep(c):
        q_items.update(Q_REF.findall(c[0]))
q_text = "\n".join(texts.get(OPEN_Q, []))


# ---- 标题索引（与 build_handbook.py 的 #sec: 解析规则一致：先“开头是”，再“包含”）----
def file_key(f):
    if f.name == "sources.md":
        return "sources"
    if f.name == "README.md":
        return "readme"
    return f.stem.split("_")[0]


def plain(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    return re.sub(r"[*`]", "", s).strip()


heads = {file_key(f): [plain(m.group(2)) for m in (re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", l) for l in lines) if m]
         for f, lines in texts.items()}


def resolve_sec(target):
    key, _, path = target.partition("/")
    hs = heads.get(key)
    if hs is None:
        return False
    start = 0
    for needle in path.split("::"):
        found = next((j for j in range(start, len(hs)) if hs[j].startswith(needle)), None)
        if found is None:
            found = next((j for j in range(start, len(hs)) if needle in hs[j]), None)
        if found is None:
            return False
        start = found + 1
    return True

# ---- 逐行检查正文 ----
for f, lines in texts.items():
    for i, line in enumerate(lines, 1):
        # 检查 1：来源编号存在
        for m in SRC_REF.finditer(line):
            sid = m.group(1)
            if sid not in registry and sid not in declared_unused:
                err(f, i, f"引用的来源编号 {sid} 没有登记")
        # 检查 3：指向已删除源文件
        if LOCAL_PATH.search(line):
            err(f, i, "含本地路径或“本地存档”字样：" + LOCAL_PATH.search(line).group(0))
        names = DOWNLOAD_NAME.findall(line)
        if names:
            backticked = re.findall(r"`[^`]*\." + DOWNLOAD_EXT + r"`", line, re.I)
            official = URL.search(line) or any(s in has_url for s in SRC_REF.findall(line))
            if backticked or not official:
                err(f, i, "引用了不在仓库中的下载文件，且同一行没有官方来源：" + "、".join(names))
        # 检查 4：内部链接
        for m in MD_LINK.finditer(line):
            target = m.group(1).strip("<>")
            if target.startswith("#sec:"):
                if not resolve_sec(target[5:]):
                    err(f, i, f"小节链接找不到对应标题：{target}")
                continue
            if re.match(r"(https?:|mailto:|#)", target):
                continue
            path = target.split("#")[0]
            if path and not (f.parent / path).exists():
                err(f, i, f"内部链接指向不存在的文件：{target}")
        for m in CODE_PATH.finditer(line):
            p = m.group(1)
            if any((base / p).exists() for base in (f.parent, KB, ROOT)):
                continue
            if "/" in p or p.endswith(".md"):
                warn(f, i, f"提到的文件在仓库里找不到：{p}")
        # 检查 5：事项编号存在
        if f != OPEN_Q:
            for m in Q_REF.finditer(line):
                qid = m.group(1)
                if qid not in q_items:
                    err(f, i, f"引用的事项编号 {qid} 在 90 文件中不存在")


# ---- 资料库以外的说明文件（README、交接）：只查本地路径、下载件、内部链接 ----
for f in sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts and KB not in p.parents):
    for i, line in enumerate(strip_code(f.read_text(encoding="utf-8")), 1):
        if LOCAL_PATH.search(line):
            err(f, i, "含本地路径或“本地存档”字样：" + LOCAL_PATH.search(line).group(0))
        names = DOWNLOAD_NAME.findall(line)
        if names and not URL.search(line):
            err(f, i, "引用了不在仓库中的下载文件：" + "、".join(names))
        for m in MD_LINK.finditer(line):
            target = m.group(1).strip("<>")
            if re.match(r"(https?:|mailto:|#)", target):
                continue
            path = target.split("#")[0]
            if path and not (f.parent / path).exists():
                err(f, i, f"内部链接指向不存在的文件：{target}")

# 检查 5：❓ 与 90 对应（按章）
for f, lines in texts.items():
    if f.name in ("90_open-questions.md", "README.md", "00_project-status.md"):
        continue
    n = sum(l.count("❓") for l in lines)
    if not n:
        continue
    stem = f.stem.split("_")[0]
    body = "\n".join(lines)
    has_local = re.search(r"^#{2,3} .*(待查|未决|存疑)", body, re.M)
    in_90 = re.search(r"(?<![\w.])" + re.escape(stem) + r"(?![\w.])", q_text)
    if not (has_local or in_90):
        warn(f, 0, f"有 {n} 个 ❓，但本章没有待查小节，90 文件也没有提到本章")

for e in errors:
    print("ERROR   " + e)
for w in warnings:
    print("WARNING " + w)
print(f"\n来源登记 {len(registry)} 个；90 文件事项编号 {len(q_items)} 个")
print(f"错误 {len(errors)} 个，警告 {len(warnings)} 个")
sys.exit(1 if errors else 0)
