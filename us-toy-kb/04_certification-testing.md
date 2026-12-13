# 04 认证、第三方测试、eFiling

截至：2026-12-07
主来源：CPSC CPC 页 [S-12]、GCC 页 [S-13]、Certificates & eFiling 更新页 [S-04]、Toy Safety 页 [S-11]

---

## 1. 儿童产品（≤12 岁）：CPC + 第三方测试 ✅ [S-12]

> “Children's products … that are subject to a consumer product safety rule … **require third-party testing and certification**. Section 14 of the CPSA, as codified in 16 CFR part 1110, requires domestic manufacturers and importers of children's products to certify in a written Children's Product Certificate (CPC), based on test results from a **third-party, CPSC-accepted laboratory** … The CPC and supporting test reports must be in **English**.”

- **谁出证**：美国国内制造商或进口商（不是中国工厂）。
- 实验室必须是 **CPSC 认可（CPSC-accepted）** 的第三方实验室。
- 豁免/测试决定（determination）适用时，仍须出 CPC，列出法规并注明所用豁免。
- 玩具在 CPC 第 2 项的写法：“16 C.F.R. part 1250 – Children's toys” + 列出适用的 F963 条款 [S-11]
- 只是“标签要求”（如年龄分级、警示）**不需要**第三方实验室评估 [S-11]

### CPC 七要素 [S-12]
1. 产品识别（足够具体到只对应这些产品）
2. 每一条适用的儿童产品安全法规引用
3. 出证的国内制造商或进口商（名称、完整地址、电话）
4. 测试记录保管人联系方式（姓名、地址、邮箱、电话）
5. 生产日期（至少年月）与生产地点（至少城市/地区、国家；同城多厂需写街道地址）
6. 测试日期与地点（可在此写豁免/决定）
7. 第三方 CPSC 认可实验室信息（小批量注册生产商写注册号）

## 2. 一般用途产品（>12 岁）：GCC ✅ [S-13]

> “… domestic manufacturers and importers of certain general-use products (i.e., non-children's products) that are **subject to a consumer product safety rule** … to certify, in a written General Certificate of Conformity (GCC) based on **testing or a reasonable testing program** …”

- 关键：**只有当一般用途产品受某条 CPSC 安全法规约束时**才需要 GCC。没有适用法规 → 无须 GCC。
- GCC 第 7 项可写“N/A”—— 第三方测试不是一般用途产品的强制要求；但如果你用了第三方报告作为依据，就要填写实验室信息。
- 🟡 CPSC 有一份“需要 GCC 的一般用途产品法规清单”，待抓取 → Q-05
- 与潮玩相关的、会触发 GCC 的一般用途法规（初判，见 06 文件）：16 CFR 1262 磁铁、16 CFR 1263 纽扣电池……

## 3. ⭐ eFiling（电子申报证书）—— 已于 2026-07-08 生效 ✅ [S-04]

| 情形 | 生效日 |
|---|---|
| 国内生产 | 2026-07-08（证书内容新要求） |
| 进口（一般） | **2026-07-08** |
| 从对外贸易区（FTZ）入境 | 2027-01-08 |

> “… all importers of a consumer product subject to CPSC's certification requirement must electronically file (eFile) the certificate data … The eFiling requirement for imported shipments does NOT apply to products that are domestically manufactured; however, manufacturers of such products must comply with the certificate content updates.” [S-04]

- 依据：修订后的 16 CFR part 1110（90 FR 1800，2025-01-08 发布）[S-04]
- 申报途径：通过 CBP 的 PGA Message Set [S-12]
- 💡 解读：对潮玩出口商意义重大 —— 以前“标 14+、不出证”在清关环节几乎没有可见性；现在**凡是需要证书的产品**进口时都要把证书数据电子化提交，CPSC 在入境口岸可以直接按数据筛查。一个被认定为儿童产品却没有 CPC 的货物，风险暴露度显著上升。
- 🟡 待查：eFiling 具体数据字段、是否允许“声明不需要证书（disclaim）”的机制及其细节 → Q-06

## 4. 追踪标签（Tracking Label）✅（CPSC 页转述）[S-11]

- 儿童产品必须符合 15 U.S.C. § 2063(a)(5) 追踪标签要求：**产品本体和包装上都要有永久性标记**（与 F963 第 7 节“生产者标记”不同，后者产品或包装二选一即可）。
- 🟡 追踪标签具体要素（生产商名称、生产地点与日期、批次等）待读 CPSC 追踪标签页 → Q-07

## 5. F963 版本按生产日期判定 ✅ [S-11]

| 生产日期晚于 | 必须符合 |
|---|---|
| 2024-04-20 | ASTM F963-23 |
| 2018-02-28 | ASTM F963-17 |
| 2017-04-30 | ASTM F963-16 |
| 2012-06-12 | ASTM F963-11 |

依据：15 U.S.C. § 2058(g)(1)，新版标准生效看**生产日期**（无论是否在美国境外生产）[S-11]

> ⚠️ 纠错记录：检索初期有说法称 F963-23 于 2025-04-20 生效，经 CPSC 官方页与 89 FR 3344 核对，**正确生效日为 2024-04-20**。

## 6. 待补
- 16 CFR 1107：第三方测试的初始测试、材料变更测试、**周期测试频率**（一般 1 年 / 有生产测试计划 2 年 / 有 ISO 17025 实验室测试计划 3 年 —— 🟡 记忆中的数字，待原文核对）→ Q-08
- 16 CFR 1109：部件测试（component part testing）
- 小批量生产商（small batch manufacturer）注册豁免
