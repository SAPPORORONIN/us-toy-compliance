# 15 FCC 无线 / 电子产品要求（47 CFR Part 15 + Part 2）

截至：2026-12-08（§1–§4 由后台子研究写成；§0、§5–§7 由主研究补写并核对 Federal Register 原文）
来源 ID 前缀 **FC-**，见文末。标记：✅ 读过一手来源（47 CFR 原文、FCC 官方页面/KDB、Federal Register）；🟡 二手（实验室、律所）；❓ 未核实。

---

## 0. 一页结论

1. **适用范围不看年龄**：FCC 管的是射频发射，**14+ 也照样管**。未经授权的射频设备不得营销，而**“营销”包括进口**（47 CFR 2.803）✅
2. **三类产品，三种路径**（详见 §7 决策表）：
   - 纯 LED + 电池 + 开关，没有振荡器 → 一般不需要授权
   - 带音乐 / 闪灯 / MCU 的电路（时钟 >9 kHz）= Class B 数字设备 → **SDoC**（自测自声明）。只有**纯电池供电且最高频率 <1.705 MHz** 时才可能按 15.103(h) 豁免；**USB 边充边用的不能豁免**
   - 蓝牙、2.4 GHz、遥控、Wi-Fi、有源 NFC = 有意辐射体 → **Certification（FCC ID）**
3. **SDoC 的责任方必须在美国**——通常是**美国品牌方或进口商**，中国工厂不能当（2.909、2.1077）✅。Certification 的获证人可以是中国工厂，但须指定美国送达代理人 ✅
4. **测试实验室有新限制**（2025-09-08 起）：被“prohibited entity”（含 Covered List、商务部实体清单、被认定为“外国对手”的主体等）**持股 ≥10% 或控制**的实验室、认证机构，FCC 不予承认；FCC 已撤销或拒绝承认 23 家 🟡。→ **评审时要核实测试报告出自 FCC 仍然承认的实验室** ✅
5. **电商平台新规**（2026-10-13 生效）：平台须在线上销售页显示 FCC ID（2027-03-01 / 2027-06-01 起分阶段）；提供仓储、履约服务的平台也算“营销”，可直接担责 ✅ → 零售客户会更严格地要求 FCC ID 和授权文件
6. **进口商须能在入境后一年内**拿出该设备符合进口条件的证明文件（2.1203(c)）✅
7. **罚款上限**：每次违规或每日 **$25,132**，持续违规最高 **$188,491**（47 U.S.C. 503(b)(2)(D)，2025 年通胀调整；2026 年不调整）✅

## 适用范围

性质：FCC 规则管的是**射频（RF）发射**——不是儿童安全测试，但**未经授权的 RF 设备不得在美国销售、进口、营销**（47 CFR 2.803）。

适用潮玩：发光公仔（LED + 电池 + IC）、音乐/声音挂件、蓝牙音箱公仔、App 连接、NFC/RFID 防伪标签、遥控玩具、USB 充电产品。

---

## 1. 分类：无意辐射体 / 有意辐射体 / 偶发辐射体（47 CFR 15.3）

### 1.1 定义原文（47 CFR 15.3）✅ [FC-01]

| 术语 | 段落 | 原文要点 |
|---|---|---|
| **RF energy** | 15.3(u) | "Electromagnetic energy at any frequency in the radio spectrum between 9 kHz and 3,000,000 MHz." |
| **偶发辐射体 Incidental radiator** | 15.3(n) | "A device that generates radio frequency energy during the course of its operation although the device is not intentionally designed to generate or emit radio frequency energy." |
| **有意辐射体 Intentional radiator** | 15.3(o) | "A device that intentionally generates and emits radio frequency energy by radiation or induction." |
| **无意辐射体 Unintentional radiator** | 15.3(z) | "A device that intentionally generates radio frequency energy for use within the device, ... but which is not intended to emit RF energy by radiation or induction." |
| **数字设备 Digital device** | 15.3(k) | "An unintentional radiator (device or system) that generates and uses timing signals or pulses at a rate in excess of 9,000 pulses (cycles) per second and uses digital techniques ..." |
| **Class B 数字设备** | 15.3(i) | "A digital device that is marketed for use in a residential environment notwithstanding use in commercial, business and industrial environments." |

- 15.3(k) 还规定：有意辐射体（Subpart C）内含的数字电路，**如果只用于使该射频设备工作、不控制其他功能**，则不另按数字设备标准管 [FC-01]。反过来，蓝牙公仔里的 MCU 如果**还控制灯光、音乐等额外功能**，那部分要按数字设备（Subpart B）另行合规（💡 实务上常见“Certification + SDoC”双报告，见 §3）。
- **偶发辐射体**（如普通直流电机、简单开关电路）：15.13 全文只有一句——"Manufacturers of these devices shall employ good engineering practices to minimize the risk of harmful interference." ✅ [FC-03]，**无设备授权、无标签要求**。
- **所有类别**都受 15.5 一般条件约束：不得造成有害干扰、必须接受干扰；FCC 通知造成有害干扰时须停止使用 ✅ [FC-04]。

