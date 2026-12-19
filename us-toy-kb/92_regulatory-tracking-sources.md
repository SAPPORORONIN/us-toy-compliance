# 92 法规变化跟踪来源清单

截至：2026-12-09（第 7 节复核周期 2026-12-13 新增）
用途：维护资料库时，到哪里看法规和执行信息的更新。**这是辅助工具，不是法规。**
核实方式：2026-12-09 逐个打开页面，记录页面上实际看到的更新方式。
- ✅ 页面已打开，更新方式在页面上可见
- ◐ 页面已打开，但订阅表单或选项在本次访问中未显示
- ❓ 页面未能打开（拒绝访问、人机验证或不存在），渠道未核实

---

## 1. 联邦通用

| 渠道 | 地址 | 更新方式 | 状态 | 对应资料库文件 |
|---|---|---|---|---|
| Federal Register（联邦公报）机构页 | https://www.federalregister.gov/agencies/consumer-product-safety-commission | 机构页上有 “Subscribe”；本库只打开了 CPSC 的机构页，其他机构（EPA、FTC、CBP、PHMSA、FCC、DHS）同一网站格式相同 | ✅（CPSC 页） | 全部联邦条目 |
| eCFR | 例：https://www.ecfr.gov/current/title-16/chapter-II/subchapter-B/part-1250 | 页面有 “Recent Changes”（https://www.ecfr.gov/recent-changes）、“My Subscriptions”（https://www.ecfr.gov/my/subscriptions）、各部分的 “Timeline” | ✅ | 01、04、05、17、19、21、23 |
| regulations.gov（规则制定卷宗和公众意见） | https://www.regulations.gov/ | — | ❓ 拒绝访问 | — |

## 2. 按机构

| 机构 | 渠道 | 地址 | 更新方式（页面原文要点） | 状态 | 对应文件 |
|---|---|---|---|---|---|
| CPSC | 订阅页 | https://www.cpsc.gov/Newsroom/Subscribe | 页面标题“Subscriptions”，订阅表单本次未显示 | ◐ | 01–06、09、17 |
| CPSC | 召回数据 API | https://www.cpsc.gov/Recalls/CPSC-Recalls-Application-Program-Interface-API-Information | 机器可读的召回数据接口（saferproducts.gov/RestWebServices/Recall，XML / JSON）；需主动查询，不是推送 | ✅ | 09、17 |
| FTC | Stay Connected | https://www.ftc.gov/news-events/stay-connected | 按主题的邮件订阅（GovDelivery）、RSS（https://www.ftc.gov/news-events/stay-connected/ftc-rss-feeds） | ✅ | 14、23 |
| EPA | TSCA 页面 | https://www.epa.gov/assessing-and-managing-chemicals-under-tsca | 页面有 “Get Email Alerts” 区块（化学品和农药新闻订阅）；另有站内新闻稿订阅 | ✅ | 19 |
| PHMSA | 危险材料法规页 | https://www.phmsa.dot.gov/standards-rulemaking/hazmat/hazardous-materials-standards-and-rulemaking-overview | “Sign-up for Email Alerts”（https://service.govdelivery.com/accounts/USDOTPHMSA/subscriber/new）；另有“Interpretations”“Notices and Advisory Bulletins” | ✅ | 21 |
| CBP | CSMS | https://www.cbp.gov/trade/automated/cargo-systems-messaging-service | “To receive the CSMS messages via email, please register below”；页面列出近期消息 | ✅ | 14、16、22 |
| CBP | UFLPA 页面 | https://www.cbp.gov/trade/forced-labor/UFLPA | 统计看板、进口商指引、FAQ 链接；本库未见专门订阅 | ✅（页面） | 22 |
| DHS | UFLPA 实体清单 | https://www.dhs.gov/uflpa-entity-list | 页面显示最后更新日期（本次为 2026-10-28）；站点通用订阅（GovDelivery）；新增实体另在联邦公报公布 | ✅ | 22 |
| FCC | RSS 和邮件 | https://www.fcc.gov/news-events/rss-feeds-and-email-updates-fcc | 各类文件、各局的 RSS；Daily Digest 邮件订阅说明 | ✅ | 15 |
| ASTM（F963） | 标准页 | https://www.astm.org/f0963-23.html | — | ❓ 拒绝访问 | 17 |

## 3. 各州

| 州 / 机构 | 渠道 | 地址 | 更新方式（页面原文要点） | 状态 | 对应文件 |
|---|---|---|---|---|---|
| 加州 OEHHA（Prop 65） | Listserv | https://oehha.ca.gov/about/listserv | 页面说明 OEHHA 维护邮件列表通知各项目新进展；Prop 65 选项在本次读取的文本中未显示；Prop 65 栏目另有 “Notices” “Latest News” | ◐ | 07 |
| 加州 CalRecycle（SB 343） | SB 343 页面 | https://calrecycle.ca.gov/wcs/recyclinglabels/ | “subscribe to the Material Characterization Study Listserv”；页面“Program News”列出诉讼和研究更新 | ✅ | 23 |
| 华盛顿 Ecology（CSPA） | CSPA 页面 | https://ecology.wa.gov/waste-toxics/reducing-toxic-chemicals/childrens-safe-products-act | “Sign up for the Children's Safe Products email list”（GovDelivery） | ✅ | 07 |
| 明尼苏达 MPCA（PFAS） | 报告页 | https://www.pca.state.mn.us/air-water-land-climate/reporting-pfas-in-products | 用户提供的页面打印件显示有 “PFAS reporting GovDelivery list” 订阅链接（ST-38）；本次在线访问遇人机验证 | ◐ | 07 |
| 新墨西哥 NMED（PFAS） | PFAS 页面 | https://www.env.nm.gov/pfas/ | “Stay Informed”（https://public.govdelivery.com/accounts/NMED/subscriber/new） | ✅ | 07b |
| 俄勒冈 OHA（Toxic-Free Kids） | 项目页 | https://www.oregon.gov/oha/ph/healthyenvironments/healthyneighborhoods/toxicsubstances/pages/toxic-free-kids.aspx | 页面写明可发邮件到项目邮箱获取规则变化的不定期更新；无订阅表单 | ✅ | 07 |
| 缅因 DEP | 安全化学品页 | https://www.maine.gov/dep/safechem/ | — | ❓ 拒绝访问 | 07 |
| TPCH（包装有毒物质） | 首页 | https://toxicsinpackaging.org/ | “Receive TPCH Updates by emailing contact@toxicsinpackaging.org”；首页“What's New”最新条目为 2024 年 | ✅ | 20 |

