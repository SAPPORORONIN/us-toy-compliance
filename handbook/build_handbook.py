# -*- coding: utf-8 -*-
"""从 us-toy-kb/*.md 生成离线单文件 HTML 手册。

用法：python handbook/build_handbook.py           生成并覆盖 HTML
      python handbook/build_handbook.py --internal  内部版：附录保留 00 进度表，不改写工作说明（默认是公开版）
      python handbook/build_handbook.py --check   只检查：仓库里的 HTML 是否与资料库一致（忽略“本文件生成”日期），
                                                  不一致或有坏链接时退出码为 1，不写文件
输出：同目录下 美国玩具潮玩测试合规手册.html（构建产物，禁止手改；改内容请改 us-toy-kb/*.md 后重跑本脚本）
资料库是唯一内容来源：本脚本只做排版、链接和交互，不改写内容。
"""
import html
import json
import re
import sys
from urllib.parse import unquote
from datetime import date
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.common.utils import escapeHtml

HERE = Path(__file__).resolve().parent
KB = HERE.parent / "us-toy-kb"
OUT = HERE / "美国玩具潮玩测试合规手册.html"
CHECK = "--check" in sys.argv
# 公开版（默认，GitHub Pages 发布的就是公开版）：附录不收 00 进度表；90 改名“未决问题”；
# 资料库里记录资料来路的工作说明（如“用户下载的”“用户提供的正本”）在渲染时改为中性措辞。资料库 md 不改。
PUBLIC = "--internal" not in sys.argv
PUBLIC_TITLES = {"90": "90 未决问题"}
# (正则, 替换)，按顺序执行；只处理工作痕迹，不碰“用户手册”“用户拆卸”“最终用户清单”等正文用语
PUBLIC_REWORD = [
    (r"等待用户提供资料", "等待补充资料"),
    (r"需要用户决定", "需要决定"),
    (r"用户同意后下载", "下载"),
    (r"用户从", "从"),
    (r"用户提供的研究摘要", "一份二手研究摘要"),
    (r"用户已提供正本", "已取得正本"),
    (r"用户提供原文：", "原文："),
    (r"用户提供：", "原文："),
    (r"用户提供的", ""),
    (r"用户购买的正本|用户购买正本", "购买的正本"),
    (r"由用户下载", "需人工取得"),
    (r"用户下载被拦截", "人工取得被拦截"),
    (r"；用户下载）", "）"),
    (r"（用户下载）", ""),
    (r"用户下载的", ""),
    (r"用户下载", "取得"),
    (r"用户粘贴", "转贴文本"),
    (r"用户(决定|确定|确认)", r"\1"),
    (r"用户若有", "如有"),
    (r"由用户 (20\d\d-\d\d-\d\d) 决定", r"于 \1 决定"),
    (r"用户 (20\d\d-\d\d-\d\d) ", r"\1 "),
]


PUBLIC_NOTE = ("\n- 这是公开版：附录不收项目进度表；资料库里记录资料来路的工作说明（谁下载、谁提供了原文）"
               "改为中性措辞，事实、数值和来源编号不变。") if PUBLIC else ""


def public_text(text):
    for pat, rep in PUBLIC_REWORD:
        text = re.sub(pat, rep, text)
    return text
GEN_DATE = re.compile(r"本文件生成 \d{4}-\d{2}-\d{2}")

# ---------------------------------------------------------------- 章节编排
# (key, 文件名)；key 用于锚点和“NN 文件”“NN §”引用
PARTS = [
    # 阅读顺序：先定年龄 → 按产品类型 → 评审工作台 → 联邦法规 → 州法 → 进口与上市 → 上市后义务 → 附录。
    # 各部分依次编为第 1–8 部分，章编号“部分.序号”（如 5.2）由脚本按此处顺序生成；资料库文件编号不变。
    # 年龄定位：定义 → 年龄判定 → 14+ 的风险和案例 → 标 14+ 后仍适用什么；第一页导读由脚本生成（见 AGE_GUIDE）
    ("年龄定位", [("02", "02_childrens-product-definition.md"),
              ("08", "08_chaowan-risk.md"),
              ("09", "09_enforcement-cases.md"),
              ("06", "06_general-use-products.md"),
              ("03", "03_age-band-matrix.md")]),
    ("按产品类型", [("25", "25_product-type-cards.md"),
                ("17", "17_safety-design-test-parameters.md")]),
    ("评审工作台", [("11", "11_supplier-review-checklist.md"),
                ("26", "26_labeling-master-table.md"),
                ("18", "18_lab-report-review.md")]),
    ("联邦法规", [("01", "01_framework.md"),
              ("04", "04_certification-testing.md"),  # 2026-12-13 原 04 与 04b 合并
              ("05", "05_chemicals.md"),
              ("19", "19_tsca-federal-chemicals.md")]),
    # 州法按义务类型排：总表 → 化学品和 PFAS → 毛绒玩具法 → 包装有毒物质 → 环保声明（EPR 移到“上市后义务”）
    ("州法", [("27", "27_state-law-by-obligation.md"),
            ("07", "07_state-laws.md"),
            ("07b", "07b_state-laws-supplement.md"),
            ("07c", "07c_stuffed-toy-laws.md"),
            ("20", "20_packaging-toxics.md"),
            ("23", "23_environmental-claims-recycling-labels.md")]),
    ("进口与上市", [("14", "14_country-of-origin-marking.md"),
                ("15", "15_fcc-wireless.md"),
                ("21", "21_lithium-battery-transport.md"),
                ("22", "22_uflpa-forced-labor.md"),
                ("16", "16_ip-counterfeit.md")]),
    # 上市后义务：年度合规日历 → 召回 → 生产者责任（EPR）
    ("上市后义务", [("28", "28_compliance-calendar.md"),
               ("24", "24_recall-procedures.md"),
               ("13", "13_epr-overview.md"),
               ("13a", "13a_battery-epr.md"),
               ("13b", "13b_packaging-epr.md")]),
    ("附录", [("91", "91_glossary.md"),
            ("92", "92_regulatory-tracking-sources.md"),
            ("sources", "sources.md"),
            ("90", "90_open-questions.md"),
            ("00", "00_project-status.md"),
            ("readme", "README.md")]),
]
if PUBLIC:
    PARTS = [(part, [(k, f) for k, f in items if k != "00"]) for part, items in PARTS]