### 1.2 潮玩典型产品如何归类（💡 = 本手册基于条文的判断，非 FCC 逐案认定）

| 产品电路 | 归类 | 依据 / 说明 |
|---|---|---|
| **纯 LED + 电池 + 开关**（无振荡器、无 IC） | 不产生 9 kHz 以上的定时信号 → 不是“数字设备”；最多算偶发辐射体，甚至谈不上射频设备 | 💡 依 15.3(k)(n)；无授权要求，只需 15.5 / 15.13 |
| **带闪烁/渐变 IC 的 LED**（RC 振荡或内部时钟） | 关键看时钟频率：**>9 kHz 且使用数字技术** = 数字设备（无意辐射体）；常见闪灯 IC 内部振荡多为数十 kHz 至 MHz 级（❓ 需看 IC 规格书） | 15.3(k) ✅；是否豁免见 §2 的 15.103(h)/(f) |
| **音乐/声音芯片挂件**（语音 IC、MCU） | 数字设备（无意辐射体）——语音 IC 时钟一般远超 9 kHz | 15.3(k) ✅；看 §2 豁免 |
| **USB 充电产品**（含充电管理 IC、可边充边用） | 数字设备；**接 USB/AC 适配器供电后，15.103(h) 低频豁免失效** | 15.103(h) ✅ [FC-02] |
| **蓝牙音箱公仔 / App 连接 / 2.4 GHz 遥控** | **有意辐射体**（多为 15.247 或 15.249）+ 内部 MCU 若控制其他功能还属数字设备 | 15.3(o)(k) ✅；须 **Certification（FCC ID）**，见 §3 |
| **27/49 MHz 或 2.4 GHz 遥控玩具**（遥控器 + 车体接收器） | 遥控器 = 有意辐射体（Certification）；车体接收器若工作在 30–960 MHz 属 Part 15 receiver（SDoC 或 Certification），2.4 GHz 接收器 >960 MHz 豁免技术条款但仍受 15.5 | 15.101(b) ✅ [FC-05] |
| **盲盒里的无源 NFC/RFID 防伪标签**（无电池、无 IC 供电，由读卡器场供能） | 见下方 1.3 | ❓ |

### 1.3 无源 NFC / RFID 标签是否受管？❓（未找到 FCC 一手明确结论）

- 47 CFR 15.225（13.553–13.567 MHz，即 NFC/HF RFID 频段）第 (f) 款原文 ✅ [FC-06]：
  > "In the case of radio frequency powered tags designed to operate with a device authorized under this section, the tag may be approved with the device or be considered as a separate device subject to its own authorization."
  - 即：**条文本身没说无源标签豁免**，只说标签“可与读卡器一起授权，或作为单独设备授权”。
- **FCC 一手来源中未找到“无源标签不需要授权”的明确表述**（检索了 15.225、KDB 关键词，暂时查不到）。
- 🟡/C 级：NXP、ST 芯片厂商论坛的员工回复多认为**纯无源标签 + 天线、无其他有源电路**时不产生自身射频能量，只是调制读卡器的场，**通常不需要有意辐射体认证**；但 ST 论坛另有回复认为“无电池不代表不受认证管”，建议问测试实验室 [FC-07]。
- 💡 **实务建议**：
  1. 防伪 NFC 贴纸本身一般**不是**评审重点；真正的有意辐射体是**读卡器/手机**（不归我们管）。
  2. 但若 NFC 芯片接入了**有电池的电路**（如公仔内 MCU 通过 NFC 动态写入、带电池的有源标签），就进入 15.225 有意辐射体范围，需 Certification。
  3. 要求供应商书面说明“标签为无源、无电池、不与产品电路连接”；拿不准时请 FCC 认可实验室出具判定意见。列入待查。

---

## 2. 15.103 豁免（Exempted devices）✅ [FC-02]

**先说清楚**：15.103 豁免的是 Part 15 的**“specific technical standards and other requirements”**（技术限值和授权、标签等），**不是**豁免 15.5（不得干扰）和 15.29（FCC 检查权）；造成有害干扰的必须停用。条文也"encouraged"制造商自愿满足技术标准 [FC-02]。