## 4. 非政府线索来源（B 级，只用作发现变化的线索）

| 来源 | 地址 | 说明 | 状态 |
|---|---|---|---|
| Safer States 立法追踪 | https://www.saferstates.org/bill-tracker/ | 倡导组织的州法案追踪；本次读取未见订阅方式；资料库已发现其标签不完整（07b） | ✅（页面） |
| The Toy Association | 资料库已存档其 2025 州立法综述（state-leg-review.pdf） | 行业协会；本次所试安全标准页面不存在 | ❓ |

## 5. 已知的近期节点（取自资料库各文件，供跟踪时对照）

| 日期 | 事项 | 见 |
|---|---|---|
| 2026-12-14 | 明尼苏达 PFAS 申报：获延期者截止 | 07 |
| 2026-12-31 | 2024-05-09 版锂电池标记停止使用 | 21 |
| 2027-01-01 | 新墨西哥 PFAS 申报截止；之后生产的产品须贴 PFAS 标签；华盛顿电池 EPR 入会 | 07b、13a |
| 2027-01-31 | TSCA PFAS 申报期开始（2026-12-19 复查未见 EPA 通知或修订终稿，按条文即此日）；华盛顿 CSPA 2026 年产品报告截止 | 19、07 |
| 2027-02-13 | 纽扣电池 16 CFR 1263 改用 ANSI/UL 4200A-2026（直接最终规则，生效前须再查联邦公报有无撤回，Q-62） | 04、06 |
| 2027 | CalRecycle 更新 SB 343 研究 | 23 |
| 2027-08-01 | 科罗拉多电池 EPR 入会 | 13a |
| 2028-01-01 | 科罗拉多电池标识；新墨西哥纺织品 PFAS 禁售、未申报产品禁售（20.13.2.9(E)）；加州 Prop 65 短版警示须写化学品名（按生产日期） | 13a、07b、07 |
| 2028-01-12 | 新泽西：化妆品、地毯 / 织物处理剂、食品包装含有意添加 PFAS 禁售；炊具 PFAS 标签 | 07b |
| 2028-08-27 | 新泽西：服装、尿布含有意添加 PFAS 禁售，制造商认证 | 07b |
| 进行中 | 加州 SB 343 初步禁令诉讼（California League of Food Producers v. Bonta） | 23 |

> 节点日期以各文件中的来源为准；本表只做索引，不新增事实。
> 每年固定日期、一次性节点和按事件计时的期限已汇总为年度合规日历，见 28 文件（2026-12-13）。

## 6. 本清单的已知缺口 ❓
1. regulations.gov、ASTM、缅因 DEP 页面未能打开，渠道未核实
2. CPSC 订阅表单、OEHHA Prop 65 邮件列表选项在本次访问中未显示
3. 未逐一核实其他各州（佛蒙特、伊利诺伊、康涅狄格、科罗拉多等）机构的订阅渠道

## 7. 复核周期 💡（2026-12-13 起的维护约定，不是法规要求）

具体日期不在这里重复列出：每年固定日期见 [年度合规日历 · 每年固定日期](<#sec:28/1. 每年固定日期>)，一次性节点见 [年度合规日历 · 一次性节点](<#sec:28/2. 一次性节点>)。本节只定“多久看一次、看完做什么”。

| 频率 | 做什么 |
|---|---|
| 每月 | 按本清单第 1–3 节的渠道看一遍公告和订阅邮件；有变化就改对应章节，把查不清的记入 `90_open-questions.md` |
| 日历节点前 30 天 | 对 28 文件中即将到期的每个日期，打开它指向的原文小节和官方来源，确认日期、门槛、费用没有变化 |
| 每季度 | 复核“截至”日期最早的几章；顺带补 Q-61 缺的访问日期，重查 Q-60 等待查的官方链接和 90 文件中的 ❓ |
| 每年 1 月 | 全库复核一次：28 文件中“每年固定日期”逐条对照当年官方公告，更新各章“截至”日期 |
| 随时 | 新法签署、规则终稿发布、CPSC 对潮玩类产品发出召回或警告时，当周更新 |

每次复核后：更新所改章节开头的“截至”日期和 `00_project-status.md` 第一行“更新”，运行 `python scripts/validate_kb.py`（应为 0 个错误）和 `python handbook/build_handbook.py`，把资料库和 HTML 一起提交。