# 不收录：10（范围外，仅存档）、12（手册结构草案，内部用）

AGE_FIRST = "02"  # 导读页插在这一章前面
# 年龄定位导读：只放链接，不改写资料库内容。(步骤, 看什么, [(文件 key, 二级标题开头；None = 整章)])
AGE_GUIDE = [
    ("定义", "什么算“儿童产品”：12 岁线、标签不是决定因素、收藏品条款",
     [("02", "1."), ("02", "2."), ("02", "4.")]),
    ("年龄判定", "CPSC 怎么判断产品面向几岁：年龄判定指南和消费者认知",
     [("04", "5."), ("02", "3."), ("02", "8.")]),
    ("14+ 的风险和案例", "行业为什么标 14+、这个做法的风险、CPSC 的执法案例",
     [("08", "A."), ("08", "B."), ("08", "C."), ("09", None)]),
    ("标 14+ 后仍适用", "定位为一般用途产品后仍要满足的规定，以及各年龄段对照",
     [("06", "6."), ("03", None), ("08", "D.")]),
]

AGE_TITLE = "先定年龄：阅读顺序"

# 阅读编号：key -> "部分.序号"；导读页 key 为 "age"
NUM = {}
PART_NO = {}
for _p, (_part, _items) in enumerate(PARTS, 1):
    PART_NO[_part] = _p
    _keys = [k for k, _ in _items]
    if AGE_FIRST in _keys:
        _keys.insert(_keys.index(AGE_FIRST), "age")
    for _i, _k in enumerate(_keys, 1):
        NUM[_k] = f"{_p}.{_i}"


def part_label(part):
    return f"第 {PART_NO[part]} 部分 · {part}" if part in PART_NO else part


# 速览：从资料库原样摘出的小节（文件 key, 小节标题开头）
OVERVIEW = [
    ("03", "## 0."),
    ("08", "## A."),
    ("06", "## 6."),
    ("11", "## 0."),
]

SRC_PREFIX = r"(?:ST2|ST|SS|SD|BT|PK|CO|FC|IP|TR|TS|TP|LB|FL|EC|RC|S|B|A)"
Q_PREFIX = r"(?:Q|L|P|D|U|R)"
SRC_ROW = re.compile(r"^\*{0,2}\[?(" + SRC_PREFIX + r"-\d{1,3})\]?\*{0,2}$")
Q_ROW = re.compile(r"^~{0,2}\*{0,2}(" + Q_PREFIX + r"-\d{1,3})\*{0,2}~{0,2}$")

STATUS = {
    "✅": "ok", "🟡": "y", "❓": "q", "💡": "idea", "⛔": "out", "⭐": "star",
    "⚠️": "warn", "✔": "done", "❌": "no",
}

TOKEN_RE = re.compile(
    r"(?P<url>https?://[^\s<>\"'，；。、（）【】「」]+[^\s<>\"'，；。、（）【】「」.,;:)])|"
    r"(?P<src>(?<![A-Za-z0-9-])" + SRC_PREFIX + r"-\d{1,3}(?![0-9A-Za-z]))"
    r"|(?P<q>(?<![A-Za-z0-9-])" + Q_PREFIX + r"-\d{1,3}(?![0-9A-Za-z]))"
    r"|(?P<fref>(?<![\w.\-:/–~])(?:0\d|1\d|2[0-7]|9[0-2])[abc]?(?:\s?文件|(?=\s?(?:§|第\s?\d|案例))))"
    r"|(?P<emo>⚠️|✅|🟡|❓|💡|⛔|⭐|✔|❌)"
)
CODE_FILE_RE = re.compile(r"^(\d\d[abc]?)_[\w.\-]+\.md$|^(sources|README)\.md$")


def chap_id(key):
    return "c-" + key


class Ctx:
    def __init__(self):
        self.src = {}        # id -> dict(file, grade, title, url)
        self.src_dups = []
        self.q = {}          # id -> text
        self.files = {}      # key -> filename
        self.titles = {}     # key -> h1 text
        self.unresolved = {}  # token -> count
        self.counts = {k: 0 for k in STATUS.values()}
        self.cur = None      # 当前渲染章节 key
        self.nolink = False  # 正在渲染链接文字：不再套链接
        self.heads = {}      # key -> [(id, 级别, 标题纯文本)]
        self.sec_used = []   # (目标, 解析到的标题)


CTX = Ctx()
MISMATCH = []  # (章节, 原文标记数, 渲染出的标记数)


def cells(line):
    s = line.strip()
    if not s.startswith("|"):
        return None
    parts = [c.strip() for c in s.strip("|").split("|")]
    return parts


