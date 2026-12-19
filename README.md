# 美国玩具·潮玩测试合规资料库与手册

这是一个美国玩具和潮玩（设计师玩具、盲盒、搪胶、毛绒挂件等）合规资料库，以及由它生成的单文件 HTML 手册。

- 在线手册：https://sappororonin.github.io/us-toy-compliance/
- 资料库（唯一内容来源）：[`us-toy-kb/`](us-toy-kb/)
- 手册成品（构建产物）：[`handbook/美国玩具潮玩测试合规手册.html`](handbook/美国玩具潮玩测试合规手册.html)

## 免责声明

本库是工作参考资料，**不构成法律意见**。法规会变，内容截至各章写明的日期；一切以官方原文和律师意见为准。每条事实的核实程度以库内的状态标记为准（见下文“证据规则”）；💡 标记的内容和评审工作台的打分阈值属于编者个人判断，未经律师确认。

## 覆盖范围

- **覆盖：** 美国法律红线，即联邦法律法规（CPSA、FHSA、CPSIA、16 CFR、ASTM F963 强制条款、TSCA、FCC、原产国标识、UFLPA 等）和州法（化学品与 PFAS、毛绒玩具法、包装有毒物质、电池和包装 EPR、环保声明）。
- **不覆盖：** 零售商、电商平台和品牌方自己的标准。它们在法律红线之上，各家不同，不纳入。`us-toy-kb/10_platform-rules.md` 只作存档，不进手册。

## 读者定位

美国品牌方的采购办（质量、产品安全、法律合规人员），用于评审供应商提交的产品是否合规。品牌方或进口商是儿童产品证书（CPC）和一般符合性证书（GCC）的出证方，承担法律责任。

## 目录结构

```
README.md                 本说明
index.html, .nojekyll     GitHub Pages 入口（跳转到手册）
CLAUDE.md                 协作约定（交接规则）
handbook/
  build_handbook.py       构建脚本：us-toy-kb/*.md → 手册 HTML
  handbook.css, handbook.js  手册样式和交互
  美国玩具潮玩测试合规手册.html  构建产物，禁止手改
  交接.md                 手册的交接记录
us-toy-kb/
  README.md               资料库规则与文件目录
  00_project-status.md    项目进度总表
  01–28_*.md              各章内容（每章末尾有本章来源登记表）
  sources.md              主来源登记表（S- 编号）
  90_open-questions.md    待查问题与待律师意见清单
  91_glossary.md          术语和缩写表
  92_regulatory-tracking-sources.md  法规变化跟踪来源
捏捏乐/交接.md            捏捏乐（含 slime）专题的交接记录
scripts/validate_kb.py    资料库校验脚本（只用 Python 标准库）
requirements.txt          构建依赖（版本固定）
.github/workflows/validate.yml  自动检查：每次推送和拉取请求时校验资料库并试构建
```

## 证据规则

完整规则见 [`us-toy-kb/README.md`](us-toy-kb/README.md)。要点：

1. **每条事实都有来源编号**（如 `S-01`、`ST-34`、`SD-12`），对应所在章节末尾或 `sources.md` 中的来源登记表，表中写有标题、官方链接、访问日期和来源等级。
2. **来源分三级：**
   - A 级：一手法规或官方来源（eCFR、Federal Register、美国法典、CPSC 官网、各州立法和政府官网）。
   - B 级：权威二手来源（第三方实验室、律所解读、行业协会）。
   - C 级：新闻、论坛，只作线索，不用于法规条款本身。
3. **四档状态标记：** ✅ 已核对原文；🟡 仅二手来源或未复核；❓ 暂时查不到（记入 `90_open-questions.md`，不推测）；💡 推理或建议（不是法规事实）。
4. **访问日期：** 来源表的“访问日期”是核对日期，表示当天打开过该链接、页面能打开且是登记的那份文件；不表示当天逐条重读了正文。正文内容以各章写明的核对说明为准。这与 `us-toy-kb/90_open-questions.md` 中 Q-61 的结案口径一致。打不开或只能看到缓存副本的链接，在登记行里注明。
5. **原件不入库：** 下载的法规、标准、数据表原件（PDF、Excel、Word 等）不放进本仓库。来源表写“原件未公开存档，以官方来源为准”，读者按表中的官方链接核对。ASTM 等标准受版权保护，资料库只摘要点、条款号和数值。

## 本地构建手册

需要 Python 3.10 以上。在仓库根目录运行：

```
python -m pip install -r requirements.txt
python scripts/validate_kb.py
python handbook/build_handbook.py
```

- `validate_kb.py` 检查来源编号是否都已登记、登记表是否有链接和访问日期、有没有指向已删除文件或本地路径的引用、内部链接是否有效、❓ 是否在 `90_open-questions.md` 中有对应。错误使退出码非零，警告只列出。
- `build_handbook.py` 把 `us-toy-kb/` 下的 Markdown 生成为 `handbook/美国玩具潮玩测试合规手册.html`，并打印自检结果（坏链接、未登记的来源编号、章节模板顺序等）。
- **手册 HTML 是构建产物，禁止手改。** 改内容请改资料库，再重新构建并把 HTML 一起提交。依赖版本固定，同一份资料库重新构建，结果只有首页的“本文件生成”日期不同。
- 默认生成**公开版**（GitHub Pages 发布的就是这一版）：附录不收 `00_project-status.md` 进度表，`90_open-questions.md` 显示为“未决问题”，资料库里记录资料来路的工作说明（如“用户下载的”）渲染时改为中性措辞，事实、数值和来源编号不变；资料库 Markdown 本身不改。加 `--internal` 生成内部版，只在本地看，不要提交。
- `python handbook/build_handbook.py --check` 只检查不写文件：仓库里的 HTML 与资料库不一致（忽略生成日期）或有坏链接时，退出码为 1。

每次推送和拉取请求，GitHub Actions 会自动运行上面的校验和检查（`.github/workflows/validate.yml`），只检查，不部署。手册网站由 GitHub Pages 从 `main` 分支直接发布。

## 报告错误

发现事实错误、链接失效或来源对不上，请在本仓库的 GitHub Issues 里提出，写明章节和小节、来源编号、你看到的官方原文链接。法规结论的修改以官方原文为准。

## 版权与许可

未另行声明前，本仓库内容保留所有权利。引用的美国联邦政府文本属公有领域；州法、标准和第三方资料的权利归各自权利人。