| 款 | 原文要点 | 对潮玩是否有用 |
|---|---|---|
| (a) | 仅用于交通工具（汽车、飞机）内的数字设备 | 否 |
| (b) | 公用事业/工厂专用控制或电源系统 | 否 |
| (c) | 专用工业/商业/医疗测试设备 | 否 |
| (d) | 仅用于家电（微波炉、洗碗机、干衣机、空调等）内 | 否 |
| (e) | 专业医疗设备（非零售渠道） | 否 |
| **(f)** | **"Digital devices that have a power consumption not exceeding 6 nW."**（6 纳瓦） | 💡 **几乎不可能适用**：任何点亮 LED 或发声的电路功耗都在毫瓦级，比 6 nW 高 5–6 个数量级 |
| (g) | 游戏手柄、鼠标等仅含非数字电路或简单信号转换电路的外设 | 一般否 |
| **(h)** | **"Digital devices in which both the highest frequency generated and the highest frequency used are less than 1.705 MHz"**，且**不能由交流电源线供电、也没有这种供电设计**；带 battery eliminator、AC 适配器、或**可边充边用的充电器**的不适用；通过其他接交流电的设备间接取电的也不适用 | 💡 **唯一可能有用的豁免**：纯电池供电、最高时钟 <1.705 MHz 的简单闪灯/音乐 IC。**USB 充电可边充边用、或插电脑 USB 取电的产品 → 不适用** |
| (i) | 设备内含多个“设备”时，**全部**符合豁免才整体豁免；多功能设备任一功能超出条件则不豁免 | 例：低频音乐 IC + 蓝牙模块 → 不能整体豁免 |
| **(j)** | 无论上述各款如何，**Covered List 上实体生产的任何设备**都必须按 Certification 程序授权（援引 §1.50002） | 见 §5 |

💡 **评审要点**：
- 想用 15.103(h) 免 SDoC，需要供应商提供 **IC 规格书**（证明最高振荡/时钟频率 <1.705 MHz）+ 产品**不能外接电源**的说明。很多语音 IC、MCU 内部 RC 振荡器为数 MHz，**不满足**。
- 豁免只是免授权，**不免 15.5 干扰责任**；仍建议做一次 Part 15B 辐射摸底（自愿）。

---

## 2A. 无意辐射体授权表（15.101）✅ [FC-05]

- 15.101(a)：除 15.23、15.103、15.113 例外外，无意辐射体须在**营销前**按 Part 2 Subpart J 取得授权。表 1 中 **"Other Class B digital devices & peripherals" → "SDoC or Certification."**；"All other receivers subject to Part 15" → "SDoC or Certification."
- 15.101(b)：只有调谐在 **30–960 MHz** 的接收器（以及 CB 接收器、雷达探测器）适用上表；**960 MHz 以上或 30 MHz 以下**的接收器豁免技术条款，但仍受 15.5 约束。
- 💡 潮玩里的音乐/闪灯数字电路（不豁免时）= **Class B 数字设备 → SDoC 即可**（也可自愿走 Certification）。

---

## 3. 设备授权程序（Part 2 Subpart J）

### 3.0 总规则：未授权不得“营销”（2.803）✅ [FC-08]

- **"Marketing"** 包括销售/出租、要约、**广告**，以及"importation, shipment, or distribution for the purpose of selling or leasing"——**进口本身就算营销** [FC-08]。
- 2.803(b)：任何人不得营销 RF 设备，除非已取得有效授权，且：Certification 设备按 2.925 正确标识；SDoC 设备满足所有技术、标签、标识与行政要求；无需授权但需满足技术标准的设备同样要满足 [FC-08]。
- 2.803(a)(1)（新）：在**在线平台**上架并提供仓储、库存、订单、贴标、包装、开票或履约服务的，即使由第三方卖家销售，也算营销 [FC-08]（日期与来源见 §5.4）。

### 3.1 两条授权路径对比