def scan_registries(texts):
    for key, text in texts.items():
        for line in text.splitlines():
            c = cells(line)
            if not c or len(c) < 2:
                continue
            m = SRC_ROW.match(c[0])
            if m:
                sid = m.group(1)
                rec = {"file": key, "grade": c[1] if len(c) > 1 else "",
                       "title": c[2] if len(c) > 2 else "",
                       "url": c[3] if len(c) > 3 else ""}
                if sid in CTX.src:
                    CTX.src_dups.append((sid, CTX.src[sid]["file"], key))
                else:
                    CTX.src[sid] = rec
            if key == "90":
                m = Q_ROW.match(c[0])
                if m and m.group(1) not in CTX.q:
                    CTX.q[m.group(1)] = c[1]


def plain(s):
    s = re.sub(r"\*\*|~~|`", "", s)
    return s


def link_token(m):
    g = m.lastgroup
    t = m.group(0)
    if CTX.nolink and g in ("url", "src", "q", "fref"):
        return t
    if g == "src":
        rec = CTX.src.get(t)
        if not rec:
            CTX.unresolved[t] = CTX.unresolved.get(t, 0) + 1
            return t
        tip = f"{t} · {plain(rec['grade'])} · {plain(rec['title'])}"
        return (f'<a class="sref" href="#src-{t}" title="{html.escape(tip, quote=True)}">{t}</a>')
    if g == "q":
        txt = CTX.q.get(t)
        if txt is None:
            return t
        tip = f"{t} · {plain(txt)}"
        return f'<a class="qref" href="#q-{t}" title="{html.escape(tip[:300], quote=True)}">{t}</a>'
    if g == "fref":
        # “07 文件” → “第 5.2 章”；“07 §1” → “5.2 §1”（显示阅读编号，悬停显示资料库文件编号）
        key = re.match(r"\d\d[abc]?", t).group(0)
        if key not in CTX.files or key not in NUM:
            return t
        disp = f"第 {NUM[key]} 章" if "文件" in t else NUM[key]
        if CTX.nolink or key == CTX.cur:
            return disp
        tip = f"资料库 {key} 文件 · {CTX.titles.get(key, '')}"
        return f'<a class="fref" href="#{chap_id(key)}" title="{html.escape(tip, quote=True)}">{disp}</a>'
    if g == "url":
        u = html.unescape(t)
        return f'<a class="url" href="{html.escape(u, quote=True)}" target="_blank" rel="noopener">{t}</a>'
    if g == "emo":
        cls = STATUS[t]
        CTX.counts[cls] += 1
        return f'<span class="st st-{cls}">{t}</span>'
    return t


def render_text(self, tokens, idx, options, env):
    CTX.nolink = bool(tokens[idx].meta.get("nolink"))
    out = TOKEN_RE.sub(link_token, escapeHtml(tokens[idx].content))
    CTX.nolink = False
    return out


def render_code_inline(self, tokens, idx, options, env):
    content = tokens[idx].content
    m = CODE_FILE_RE.match(content.strip())
    esc = escapeHtml(content)
    if m:
        key = m.group(1) or ("sources" if m.group(2) == "sources" else "readme")
        if key in CTX.files:
            return f'<a class="fref" href="#{chap_id(key)}"><code>{esc}</code></a>'
    return f"<code>{esc}</code>"


MD = MarkdownIt("commonmark", {"html": False, "breaks": True}).enable(["table", "strikethrough"])
MD.add_render_rule("text", render_text)
MD.add_render_rule("code_inline", render_code_inline)


def index_headings(key, text):
    """预先登记每章的标题和 id（与 render_md 的编号规则一致），供“#sec:”小节链接解析。"""
    tokens = MD.parse(text)
    out = []
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            out.append((f"{key}-h{len(out) + 1}", int(tok.tag[1]), plain(tokens[i + 1].content).strip()))
    CTX.heads[key] = out


def resolve_sec(target):
    """#sec:KEY/标题开头[::下级标题开头] → 标题 id。先按“开头是”匹配，再按“包含”匹配；找不到就报错。"""
    key, _, path = target.partition("/")
    heads = CTX.heads.get(key)
    if heads is None:
        raise SystemExit(f"小节链接：没有这一章 {key}（{target}）")
    start, hit = 0, None
    for needle in path.split("::"):
        found = next((j for j in range(start, len(heads)) if heads[j][2].startswith(needle)), None)
        if found is None:
            found = next((j for j in range(start, len(heads)) if needle in heads[j][2]), None)
        if found is None:
            raise SystemExit(f"小节链接找不到标题：{target}")
        start, hit = found + 1, heads[found]
    CTX.sec_used.append((target, hit[2]))
    return hit[0]


def render_md(text, key, toc):
    """渲染一个 md；给标题、来源行、待查行加锚点；收集 h2/h3 目录。"""
    CTX.cur = key
    tokens = MD.parse(text)
    n = 0
    for i, tok in enumerate(tokens):
        if tok.type == "inline" and tok.children:
            depth = 0
            for ch in tok.children:
                if ch.type == "link_open":
                    depth += 1
                    href = unquote(ch.attrGet("href") or "")
                    if href.startswith("#sec:"):
                        ch.attrSet("href", "#" + resolve_sec(href[5:]))
                        ch.attrSet("class", "fref")
                elif ch.type == "link_close":
                    depth -= 1
                elif depth and ch.type == "text":
                    ch.meta["nolink"] = True
        if tok.type == "heading_open":
            n += 1
            hid = f"{key}-h{n}"
            tok.attrSet("id", hid)
            lvl = int(tok.tag[1])
            if toc is not None and lvl in (2, 3):
                t = plain(tokens[i + 1].content)
                t = re.sub(r"\[(?:[A-Z0-9]+-\d+[a-z]?)\]|⚠️|✅|🟡|❓|💡|⛔|⭐|✔|❌", "", t)
                toc.append((lvl, re.sub(r"\s+", " ", t).strip(), hid))
        elif tok.type == "tr_open":
            # 第一个单元格内容
            j = i + 1
            while j < len(tokens) and tokens[j].type not in ("inline", "tr_close"):
                j += 1
            if j < len(tokens) and tokens[j].type == "inline":
                first = tokens[j].content.strip()
                m = SRC_ROW.match(first)
                if m and CTX.src.get(m.group(1), {}).get("file") == key:
                    tok.attrSet("id", "src-" + m.group(1))
                    tok.attrSet("class", "srcrow")
                elif key == "90":
                    m = Q_ROW.match(first)
                    if m:
                        tok.attrSet("id", "q-" + m.group(1))
                        tok.attrSet("class", "qrow")
    out = MD.renderer.render(tokens, MD.options, {})
    # 任务清单
    out = re.sub(r"<li>\[ \] ?", '<li class="task"><input type="checkbox" class="tk"> ', out)
    out = re.sub(r"<li>\[x\] ?", '<li class="task"><input type="checkbox" class="tk" checked> ', out)
    # 表格横向滚动
    out = out.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    return out


