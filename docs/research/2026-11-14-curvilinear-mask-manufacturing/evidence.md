# 研究记录与证据边界

截止日期：2026-11-14。研究形式：按子题组织的一手资料深度综述；非 PRISMA 系统综述。AI 辅助检索与撰写。

## 顺序与检索

1. 术语与写入：`curvilinear mask manufacturing 2025 2026`，限定 SPIE、IMS、JEOL；补充 NuFlare。
2. 制造商：分别检索 curvilinear + TSMC、Intel、Tekscend、Toppan、DNP、Photronics。
3. 数据与制造链：Multigon、SEMI P49/P39、curvilinear MPC、mask qualification、mask metrology；追踪到官方标准页面和设备/EDA 产品说明。
4. OPC：curvilinear OPC、ILT、High-NA、SmartFracture、GPU、mask-wafer co-optimization；区分原始研究、厂商技术说明和性能宣传。
5. High-NA 与反证：方向性 SRAF 制造、真实 mask EPE、数据压缩的 wafer fidelity、full-chip 算例尺度。
6. 综合复核：检查时间、单位、模拟/实测区别、预测/现状区别、书目存在性及 DOI。商业聚合页只用来发现候选，不作为正文技术结果的主要依据。

## 核心资料与允许推论

| 资料 | 阅读范围 | 可支持与不可支持 |
|---|---|---|
| [NuFlare MBM-4000，2025-09-30](https://www.nuflare.co.jp/wp-content/uploads/news/news_20250930.pdf) | 官方公告 PDF，第 1 页 | 可引用发布、束数、标称精度；不能当客户全图形最终轮廓误差 |
| [IMS 产品页](https://www.ims.co.at/en/products/) | 官方页面正文 | 多束写入与曲线 ILT；其中旧型号时间与数字不能冒充最新规格 |
| [JEOL 2026-05-29 说明](https://www.jeol.com/assets/pdf/ir/financial_results/financial_results_briefing_2026_dab6Ky.pdf) | 官方 PDF，MBMW 产品部分 | 产品定位与新调度方法；不是相应节点量产证明 |
| [TSMC 2025 年报](https://investor.tsmc.com/sites/ir/annual-report/2025/2025%20TSMC%20Annual%20Report.E.pdf) | Mask Technology，PDF 第 54 页（零起始页索引 53） | 曲线相关研发、工艺和检测修补进展；无曲线产量比例 |
| [Micron/D2S，SPIE JM3 23(2), 021304](https://design2silicon.com/wp-content/uploads/2024/06/Curvilinear-mask-metrology-what-is-the-equivalent-critical-dimension.pdf) | 公开论文 PDF，§1、§2、§3.2、结论 | 计量方案与同掩模实测比较；不是全行业统一标准，不外推为通用良率百分比 |
| [JSAP NGL 2025 程序](https://annex.jsap.or.jp/group/ngl/docs/NGL2025_Program%20%282%29.pdf) | P25 题目与作者单位 | Tekscend/Winbond 联合报告存在；不能复述未读实验细节 |
| [SPIE Photomask 2025 程序](https://www.spiecareercenter.org/documents/ConferencesExhibitions/Programs/2025/PUV25-Final-ExGuide.pdf) | Mask Process Correction and Multigons 场次 | Intel 端到端议题及联合研究存在；不能仅凭标题认定生产指标 |
| [DNP 2024-12-12 公告](https://www.global.dnp/en/news/detail/2024/12/1212_20176139/) | 正文 | High-NA 评价掩模供应；不是全曲线量产证明 |
| [DNP 综合报告 2024](https://www.dnp.co.jp/ir/library/annual/pdf/DNP_integrated2024j_P32-47.pdf) | 曲线开发方向段 | 曲线开发与需求；非量产份额 |
| [Photronics 2026 年 10-Q](https://photronicsinc.gcs-web.com/static-files/e10c0371-67a1-4459-bb95-0a5db6c36db6) | 技术演进段 | 技术需求与布局；不直接证明商业出货 |
| [Synopsys SPIE 2025 论文页](https://www.synopsys.com/events/spie-advanced-lithography-patterning/spie-papers/papers-2025.html) | 官方论文目录 | 研究报告存在；不是全文结果 |
| [eBeam 2026 调查](https://www.ebeam.org/docs/2026-ebeam-luminaries-survey-final-web.pdf) | PDF 第 12—14 页文字 | 受访者判断与担忧排序；非生产普查 |
| [SEMI preliminary 说明](https://www.semi.org/en/standards-watch-2023-jun/new-preliminary-standard-for-curvilinear-approved) | 正文 | 2023 年标准程序与属性 |
| [SEMI P49 商店页](https://store-us.semi.org/products/p04900-semi-p49-specification-for-experimental-curvilinear-multigon-extension-to-semi-p39) | 版本及 notice | 页面有 Current 与旧到期提示并存；不能推断后继正式版本状态 |
| [Siemens 曲线 MDP](https://www.siemens.com/en-us/products/ic/calibre-manufacturing/curvilinear-data-preparation/clmdp/) | 官方页面正文 | native multigon、MBW 3.0/MBF 2.1 及工具支持；非客户性能比较 |
| [Siemens 曲线验证](https://www.siemens.com/lv-lv/products/ic/calibre-manufacturing/curvilinear-data-preparation/curvilinear-verification/) | 官方页面正文 | 曲率、面积、距离等检查种类 |
| [Siemens 曲线 MPC](https://resources.sw.siemens.com/no-NO/technical-paper-curvilinear-mask-process-correction-status-quo-and-outlook/) | 技术论文落地页摘要 | MPC 议题与表示问题；未取得所链接全文 |
| [imec / Tsai 2026 SPIE 记录](https://imec-publications.be/entities/publication/c951310f-6ef3-45a1-b00f-2f9295997166/full) | 机构仓储摘要与书目 | 允许误差、压缩及 mask-to-wafer fidelity；不引用未知具体压缩比 |
| [KLA 产品资料](https://www.qoniac.com/products/reticle-qualification) | KLA 品牌产品页相关正文 | 曲线/path/multigon 支持；功能依型号，无法证明所有图形灵敏度 |
| [Lasertec 官方业务说明](https://www.lasertec.co.jp/en/ir/plan/message.html) | FY2026 新产品部分 | ACTIS A200HiT 厂商吞吐量陈述；不是曲线专属客户实验 |
| [ASML 2025 年报告](https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm) | 计算光刻相关披露 | 曲线 OPC 与 High-NA 软件能力发展；不推断所有客户收益 |
| [Siemens 2026-08-24 曲线 OPC](https://blogs.sw.siemens.com/calibre/2026/08/24/why-curvilinear-opc-demands-a-new-optimization-approach/) | 官方技术博客正文 | site/anchor 解耦思路；不照搬未提供独立量化依据的商业收益 |
| [Siemens GPU-native MRC](https://resources.sw.siemens.com/en-US/white-paper-curvilinear-mrc-with-gpu-native-calibre/) | 白皮书落地页 | 最高 37× 是厂商陈述；不推广为端到端收益 |
| [IEEE 2026 参数曲线研究](https://ieeexplore.ieee.org/abstract/document/11686335/) | 官方摘要 | 参数边界、解析模型和梯度方向；不是制造部署 |
| [He 等，2026，LAM 7,49](https://www.light-am.com/en/article/doi/10.37188/lam.2026.049) | HTML 摘要、方法、Fig.5 结果和 Discussion | 原始数值研究；1 mm²/1000 GPU/31.7h 为线性外推 |
| [Chen 等，2026，LAM 7,100](https://www.light-am.com/article/doi/10.37188/lam.2026.100) | HTML 模型与数值验证 | 曲线厚掩模紧凑模型与物理一致性；非独立生产客户评测 |
| [Moon 等，SPIE 2025](https://nanolithography.spiedigitallibrary.org/conference-proceedings-of-spie/13655/136550B/Curvilinear-OPC-and-mask-data-prep-for-high-NA-lithography/10.1117/12.3070245.full) | 官方摘要 | 应用层别、格式和实际掩模质量议题；不引用未核实改善百分比 |
| [Hwang 等，SPIE 2025](https://biomedicaloptics.spiedigitallibrary.org/conference-proceedings-of-spie/13425/0000/Enhancement-of-DOF-through-RET-and-mask-manufacturability-in-high/10.1117/12.3055034.full) | 官方摘要 | 特定方向/实验 SRAF 阈值和 EPE；不是通用设备极限 |
| [imec 曲线设计说明](https://www.imec-int.com/en/articles/curvilinear-technology-game-changer-logic-technology-roadmap) | 正文的 OPC/设计区分与案例 | 区分曲线掩模和曲线电路设计；成本/PPA 数字不归给单独 OPC |
| [D2S 曲线技术资料](https://www.design2silicon.com/technologies/curvilinear/) | 正文与论文目录 | 像素补偿、VSB/193i 研究路线；带厂商立场 |

## 复核中作出的关键修正

- 以 2026 年调查替换早期调查作为“当前”判断，但保持“预测/意见”标签。
- 未将 DNP High-NA 样品、Intel 邀请报告题目等同于全曲线 HVM。
- 未把 P49 preliminary 描述为已核实的正式共识标准。
- 将论文摘要中的 full-chip 大面积运行叙述回查正文，明确其为外推。
- High-NA 的 2.8 nm/4.2 nm 采用晶圆等效尺度；约 5 nm EPE 则标为掩模侧。
- 未使用制造商设备节点标签作为相应节点已量产的证据。
- 未采用商业聚合页里与 SPIE 论文不相符的 DOI。

## 待补充资料

需要后续获得全文或制造方数据，才能进一步评价：Tekscend/Winbond 联合论文的定量结果、Intel 从 OPC 到 finished plate 的实际 TAT、曲线专属检测与修补成功率、跨厂验收规范、P49 后继版本状态、真实生产全层的独立算力/成本统计。

## 图文修订版补充研究

本轮补充了 VSB 与 multi-beam 的 throughput、dose control、multi-pass 和 calibration 比较，以及基础 OASIS 与 MULTIGON extension 的关系。当时的修订版采用 34 个统一引用编号。本次 OPC 扩写后为 42 个引用、7 幅原始来源配图，未生成新图。配图下载与提取记录见同目录 `配图来源.json`，每幅图附 SHA-256。

新增材料改变了两处表达。SEMI P49 官方 Scope 明确说明该扩展是 P39 superset，且不兼容原有 P39 reader；基础 OASIS 的 CIRCLE 也应与一般 spline-based freeform 边界分开讨论。Photomask Japan 2026 官方 tutorial 页面则明确披露 P49/MULTIGON 正在用于 production，支持存在生产采用；SEMI 页面上的正式版本状态仍未独立解决，不能由生产披露倒推标准程序。

NCS EBV Text 只用来解释实现中的 outer、hole、section、explicit/implicit Bézier 等概念，未把其文本语法当成 P49 binary encoding。未取得付费标准全文，因此没有声称核实 binary opcodes、字段位宽或全部 conformance rules。

VSB 与 multi-beam 的历史 throughput 图出自 NuFlare 2016 年材料，经 D2S 的 SPIE 2020 论文转载。图中 EBM-9500 / MBM-1000 及 50/75 μC/cm² 条件随图保留，未把交点推广为 2026 年通用阈值。文章中的 VSB 时间分解和 PWL 弦高关系是解释性近似，不是厂商 scheduler 或生产 benchmark。

补充来源包括 NuFlare 2022 技术演示、IMS 2013 架构论文、IMS 2015 local-registration 研究、IMS/HOYA/FUJIFILM 2021 mask-stack 实验、SEMI P49 官方 Scope、KLayout 官方文档与实现、NCS 格式/文本语法说明、Synopsys 厂商署名技术文章，以及 PMJ 2026 官方 tutorial 页面。可点击的完整入口均列在图文修订版参考资料中。

## OPC 深入修订

新增主张与来源按下表限定。正文对优化变量、敏感度、参数化惩罚以及验证流程的讨论，有明确标注的解释和建议，不冒充厂商内部实现或行业统一验收规范。

| 来源 | 阅读范围 | 使用边界 |
|---|---|---|
| Zheng 等，CardOPC，DAC 2025，DOI 10.1109/DAC63849.2025.11133367 | 作者公开论文与 IEEE 摘要 | Cardinal spline 控制点迭代、width/space/area/curvature MRC、拟合 ILT 与修复 MRC；未采用摘要中的泛化性能宣传 |
| Chen 等，DevelSet，IEEE TCAD 2023，DOI 10.1109/TCAD.2023.3286262 | 作者公开论文摘要及方法描述 | Level-set 表示与 curvature 项；没有把小型算例速度当作 full-chip 生产性能 |
| Yi 与 Chen，CSIAM Transactions on Applied Mathematics 2026，DOI 10.4208/csiam-am.SO-2025-0032 | 出版社摘要 | Periodic B-spline、区域积分与控制点梯度，作为参数曲线 ILT 的反例；未声称与 P49 conformance 相同或已制造部署 |
| Siemens，Curves ahead! IC manufacturing prepares for curvilinear masks | 官方完整白皮书，重点第 9、10 页 | Fast ILT 放置 CL SRAF、non-ILT CL OPC 处理主图形与后续检查；提取原 Fig. 6，未引用案例 7× 为普遍收益 |
| Pang，JM3 2021，DOI 10.1117/1.JMM.20.3.030901 | 综述 §6.6，第 29、30 页 | MWCO 串联 mask/wafer simulation，利用 wafer EPE 调整 VSB shots，并改变交接内容 |
| Pang 等 / D2S 与 Micron，JM3 2024，DOI 10.1117/1.JMM.23.1.011207 | 原始全文，重点 §2.6、§3.4，Fig. 8、9、19 | 分开几何示例模拟结果和 61 patterns × 63 conditions 实测；process window >2× 对照是传统 OPC，MWCO 相对 overlapping-shot ILT 的额外收益是略好的窗口和约一半 shots；未把所有收益归于 MWCO |
| Micron，2026 EUVL and Source Workshop，P2 keynote | 官方摘要集第 5 页 | 更广的 MWCO 包含 data type、write correction、blank、tonality；High-NA advanced DRAM 仍在 active evaluation，未声称该方案量产 |
| Raj 等，SPIE 132161O，2024，DOI 10.1117/12.3034684 | SPIE 官方摘要 | Native Multigon MRC、Multigon-to-Multigon/PWL 与 runtime 比较的研究范围；未补写全文未知的精度或加速倍数 |

关键术语限定如下。Curvilinear OPC 与 ILT 以常见实现、搜索空间和流程分工比较，不把像素表示当作 ILT 的必要条件，不声称 ILT 保证全局最优，也不把所有边界方法说成绝对固定 topology。MULTIGON 是表示与交付的一部分，不自动规定优化器、rasterization、梯度或 signoff 方法。格式支持、几何等价、MRC、lithography verification 和实测反馈是不同证据。

新增配图为 Siemens 白皮书原 Fig. 6 和 D2S/Micron 原 Fig. 9。均由官方或作者公开 PDF 页面裁取，未重绘。图中 0 nm wafer EPE 明确限定为局部模拟结果。