| 项目 | **SDoC（供应商符合性声明）** | **Certification（认证，FCC ID）** |
|---|---|---|
| 条文 | 2.906、2.1071–2.1077 ✅ [FC-09][FC-13][FC-14] | 2.907、2.911、2.925 ✅ [FC-10][FC-11][FC-12] |
| 适用（潮玩） | 不豁免的数字电路（音乐 IC、闪灯 MCU、USB 充电电路）= Class B 数字设备 | 有意辐射体：蓝牙、2.4 GHz、遥控器、Wi-Fi、有源 NFC |
| 谁审批 | **无人审批**：责任方自己测试、自己声明；FCC 不收样品，除非依 2.945 要求 [FC-09] | 向 **TCB** 提交申请，TCB 发证并上传 FCC EAS 数据库 [FC-11] |
| 测试实验室 | 2.906(a)(1)：**不得**在"owned by, controlled by, or under the direction of a prohibited entity"（2.902 定义）的测试设施测试 [FC-09]；2.948(b) 要求测试实验室保存测试场地描述 [FC-15] | 2.948(a)：须在 **经 ISO/IEC 17025 认可** 且 **经 FCC 承认（2.951）** 的实验室测试 [FC-15]；境外实验室须通过 MRA 或 FCC 承认的认可机构 [FC-15] |
| 责任方 | 2.909(b)：制造商；**进口的则为进口商**；零售商/OEM 可以协议承担；**必须 "located in the United States"** [FC-16] | 2.909(a)：**获证人（grantee）** 负责合规 [FC-16]；可以是中国工厂 |
| 美国联系人 | 责任方本身在美国 | 2.911(d)(7)：申请人须**指定美国境内送达代理人**（agent for service of process），签字确认，义务持续至停止在美营销/进口后至少一年 [FC-11] |
| 产品标识 | 2.1074(a)：责任方自定唯一标识（不得与 FCC ID 格式混淆）；(b) **可自愿**加 FCC 标志（logo），但不免 2.1077 的合规信息 [FC-14] | 2.925：标签上 "FCC ID" + 识别码，永久固定、购买时可见 [FC-12] |
| 随附文件 | 2.1077 合规信息声明（见 3.3） | 15.19 声明 + 15.21 告诫 + FCC ID |
| Covered List 实体 | 2.906(d)：Covered List 实体生产的设备**不得**走 SDoC，须走 Certification [FC-09] | 2.911(d)(5)：申请人须签字声明设备不被 2.903 禁止，并肯定或否定声明自己是否在 Covered List 上 [FC-11] |

- 2.906(c)：SDoC 设备**可以自愿**申请 Certification [FC-09]。
- 2.907(c)：本可 SDoC 或**本可豁免授权**的设备，若由 Covered List 实体生产，**必须走 Certification** [FC-10]。
- 2.1072(c)：不得在广告中以误导方式使用 SDoC，或暗示 SDoC 不只是责任方自我判定 [FC-13]。

### 3.2 责任方（Responsible party）必须在美国 —— 对品牌方的含义 ✅ [FC-16][FC-17]

- 2.909(b) 原文要点："the party responsible for the compliance of the equipment with the applicable standards"… must be **"located in the United States"**；进口设备 → **进口商**为责任方；零售商或 OEM 可与制造商/进口商约定承担责任 [FC-16]。
- 2.1077(a)(3)：SDoC 合规信息中的责任方 **"must be located within the United States"** [FC-17]。
- 💡 **含义**：对 SDoC 产品（音乐挂件、闪灯公仔等），**中国工厂不能当责任方**；通常是**美国品牌方或美国进口商（IOR）**。品牌方应确认：(1) 谁在合规信息声明上署名；(2) 测试报告与技术档案由谁保存、能否在 FCC 要求时提交。
- 对 Certification 产品，FCC ID 获证人可以是中国工厂（2.909(a)），但须有**美国送达代理人**（2.911(d)(7)）[FC-11]。

### 3.3 合规信息声明（2.1077，SDoC 产品）✅ [FC-17]

必须**随产品**（营销或进口时）提供，内容包括：
1. 产品标识（如名称、型号）；
2. 合规声明（Part 15 设备用 15.19(a)(3) 的声明，即"complies with the rules"）；
3. 美国责任方的名称、地址、电话或网络联系方式。
- 2.1077(b)：用已授权模块组装的产品，还要列出每个模块（Certification 模块列 FCC ID），并附各 SDoC 模块的合规声明。
- 2.1077(c)：放在**用户手册或单独纸张**中；手册仅电子提供时可电子提供，或依 2.935 [FC-17]。

### 3.4 标签与说明书文字 ✅

| 要求 | 条文 | 内容 |
|---|---|---|
| **Part 15 两条件声明**（SDoC 和 Certification 设备都要） | 15.19(a)(3) [FC-18] | "This device complies with part 15 of the FCC Rules. Operation is subject to the following two conditions: (1) This device may not cause harmful interference, and (2) this device must accept any interference received, including interference that may cause undesired operation." 须在设备醒目位置 |
| **太小放不下** | 15.19(a)(5) [FC-18] | 设备太小、无法以 **≥4 号字**标注且无电子显示屏 → 放进**用户手册**，并且**还要**放在**包装上**或**可移除标签**上（💡 迷你挂件常用此条） |
| **FCC ID 标签** | 2.925(a)(d)(f) [FC-12] | "FCC ID" 大写在同一行；永久固定、购买时外部可见；字号不必大于 8 号；<4 号字无法标注且无显示屏 → 手册 + 包装或可移除标签 |
| **改装告诫** | 15.21 [FC-19] | 有意或无意辐射体的手册须告诫：未经合规责任方明确批准的改动可能使用户失去操作权限 |
| **Class B 说明书声明** | 15.105(b) [FC-20] | "Note: This equipment has been tested and found to comply with the limits for a Class B digital device, pursuant to part 15 of the FCC Rules..."（含 4 条纠正干扰措施）；**15.103 豁免设备不需要**（15.105(c)） |
| **SDoC 标志** | 2.1074(b) [FC-14] | 自愿；不能代替 2.1077 |
| **电子标签 e-label** | 2.935 [FC-21] | 仅限**有内置显示屏**、或**只能与有显示屏的设备配合工作**的设备（💡 App 连接公仔可能适用，需论证）；≤3 步从设置菜单可访问；且**设备或包装上仍须**有 FCC ID 或型号 + 网址，以便进口/销售时识别 |