def extract_section(text, head_prefix):
    lines = text.splitlines()
    start = None
    level = None
    for i, ln in enumerate(lines):
        if start is None and ln.startswith(head_prefix):
            start = i
            level = len(ln) - len(ln.lstrip("#"))
            continue
        if start is not None:
            m = re.match(r"^(#+) ", ln)
            if m and len(m.group(1)) <= level:
                return "\n".join(lines[start:i]), lines[start]
    if start is None:
        raise SystemExit(f"速览小节找不到：{head_prefix}")
    return "\n".join(lines[start:]), lines[start]


def lawyer_items():
    """90 文件 B1/B2 中“涉及”列 → 每章的待律师意见条目。"""
    text = (KB / "90_open-questions.md").read_text(encoding="utf-8")
    sec = re.search(r"## B\. 需要律师意见.*?(?=\n## B3)", text, re.S).group(0)
    per = {}
    for line in sec.splitlines():
        c = cells(line)
        if not c or not Q_ROW.match(c[0]):
            continue
        qid = Q_ROW.match(c[0]).group(1)
        for k in re.findall(r"\d\d[abc]?", c[-1]):
            per.setdefault(k, []).append((qid, plain(c[1])))
    return per


def meta_line(text, label):
    m = re.search(r"^" + label + r"[:：]\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


EMO_RE = re.compile(r"⚠️|✅|🟡|❓|💡|⛔|⭐|✔|❌")

# 年龄标尺：03 文件 §0 表格“分界线”列（按行序）→ 年龄区间（岁；含下限、不含上限）
# 只决定横条的位置；文字全部取自 03 文件原表。表格行变了会报错，不会悄悄画错。
AGE_ROWS = [
    ("≤18 个月", 0, 1.5),
    (">18 个月", 1.5, 3),
    ("<3 岁", 0, 3),
    ("3 岁 ~ <6 岁", 3, 6),
    ("3 岁 ~ <8 岁", 3, 8),
    (">36 个月", 3, 8),
    ("<8 岁", 0, 8),
    ("≤12 岁", 0, 13),
    ("<14 岁", 0, 14),
    ("≥14 岁", 14, 16),
]
AXIS_MAX = 16
TICKS = [(0, "0"), (1.5, "18 个月"), (3, "3 岁"), (6, "6"), (8, "8"), (13, "13"), (14, "14"), (16, "")]


def inline(s):
    CTX.cur = "ruler"
    return MD.renderInline(s)


def ruler_html(text03):
    body, _ = extract_section(text03, "## 0.")
    rows = []
    for line in body.splitlines():
        c = cells(line)
        if not c or len(c) < 4 or c[0] in ("分界线",) or set(c[0]) <= set("-: "):
            continue
        rows.append(c)
    if len(rows) != len(AGE_ROWS):
        raise SystemExit(f"03 §0 表格行数变了（{len(rows)}），请更新 AGE_ROWS")
    pct = lambda v: f"{v / AXIS_MAX * 100:.3f}%"
    out = ['<div class="ruler">',
           '<div class="rl-row rl-axisrow"><div class="rl-lab rl-unit">分界线（法规）</div><div class="rl-axis">']
    for v, lab in TICKS:
        out.append(f'<span class="tk{" k" if v == 14 else ""}" style="left:{pct(v)}">{lab}</span>')
    out.append('</div></div>')
    for c, (head, lo, hi) in zip(rows, AGE_ROWS):
        label = plain(c[0])
        if not label.startswith(head):
            raise SystemExit(f"03 §0 第 {AGE_ROWS.index((head, lo, hi)) + 1} 行不是“{head}”而是“{label}”，请更新 AGE_ROWS")
        if lo / AXIS_MAX >= 0.5:
            pos = f'text-align:right;padding-right:calc(100% - {pct(hi)})'
        else:
            pos = f'padding-left:{pct(lo)}'
        grid = "".join(f'<i class="gl{" k" if v == 14 else ""}" style="left:{pct(v)}"></i>' for v, _ in TICKS[1:-1])
        out.append(
            f'<div class="rl-row" data-lo="{lo}" data-hi="{hi}">'
            f'<div class="rl-lab"><b>{inline(c[0])}</b><small>{inline(c[1])}　{inline(c[3])}</small></div>'
            f'<div class="rl-track">{grid}<i class="rl-sel"></i>'
            f'<div class="rl-bar" style="left:{pct(lo)};width:{pct(hi - lo)}"></div></div>'
            f'<span class="rl-txt" style="{pos}">{inline(c[2])}</span></div>')
    out.append('</div>')
    return "".join(out)


def split_code(key, title):
    if title.startswith(key + " "):
        return key, title[len(key) + 1:]
    return "", title


def disp_title(key):
    """阅读编号 + 章名（不带资料库文件编号）"""
    if key == "age":
        return f"{NUM['age']} {AGE_TITLE}"
    return f"{NUM[key]} {split_code(key, CTX.titles[key])[1]}"


def chips(key, text, part_src):
    n = {k: 0 for k in ("✅", "🟡", "❓", "💡")}
    for m in EMO_RE.findall(text):
        if m in n:
            n[m] += 1
    out = []
    asof = meta_line(text, "截至")
    if asof:
        out.append(f'<span class="chip">截至 {html.escape(asof[:40])}</span>')
    if part_src:
        out.append(f'<span class="chip">来源 {part_src} 条</span>')
    names = {"✅": "已核原文", "🟡": "二手", "❓": "未查到", "💡": "推理 / 建议"}
    cls = {"✅": "ok", "🟡": "y", "❓": "q", "💡": "idea"}
    for k, v in n.items():
        if v:
            out.append(f'<span class="chip c-{cls[k]}" title="{names[k]}：本章出现 {v} 处">{k} {v}</span>')
    return "".join(out), n


def main():
    texts = {}
    order = []
    part_of = {}
    for part, items in PARTS:
        for key, fn in items:
            p = KB / fn
            if not p.exists():
                raise SystemExit(f"缺文件：{p}")
            texts[key] = p.read_text(encoding="utf-8")
            if PUBLIC:
                texts[key] = public_text(texts[key])
            CTX.files[key] = fn
            m = re.search(r"^# (.+)$", texts[key], re.M)
            CTX.titles[key] = plain(m.group(1)) if m else fn
            if PUBLIC and key in PUBLIC_TITLES:
                CTX.titles[key] = PUBLIC_TITLES[key]
            order.append(key)
            part_of[key] = part
    scan_registries(texts)
    for k in order:
        index_headings(k, texts[k])
    lawyer = lawyer_items()
    src_count = {}
    for sid, rec in CTX.src.items():
        src_count[rec["file"]] = src_count.get(rec["file"], 0) + 1

    nav = []      # (part, [(key, title, toc)])
    sections = []  # (key, title, html)

    # ---- 首页
    status_text = texts["00"] if "00" in texts else (KB / "00_project-status.md").read_text(encoding="utf-8")
    kb_date = meta_line(status_text, "更新")[:10]
    scope = meta_line(status_text, "范围")
    reader = meta_line(status_text, "读者")
    rule3 = re.search(r"^3\. \*\*状态标注\*\*.*$", texts["readme"], re.M).group(0)
    rule2 = re.search(r"^2\. \*\*来源等级\*\*\n((?:   - .*\n)+)", texts["readme"], re.M).group(0)
    info_md = [
        f"""## 这本手册怎么来的

- 全部内容由 `us-toy-kb` 资料库的 Markdown 文件自动生成，没有另外改写。资料库更新后重新运行 `handbook/build_handbook.py` 即可。{PUBLIC_NOTE}
- 每章开头的“截至”日期是该章内容的核对日期。法规会变，引用前请看日期。
- 来源编号（如 S-01、SD-04）可以点击，跳到所在章节末尾的来源表；鼠标停在编号上会显示来源标题。
- 待查和待律师意见的编号（如 Q-18、L-02）可以点击，跳到附录“{disp_title("90")}”。
- 章节按阅读顺序编号（如 {NUM["07"]}）。资料库文件编号（如 07）保留在每章开头的文件名里，对照表在本页最后。正文里“07 文件”“07 §1”这类引用显示为阅读编号，鼠标停在上面会显示资料库文件编号；表格“涉及”列等处的裸编号仍是资料库文件编号。
""",
        f"""## 标记说明（资料库规则原文）

{re.sub(r"^3\. ", "- ", rule3)}

{re.sub(r"^2\. ", "- ", rule2)}""",
        f"""## 怎么用

- **先定年龄**：{part_label("年龄定位")}按“定义 → 年龄判定 → 14+ 的风险和案例 → 标 14+ 后仍适用”的顺序排列，第一页 {NUM["age"]} 是阅读顺序。
- **按产品类型查**：{NUM["25"]} 有毛绒、搪胶、盲盒、金属挂件、磁吸、发光发声、捏捏乐 7 张卡，每张链接到原文。
- **核对标签和包装**：{NUM["26"]} 把各章的标签、警示和声明收成一张总表，另有盲盒外盒一节。
- **查州法**：{NUM["27"]} 是州 × 义务总表，每格链接到原文小节。
- **查截止日期**：{NUM["28"]} 是年度合规日历，按月份列出每年要做的申报、注册和缴费，另列一次性节点。
- **评审一个产品**：从 {NUM["11"]} 开始，按 5 步勾选。打分、勾选和结论会保存在本机浏览器里，最后在“评审记录”处打印或存 PDF。
- **查某个问题**：用顶部搜索框，搜全部章节。
- **区分事实和判断**：顶部“标出 💡”会把含 💡（推理 / 建议，非法规事实）的段落和表格行标黄；“标出 ❓”标出尚未查清的内容。
- 范围外、不收录：`10_platform-rules.md`（平台规则，仅存档）、`12_handbook-outline.md`（手册结构草案）。
""",
    ]
    CTX.files["home"] = "（首页）"
    tot = {k: 0 for k in ("✅", "🟡", "❓", "💡")}
    for k in order:
        for m in EMO_RE.findall(texts[k]):
            if m in tot:
                tot[m] += 1
    figs = [(str(len(order)), "章", "资料库文件"), (str(len(CTX.src)), "条", "登记来源"),
            (str(tot["✅"]), "处", "✅ 已核对原文"), (str(tot["🟡"]), "处", "🟡 仅二手来源 / 未复核"),
            (str(tot["❓"]), "处", "❓ 暂时查不到"), (str(tot["💡"]), "处", "💡 推理 / 建议")]
    fig_html = "".join(
        f'<div class="fig"><b>{a}<small>{u}</small></b><span>{html.escape(l)}</span></div>' for a, u, l in figs)
    part_cards = []
    kbmap = []
    for part, items in PARTS:
        keys = [k for k, _ in items]
        if AGE_FIRST in keys:
            keys.insert(keys.index(AGE_FIRST), "age")
        lis = "".join(
            f'<a href="#{chap_id(k)}"><span class="code">{NUM[k]}</span>'
            f'<span>{html.escape(disp_title(k).split(" ", 1)[1])}</span></a>' for k in keys)
        part_cards.append(f'<div class="pcard"><h3>{html.escape(part_label(part))}</h3>{lis}</div>')
        for k in keys:
            kb = "（手册生成）" if k == "age" else CTX.files[k]
            kbmap.append(f'<tr><td>{NUM[k]}</td><td><code>{html.escape(kb)}</code></td>'
                         f'<td><a class="fref" href="#{chap_id(k)}">{html.escape(disp_title(k).split(" ", 1)[1])}</a></td></tr>')
    disc = (f'本手册不构成法律意见。内容截至资料库日期 {html.escape(kb_date)}，法规会变，'
            '一切以官方原文为准；💡 标记的内容和评审工作台的打分阈值属于编者个人判断，未经律师确认。')
    home_html = (
        f'<aside class="disc disc-top" role="note"><b>免责声明</b><div>{disc}</div></aside>'
        '<div class="hero">'
        '<div class="hero-t"><h1 id="home-h1">美国玩具·潮玩测试合规手册</h1>'
        f'<p class="lede">{inline(scope)}</p>'
        f'<p class="sub">读者：{inline(reader)}</p>'
        f'<p class="sub">资料库版本 {kb_date}　本文件生成 {date.today().isoformat()}</p>'
        '<div class="hero-go"><a class="btn" href="#c-11">开始评审一个产品</a><a class="btn ghost" href="#c-age">先定年龄</a><a class="btn ghost" href="#c-25">按产品类型查</a><a class="btn ghost" href="#c-ov">一页速览</a></div></div>'
        f'<div class="figs">{fig_html}<p class="figs-n">✅🟡❓💡 为资料库中标记出现的次数</p></div>'
        '</div>'
        '<section class="hsec"><h2 id="home-age">年龄分界线</h2>'
        f'<p class="from">摘自 <a class="fref" href="#c-03">{html.escape(disp_title("03"))}</a> §0；横条为各条法规覆盖的年龄段，橙线为 14 岁</p>'
        f'{ruler_html(texts["03"])}</section>'
        f'<section class="hsec"><h2 id="home-parts">章节</h2><div class="pcards">{"".join(part_cards)}</div></section>'
        '<section class="hsec info">' + "".join(
            f'<div class="icard">{render_md(m, "home" + str(i), None)}</div>' for i, m in enumerate(info_md)) +
        '</section>'
        '<section class="hsec"><h2 id="home-kbmap">章节编号对照</h2>'
        '<p class="from">左列是手册里的阅读编号，中列是 us-toy-kb 资料库的文件名（内部引用、表格“涉及”列用的是文件编号）。</p>'
        f'<div class="tw"><table><thead><tr><th>阅读编号</th><th>资料库文件</th><th>章名</th></tr></thead>'
        f'<tbody>{"".join(kbmap)}</tbody></table></div></section>')
    sections.append(("home", "首页", home_html))

    # ---- 速览
    ov_parts = []
    for key, head in OVERVIEW:
        body, hline = extract_section(texts[key], head)
        ov_parts.append((key, body))
    ov_toc = []
    ov_body = ""
    for k, body in ov_parts:
        ov_body += (f'<p class="from">摘自 <a class="fref" href="#{chap_id(k)}">{html.escape(disp_title(k))}</a></p>')
        ov_body += render_md(body, "ov" + k, ov_toc)
    ov_html = ('<header class="chead"><div class="crumb">开始</div>'
               '<div class="ctl"><h1 id="ov-h1">一页速览</h1></div>'
               '<p class="cdesc">以下各节从资料库原样摘出，标题下注明出处；完整内容见对应章节。</p></header>'
               f'<div class="md">{ov_body}</div>')
    sections.append(("ov", "一页速览", ov_html))
    nav.append(("开始", [("home", "首页", []), ("ov", "一页速览", [t for t in ov_toc if t[0] == 2])]))

    # ---- 正文章节
    for part, items in PARTS:
        entries = []
        for key, fn in items:
            toc = []
            body = render_md(texts[key], key, toc)
            raw_n = len(EMO_RE.findall(texts[key]))
            got_n = body.count('class="st st-')
            if raw_n != got_n:
                MISMATCH.append((key, raw_n, got_n))
            # 取出 h1，放进章头
            m = re.match(r'\s*<h1 id="([^"]+)">(.*?)</h1>\s*', body, re.S)
            h1_id, h1_inner = (m.group(1), m.group(2)) if m else (f"{key}-h1", html.escape(CTX.titles[key]))
            if m:
                body = body[m.end():]
            code, _ = split_code(key, CTX.titles[key])
            if code and h1_inner.startswith(code + " "):
                h1_inner = h1_inner[len(code) + 1:]
            chip_html, _n = chips(key, texts[key], src_count.get(key, 0))
            banner = ""
            if key in lawyer:
                lis = "".join(
                    f'<li><a class="qref" href="#q-{q}">{q}</a> {html.escape(t[:120])}{"…" if len(t) > 120 else ""}</li>'
                    for q, t in lawyer[key])
                banner = (f'<aside class="lawyer"><b>本章涉及待律师意见的判断</b>'
                          f'<span>摘自 {NUM["90"]}（资料库 90 文件）B 部分；B2 的 💡 判断在律师背书前不作为评审标准</span><ul>{lis}</ul></aside>')
            head = (f'<header class="chead"><div class="crumb">{html.escape(part_label(part))}</div>'
                    f'<div class="ctl"><span class=code>{NUM[key]}</span><h1 id="{h1_id}">{h1_inner}</h1></div>'
                    f'<div class="cmeta">{chip_html}<span class="chip file"><code>us-toy-kb/{fn}</code></span></div></header>')
            extra = ""
            if key == "11":
                steps = [(t, hid) for lvl, t, hid in toc if lvl == 2 and t.startswith("第")]
                flow = "".join(
                    f'<a class="fstep" href="#{hid}" data-step="{i + 1}"><b>{html.escape(t.split("：")[0])}</b>'
                    f'<span>{html.escape(t.split("：", 1)[1] if "：" in t else "")}</span><em></em></a>'
                    for i, (t, hid) in enumerate(steps))
                head += f'<div class="flow">{flow}</div>'
                extra = ('<div class="record"><h2 id="record">评审记录（打印 / 存 PDF）</h2>'
                         f'<p class="note">本节由手册工具生成，汇总你在本章和 {NUM["18"]} §4 中的勾选。'
                         '勾选只保存在本机浏览器里，换电脑或清除浏览器数据会丢失；需要存档请打印或存 PDF。</p>'
                         '<div id="recbox"></div></div>')
                toc.append((2, "评审记录（打印 / 存 PDF）", "record"))
            sections.append((key, disp_title(key), head + banner + f'<div class="md">{body}</div><!--/md-->' + extra))
            entries.append((key, CTX.titles[key], toc))
        nav.append((part, entries))

    # ---- 年龄定位导读（放在“年龄定位”板块最前）
    tocs = {k: toc for _, ents in nav for k, _, toc in ents}
    steps_html = ""
    for i, (step, what, refs) in enumerate(AGE_GUIDE, 1):
        links = []
        for k, prefix in refs:
            if prefix is None:
                links.append(f'<a class="fref" href="#{chap_id(k)}">{html.escape(disp_title(k))}</a>')
                continue
            hit = [(t, hid) for lvl, t, hid in tocs[k] if lvl == 2 and t.startswith(prefix)]
            if not hit:
                raise SystemExit(f"年龄定位导读：{k} 找不到以“{prefix}”开头的二级标题，请更新 AGE_GUIDE")
            t, hid = hit[0]
            # 链接文字取原文标题行（目录里的标题会去掉 💡 等标记，留下空括号）
            m = re.search(r"^## " + re.escape(prefix) + r"(.*)$", texts[k], re.M)
            label = prefix + re.sub(r"[*`]", "", m.group(1)) if m else t
            label = re.sub(r"\s*[✅🟡]+\s*$", "", label)
            links.append(f'<a class="fref" href="#{hid}">{NUM[k]} §{html.escape(label.strip())}</a>')
        steps_html += (f'<li><b>第 {i} 步：{html.escape(step)}</b><div class="guide-what">{html.escape(what)}</div>'
                       f'<div class="guide-links">{"".join(links)}</div></li>')
    age_html = (f'<header class="chead"><div class="crumb">{html.escape(part_label("年龄定位"))}</div>'
                f'<div class="ctl"><span class=code>{NUM["age"]}</span><h1 id="age-h1">{AGE_TITLE}</h1></div>'
                '<p class="cdesc">同一个产品按儿童产品（≤12 岁）还是 14+ 一般用途产品处理，后面要查的东西完全不同。'
                '按下面四步读；各步链接到资料库原文的小节，本页不另写内容。</p></header>'
                f'<div class="md"><ol class="guide">{steps_html}</ol></div>')
    first_age = next(i for i, (k, _, _) in enumerate(sections) if k == AGE_FIRST)
    sections.insert(first_age, ("age", disp_title("age"), age_html))
    for part, ents in nav:
        if part == "年龄定位":
            ents.insert(0, ("age", AGE_TITLE, []))

    # ---- 上一章 / 下一章
    seq = [k for k, _, _ in sections]
    titles = {k: t for k, t, _ in sections}
    final = []
    for i, (k, t, b) in enumerate(sections):
        pn = '<nav class="pn">'
        if i > 0:
            p = seq[i - 1]
            pn += f'<a class="prev" href="#{chap_id(p)}"><small>上一章</small><b>{html.escape(titles[p])}</b></a>'
        else:
            pn += '<span></span>'
        if i < len(seq) - 1:
            q = seq[i + 1]
            pn += f'<a class="next" href="#{chap_id(q)}"><small>下一章</small><b>{html.escape(titles[q])}</b></a>'
        pn += '</nav>'
        final.append((k, t, b + pn))

    # ---- 组装
    nav_html = []
    for gi, (part, entries) in enumerate(nav, 1):
        # 每个板块一个分组，颜色在 handbook.css 的 .g1–.g9（g1 = 开始，g2–g9 = 第 1–8 部分）
        if gi > 1:
            nav_html.append('</div>')
        nav_html.append(f'<div class="ng g{gi}"><div class="np">{html.escape(part_label(part))}</div>')
        for key, title, toc in entries:
            code, rest = split_code(key, title)
            code = NUM.get(key, code)
            sub = "".join(
                f'<a class="nh nh{lvl}" href="#{hid}">{html.escape(t)}</a>' for lvl, t, hid in toc)
            nav_html.append(
                f'<div class="nc" data-key="{key}"><a class="nt" href="#{chap_id(key)}" title="双击收起 / 展开小标题">'
                f'<span class="code">{html.escape(code)}</span><span class="tt">{html.escape(rest)}</span></a>'
                f'<div class="nsub">{sub}</div></div>')
    if nav:
        nav_html.append('</div>')
    sec_html = "\n".join(
        f'<section class="chap" id="{chap_id(k)}" data-key="{k}" data-title="{html.escape(t, quote=True)}">{b}'
        + ('' if k == 'home' else f'<aside class="disc disc-foot" role="note"><b>免责声明</b><div>{disc}</div></aside>')
        + '</section>'
        for k, t, b in final)

    css = (HERE / "handbook.css").read_text(encoding="utf-8")
    js = (HERE / "handbook.js").read_text(encoding="utf-8")
    mark = ('<svg class="mark" viewBox="0 0 28 28" aria-hidden="true">'
            '<rect x="3" y="6" width="22" height="3" rx="1.5" class="m1"/>'
            '<rect x="3" y="12.5" width="15" height="3" rx="1.5" class="m1"/>'
            '<rect x="3" y="19" width="9" height="3" rx="1.5" class="m1"/>'
            '<rect x="20" y="3" width="2.4" height="22" rx="1.2" class="m2"/></svg>')
    page = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>美国玩具·潮玩测试合规手册</title>
<style>{css}</style></head>
<body>
<header class="top">
  <button id="navbtn" class="ib" aria-label="目录"><span></span><span></span><span></span></button>
  <a class="brand" href="#c-home">{mark}<span class="bt">美国玩具·潮玩测试合规手册</span><span class="ver">资料库 {html.escape(kb_date[:10])}</span></a>
  <div class="search"><input id="q" type="search" placeholder="搜索全部章节" autocomplete="off"><kbd>/</kbd></div>
  <div class="tools">
    <label class="tg"><input type="checkbox" id="hl-idea"><span>标出 💡</span></label>
    <label class="tg"><input type="checkbox" id="hl-q"><span>标出 ❓</span></label>
    <button id="printbtn" class="ib txt" title="打印本章">打印本章</button>
  </div>
  <div id="prog"></div>
</header>
<nav id="nav">{''.join(nav_html)}</nav>
<main id="main">
<div id="results" hidden></div>
{sec_html}
</main>
<button id="totop" aria-label="回到顶部" hidden>↑</button>
<script>{js}</script>
</body></html>"""
    stale = False
    if CHECK:
        old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        stale = GEN_DATE.sub("", old) != GEN_DATE.sub("", page)
        print(f"检查模式：未写文件；仓库中的 HTML {'与资料库不一致，请重跑本脚本并提交' if stale else '与资料库一致'}")
    else:
        OUT.write_text(page, encoding="utf-8")

    # ---- 自检报告
    print(f"输出：{OUT}  ({len(page.encode('utf-8'))/1024:.0f} KB)")
    print(f"章节 {len(sections)}；来源登记 {len(CTX.src)}；待查登记 {len(CTX.q)}")
    print("资料库标记计数：", json.dumps(tot, ensure_ascii=False))
    print("各章 ✅🟡❓💡 等标记与原文数量不一致（多为代码块内不着色）：", MISMATCH or "无")
    if CTX.src_dups:
        print("来源编号重复登记（只链接到第一处）：", CTX.src_dups)
    if CTX.unresolved:
        print("未找到登记行的来源编号：", json.dumps(CTX.unresolved, ensure_ascii=False))
    nojs = re.sub(r"<script>.*?</script>", "", page, flags=re.S)
    ids = re.findall(r'\sid="([^"]+)"', nojs)
    dup_ids = sorted({i for i in ids if ids.count(i) > 1})
    hrefs = re.findall(r'href="#([^"]+)"', nojs)
    broken = sorted({h for h in hrefs if h not in set(ids)})
    print(f"内部链接 {len(hrefs)}，坏链接 {len(broken)}", broken[:30])
    print("重复的 id：", dup_ids[:20] or "无")
    print(f"小节链接（#sec:）{len(CTX.sec_used)} 个，全部解析成功")
    # 统一章节模板：一页结论 → 适用范围 → 要求 → 对评审的含义 → 待查 → 来源
    # 工作台（11、18、25、26）和附录不套模板。
    TPL = ["一页结论", "适用范围", "对评审的含义", "待查", "来源"]
    TPL_SKIP = {"11", "18", "25", "26", "91", "92", "sources", "90", "00", "readme"}
    bad = []
    for k in [k for _p, items in PARTS for k, _f in items if k not in TPL_SKIP]:
        h2 = re.findall(r"^## (.+)$", texts[k], re.M)
        pos = [next((i for i, h in enumerate(h2) if w in h), None) for w in TPL[:-1]]
        # “来源”取最后一个（正文标题里可能出现“官方来源”等字样）
        pos.append(next((i for i in range(len(h2) - 1, -1, -1) if "来源" in h2[i]), None))
        if None in pos or pos != sorted(pos):
            bad.append(f"{k}:{['缺' + w if q is None else w for w, q in zip(TPL, pos)]}")
    print("统一模板顺序不符的章：", bad or "无")
    if CHECK and (stale or broken or dup_ids):
        sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