💡 **普通无屏潮玩不能用 e-label**；纯蓝牙公仔若"只能与手机 App 配合工作"可能符合 2.935(a) 第二种情形，但多数蓝牙音箱可独立工作，不宜依赖 e-label。

---

## 4. 进口规则（47 CFR 2.1201–2.1207）

### 4.1 核心条文 ✅

| 条文 | 要点 |
|---|---|
| 2.1201(b)(c) [FC-22] | 本 Subpart 规定"capable of causing harmful interference"的 RF 设备进口条件；可进入**对外贸易区或保税仓库**，但只有满足本节条件才能提出 |
| **2.1203(a)** [FC-23] | "No radio frequency device may be imported into the Customs territory of the United States unless the **importer or ultimate consignee, or their designated customs broker**, determines that the device meets one of the conditions for entry set out in § 2.1204." |
| 2.1203(b) [FC-23] | 不满足任一条件 → 可能**拒绝入境、拒绝提取、要求退回海关口岸**，以及其他行政、民事和刑事救济 |
| **2.1203(c)** [FC-23] | 做出判定者须在**入境后一年内**应要求提供"documentation on how an imported radio frequency device was determined to be in compliance" |
| **2.1204(a)** [FC-24] | 进口条件（满足其一即可），与潮玩相关的有：**(1)** 有有效 FCC 授权（未被 2.939(e) 限制）；**(2)** 不需要授权且符合 FCC 技术与行政规定；**(3)** ≤**4,000 台**用于测试评估/产品开发/市场适应性，**不得销售**；(4) ≤400 台用于展会展示；(5) 仅为再出口；(7) 个人自用 ≤3 台；(8) 维修；**(11)** Certification 设备**同一 FCC ID ≤12,000 台**用于**销售前准备**（包装、转运至配送中心和零售商），须已在 FCC 认可实验室完成测试并已向 TCB 提交申请、贴临时可移除标签、保持所有权、保存记录 60 个月，**获证前不得交付终端用户、展示、运行或销售** |
| 2.1204(b) [FC-24] | **ultimate consignee** 须能证明符合所选进口条件及判定依据 |
| 2.1207 [FC-25] | FCC 可检查或测试任何进口 RF 设备；已入境的，最终收货人或后续所有人须在入境一年内应要求提供设备供检查测试 |

### 4.2 FCC Form 740 已取消 ✅ [FC-26]

- 2017 年 11 月 2 日生效的 Federal Register 规则（82 FR 50814 起，FR Doc. 2017-23217）："removes the requirement to file the import declaration FCC Form 740"；正文："The Commission discontinued use of FCC Form 740 and eliminated §§ 2.1205 and 2.1203(b)"（后来 2.1203(b) 重新编为现行的拒绝入境条款）[FC-26]。LII 上 2.1205 现为 "Page not found"，与“已删除”一致。
- 同一规则用 **SDoC** 取代原 Verification 和 Declaration of Conformity 两种程序，并要求 SDoC 责任方在美国（"a domestic presence under the new SDoC rules"）[FC-26]。

### 4.3 对品牌方/进口商的含义 💡

1. **进口商（或最终收货人/报关行）自己要做出“符合进口条件”的判定**，而且**一年内**须能拿出证明文件 → 进口前应收齐：FCC ID 授权证（或 SDoC 测试报告 + 合规信息声明）、标签照片、豁免判定依据（如适用 15.103(h)）。
2. 不再需要向海关/FCC 填 Form 740，但 2.1203(b) 的**拒绝入境/退运**风险仍在。
3. 大货不能凭“打样/测试”名义进口（条件 (3) 明确"will not be offered for sale or marketed"）。
4. 新品赶档期：Certification 产品可用 2.1204(a)(11) 在**获证前**进口 ≤12,000 台进仓备货，但**严格条件**（临时标签原文、记录 60 个月、不得展示/销售）。

---

## 5. 2024–2026 新变化：Covered List、"bad labs"、外国对手所有权披露

### 5.1 “Bad labs” 第一号令（FCC 25-27，ET Docket 24-136）✅ [FC-27]
- Federal Register 2025-08-07 公布；**2025-09-08 生效**（部分条款延后，另行公告）
- 要求所有经 FCC 承认的 TCB、测试实验室、实验室认可机构**向 FCC 证明**不被 prohibited entity 拥有、控制或指挥，并**报告 ≥5% 的股权或表决权**
- **不承认、并撤销承认**：被 prohibited entity 拥有、控制或指挥的机构，“regardless of the existence of MRAs or physical location”；**直接或间接持股 ≥10%** 即视为“拥有”
- **“Prohibited entity”** 包括：FCC Covered List；商务部 BIS 实体清单、军事最终用户清单；国土安全部 UFLPA 实体清单；NDAA 2023 第 5949 条半导体公司清单；国防部 1260H 中国军事企业清单；财政部 NS-CMIC 清单；以及商务部认定为 **“foreign adversaries”** 的实体
- 🟡 后续执法：FCC 声明已对 23 家 “bad labs” 撤销或拒绝承认（检索摘要）[FC-31]

### 5.2 第二号令（FCC 26-28）✅ [FC-28]
- Federal Register 2026-05-15 公布；**2026-06-15 生效**（部分条款延后）
- 对在 **“Trusted Test Labs”** 测试、受 PAG 管辖的申请设**优先快速审批**；加强**上市后监督和执法**程序；设立保密举报渠道；指示编制**统一的 prohibited entity 名单**，便于申请人筛查

### 5.3 🟡 第三号令（据报道）
- 律所 Wiley 2026-11 快讯：将测试实验室承认限制为美国和“Reciprocal Economies”，**2028-12-01 生效**（未读 FCC 原文）[FC-31] → 待查

### 5.4 Covered List 组件漏洞与电商平台（FCC 26-50，ET Docket 21-232）✅ [FC-29]
- Federal Register 2026-09-11 公布；**2026-10-13 生效**
- 设备内含 **Covered List 实体生产的逻辑芯片类组件**（“logic-bearing hardware components”），而该设备若整机由该实体生产就会被禁的 → 不予授权
- 营销规则覆盖**任何**营销未授权设备的主体，包括在线平台
- **在线平台须在线上销售点显示 FCC ID**（例外：既有商品页、非“high-volume”第三方卖家、二手设备）；对设备有实物接触或所有权的平台 **2027-03-01** 起执行，依赖第三方卖家声明的平台 **2027-06-01** 起执行；**暂不要求在外包装上显示 FCC ID**
- 💡 对潮玩：普通发光 / 音乐 IC 一般不是 Covered List 实体的产品，但含蓝牙、Wi-Fi 模块的产品应向供应商索取**模块品牌和 FCC ID**，确认不涉及 Covered List 实体。

## 6. 执法案例与罚款

### 6.1 罚款上限 ✅ [FC-30][FC-32][FC-33]
- 47 U.S.C. 503(b)(2)(D)（不属于持照人、承运商等的“其他情形”）：法条原文为每次违规或每日 $10,000、持续违规最高 $75,000
- **经 2025-01-15 通胀调整后：$25,132 / 每次或每日；$188,491 / 持续违规上限**
- FCC 执法局公告 DA 26-600（2026-06-17）：**2026 年不做通胀调整** 🟡（检索摘要）

### 6.2 案例
- 🟡 FCC 20-101：因 HobbyKing 营销不合规的无线视频发射器，对其关联公司处以 $2,861,128 罚款（此前已发过警告性 citation）[FC-34]
- 🟡 2020-12 FCC 对 Grainger 发出 citation（DA 20-1538），要求停止营销未授权射频设备 [FC-34]
- ❓ 未检索到以**发光玩具、音乐挂件**为对象的 FCC 执法案例

## 7. 对评审的含义：评审决策表（💡 基于以上条文的归纳）

| 产品功能 | FCC 类别 | 授权路径 | 向供应商索取 |
|---|---|---|---|
| 纯 LED + 电池 + 开关，无 IC | 非数字设备（最多偶发辐射体） | 无需授权；仍受 15.5 不得干扰 | 电路图 / BOM，证明无振荡器、无 IC |
| 闪灯 / 音乐 IC，**纯电池供电**，最高频率 **<1.705 MHz** | 数字设备，但可按 15.103(h) 豁免 | 豁免授权（仍受 15.5） | **IC 规格书**（证明振荡频率）+ 不能外接电源的说明 |
| 闪灯 / 音乐 IC / MCU，频率 ≥1.705 MHz，或可 USB 供电 | Class B 数字设备 | **SDoC** | ① 测试报告（FCC Part 15B），② 实验室信息（确认非 prohibited entity）；③ 合规信息声明草稿（**美国责任方**，见 3.3）；④ 15.19 声明和 15.105 说明书文字 |
| 蓝牙 / 2.4 GHz / Wi-Fi / 遥控器 / 有源 NFC | 有意辐射体（+ 数字设备部分） | **Certification（FCC ID）**；MCU 控制其他功能的部分另做 SDoC | ① **FCC ID**（在 FCC EAS 数据库核对获证人、型号、频段）；② 使用已认证模块时，模块 FCC ID + 模块集成说明；③ 标签照片（“FCC ID: …”）；④ 美国送达代理人信息（获证人为境外公司时） |
| 盲盒里的无源 NFC / RFID 防伪贴 | ❓ 条文未明确豁免（§1.3） | 一般无需单独授权（🟡 业界看法） | 书面说明：无源、无电池、不与产品电路连接 |
| 遥控玩具接收端（30–960 MHz） | Part 15 接收器 | SDoC 或 Certification | 测试报告 |

**进口前的文件包**（2.1203(c)：入境后一年内须能提供）：
- [ ] 授权证据（FCC ID 授权证，或 SDoC 测试报告 + 合规信息声明，或豁免依据）
- [ ] 标签和说明书照片
- [ ] 测试实验室身份（是否仍被 FCC 承认）

---

## 待查问题

1. 无源 NFC / RFID 防伪标签是否需要授权——FCC 官方无明确表述（§1.3）
2. “bad labs”第一号令中延后生效的条款何时生效
3. 第三号令（实验室承认限于美国和“Reciprocal Economies”，2028-12-01）的 FCC 原文
4. 统一的 prohibited entity 名单是否已公布
5. 针对发光玩具、音乐挂件的 FCC 执法案例
6. DA 26-600 原文（2026 年不做通胀调整）
---

## 来源（访问日期 2026-12-07）

| ID | 级别 | 标题 | URL | 访问 |
|---|---|---|---|---|
| FC-01 | A | 47 CFR 15.3 Definitions（LII 镜像） | https://www.law.cornell.edu/cfr/text/47/15.3 | 2026-12-19 |
| FC-02 | A | 47 CFR 15.103 Exempted devices（LII） | https://www.law.cornell.edu/cfr/text/47/15.103 | 2026-12-19 |
| FC-03 | A | 47 CFR 15.13 Incidental radiators（LII） | https://www.law.cornell.edu/cfr/text/47/15.13 | 2026-12-19 |
| FC-04 | A | 47 CFR 15.5 General conditions of operation（LII） | https://www.law.cornell.edu/cfr/text/47/15.5 | 2026-12-19 |
| FC-05 | A | 47 CFR 15.101 Equipment authorization of unintentional radiators（LII） | https://www.law.cornell.edu/cfr/text/47/15.101 | 2026-12-19 |
| FC-06 | A | 47 CFR 15.225 Operation within the band 13.110–14.010 MHz（LII） | https://www.law.cornell.edu/cfr/text/47/15.225 | 2026-12-19 |
| FC-08 | A | 47 CFR 2.803 Marketing of radio frequency devices prior to equipment authorization（LII，含 2026 在线平台修订） | https://www.law.cornell.edu/cfr/text/47/2.803 | 2026-12-19 |
| FC-09 | A | 47 CFR 2.906 Supplier's Declaration of Conformity（LII） | https://www.law.cornell.edu/cfr/text/47/2.906 | 2026-12-19 |
| FC-10 | A | 47 CFR 2.907 Certification（LII） | https://www.law.cornell.edu/cfr/text/47/2.907 | 2026-12-19 |
| FC-11 | A | 47 CFR 2.911 Application requirements（LII） | https://www.law.cornell.edu/cfr/text/47/2.911 | 2026-12-19 |
| FC-12 | A | 47 CFR 2.925 Identification of equipment（LII） | https://www.law.cornell.edu/cfr/text/47/2.925 | 2026-12-19 |
| FC-13 | A | 47 CFR 2.1072 Limitation on SDoC（LII） | https://www.law.cornell.edu/cfr/text/47/2.1072 | 2026-12-19 |
| FC-14 | A | 47 CFR 2.1074 Identification（LII） | https://www.law.cornell.edu/cfr/text/47/2.1074 | 2026-12-19 |
| FC-15 | A | 47 CFR 2.948 Measurement facilities（LII） | https://www.law.cornell.edu/cfr/text/47/2.948 | 2026-12-19 |
| FC-16 | A | 47 CFR 2.909 Responsible party（LII） | https://www.law.cornell.edu/cfr/text/47/2.909 | 2026-12-19 |
| FC-17 | A | 47 CFR 2.1077 Compliance information（LII） | https://www.law.cornell.edu/cfr/text/47/2.1077 | 2026-12-19 |
| FC-18 | A | 47 CFR 15.19 Labeling requirements（LII） | https://www.law.cornell.edu/cfr/text/47/15.19 | 2026-12-19 |
| FC-19 | A | 47 CFR 15.21 Information to user（LII） | https://www.law.cornell.edu/cfr/text/47/15.21 | 2026-12-19 |
| FC-20 | A | 47 CFR 15.105 Information to the user（LII） | https://www.law.cornell.edu/cfr/text/47/15.105 | 2026-12-19 |
| FC-21 | A | 47 CFR 2.935 Electronic labeling of radiofrequency devices（LII） | https://www.law.cornell.edu/cfr/text/47/2.935 | 2026-12-19 |
| FC-22 | A | 47 CFR 2.1201 Purpose（LII） | https://www.law.cornell.edu/cfr/text/47/2.1201 | 2026-12-19 |
| FC-23 | A | 47 CFR 2.1203 General requirement for entry into the U.S.A.（LII） | https://www.law.cornell.edu/cfr/text/47/2.1203 | 2026-12-19 |
| FC-24 | A | 47 CFR 2.1204 Import conditions（LII；修订至 91 FR 57801, 2026-09-11） | https://www.law.cornell.edu/cfr/text/47/2.1204 | 2026-12-19 |
| FC-25 | A | 47 CFR 2.1207 Examination of imported equipment（LII） | https://www.law.cornell.edu/cfr/text/47/2.1207 | 2026-12-19 |
| FC-26 | A | Federal Register 82 FR (2017-11-02), FR Doc. 2017-23217 "Authorization of Radiofrequency Equipment"（govinfo HTML；federalregister.gov 跳转 unblock 页面，未绕过） | https://www.govinfo.gov/content/pkg/FR-2017-11-02/html/2017-23217.htm | 2026-12-19 |
| FC-27 | A | 90 FR (2025-08-07), FR Doc. 2025-14970，FCC 25-27 Report and Order（bad labs） | https://www.govinfo.gov/content/pkg/FR-2025-08-07/html/2025-14970.htm | 2026-12-19 |
| FC-28 | A | 91 FR (2026-05-15), FR Doc. 2026-09822，FCC 26-28 Second Report and Order | https://www.govinfo.gov/content/pkg/FR-2026-05-15/html/2026-09822.htm | 2026-12-19 |
| FC-29 | A | 91 FR 57798 (2026-09-11), FR Doc. 2026-18535，FCC 26-50 Third Report and Order（组件与在线平台） | https://www.govinfo.gov/content/pkg/FR-2026-09-11/html/2026-18535.htm | 2026-12-19 |
| FC-30 | A | 90 FR (2025-01-15), FR Doc. 2025-00494，FCC 罚款通胀调整 | https://www.govinfo.gov/content/pkg/FR-2025-01-15/html/2025-00494.htm | 2026-12-19 |
| FC-31 | B | Wiley 律所快讯：FCC Further Restricts Foreign Participation in Equipment Authorization Program（检索摘要） | https://www.wiley.law/alert-FCC-Further-Restricts-Foreign-Participation-in-Equipment-Authorization-Program-Seeks-Comment-on-Additional-Bad-Labs-Safeguards | 2026-12-19 |
| FC-32 | A | 47 U.S.C. 503（LII） | https://www.law.cornell.edu/uscode/text/47/503 | 2026-12-19 |
| FC-33 | A | FCC DA 26-600（2026-06-17）2026 年不做罚款通胀调整（检索摘要） | https://docs.fcc.gov/public/attachments/DA-26-600A1.pdf | 2026-12-19 |
| FC-34 | B | FCC 20-101（HobbyKing）、DA 20-1538（Grainger）检索摘要 | FCC 20-101：https://docs.fcc.gov/public/attachments/FCC-20-101A1.pdf ；DA 20-1538：https://docs.fcc.gov/public/attachments/DA-20-1538A1.pdf（FCC 官网，2026-12-19 补登：Citation and Order，W.W. Grainger, Inc.，2020-12-29 发布，6 页）。**访问受限**：docs.fcc.gov 对自动访问返回 403（2026-12-19 本库用浏览器打开两份 PDF 均为 Access Denied），两份文件的标题、文号、日期和内容据抓取工具的缓存副本核对（FCC 20-101 为 Forfeiture Order，2020-07-23 发布，罚款 $2,861,128）；读者打不开时，可在 FCC 官网文件检索中按文号 FCC 20-101、DA 20-1538 查找 | 2026-12-19 |
| FC-07 | C | NXP / ST 社区论坛关于无源 NFC 标签 FCC 要求的回复（检索摘要，非官方） | https://community.nxp.com/t5/NFC/NTAG-5-FCC-Certification/m-p/1249809 ；https://community.st.com/t5/st25-nfc-rfid-tags-and-readers/m24srxx-fcc-requirements/td-p/362923 | 2026-12-19 |
