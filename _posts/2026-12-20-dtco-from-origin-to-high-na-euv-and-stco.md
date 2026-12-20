---
layout: post
read_time: true
show_date: true
title: "DTCO 全景深研：从亚波长微缩危机到 High-NA EUV、晶圆厂全链路协同与 STCO / CMOS 2.0"
date: 2026-12-20 18:30:00 +0800
last_modified_at: 2026-12-20
author: 端点星日志
description: "系统梳理设计–工艺协同优化（DTCO）的起源、物理动因、严格定义与四代范式变迁；深度剖析 Intel、TSMC、Samsung、imec 与 ASML 的产业路线差异；还原晶圆厂从 Pathfinding、虚拟制造、vPDK 到 HVM 量产的软硬件闭环与跨模块协作全链路；定量对比 EUV / High-NA EUV 与 DUV 时代在随机缺陷、Mask 3D、变形光学半视场拼接与混合机群经济学上的 DTCO 新要求。"
categories: [计算光刻]
tags: [DTCO, STCO, 计算光刻, EUV, High-NA EUV, DUV, 先进制程]
toc: true
mathjax: true
---

如果你把过去半个世纪的半导体微缩史压成一条曲线，会发现一个颇具反差感的事实：在 2005 年之前，芯片密度每两年翻一番几乎完全靠**晶体管和光刻的“物理硬缩”**——波长更短、数值孔径更大、栅氧化层更薄，电路设计师只需拿到一份更新后的设计规则文件（PDK），就能直接享受到免费的面积、功耗和主频红利；而在 14 nm 之后，单纯靠光刻机把线条印得更细，已经撑不起哪怕一半的世代微缩目标。[[1]](#ref-liebmann16) [[2]](#ref-imec-n7n5)

接过摩尔定律接力棒的，并不是某一种神奇的新光刻机，也不是某一套孤立的 EDA 算法，而是一场贯穿整个半导体产业上下游的方法论革命——**设计–工艺协同优化（Design-Technology Co-Optimization, DTCO）**。

今天，当先进逻辑迈过 3 nm / 2 nm、跨入埃米时代（Angstrom Era：18A / A16 / A14 / 14A），当 **0.55 NA High-NA EUV** 已经进入晶圆厂产线、**背面供电（BSPDN）**与 **GAA 纳米片**全面商业化、**CFET** 与 **CMOS 2.0** 走上日程，DTCO 本身也早已不再是 2010 年代那个“帮 193i 双重曝光解决着色冲突”的版图技巧，而是演化成了统筹器件物理、计算光刻、材料工艺、EDA 工具链、晶圆厂跨模块集成乃至三维系统架构的**核心操作系统**。[[3]](#ref-imec-cmos20) [[8]](#ref-asml-euvl24)

本文将以**一手学术论文（SPIE / IEEE IEDM / VLSI / ICCAD / TCAD）**与**头部晶圆厂、设备商及研发机构（TSMC、Intel Foundry、Samsung、imec、ASML）公开技术披露**为依据，系统回答五个核心问题：
1. **起源与演进**：DTCO 究竟为什么被提出来？它严格指的是什么？从 Happy Scaling、DFM/RET、DTCO 1.0–3.0 到 STCO / CMOS 2.0，概念发生了怎样的实质变迁？
2. **产业版图**：TSMC、Intel、Samsung、imec 与 ASML 在同一套物理约束下，如何走出了截然不同的 DTCO 路线与工程经济学选择？
3. **晶圆厂落地**：在真实量产晶圆厂中，DTCO 是如何从 T-48 个月的 Pathfinding 一路跑通到 T0 量产 PDK 1.0 的？软硬件协同栈和 FEOL/MOL/BEOL/Litho/Metrology 跨部门之间究竟靠什么契约协作？
4. **EUV 与 High-NA 重构**：截至 2026 年 EUV 与 High-NA EUV 走到了哪一步？相比 DUV 193i 多重曝光，EUV 与 High-NA 在随机缺陷、Mask 3D 阴影、超薄光刻胶和半视场拼接上，对 DTCO 提出了哪些本质不同的新要求？
5. **前沿趋势**：AI 代理模型、GPU 加速计算光刻、3D 热电协同与 CMOS 2.0 正在把 DTCO 推向何方？

---

## 一、历史与本质：DTCO 为何诞生，概念经历了哪四次跃迁？

### 1.1 物理危机：从“快乐微缩”的终结到 DFM 规则墙的崩塌

在微电子教科书里，1974 年罗伯特·登纳德（Robert Dennard）提出的等比例微缩定律描绘了一幅近乎完美的工程图景——业界称之为**“快乐微缩（Happy Scaling）”**：将器件横向与纵向尺寸按比例因子 $1/\kappa$（典型 $\kappa \approx \sqrt{2} \approx 1.41$）缩小、供电电压同步降低 $1/\kappa$，则单晶体管面积缩至 $1/\kappa^2 \approx 0.5\times$、延时降为 $1/\kappa$、功耗密度保持不变。[[1]](#ref-liebmann16)

在长达三十年的快乐微缩期，**工艺开发（Technology）**与**芯片设计（Design）**之间维持着一种清晰的**单向串行解耦（Over-the-Wall）**契约：
* 晶圆厂工艺团队专心把光刻波长从 436 nm（g-line）$\to$ 365 nm（i-line）$\to$ 248 nm（KrF）$\to$ 193 nm（ArF）一路下推，把器件做小，然后把制造边界封装成一套静态的**设计规则（Design Rules, DR）**和 SPICE 模型，打包成 PDK 扔过“墙”去；
* 芯片设计团队把 PDK 当作黑盒，在规则允许的二维平面内几乎可以任意绘制多边形，只要通过 DRC（设计规则检查），就能稳定地流片拿到翻倍的密度。

2005 年前后（90 nm $\to$ 65 nm 节点），这套契约在两个维度上同时破裂：
1. **光学波长的刚性停滞**：受限于 157 nm $\mathrm{CaF}_2$ 本征双折射与 13.5 nm EUV 长期延期，工业光刻波长在 **193 nm（ArF）停留了整整近二十年**。由瑞利第一公式 $CD = k_1 \lambda/\mathrm{NA}$，特征尺寸不断远小于曝光波长，系统被迫滑入深度亚波长区间（$k_1 \to 0.25$ 理论死线）。[[13]](#ref-rayleigh-post)
2. **器件与互连的非理想效应爆发**：90 nm 以后栅氧化层漏电迫使 Dennard 电压缩放终结（引入应变硅、HKMG），随后平面 MOSFET 短沟道效应失控，迫使器件在 22/16/14 nm 跃迁至三维 **FinFET**；同时金属线宽缩小引发严重的铜电子散射效应，RC 延时反超晶体管本征开关延时。

面对亚波长成像严重畸变，产业界在 65 nm–28 nm 时代的第一反应是建立 **DFM（Design for Manufacturability，可制造性设计）**与大规模部署 **RET/OPC（分辨率增强技术 / 光学邻近修正）**。然而，DFM 在哲学上仍然是**“单向事后补丁”**：
* 工艺端先定义好制程，再把光刻/刻蚀/CMP 暴露出的热点翻译成越来越庞杂的禁止图形（Forbidden Pitch）和复杂条件规则——从 90 nm 的数百条 DRC 暴涨至 28/20 nm 的数千条；
* 设计端画完版图后，由计算光刻团队拼命通过 OPC、SRAF（亚分辨率辅助图形）和 SMO（光源掩模协同优化）去“把原本印不出来的任意图形硬掰出来”。

到了 **20 nm / 14 nm** 门槛，这条单向补丁路线彻底撞墙了。193 nm 浸没式光刻（$\mathrm{NA}=1.35$）的单次曝光物理极限卡死在约 **38–40 nm 半节距（76–80 nm Pitch）**。要继续微缩，就必须强行导入**多重曝光（LELE 双重曝光、SADP 自对准双重曝光、SAQP 四重曝光）**和**FinFET 离散鳍片架构**。此时如果继续沿用“工艺黑盒定义 $\to$ 设计自由绘制 $\to$ 事后修补”的模式，会出现灾难性后果：任意二维版图会产生大量无法解开的**奇环着色冲突（Odd-Cycle Coloring Conflict）**，掩模套数失控，标准单元面积不减反增，布线拥塞彻底吞噬微缩红利。[[1]](#ref-liebmann16) [[4]](#ref-liebmann10)

### 1.2 DTCO 到底指的是什么？精确定义与数学本质

正是在 2010–2016 年跨越 20 nm / 14 nm 鸿沟的生死关头，以 IBM / GLOBALFOUNDRIES / TEL 的 **Lars Liebmann**、卡内基梅隆大学的 **Lawrence Pileggi** 与 **Kaushik Vaidyanathan**，以及比利时 **imec** 为代表的产学研先驱，在 SPIE 与 IEEE 会议上正式确立并系统化了 **DTCO（Design-Technology Co-Optimization）** 方法论。[[1]](#ref-liebmann16) [[4]](#ref-liebmann10) [[5]](#ref-liebmann12)

> **严格工程定义**：DTCO 是在半导体工艺节点**冻结之前**，打破“工艺开发”与“电路/版图设计”之间的黑盒墙，将**器件结构（FEOL）、局域互连（MOL）、后道金属栈（BEOL）、光刻图形化方案（Litho/Patterning）**与**标准单元架构、SRAM 位元、设计规则（DR）及 EDA 布局布线工具（P&R）**放入同一个闭环中进行**双向联合寻优**，以实现全芯片/模块级的 **PPAC（Power 功耗、Performance 性能、Area 面积、Cost 成本）**全局最优，而非追求单一维度的特征尺寸极小化。[[1]](#ref-liebmann16) [[2]](#ref-imec-n7n5) [[15]](#ref-tsmc-dtco)

为了看清 DTCO 究竟改变了什么，我们可以把标准逻辑单元的面积写成一道极其朴素却威力巨大的乘积方程：

$$
A_{\mathrm{cell}} = W_{\mathrm{cell}} \times H_{\mathrm{cell}} = \underbrace{\big(N_{\mathrm{CPP}} \cdot \mathrm{CPP}\big)}_{\text{单元宽度}} \times \underbrace{\big(N_{\mathrm{T}} \cdot \mathrm{MMP}\big)}_{\text{单元高度}}.
\tag{1}
$$

其中：
* $\mathrm{CPP}$（Contacted Poly Pitch / Contacted Gate Pitch）是相邻晶体管栅极节距，$\mathrm{MMP}$（Minimum Metal Pitch，常指 M0/M1/M2 最密金属节距）是底层互连节距——这两项是传统意义上的**“光刻/工艺几何尺寸”**；
* $N_{\mathrm{CPP}}$ 是一个标准单元（连同边界隔离）占据的栅极列数，$N_{\mathrm{T}}$ 是标准单元纵向占据的金属布线轨道数（**Track Height**，如 12T、9T、6T、5T、4T、3T）——这两项则是**“单元架构与设计–工艺协同参数”**。

式（1）一眼就能揭示 DTCO 的底层逻辑：当光刻和物理极限导致 $\mathrm{CPP}$ 和 $\mathrm{MMP}$ 每一代只能勉强缩减 10%–15% 时（乘积仅缩 20%–28%，远低于经典摩尔定律的 50% 面积缩减），唯一能保住世代微缩节奏的办法，就是通过深度工艺–设计协同，**把 $N_{\mathrm{CPP}}$ 和 $N_{\mathrm{T}}$ 狠狠压下来**——同时不让绕线拥塞、引脚可达性（Pin Accessibility）、接触电阻或 IR 压降把性能毁掉！

<figure class="technical-figure" id="fig-dtco-evolution">
  <div class="figure-image"><a href="/assets/images/dtco-deep-dive/fig1_dtco_paradigm_evolution.png" target="_blank" rel="noopener" aria-label="查看图 1：逻辑微缩驱动力迁移与四代协同范式演进大图"><img src="/assets/images/dtco-deep-dive/fig1_dtco_paradigm_evolution.png" alt="左图展示从 28nm 到 A7 CFET 世代逻辑密度微缩贡献中纯几何节距微缩占比下降而 DTCO 与 STCO 占比上升，同时标准单元高度从 12T 压缩至 3.5T；右图对比快乐微缩、DFM/RET、DTCO 与 STCO/CMOS 2.0 四代协同范式" width="4469" height="1830" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 1．半导体微缩驱动力的历史迁移与四代设计–工艺协同范式。(a) 28 nm 至 A7（CFET）世代中，纯几何节距微缩（$\mathrm{CPP}\times\mathrm{MMP}$）与 DTCO/STCO 架构助推器对密度提升的示意贡献占比，及典型高密度标准单元高度从 $12\mathrm{T}$ 压缩至 $3.5\mathrm{T}$ 的演进趋势；(b) 从单向串行的快乐微缩、事后补丁式的 DFM/RET、冻结前双向闭环的 DTCO，到三维系统级 STCO / CMOS 2.0 的范式跃迁。自绘图（[generate_figures.py](/assets/images/dtco-deep-dive/generate_figures.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

### 1.3 不同时代的四次概念变迁：从“版图规整”到“双面晶圆与 CMOS 2.0”

回顾过去十五年，“DTCO”这四个字母虽然没变，但它在不同制程代际里涵盖的技术外延却经历了四次清晰的跃迁：

| 演进阶段 | 代表节点与年代 | 核心矛盾 | DTCO 的实质内涵与关键抓手 | 代表性标志成果 |
| :--- | :--- | :--- | :--- | :--- |
| **DTCO 1.0**<br>图形化导向<br>*(Patterning-Centric)* | 20 nm – 14 nm<br>(2010–2016) | 193i 多重曝光着色冲突、亚波长对比度崩塌、FinFET 鳍片离散化 | 主动牺牲设计自由度换取可制造性：**1D 单向规律网格（Regular Fabric）**、模板化版图（Template-based DTCO）、着色感知 P&R、Fin 网格对齐 [[4]](#ref-liebmann10) [[5]](#ref-liebmann12) | IBM/Liebmann 模板化 DTCO 理论、14/16 nm FinFET 9T/7.5T 标准单元 |
| **DTCO 2.0**<br>标准单元助推器导向<br>*(Scaling-Booster)* | 10 nm – 3 nm<br>(2017–2023) | $\mathrm{CPP}$ 与 $\mathrm{MMP}$ 物理微缩骤降，纯光刻缩放贡献跌破 50% | 通过创新工艺结构直接压缩 $N_{\mathrm{CPP}}$ 与 $N_{\mathrm{T}}$：**SDB 单扩散断口、COAG 有源区上方栅接触、SAGC 自对准栅切断、Fin 减鳍（3Fin$\to$2Fin$\to$1Fin）、混高单元（FinFlex）** [[2]](#ref-imec-n7n5) [[16]](#ref-tsmc-finflex) | 7 nm / 5 nm / 3 nm 6T$\to$5.5T 单元、Intel 10 nm SDB/COAG、TSMC N3 FinFlex |
| **DTCO 3.0**<br>双面晶圆与 High-NA 导向<br>*(GAA + BSPDN + High-NA)* | 2 nm / 18A / A16 / A14<br>(2024–2028) | 前道电源/信号争抢轨道、超细金属 RC/IR-Drop 失控、0.33 NA EUV 多曝成本与 High-NA 半视场拼接 | 器件切入 **GAA 纳米片**（可连续调宽），供电搬至晶圆背面（**BSPDN：BPR / PowerVia / 直接背面接触 SPR & PowerDirect**），光刻与 EDA 联合求解 **随机缺陷护栏**与 **Block-and-Route 半视场拼接** [[18]](#ref-intel-18a) [[17]](#ref-tsmc-a16-a14) [[10]](#ref-asml-stitch) | Intel 18A PowerVia + RibbonFET、TSMC N2 NanoFlex / A16 SPR、ASML EXE:5200 High-NA 生态 |
| **STCO / CMOS 2.0**<br>三维系统与异构分层<br>*(System-Technology Co-Opt)* | A7 (CFET) 及以后<br>(2029–2035+) | 2D 平面密度与功耗密度（热墙）触顶，单一通用 CMOS 工艺无法兼顾算力/存储/互联 | 从标准单元跃升至**系统级协同（STCO）**：垂直堆叠 **CFET**（3T–4T）、**背面信号/NoC 路由**、**亚微米 W2W 混合键合（400 nm 节距）**将计算逻辑、时序逻辑、缓存阵列拆到专属异构工艺层 [[3]](#ref-imec-cmos20) [[23]](#ref-imec-roadmap) | imec **CMOS 2.0** 架构、Monolithic/Sequential CFET、3D-IC 混合键合与硅光/CPO 协同 |

### 1.4 解剖核心 DTCO Scaling Boosters：如何凭空“挤”出近一半面积？

为了让读者对式（1）有直观的工程体感，图 2 定量解剖了过去十年最核心的四类 DTCO 助推器（Scaling Boosters）如何从横向和纵向压缩标准单元：

1. **横向压缩（DDB $\to$ SDB，单扩散断口）**：在传统双扩散断口（Double Diffusion Break, DDB）中，为了隔开相邻两个标准单元的有源区（防止漏电与边缘应力畸变），中间必须插入 **2 根虚拟栅极（Dummy Gates）**，凭空吃掉 2 个 CPP。通过引入高精度深槽刻蚀并回填绝缘介质，**单扩散断口（SDB）**将隔离区压缩到仅占 **1 个 CPP**。对一个典型 4-CPP 宽的 2 输入逻辑门，SDB 直接把单元宽度砍掉约 **15%–25%**！代价则是深槽刻蚀对相邻晶体管沟道施加了剧烈的机械应力变化，必须由 TCAD、器件模型与标准单元库联合校准应力效应（Layout-Dependent Effects, LDE）。[[2]](#ref-imec-n7n5)
2. **纵向压缩第一步（COAG + SAGC，消除中部隔离带）**：过去出于套刻误差防止短路的安全考量，栅极接触孔（Gate Contact）绝对禁止直接落在有源区上方，必须把栅极拉长到 pMOS 与 nMOS 之间的隔离缝里再打孔，这白白耗掉了 1–2 条金属轨道高度。借助**自对准接触（SAC）**与**高选择比介质盖层**工艺，**COAG（Contact Over Active Gate）**允许栅接触直接落在有源区正上方；配合 **SAGC（Self-Aligned Gate Cut）**精确切断相邻单元栅极，一举把标准单元高度从 9T/7.5T 压缩至 **6T**。[[18]](#ref-intel-18a) [[23]](#ref-imec-roadmap)
3. **纵向压缩第二步（Fin 减鳍 / GAA 纳米片 + BPR / BSPDN）**：在 FinFET 时代，为了把单元压到 5T–6T，每个晶体管不得不从 3 根鳍片砍到 2 根甚至 1 根（Fin Depopulation），驱动电流随之跳水；切入 **GAA 纳米片（Nanosheet）**后，可以在相同占地内堆叠 3–4 层水平硅片并连续调节片宽（Effective Width $W_{\mathrm{eff}}$），彻底摆脱离散鳍片束缚。更进一步，传统前道供电（FSPDN）的粗电源轨（VDD/VSS）横亘在单元上下边界，吃掉 1–1.5 条宝贵的 M0 信号轨；将电源轨埋入硅片浅槽隔离区（**BPR, Buried Power Rail**）或彻底翻转到晶圆背面（**BSPDN**），可以直接释放正面轨道，将单元进一步压至 **5T 乃至 4.5T**，同时将 IR 压降削减 50%–85%。[[6]](#ref-probe30) [[18]](#ref-intel-18a)
4. **纵向压缩终极形态（Forksheet $\to$ CFET）**：在平面结构中，无论如何微缩，pMOS 与 nMOS 之间仍必须留出足够的横向间距（n-to-p spacing）用于注入隔离与工艺对准。imec 提出的 **Forksheet** 先在 n/p 之间竖起一道介质墙把两者拉近；而终极的 **CFET（Complementary FET）** 则干脆把 pMOS 直接垂直叠放在 nMOS 正上方，**彻底消除平面 n-p 间距**，将标准单元高度一举腰斩至 **4T 乃至 3T**！[[3]](#ref-imec-cmos20) [[23]](#ref-imec-roadmap)

<figure class="technical-figure" id="fig-scaling-boosters">
  <div class="figure-image"><a href="/assets/images/dtco-deep-dive/fig2_dtco_scaling_boosters_cell.png" target="_blank" rel="noopener" aria-label="查看图 2：标准单元核心 DTCO 助推器几何机理与定量面积分解大图"><img src="/assets/images/dtco-deep-dive/fig2_dtco_scaling_boosters_cell.png" alt="左图展示横向 DDB 到 SDB 节省 1 CPP 以及纵向从 7.5T FinFET 到 5T GAA+COAG+BSPDN 再到 3.5T CFET 的标准单元解剖；右图以对数柱状图定量分解典型 2 输入逻辑单元从 16/14nm 到 A7 CFET 的面积微缩来源" width="4470" height="1890" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 2．标准单元微缩解剖与定量面积桥。(a) 横向（DDB $\to$ SDB）与纵向（COAG + GAA 纳米片 + BSPDN + CFET 垂直堆叠）核心 DTCO 助推器的几何工作机理；(b) 基于式（1）对代表性 2 输入逻辑单元从 16/14 nm（$9\mathrm{T}$，DDB，$\mathrm{CPP}=70\text{ nm}, \mathrm{MMP}=64\text{ nm}$）演进至 A7 CFET（$3.5\mathrm{T}$，$\mathrm{CPP}=40\text{ nm}, \mathrm{MMP}=16\text{ nm}$）的定量分解——单靠几何节距微缩与 DTCO 架构助推器各扛起近半壁江山，最终实现超 $20\times$ 等效单元面积缩减。自绘图（[generate_figures.py](/assets/images/dtco-deep-dive/generate_figures.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

为了把上述演进锚定在真实的全球产业时间轴上，图 3 引用了 imec 首席执行官 Luc Van den hove 在 ITF 2024 发布、并由 ASML 在 2024 EUVL Workshop 公开主题报告中引用的 15 年逻辑路线图原图。可以看到，从 2018 年的 N7 到 2039 年的 sub-A2，**晶体管架构（FinFET $\to$ NanoSheet $\to$ CFET $\to$ 2DFET）、标准单元轨高（$6\mathrm{T} \to 5\mathrm{T} \to 4\mathrm{T} \to <4\mathrm{T}$）、EUV 数值孔径（$0.33 \to 0.55 \to 0.75\text{ NA}$）与背面互连演进（背面全局供电 $\to$ 背面局域信号线）**四条主线严丝合缝地咬合在一起——没有任何一条线可以脱离另外三条单独推进。[[8]](#ref-asml-euvl24)

<figure class="technical-figure" id="fig-imec-asml-roadmap">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/imec_asml_logic_roadmap_2024.png" target="_blank" rel="noopener" aria-label="查看图 3：imec 与 ASML 2024 年公开的 15 年逻辑器件、轨高、EUV NA 与背面互连全景路线图原图"><img src="/assets/images/references/dtco-2026/imec_asml_logic_roadmap_2024.png" alt="imec 与 ASML 公布的 2018 至 2039 年逻辑路线图，涵盖 N7 到 sub-A2 的器件架构、Metal Tracks、EUV NA 金属节距及背面供电演进" width="2400" height="1350" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 3．imec 与 ASML 公开的 15 年先进逻辑全景路线图（N7 至 sub-A2）：清晰展示了器件结构（FinFET $\to$ NanoSheet $\to$ CFET $\to$ 2DFET）、标准单元高度（$6\mathrm{T} \to <4\mathrm{T}$）、EUV 金属节距（$40\text{ nm} \to 10\text{–}14\text{ nm}$）以及背面供电向背面局域信号演进的四维 DTCO 协同节奏。原图出自 ASML（Jan van Schoot 等）2024 EUVL Workshop 公开主题演讲（标记 Public）第 3 页，数据标明源自 Luc Van den hove（imec ITF, 2024 年 5 月 21 日）。© ASML / imec（[原演讲 PDF](https://euvlitho.com/2024/P3.pdf)）。[[8]](#ref-asml-euvl24)</figcaption>
</figure>

---

## 二、全行业实战版图：TSMC、Intel、Samsung、imec 与 ASML 如何打赢 DTCO 之战？

同样面对 2 nm 以下的物理铁壁，全球最顶尖的晶圆厂、科研机构与光刻设备巨头并没有收敛到同一份标准答案，而是基于各自的技术积累、客户生态与资本开支约束，演化出了极具辨识度的五大 DTCO 战略范式。

### 2.1 TSMC（台积电）：务实的“连续灵活度”与极致的制造 ROI

作为全球最大的纯晶圆代工厂，台积电必须同时服务苹果（极度看重高密度低功耗）、NVIDIA/AMD（极度看重高频超大 Die 良率与算力密度）等风格迥异的顶级客户。因此，TSMC 的 DTCO 哲学核心可以概括为八个字：**“渐进解耦、按需灵活”**——绝不在同一个节点里同时堆砌过多高风险颠覆性工艺，而是通过精细的单元架构自由度把每一代成熟硬件榨到极致：[[15]](#ref-tsmc-dtco) [[16]](#ref-tsmc-finflex) [[17]](#ref-tsmc-a16-a14)

* **N3 时代——FinFlex™（打破统一轨高枷锁）**：在 FinFET 最后一代 N3 上，TSMC 没有强迫整颗芯片在“高密度低性能”和“高性能低密度”之间二选一，而是通过 **FinFlex™** 允许设计者在**同一个功能模块（Block）内部**自由混搭三种 Fin 配置的标准单元——`3-2 Fin`（超高性能）、`2-2 Fin`（均衡）与 `2-1 Fin`（极致面积与低功耗）。关键路径用 `3-2 Fin` 冲主频，非关键路径用 `2-1 Fin` 省面积和漏电，相当于把 DTCO 旋钮直接交给了布局布线（P&R）工具。[[16]](#ref-tsmc-finflex)
* **N2 时代——NanoFlex™（GAA 连续片宽协同）**：2025–2026 年步入量产的 N2 是 TSMC 首次切入 GAA 纳米片，刻意保留成熟的前道供电以稳住良率曲线，同时推出 **NanoFlex™**——利用纳米片沟道宽度可连续调节的特性，让高短单元（Short Cell，省面积/低功耗）与高长单元（Tall Cell，强驱动）在同一模块内无缝拼接优化 PPA。[[17]](#ref-tsmc-a16-a14)
* **A16 时代——Super Power Rail（SPR，一步跨越直接背面接触）**：针对 AI 加速器与 HPC 的极端供电与 IR-Drop 痛点，TSMC 在 A16 上没有走“埋入式电源轨（BPR）+ 侧向 nTSV”的过渡路线，而是直接攻克工艺难度最高、但面积收益最大的**直接背面源漏接触（Direct Backside Contact, DBC）**，命名为 **Super Power Rail（SPR）**。官方披露相比 N2P，A16 在同功耗下提速 8%–10%，同主频下省电 15%–20%，芯片密度最高提升 1.10×。[[17]](#ref-tsmc-a16-a14)
* **A14 时代——NanoFlex™ Pro 与计算光刻压榨**：面向 2028 年量产的第二代纳米片节点 **A14**，TSMC 升级为 **NanoFlex™ Pro**（较 N2 提速 10%–15% 或降功耗 25%–30%，逻辑密度提升超 20%，SRAM 单元面积下探至 $<0.017\ \mu\mathrm{m}^2$）。在光刻策略上，TSMC 依托全球最庞大的已折旧 0.33 NA EUV 机群与 **cuLitho GPU 加速计算光刻 / 曲线 ILT**，在 N2/A16 及 A14 初期审慎延续 0.33 NA EUV 多重曝光，直到 High-NA 生态（MOR 光刻胶、防尘膜、半视场拼接吞吐）达成最优单位晶圆成本再全面切换。[[13]](#ref-rayleigh-post) [[17]](#ref-tsmc-a16-a14)

### 2.2 Intel Foundry（英特尔）：从“激进 DTCO 教训”到 PowerVia + High-NA 的双线突围

Intel 是整个半导体行业历史上对 DTCO 助推器探索最早、也交过最昂贵学费的 IDM / 代工巨头：
* **10 nm 时代的先驱与教训**：早在 10 nm 节点（后更名 Intel 7），Intel 就在业界率先将 **SDB（单扩散断口）、COAG（有源区上方栅接触）**与钴（Co）局域互连全面导入量产标准单元，试图仅凭 193i DUV SAQP 实现高达 $2.7\times$ 的单代微缩。结果由于 DUV 四重曝光套刻误差、COAG 对准窗口与新材料良率同时叠加，导致 10 nm 延期数年。这段历史成为了全行业教科书级的反面案例：**DTCO 必须严控单代工艺复杂度风险预算（Risk Budget），绝不能把光刻难度与结构创新无节制地耦合在同一个节点引爆**。
* **Intel 18A——全球率先商业化“RibbonFET + PowerVia”**：痛定思痛后，Intel 在 **18A**（2 nm 级，支撑 Panther Lake 移动端与 Clearwater Forest 服务端产品）上采取了极度精准的解耦验证策略——提前用内部测试芯片独立验证 **PowerVia（背面供电）**，再与 **RibbonFET（GAA 纳米片）**合体。在 VLSI 与 IEDM 公开的硅片实测数据中，PowerVia 通过背面微米/纳米通孔与正面信号完全解耦，不仅将电压降（IR Droop）大幅压低，还把标准单元布线利用率（Cell Utilization）推高至 **$>90\%$**，带来约 **5%–10%** 的额外布局效率红利与显著功耗优势。[[18]](#ref-intel-18a) [[19]](#ref-intel-powervia)
* **Intel 14A——PowerDirect + High-NA EUV 的激进领跑**：进入 **14A**（1.4 nm 级），Intel 将背面供电从侧向通孔演进至直接接触源漏的 **PowerDirect**，升级 **RibbonFET 2** 与定制加速单元 **Turbo Cells**，并在全球率先于俄勒冈州 D1X（Fab 25）完成 **ASML TWINSCAN EXE:5000 与生产级 EXE:5200 High-NA EUV** 装机与产线学习曲线跑通（甚至在 18A 部分晶圆层上提前用 High-NA 积累实操经验），力图用 High-NA 单曝砍掉 0.33 NA 多曝的 EPE 链条实现工艺反超。[[18]](#ref-intel-18a) [[20]](#ref-intel-euvl24)

### 2.3 Samsung（三星）：早入 GAA、深耕 MOL/Hyper Cell 与 High-NA 掩模材料

三星在 3 nm（3GAE / SF3）率先量产全球首个 GAA 晶体管 **MBCFET（Multi-Bridge Channel FET）**，证明了变宽纳米片在设计灵活度上的价值，但在早期良率爬坡中也深刻体会到 GAA 释放均匀性与寄生电阻控制的挑战。因此，在 **SF2 / SF2P** 等 2 nm 迭代中，三星采取了相对务实的节奏：
* 短期将供电保留在正面，把 DTCO 火力集中在**沟道应变、MOL/BEOL 降阻、标准单元级 Hyper Cells 布局优化**与良率收敛，计划在更成熟节点再全面导入 BSPDN；[[21]](#ref-foundry-2025)
* 在上游图形化与掩模技术栈上，三星半导体研发中心持续在 SPIE 与 EUVL Workshop 披露其在 **High-NA Low-n / High-k 新型吸收层（Pt、Ir、Ru 等材料筛选）、碳纳米管（CNT）防尘膜、Actinic EUV 掩模检测（与 Lasertec 合作）以及曲线 SRAF 的 EPE 表征**方面的系统性突破（见下文图 13）。[[22]](#ref-samsung-euvl24)

为了直观对比 Intel、TSMC、Samsung 在 2 nm 及以下节点最核心的 DTCO 分歧点——**背面供电架构选择**，图 4 给出了 UCSD VLSI CAD 实验室在开源 DTCO 框架 **PROBE3.0** 中对四种前后道供电方案（FSPDN、FSPDN+BPR、BSPDN+nTSV、BSPDN+BPR）的截面结构对比。不同晶圆厂对“是否引入 BPR”、“是否需要电源 Tap Cell 占位”以及“是否一步到位做直接背面接触（SPR / PowerDirect）”的取舍，本质上都是在**前道面积释放、背面热机械应力、对准套刻精度与制造良率**之间做多目标帕累托权衡。[[6]](#ref-probe30)

<figure class="technical-figure" id="fig-probe30-bspdn">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/probe30_bspdn_crosssections.png" target="_blank" rel="noopener" aria-label="查看图 4：PROBE3.0 论文中四种前道与背面供电方案的截面结构对比原图"><img src="/assets/images/references/dtco-2026/probe30_bspdn_crosssections.png" alt="四种供电网络截面结构对比：(a) 传统前道供电 FSPDN；(b) 前道供电加埋入式电源轨 BPR；(c) 背面供电 BSPDN 加通孔 TSV；(d) 背面供电加埋入式电源轨 BPR" width="1071" height="825" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 4．DTCO 核心助推器——四种供电网络（PDN）截面拓扑对比：(a) 传统前道供电 $P_{\mathrm{FS}}$（电源线经 M0/V0/M1 占满正面轨道）；(b) 前道供电 + 埋入式电源轨 $P_{\mathrm{FB}}$（MBUR/VBUR 下沉至 STI）；(c) 背面供电 $P_{\mathrm{BS}}$（经背面金属 BM1/BM2 与 nTSV 穿透衬底供至 M0，类似早期 PowerVia 思路）；(d) 背面供电 + 埋入式电源轨 $P_{\mathrm{BB}}$（省去前道 Tap Cell 占位，进一步逼近直接背面接触 SPR/PowerDirect 的密度极限）。原图裁自 UCSD VLSI CAD Lab（Choi, Kahng 等）*PROBE3.0* 论文 Fig. 5（仅裁去周围正文）。© 作者 / IEEE TCAD（[arXiv 原文](https://arxiv.org/abs/2304.13215)）。[[6]](#ref-probe30)</figcaption>
</figure>

### 2.4 imec：全球 DTCO / STCO 路线图的“总设计师”与 CMOS 2.0 架构

如果说晶圆厂关注的是未来 2–5 年的量产节点，那么总部位于比利时鲁汶的 **imec** 则扮演了全球半导体生态**未来 5–15 年前瞻 DTCO / STCO 探路者**的角色——TSMC、Intel、Samsung、SK hynix、Micron、ASML、Applied Materials、Lam、TEL、Synopsys、Cadence 都是其核心合作伙伴。imec 的独特贡献在于：
1. **构建预竞争的预测性 PDK 与器件路线图**：imec 最早将 DTCO 系统化为从器件（FinFET $\to$ Nanosheet $\to$ Forksheet $\to$ Monolithic/Sequential CFET）到背面互联（BPR $\to$ Direct Backside Contact $\to$ Backside NoC）的完整评估框架，并在 300 mm 洁净室用真实硅片验证关键集成模块（如 CFET 的中间介质隔离 MDI、双面接触与直接金属刻蚀 DME）。[[2]](#ref-imec-n7n5) [[23]](#ref-imec-roadmap)
2. **与 ASML 共建 High-NA EUV 联合实验室与 AttoLab**：在荷兰 Veldhoven 落地早期 0.55 NA EXE:5000/5200 联合产线，为全行业提前扫清超薄光刻胶（MOR/Dry Resist）、Low-n 掩模、曲线图形与随机缺陷热点的集成雷区；同时建立 **AttoLab** 从阿秒–皮秒尺度研究 91.84 eV EUV 光子激发二次电子的微观物理机制。[[13]](#ref-rayleigh-post) [[23]](#ref-imec-roadmap)
3. **提出 STCO 与 CMOS 2.0 范式（2025–2026）**：在 Julien Ryckaert（imec 逻辑技术副总裁）与 ETH Zürich（Luca Benini）等学者合著的 IEEE ICCAD 2025 特邀论文《*CMOS 2.0 – Redefining the Future of Scaling*》中，imec 明确指出：**CFET 之后，单一平面 CMOS 开关已逼近物理尽头，未来的微缩必须依托两大工艺突破——亚微米晶圆级混合键合（W2W Hybrid Bonding，节距从 $20\ \mu\mathrm{m} \to 2\ \mu\mathrm{m} \to 400\text{ nm}$）与双面晶圆加工（Double-Sided Processing）**。通过这两大支柱，传统“把所有功能硬塞进同一层硅”的 SoC 模式将被 **CMOS 2.0** 取代——高密度组合逻辑（HD Logic）、高驱动时序/关键路径逻辑（HP Logic）、存储阵列（AuC）与全局互联网络（NoC Fabric）将被拆分到各自工艺最优化的异构三维叠层中，由 STCO 实现全局系统 PPA 最优！[[3]](#ref-imec-cmos20)

<figure class="technical-figure" id="fig-imec-cmos20-3dic">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/imec_cmos20_vs_3dic.png" target="_blank" rel="noopener" aria-label="查看图 5：imec 论文中 2D/2.5D Chiplet、3D 堆叠到 CMOS 2.0 与混合键合节距微缩 SEM 截面原图"><img src="/assets/images/references/dtco-2026/imec_cmos20_vs_3dic.png" alt="imec CMOS 2.0 与 3D-IC 对比图，展示 3D 互联节距从 20 微米、2 微米微缩至 400 纳米的真实截面电镜照片" width="1104" height="765" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 5．从 2D/2.5D Chiplet、经典 3D-IC 走向 **CMOS 2.0（STCO）**：随着三维互联节距跨越两个数量级（从微凸点 $20\ \mu\mathrm{m}$、早期键合 $2\ \mu\mathrm{m}$ 缩至 imec 展示的 **$400\text{ nm}$ 超细间距晶圆级混合键合**，见下方真实电镜截面），跨层互联不再存在严重的能效惩罚，使得同一计算核心内部的细粒度功能模块可以拆分至不同的定制工艺层（Tech A / Tech B）。原图裁自 Brunion, Ryckaert 等（imec / ETH Zürich / KIT），*IEEE ICCAD 2025 Invited Paper*（DOI: 10.1109/ICCAD66269.2025.11240655, arXiv:2510.04535）Fig. 1。© 2025 IEEE / imec（[arXiv 原文](https://arxiv.org/abs/2510.04535)）。[[3]](#ref-imec-cmos20)</figcaption>
</figure>

<figure class="technical-figure" id="fig-imec-cmos20-double">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/imec_cmos20_double_sided.png" target="_blank" rel="noopener" aria-label="查看图 6：imec 论文中双面加工与精细混合键合催生 CMOS 2.0 异构叠层原图"><img src="/assets/images/references/dtco-2026/imec_cmos20_double_sided.png" alt="BSPDN 演进为双面晶圆加工、SRAM 3D 堆叠演进为精细间距混合键合，共同汇合形成多层异构 CMOS 2.0 平台" width="1086" height="386" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 6．CMOS 2.0 的两大技术支点：由背面供电（BSPDN）催生的**晶圆双面加工能力**，与由 3D SRAM 堆叠催生的**亚微米精细混合键合**，最终交汇形成多层异构工艺栈（Tech A–D）。原图裁自同篇 imec IEEE ICCAD 2025 论文 Fig. 2。© 2025 IEEE / imec（[arXiv 原文](https://arxiv.org/abs/2510.04535)）。[[3]](#ref-imec-cmos20)</figcaption>
</figure>

### 2.5 ASML：全景光刻（Holistic Lithography）把机台物理写进 EDA 规则

作为全球唯一 EUV / High-NA EUV 光刻机供应商，ASML 早已不再是单纯卖硬件的光学公司。通过收购计算光刻龙头 **Brion** 与电子束检测龙头 **HMI**，ASML 打造了贯穿 DTCO 图形化核心的 **Holistic Lithography（全景光刻）**闭环：[[8]](#ref-asml-euvl24) [[12]](#ref-asml-holistic)
* **计算光刻软件层（Tachyon 平台）**：利用 **Tachyon SMO** 在节点早期就将光刻机自由形态照明光瞳（FlexRay / 低光瞳填充比）与标准单元的关键剪辑图形（Critical Clips）联合寻优，反向告诉晶圆厂“哪些金属节距、通孔间距、Tip-to-Tip 组合在光学上拥有最大工艺窗口（Process Window），哪些属于光学死区必须写进 DRC 禁区”；
* **量测与控制闭环（YieldStar + HMI eScan）**：把晶圆实测套刻误差、多束电镜提取的 2D 真实轮廓与随机缺陷数据实时喂回机台扫描控制与 OPC/ILT 模型；
* **向 EDA 顶层布局反向渗透（High-NA "Block and Route"）**：面对 High-NA 0.55 NA 变形光学导致的半视场限制（$26\text{ mm} \times 16.5\text{ mm}$），ASML 联合 Synopsys、Intel 与 imec 在 2024–2026 年 SPIE 会议上推出 **Block-and-Route** 与 **Stitching Zone Compensation（SZC）** 方法，将光刻机视场边界直接转化为 EDA 芯片级布局规划（Floorplanning）约束——这标志着光刻设备商的 DTCO 触角，已经从微观掩模图形一路延伸到了芯片顶层架构规划。[[10]](#ref-asml-stitch) [[11]](#ref-synopsys-highna)

| 机构 / 厂商 | DTCO 核心战略定位 | 关键节点与标志技术 | 光刻协同路线 |
| :--- | :--- | :--- | :--- |
| **TSMC** | 渐进解耦、客户导向的灵活标准单元架构与极致良率 ROI | N3 **FinFlex** $\to$ N2 **NanoFlex** $\to$ A16 **SPR（直接背面接触）** $\to$ A14 **NanoFlex Pro** | 0.33 NA EUV 多曝 + cuLitho/ILT 榨干成本优势，审慎推进 High-NA [[17]](#ref-tsmc-a16-a14) |
| **Intel Foundry** | 激进导入前沿结构助推器与新代际光刻硬件，争取单代跨跳 | 10nm SDB/COAG $\to$ **18A（RibbonFET + PowerVia）** $\to$ **14A（RibbonFET 2 + PowerDirect + Turbo Cells）** | 全球最激进导入 **0.55 NA High-NA（EXE:5000/5200）**，力求 14A 单曝降 EPE [[18]](#ref-intel-18a) [[20]](#ref-intel-euvl24) |
| **Samsung** | 早入 GAA（MBCFET），2nm 稳守前道 MOL/BEOL 与 Hyper Cells，深耕掩模材料 | SF3 MBCFET $\to$ SF2/SF2P（前道 + Hyper Cells）$\to$ 远期 BSPDN & 1nm | 0.33 NA EUV 为主，深耕 High-NA **Low-n/High-k 吸收层、CNT 防尘膜与 Actinic 检测** [[21]](#ref-foundry-2025) [[22]](#ref-samsung-euvl24) |
| **imec** | 全球预竞争路线图定义者，打通 5–15 年器件、互联与系统级演进 | Forksheet $\to$ **CFET（3T–4T）**、BPR/DBC/背面 NoC、**STCO / CMOS 2.0** | 与 ASML 共建 **High-NA 联合实验室**、推进 **Hyper-NA 0.75** 与 AttoLab [[3]](#ref-imec-cmos20) [[23]](#ref-imec-roadmap) |
| **ASML (+ ZEISS)** | **Holistic Lithography**（硬件机台 + Tachyon SMO + 多束量测）反向定义设计边界 | NXE:3800E $\to$ **EXE:5000 / 5200B** $\to$ Hyper-NA 0.75 平台演进 | 以 **Tachyon SMO、Low-n 掩模对比度路线、Block-and-Route 半视场拼接** 深度绑定 EDA [[8]](#ref-asml-euvl24) [[10]](#ref-asml-stitch) |

---

## 三、晶圆厂实战拆解：DTCO 在真实量产中是如何一步步实现的？

理论界常把 DTCO 画成“设计与工艺互相握手”的抽象圆圈，但在一座投资超 200 亿美元的先进晶圆厂里，DTCO 是一条持续长达 **36 至 48 个月**、牵动上千名跨学科工程师与数十款顶级工业软件的精密流水线。

### 3.1 完整端到端路径：从 T-48 个月 Pathfinding 到 T0 量产 PDK 1.0

一个全新先进逻辑节点（例如 2 nm 或 1.4 nm 级）的 DTCO 全生命周期，通常严格划分为六个阶段（见图 8 顶层）：[[6]](#ref-probe30) [[24]](#ref-synopsys-dtco)

1. **Stage 1：技术探路（Pathfinding，T-48m ~ T-36m）**
   * **核心任务**：在连一片测试硅片都还没流出来之前，确定节点的顶层架构赌注——选 FinFET 还是 GAA 纳米片？堆 3 层片还是 4 层片？电源留在正面还是搬去背面（BPR 还是直接背面接触）？M0/M2 节距定在 22 nm 还是 18 nm，用 0.33 NA 双曝还是 0.55 NA High-NA 单曝？
   * **交付物**：候选技术矩阵（Technology Matrix）与初步 $\mathrm{CPP}/\mathrm{MMP}/\mathrm{Track}$ 目标区间。
2. **Stage 2：虚拟晶圆厂与预测性 vPDK（Virtual Fab & vPDK，T-36m ~ T-24m）**
   * **核心任务**：由于真实工艺硬件尚未就绪，必须通过 **TCAD（如 Synopsys Sentaurus）**与**三维虚拟工艺制造仿真（如 Lam Research SEMulator3D / Synopsys Process Explorer）**在计算机里“虚拟跑完几百步刻蚀、沉积、外延、退火和 CMP”，生成带真实三维形貌与统计变异性的虚拟晶体管和互连栈；接着自动提取出第一版 **BSIM-CMG 紧凑模型（Compact Model）**、**互连寄生技术文件（ITF / ICT / MIPT）**与早期设计规则草案，组装成**虚拟工艺设计套件（vPDK）**。[[24]](#ref-synopsys-dtco)
3. **Stage 3：自动化标准单元、环振（RO）与 Mini-Block PPA 闭环（T-24m ~ T-18m）**
   * **核心任务**：这是 DTCO 迭代最疯狂的阶段。用人工手画几十套不同 Track、不同 Gear Ratio（M1 节距与 CPP 之比）、不同供电架构的标准单元库根本来不及，因此现代 DTCO 大量采用 **SMT（可满足性模理论）或强化学习驱动的自动化标准单元版图生成引擎**（图 7 即展示了学术与工业界高度认可的 PROBE3.0 自动设计使能流：输入技术与设计参数，自动吐出 GDS/LEF、跑完 LVS/PEX 寄生提取并完成 Liberty 时序功耗特征化）。[[6]](#ref-probe30)
   * **闭环裁决**：不仅看单个晶体管的 $I_{\mathrm{on}}/I_{\mathrm{off}}$，更要在**环振（Ring Oscillator, RO）**和真实**模块级电路（Mini-Block，如 ARM/RISC-V 核心或 AI 乘加阵列，数万至数十万门）**上跑完综合与布局布线（P&R），实测**绕线拥塞度、引脚可达性、块级有效面积、最坏 IR-Drop 和动态功耗**。一旦发现某个工艺参数（例如 M0 轨距太紧导致引脚打不通、或背面 nTSV 禁布区太大吃掉布局面积）让块级 PPA 倒退，立刻打回 Stage 2 修改工艺定义！
4. **Stage 4：早期 PDK（0.1–0.5）与先导客户测试芯片（Shuttle Test Chip，T-18m ~ T-12m）**
   * **核心任务**：冻结核心架构并发布 PDK 0.1/0.5 给内部库团队与阿尔法先导客户（如苹果、NVIDIA、高通或 Intel 内部产品团队），设计覆盖 SRAM、标准单元阵列、大尺寸逻辑宏单元、电迁移（EM）与光刻图形学测试结构（Test Key）的 **Shuttle 验证芯片**并真正流片。同步展开第一轮全流程 **SMO + OPC/ILT** 掩模制备与曝光窗口评估。
5. **Stage 5：硅片表征、热点清除与良率爬坡（Silicon Calibration & Yield Ramp，T-12m ~ T-3m）**
   * **核心任务**：硅片出炉后，用真实电学测试数据（WAT / SRAM 良率位图 / RO 实测频点）和多束电镜（CD-SEM）量测轮廓替换 vPDK 中的虚拟预测参数；利用物理失效分析（PFA）定位微桥连、漏孔、高阻通孔等系统性热点与随机缺陷热点，反向收紧特定 DRC 规则、更新 OPC/ILT 与随机缺陷模型，并标定最终的统计工艺角（SSG/FFG/TT Corners）。
6. **Stage 6：量产 PDK 1.0 冻结与 HVM 全厂持续微调（T0+）**
   * **核心任务**：发布签核级 PDK 1.0 支撑客户流片量产；进入高产能制造（HVM）后，DTCO 仍通过全厂 **APC（先进过程控制）**与量测反馈持续微调机台套刻补偿、剂量配方与热点修补，支撑节点后续衍生版（如 N3 $\to$ N3E/N3P，N2 $\to$ N2P，18A $\to$ 18A-P）的持续演进。

<figure class="technical-figure" id="fig-probe30-pdk">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/probe30_dtco_pdk_enablement.png" target="_blank" rel="noopener" aria-label="查看图 7：PROBE3.0 自动化标准单元库与 vPDK 设计使能生成流程原图"><img src="/assets/images/references/dtco-2026/probe30_dtco_pdk_enablement.png" alt="DTCO 中从器件模型卡、ICT/ITF、LVS 规则与技术参数出发，经 SMT 自动标准单元生成、GDS/LEF、LVS/PEX 寄生提取与库特征化，输出 TLUPlus/QRC、LEF、Liberty 与 Techfile 的完整自动化流程" width="1097" height="643" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 7．现代 DTCO 设计使能（Design Enablement）自动化流水线示例：输入器件 Model Card、互连工艺文件（ICT/ITF）、LVS 规则与技术/设计参数，通过 **SMT 自动标准单元版图生成**、**GDS/LEF 导出**、**LVS/PEX 寄生提取**与**库特征化（Library Characterization）**，一键生成可直接喂入商用综合与 P&R 工具的 **TLUPlus/QRC、LEF、Liberty 与 Techfile**，将单轮 DTCO 寻优周期从数月压缩至数天。原图裁自 Choi, Kahng 等（UCSD VLSI CAD Lab），*PROBE3.0*（arXiv:2304.13215）Fig. 3。© 作者 / IEEE TCAD（[arXiv 原文](https://arxiv.org/abs/2304.13215)）。[[6]](#ref-probe30)</figcaption>
</figure>

### 3.2 软硬件协同的五大硬性技术要求

要在真实产线上跑通上述闭环，对**软件（TCAD/EDA/计算光刻）**与**硬件（晶圆厂设备与物理工艺）**之间的协同提出了前所未有的严苛要求：

1. **跨尺度多物理场保真度（Atomistic $\to$ TCAD $\to$ 3D PEX $\to$ Signoff）**：在 2 nm 及以下，传统连续介质漂移–扩散方程已经失效——硅纳米片厚度仅 5–6 nm，量子限域效应、界面粗糙度散射、金属晶界散射和纳米级自热效应（Self-Heating Effect, SHE）成为主导；更致命的是，**MOL 局域互连与接触电阻 $R_c$** 已占到整个晶体管总串联电阻的 40%–50% 以上。软件栈必须实现从原子级仿真（QuantumATK）、三维工艺形貌仿真（SEMulator3D / Sentaurus）到场求解器寄生提取（3D RC Extraction）与电热耦合签核的无缝数据贯通。[[24]](#ref-synopsys-dtco) [[7]](#ref-ml-dtco)
2. **数据契约的双向自动化与敏捷性**：过去每改一次工艺参数（比如把 M0 金属厚度加厚 2 nm 或改变通孔锥角），重做一套标准单元库、寄生文件和签核规则需要 3–6 个月，根本无法支持大空间寻优。现代 DTCO 要求建立参数化、机器可读的中间表示（Parametric Techfile / Automated Cell Synthesis / ML Surrogate Models），实现“上午调整工艺参数，下午拿到完整块级 PPA 与热点报告”的敏捷闭环。[[6]](#ref-probe30) [[7]](#ref-ml-dtco)
3. **布局相关效应（LDE）与三维热电耦合的显式建模**：SDB 应力、多阈值电压注入边界、背面供电引入的衬底减薄（硅片磨薄至 $<1\ \mu\mathrm{m}$ 导致热容骤降、局部热点温升加剧）以及 3D 堆叠层间热串扰，都无法再用简单的固定安全裕度（Guardband）一刀切掩盖——否则性能红利会被悲观裕度吃光。EDA 布局布线与时序签核工具必须具备**工艺变异性感知、背面供电感知和 3D 热感知（Thermal-Aware P&R）**能力。[[3]](#ref-imec-cmos20) [[19]](#ref-intel-powervia)
4. **计算光刻与硬件扫描控制的高度一体化**：掩模反演（OPC / 曲线 ILT）不再只追求几何边缘贴合，而必须把真实光刻机台的光瞳像差、扫描同步误差、反射式掩模三维电磁场（M3D）、多束电子束掩模写入模糊（MPC）以及光刻胶随机缺陷概率全部耦合进同一个可微目标函数——这对算力提出了数量级暴涨的要求，直接催生了 **NVIDIA cuLitho + TSMC / ASML / Synopsys** 的 GPU 加速计算光刻基础设施。[[13]](#ref-rayleigh-post) [[14]](#ref-curvilinear-post)
5. **量测数据回灌的“全轮廓化”**：传统 CD-SEM 只抽测几条一维线宽标量，早已无法捕捉二维拐角圆化、Tip-to-Tip 缩颈、局部线宽粗糙度（LCDU）与曲线掩模保真度。现代 Fab 必须依赖高吞吐多束电子束检测（Multi-beam e-Beam）提取海量**二维真实晶圆轮廓（SEM Contours）**，与设计版图和光刻仿真轮廓逐像素对齐，计算全芯片级 **EPE（边缘放置误差）**分布并闭环回灌模型。[[22]](#ref-samsung-euvl24) [[14]](#ref-curvilinear-post)

### 3.3 晶圆厂内部不同 Process 模块是如何协作与博弈的？

在晶圆厂内部，DTCO 最残酷也最真实的战场，发生在五大工艺模块（Modules）与设计使能团队（Design Enablement）之间的日常博弈。任何一个模块追求局部最优，都会立刻在其他模块引发灾难（见图 8 底层）：

* **FEOL（前道器件与外延）$\leftrightarrow$ MOL（中道局域互连）**：
  FEOL 团队为了提升 GAA 驱动电流，希望增加纳米片堆叠层数或拉宽片宽、压低 $\mathrm{CPP}$；但这会直接压缩相邻源漏外延（Epi）之间的横向净空，导致 MOL 团队做自对准接触（SAC）和 **COAG** 时，源漏接触与栅极之间的介质隔离墙变薄至不足 4–5 nm——一方面寄生电容 $C_{\mathrm{gd}}$ 暴涨（吞噬掉 FEOL 辛辛苦苦换来的速度增益），另一方面一旦套刻偏差 1.5 nm 就会直接击穿短路。双方必须在 DTCO 会议桌上联合求解**接触槽宽、介质低 $k$ 材料（SiOCN/Airgap）与栅极高度**的折中点。
* **BEOL（后道互连）$\leftrightarrow$ BSPDN（背面供电与减薄键合）**：
  当 M0/M1 金属半节距跌破 12 nm，传统铜（Cu）互连因为阻挡层（TaN/Co Liner）占去过大截面积且电子平均自由程受晶界散射，电阻率呈指数级飙升。BEOL 团队导入**钌（Ru）或钼（Mo）无阻挡层直接金属刻蚀（DME）**来降阻；而 BSPDN 团队把电源搬到背面时，需要将正面已加工好的晶圆键合到载片（Carrier Wafer）上，再从背面把 $775\ \mu\mathrm{m}$ 厚的硅衬底一路研磨减薄到亚微米级，再打孔接通背面电源轨。这个过程会引入剧烈的**晶圆翘曲（Wafer Warpage）与非线性面内畸变**，直接威胁正面与背面之间的套刻对准（Backside-to-Frontside Overlay），迫使光刻、键合、CMP 与 EDA（规定背面 nTSV 周围的应力禁布区 Keep-Out Zone）高度联动！[[3]](#ref-imec-cmos20) [[6]](#ref-probe30)
* **Litho（光刻）$\leftrightarrow$ Etch / Dep / CMP（刻蚀、沉积与平坦化）**：
  光刻机印出的光刻胶图形只是“半成品”。在 High-NA EUV 时代，由于焦深骤降与防倒塌限制，光刻胶被迫减薄至 15 nm 左右，几乎丧失了传统抗干法刻蚀的厚度储备；这就要求光刻团队必须与刻蚀/沉积团队（如 Lam、TEL、AMAT）联合研发**金属氧化物胶（MOR）/ 干法沉积显影胶（Dry Resist）+ 超薄硬掩模（Hard Mask）+ 原子层刻蚀（ALE）**。此外，CMP 平坦化造成的金属碟形凹陷（Dishing）高度依赖版图局部图形密度，因此 CMP 工艺模型必须直接反哺 EDA 的 Dummy Fill（虚拟金属填充）规则。[[13]](#ref-rayleigh-post) [[25]](#ref-lam-euvl24)
* **Metrology / FA（量测与失效分析）$\leftrightarrow$ 全厂设计规则与模型**：
  量测不再是产线末端的“质检员”，而是全厂 DTCO 的“神经末梢”。一旦良率分析（Yield Enhancement）和物理失效分析（PFA）在测试芯片上捕获到特定拓扑图形（例如“窄线紧邻大块孤立通孔”）的随机断线率超标，就会立刻触发两条反馈回路：短期交由计算光刻团队做局部 **OPC/ILT 偏置与剂量补偿**，长期则回写进 **PDK 设计规则与标准单元库**，彻底封杀该脆弱图形。

<figure class="technical-figure" id="fig-fab-closed-loop">
  <div class="figure-image"><a href="/assets/images/dtco-deep-dive/fig3_fab_dtco_closed_loop.png" target="_blank" rel="noopener" aria-label="查看图 8：晶圆厂量产级 DTCO 全链路软硬件协同与跨模块闭环架构大图"><img src="/assets/images/dtco-deep-dive/fig3_fab_dtco_closed_loop.png" alt="三层架构图：顶层为节点 6 阶段生命周期，中层为 TCAD/虚拟制造、紧凑模型、自动标准单元、块级 P&R 与计算光刻软件栈，底层为 FEOL、MOL、BEOL/BSPDN、光刻刻蚀与量测失效分析硬件工艺模块，底部贯通全厂闭环反馈" width="4620" height="2429" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 8．晶圆厂量产级 DTCO 全链路软硬件协同架构：以 T-48m 至 T0+ 的六阶段节点周期为时间轴，打通中层软件/TCAD/EDA/计算光刻工具栈与底层 Fab 跨工艺模块（FEOL $\leftrightarrow$ MOL $\leftrightarrow$ BEOL/BSPDN $\leftrightarrow$ Litho/Etch $\leftrightarrow$ Metrology/FA）之间的双向数据契约与硅片闭环反馈。自绘图（[generate_figures.py](/assets/images/dtco-deep-dive/generate_figures.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

---

## 四、EUV 与 High-NA EUV 最新进展：相比 DUV，DTCO 究竟发生了哪些本质巨变？

光刻是半导体制造的节奏器。过去十年，行业经历了从 **193 nm DUV 浸没式多重曝光** $\to$ **0.33 NA EUV** $\to$ **0.55 NA High-NA EUV** 的历史性跨越。很多非光刻背景的工程师会误以为“EUV 只是把波长缩短了 14 倍，把原来多张掩模变回一张，DTCO 应该变简单了”——**事实恰恰相反：EUV 确实砍掉了 DUV 的部分旧噩梦，但同时把一整套全新的量子统计、三维电磁学与变形光学约束写进了 DTCO 的核心方程里。**

### 4.1 EUV 与 High-NA EUV 最新工程进展（截至 2026 年底）

综合 ASML、Carl Zeiss SMT、imec、Intel、TSMC、Samsung 与 SK hynix 在 2024–2026 年 SPIE、EUVL Workshop 及官方财报/技术论坛的公开披露，EUV 家族已形成清晰的三级梯队：[[8]](#ref-asml-euvl24) [[13]](#ref-rayleigh-post) [[20]](#ref-intel-euvl24) [[9]](#ref-vanschoot24)

1. **0.33 NA Low-NA EUV（量产中坚：NXE:3600D / NXE:3800E）**：
   * 单次曝光量产极限约 **13.5 nm 半节距（27–28 nm Pitch）**；结合 EUV 双重曝光（DP，如 SADP/LELE）可下探至 **~18–21 nm Pitch**，撑起 TSMC N3/N2/A16/A14 初期、Samsung SF2 与 DRAM 1α–1γ 节点。
   * 旗舰机台 **NXE:3800E** 已将 LPP 锡液滴光源推升至 **~500 W**，在 $30\text{ mJ/cm}^2$ 剂量下产能突破 **220 wph**，套刻精度逼近亚纳米级。
2. **0.55 NA High-NA EUV（进入产线验证与早期导入：EXE:5000 / EXE:5200B）**：
   * 借助 Carl Zeiss SMT 革命性的**变形中心遮拦反射物镜（Anamorphic Optics：扫描向 $8\times$、非扫描向 $4\times$）**，将数值孔径从 $0.33$ 跃升至 $0.55$，单次曝光量产分辨率直达 **8 nm 半节距（16 nm Pitch）**——相比 0.33 NA 单曝实现约 **$1.7\times$ 特征微缩与 $2.9\times$ 密度跃升**，一步替代多达 2–4 张 0.33 NA EUV 多重曝光掩模。[[8]](#ref-asml-euvl24) [[9]](#ref-vanschoot24)
   * **晶圆厂与实验室落地里程碑**：
     * **ASML–imec 联合实验室（Veldhoven）**：已完成 0.55 NA 首批全流程金属线（20 nm / 16 nm Pitch）、Tip-to-Tip 与接触孔阵列成像验证，全面推进 MOR/干法胶、Low-n 掩模与曲线 ILT 生态成熟；[[8]](#ref-asml-euvl24)
     * **Intel Foundry（俄勒冈州 D1X / Fab 25）**：全球首家接收并组装调试 **EXE:5000** 与生产级 **EXE:5200**，公开披露其初期启动可靠性较当年首代 0.33 NA 机台高出约 **~2×**、光源功率达标率超预期，并已展示 **20 nm Pitch 水平线/空（MOR）与 20 nm Pitch Tip-to-Tip** 的首批晶圆 SEM 实拍图（见图 11），瞄准 Intel 14A 全面商用；[[20]](#ref-intel-euvl24)
     * **SK hynix（韩国利川 M16）**：在存储界率先装机生产级 **EXE:5200B**（标称 175 wph @ $50\text{ mJ/cm}^2$），为 1d DRAM 与 HBM4/5 世代抢跑；[[13]](#ref-rayleigh-post)
     * **TSMC 与 Samsung**：采取稳健财务与良率节奏，已引入研发验证机台评估 0.55 NA 生态，但在 N2/A16/SF2 主力产能上仍以 0.33 NA 多曝为主，静待 High-NA 掩模、MOR 胶与半视场拼接综合成本进一步收敛。
3. **Hyper-NA 0.75 NA EUV（2030s 远期探索）**：
   * ASML、ZEISS 与 imec 在 2024–2026 年 SPIE 会议上已启动 **$>0.75\text{ NA}$ Hyper-NA** 的光学架构可行性研究，目标指向 2030 年代中后期的 **12–14 nm Pitch（6 nm HP）**；但其焦深将进一步跌至 ~10 nm，且直面 91.84 eV 光子散粒噪声与 ~2 nm 二次电子模糊的量子天花板。[[8]](#ref-asml-euvl24) [[13]](#ref-rayleigh-post)

### 4.2 核心对比：EUV / High-NA DTCO 与 DUV DTCO 究竟有何不同？

图 9 与下方深度对比表，从**物理机理、掩模成像、版图拓扑、EDA 约束与制造经济学**七个维度，完整拆解了三代光刻范式下的 DTCO 重构。

<figure class="technical-figure" id="fig-duv-vs-euv-dtco">
  <div class="figure-image"><a href="/assets/images/dtco-deep-dive/fig4_duv_vs_euv_highna_dtco.png" target="_blank" rel="noopener" aria-label="查看图 9：DUV 透射掩模与 EUV/High-NA 反射式 M3D 阴影物理及三代版图规则重构大图"><img src="/assets/images/dtco-deep-dive/fig4_duv_vs_euv_highna_dtco.png" alt="左图对比 DUV 透射石英掩模、0.33 NA EUV 6度斜入射 Ta 吸收层阴影与 0.55 NA High-NA 变形光学 Low-n 薄吸收层；右图对比 DUV SAQP 1D 着色切断网格、0.33 NA EUV 2D 双向布线加随机缺陷护栏，以及 High-NA Block and Route 半视场拼接布局" width="4530" height="1890" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 9．DUV 193i、0.33 NA EUV 与 0.55 NA High-NA EUV 的底层成像物理与 DTCO 版图规则重构。(a) 掩模从透射式薄片演变为斜入射反射式三维多层膜结构，引发 M3D 阴影、H–V 偏置与焦面漂移，并在 High-NA 时代通过变形光学（$4\times/8\times$）与更薄的 Low-n 相移吸收层加以抑制；(b) 三代光刻下 EDA 布局布线与 DRC 约束的结构性演进：从 DUV 的“1D 网格 + 着色 + Cut 掩模地狱”，转向 0.33 NA EUV 的“2D 自由度 + 随机缺陷护栏”，再转向 High-NA 的“单曝简化 EPE + Block-and-Route 半视场拼接”。自绘图（[generate_figures.py](/assets/images/dtco-deep-dive/generate_figures.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

下面逐一剖析 EUV / High-NA 给 DTCO 带来的 **六大本质新要求**：

#### 新要求一：失效模式从“确定性套刻/着色”转向“概率性随机缺陷（Stochastics）”
在 DUV 193i 时代，单个 193.37 nm 光子能量仅 $6.41\text{ eV}$，在 $30\text{ mJ/cm}^2$ 剂量下每平方纳米落入高达 **292 颗光子**，统计涨落极小；DUV DTCO 的头号敌人是**确定性的几何与套刻误差**——例如 SAQP 中两次侧墙沉积产生的线距交替漂移（Pitch Walking）、多张 Cut/Block 掩模叠加导致的 EPE 爆炸，以及复杂 2D 图形引发的奇环着色冲突。

进入 13.5 nm EUV 时代，单光子能量暴涨 14.3 倍至 **$91.84\text{ eV}$**，同等剂量下光子面密度骤降至 **20.4 颗/$\mathrm{nm}^2$**；叠加 15 nm 超薄光刻胶的有限吸收率与 ~2 nm 二次电子扩散模糊，EUV 的核心失效变成了**概率性的随机缺陷（Stochastic Failures）**——哪怕空中像仿真完全达标，亿万个特征中仍会随机冒出**微桥连（Micro-bridging）、微断线（Micro-break）、漏孔（Missing Contact Hole）**与剧烈的局部线宽起伏（LCDU / LER）。[[8]](#ref-asml-euvl24) [[13]](#ref-rayleigh-post)

这彻底改变了 DTCO 规则与设计范式：
* **随机敏感度感知 DRC（Stochastic-Aware DRC）**：不再只规定单一最小线宽/间距，而是依据局部 **NILS（归一化图像对数斜率）**与局部曝光剂量建立概率失效率模型；凡是 NILS 偏低、容易发生桥连或断线的极窄 Tip-to-Tip 与孤立小通孔，必须放宽局部间距、放大通孔面积（椭圆孔/矩形槽孔）或施加**双孔冗余（Redundant Via）**；
* **剂量–产能–良率联合寻优**：正如 ASML 在图 12 所示的对比度路线图所揭示的，要想把 16–28 nm 金属节距的随机缺陷压在良率红线以下，必须同步协调 **NILS 提升（High-NA + Low-n 掩模 + 灵活低填充照明）**与 **高吸收光刻胶（从 $63\text{ mJ/cm}^2$ 的 CAR 切换至 $35\text{–}45\text{ mJ/cm}^2$ 的金属氧化物胶 MOR）**——否则所需曝光剂量将暴涨至机台产能彻底瘫痪。[[8]](#ref-asml-euvl24)

#### 新要求二：反射式斜入射引发的 Mask 3D（M3D）效应与吸收层材料共设计
DUV 采用透射式石英掩模，光线垂直穿过厚约 70 nm 的铬吸收层，掩模可较好地近似为二维薄片；而 EUV 掩模是建立在 40 对 Mo/Si 布拉格多层反射膜上的反射式三维结构，入射主光线必须以 **$6^\circ$（0.33 NA）** 乃至 High-NA 的斜入射角打在掩模上再反射进物镜（否则入射光与反射光会迎头相撞）。[[22]](#ref-samsung-euvl24)

高达 55–70 nm 的传统钽（Ta）基吸收层在斜入射下会产生严重的 **Mask 3D（M3D）效应**：
1. **几何阴影与 H–V 偏置（Shadowing & H–V Bias）**：垂直于入射面的线条（水平线 H）被吸收体侧壁遮挡产生明显阴影，有效线宽与对比度与平行于入射面的线条（垂直线 V）天然不对称；
2. **远心误差与最佳焦面漂移（Telecentricity Error / Best-Focus Shift）**：不同节距（Pitch）的图形其 $\pm 1$ 级衍射光在吸收层中积累的相位差不再对称，导致密集线与孤立线的**最佳焦面发生剧烈错位**，大幅压缩共同工艺窗口（Common Process Window）。

为了破解 M3D，EUV / High-NA DTCO 不得不把优化维度直接下探到**掩模材料复折射率 $\tilde{n} = n - ik$**：
* **压低折射率 $n$（Low-n 相移吸收层）**：引入衰减相移效应，显著抬高空中像对比度（NILS）；
* **抬高消光系数 $k$（High-k 薄吸收层）**：在同等遮光率下把吸收层厚度从 60–70 nm 砍至 30–50 nm，直接削弱斜入射阴影与最佳焦面漂移！图 13 展示了三星研发中心在 2024 EUVL Workshop 公开的 High-NA 吸收层 $n\text{–}k$ 材料映射（涵盖 Ru、Rh、Pt、Ir、Sn、Ni 等候选体系）与光学/光刻联合仿真流程。[[22]](#ref-samsung-euvl24)

#### 新要求三：版图拓扑的“放与收”——EPE 依赖图的剧烈简化
从 DUV 193i SAQP 切换到 0.33 NA EUV 单曝时，标准单元与底层金属（M0/M1/M2）迎来了久违的**设计自由度解放**：不再强制完全 1D 单向切割，可以恢复更紧凑的 **2D 双向拐弯（Bidirectional Routing）**与直接印刷的紧 Tip-to-Tip，单层掩模数从 4–6 张骤降至 1 张，极大压缩了周转周期与套刻链。

然而，当工艺下探至 2 nm / A14（金属节距 18–22 nm）时，0.33 NA EUV 单曝又碰壁了，迫使厂商（如 TSMC N2/A14 初期）重回 **0.33 NA EUV 多重曝光（2–4 张掩模）**。此时，**0.55 NA High-NA EUV** 的核心 DTCO 价值就爆发出来了——图 10 来自 Intel Foundry（Steven Carson, 2024 EUVL Workshop）的真实晶圆厂 EPE 依赖图对比，极其震撼地说明了一切：
* 左侧的 **0.33 NA 2/4 掩模多曝**中，顶层（$\mathrm{OL}_a, \mathrm{OL}_b$）、当前层（$\mathrm{CL}_a\text{–}\mathrm{CL}_d$）与底层（$\mathrm{UL}_a, \mathrm{UL}_b$）之间交织出如蜘蛛网般密密麻麻的跨掩模套刻依赖链，不仅把 EPE 变异性成倍放大，还让 EDA 的着色与验证规则极其臃肿；
* 右侧的 **0.55 NA High-NA 单曝（FF:HF:FF）**，则瞬间把蜘蛛网砍成了一条极其清爽的对称分支（$\mathrm{OL} \to \mathrm{CL}_{\mathrm{HF1}}/\mathrm{CL}_{\mathrm{HF2}} \to \mathrm{UL}$），**释放了更灵活的设计规则、大幅简化 EDA 流程并显著压低 EPE 变异性**！[[20]](#ref-intel-euvl24)

<figure class="technical-figure" id="fig-intel-epe">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/intel_highna_epe_vs_lowna_mp.png" target="_blank" rel="noopener" aria-label="查看图 10：Intel Foundry 公开的 0.33 NA 多曝与 0.55 NA High-NA 单曝 EPE 套刻依赖图对比原图"><img src="/assets/images/references/dtco-2026/intel_highna_epe_vs_lowna_mp.png" alt="Intel Foundry 对比 0.33 NA 2/4 掩模多重曝光复杂套刻链与 0.55 NA High-NA 半视场单次曝光极简套刻链的 EPE 依赖关系图" width="2400" height="1350" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 10．High-NA EUV 对 DTCO 与 EDA 复杂度的核心减负红利：左侧 0.33 NA EUV 多重曝光（2 掩模与 4 掩模层）形成高度耦合的层间/层内套刻误差传递网；右侧 0.55 NA High-NA 单次曝光彻底剪断了层内多曝套刻链，直接带来更灵活的设计规则、简化的 EDA 流程与更低的 EPE 变异性。原图出自 Intel Foundry（Steven Carson）2024 EUVL Workshop 公开报告第 18 页。© Intel Corporation（[原演讲 PDF](https://euvlitho.com/2024/P4.pdf)）。[[20]](#ref-intel-euvl24)</figcaption>
</figure>

#### 新要求四：High-NA 变形光学（$4\times/8\times$）与半视场拼接对顶层 Floorplan 的逆向改造
天下没有免费的午餐。High-NA 0.55 NA 之所以必须采用 **扫描向 $8\times$、非扫描向 $4\times$ 的变形放大率（Anamorphic Optics）**，是因为若在 $0.55\text{ NA}$ 下坚持传统 $4\times$ 缩小，掩模端入射角与反射角会因光锥过宽而直接重叠，且 M3D 阴影将导致水平线对比度彻底崩塌（ASML 早在 2014 年就证明，只有把扫描方向放大率翻倍至 $8\times$，才能把水平线的 NILS 救回 $>2.0$ 的可用区间）。[[8]](#ref-asml-euvl24)

但保持标准 6 英寸掩模基板尺寸不变、一维放大率翻倍的直接物理后果，就是**单次曝光最大视场腰斩一半**：从传统 0.33 NA 的 **$26\text{ mm} \times 33\text{ mm} = 858\text{ mm}^2$**，缩水为 **$26\text{ mm} \times 16.5\text{ mm} = 429\text{ mm}^2$**！

这对移动端小尺寸 SoC 影响不大，但对当下 AI 时代动辄逼近 $800\text{ mm}^2$ 光罩极限的旗舰 GPU / AI 训练芯片（如 Blackwell / Rubin 级大 Die），就意味着**一颗完整芯片必须拆成两张配对掩模（Paired Reticles：Top Half-Field + Bottom Half-Field），在同一晶圆上做芯片内半视场拼接（In-Die Half-Field Stitching）**！这给 DTCO 带来了前所未有的**芯片顶层规划级新要求**（见图 11a 与图 9b 右列）：[[10]](#ref-asml-stitch) [[20]](#ref-intel-euvl24) [[11]](#ref-synopsys-highna)
* **Block-and-Route 拼接感知布局（Stitch-Aware Floorplanning）**：拼接缝（Stitching Boundary）处存在两次曝光叠加的剂量过渡与套刻偏差，绝不能让高密度的底层标准单元或 SRAM 位元横跨缝隙。EDA 布局规划工具必须在芯片顶层主动预留一条窄**拼接禁布带（Stitching Exclusion Zone）**，将所有对精度极度敏感的逻辑块与存储宏分别安置在 Top HF 与 Bottom HF 内部，仅利用**套刻容忍度高得多的顶层宽金属（Upper Metal Routing）**跨越拼接缝完成互联！
* **拼接感知 OPC / ILT 与剂量补偿（SZC）**：对于不得不跨越拼接带的全局电源/信号线，计算光刻软件（如 Synopsys / ASML 2025–2026 SPIE 联合方案）必须在拼接过渡区施加专用的 **Stitching Zone Compensation（SZC）**与全视场协同 OPC/ILT，抵消边界处的 CD 与 LCDU 跳变。
* **方向不对称设计约束**：$4\times/8\times$ 变形光学意味着掩模在 X 方向和 Y 方向的写入误差（MEEF）与光学衰减不对称，要求标准单元的首选布线方向（Preferred Routing Direction）与光刻机扫描方向严格对齐。

<figure class="technical-figure" id="fig-intel-stitch">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/intel_highna_half_field_stitching.png" target="_blank" rel="noopener" aria-label="查看图 11a：Intel Foundry 公开的 High-NA 半视场拼接与 EDA 协同示意图原图"><img src="/assets/images/references/dtco-2026/intel_highna_half_field_stitching.png" alt="Intel Foundry 展示 Top Half-Field 与 Bottom Half-Field 通过 STITCH 区域拼接克服芯片面积限制，并明确指出需要设计与 EDA 工具协同管理" width="2400" height="1350" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 11a．Intel Foundry 公开的 High-NA EUV 半视场拼接（Half-Field Stitching）方案：面对 $26\text{ mm}\times 16.5\text{ mm}$ 半视场限制，通过 Top HF 与 Bottom HF 拼接跨越超大 Die 面积红线；Intel 明确指出拼接本身无不可逾越的物理障碍，但**必须在设计版图与 EDA 工具层引入专门的拼接管理机制**。原图出自 Intel Foundry（Steven Carson）2024 EUVL Workshop 公开报告第 19 页。© Intel Corporation（[原演讲 PDF](https://euvlitho.com/2024/P4.pdf)）。[[20]](#ref-intel-euvl24)</figcaption>
</figure>

<figure class="technical-figure" id="fig-intel-sems">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/intel_exe5000_first_images.png" target="_blank" rel="noopener" aria-label="查看图 11b：Intel D1X 晶圆厂 ASML EXE:5000 High-NA EUV 首批晶圆 SEM 实拍原图"><img src="/assets/images/references/dtco-2026/intel_exe5000_first_images.png" alt="Intel D1X 晶圆厂在 EXE:5000 上获得的首批 High-NA 晶圆 SEM 实拍图，涵盖 28H L/S CAR、24H T2T CAR、20H L/S MOR、20H T2T MOR 与 CH 50x48 接触孔阵列" width="2400" height="1350" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 11b．产线硬件实证：Intel 俄勒冈州 D1X 晶圆厂首台 **ASML TWINSCAN EXE:5000** 印出的首批晶圆扫描电镜（SEM）实拍图，清晰对比了传统化学放大胶（CAR：28 nm 节距水平线/空、24 nm 节距 Tip-to-Tip、$50\times 48\text{ nm}$ 接触孔）与**金属氧化物胶（MOR：单次曝光直达 20 nm 节距水平线/空与 20 nm 节距 Tip-to-Tip）**在高频图形上的锐利度跃升。原图出自同份 Intel Foundry 2024 EUVL Workshop 公开报告第 22 页。© Intel Corporation（[原演讲 PDF](https://euvlitho.com/2024/P4.pdf)）。[[20]](#ref-intel-euvl24)</figcaption>
</figure>

#### 新要求五：焦深骤降 64%、超薄 MOR/干法胶与刻蚀一体化协同
由瑞利第二公式 $\mathrm{DOF} \propto \lambda/\mathrm{NA}^2$，将数值孔径从 $0.33$ 提高至 $0.55$，会在释放分辨率的同时让**光学焦深瞬间暴跌 $1 - (0.33/0.55)^2 = \mathbf{64\%}$**（三星与 imec 在图 13 关联的 2024 报告中亦重点标出了这根 64% 的焦深悬崖）。[[13]](#ref-rayleigh-post) [[22]](#ref-samsung-euvl24) 极浅焦深叠加上显影液表面张力引起的细线毛细倒塌极限（高宽比 $AR \le 2.0\text{–}2.5$），迫使 High-NA 光刻胶减薄至 **15 nm 左右**。

在 DUV 时代，光刻胶足够厚（80–150 nm），光刻与刻蚀可以相对独立优化；而在 High-NA 时代，15 nm 超薄胶不仅要扛住光子散粒噪声（倒逼高吸收 **MOR / Dry Resist**），还必须与下层旋涂碳/超薄硬掩模以及下游**原子层刻蚀（ALE）/ 直接金属刻蚀（DME）**作为单一耦合系统来联合优化——甚至包括 CMP 全局平坦度（晶圆表面几纳米的高低起伏就可能直接把图形甩出 High-NA 焦深窗口，这反过来要求 EDA 对芯片全版图金属密度均匀性施加更严格的 Dummy Fill 约束）！[[25]](#ref-lam-euvl24)

#### 新要求六：混合机群经济学（Hybrid Fab DTCO）与曲线 ILT 常态化
最后需要强调一个极其现实的晶圆厂视角：**即便在 2028–2030 年，也不存在“全芯片每一层都用 High-NA EUV”的晶圆厂**。一台 EXE:5200B 售价高达 3.5–4.0 亿美元、耗电超兆瓦级，且半视场扫描吞吐（~175 wph）低于 0.33 NA EUV（220 wph）和 193i DUV（>280 wph）。真实产线的 DTCO 必须做精细的**分层光刻分配（Layer-by-Layer Litho Assignment）**：
* **最激进的 2–5 层关键底层（如 M0/M2 16–18 nm 金属、紧节距通孔/栅切断）**：按成本/EPE 收益择优配置 0.55 NA High-NA 单曝或 0.33 NA EUV 双曝 + 曲线 ILT；
* **中层关键互连与接触层**：主力使用 0.33 NA EUV 单曝；
* **上层中粗金属、全局供电、背面粗金属与常规注入层**：全部交给高产能、低折旧的 **193i / KrF / i-line DUV** 机群。

<figure class="technical-figure" id="fig-asml-nils-roadmap">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/asml_euv_contrast_roadmap.png" target="_blank" rel="noopener" aria-label="查看图 12：ASML 公开的 EUV 对比度（NILS）演进路线图（36nm 至 10nm 金属节距）原图"><img src="/assets/images/references/dtco-2026/asml_euv_contrast_roadmap.png" alt="ASML EUV 对比度 NILS 随金属节距从 36 nm 缩至 10 nm 的路线图，依次接入标准 Ta 掩模、Low-n 吸收层、EXE:5x00 0.55 NA、10% 低填充灵活照明与 0.75 NA Hyper-NA，并对比 CAR 63 mJ/cm2 与 MOR 35-45 mJ/cm2" width="2400" height="1350" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 12．ASML 公开的 EUV 图像对比度（NILS）全栈接力路线图（金属节距 36 nm $\to$ 10 nm）：清晰量化了单独依赖任何一项技术都会在 NILS 跌破 2.0 之前耗尽工艺窗口，唯有通过 **标准 Ta 掩模（蓝）$\to$ Low-n 相移吸收层（绿）$\to$ 0.55 NA High-NA（紫）$\to$ 10% 低光瞳填充灵活照明（深灰虚线）$\to$ 0.75 NA Hyper-NA（浅灰虚线）** 叠加 **CAR（$63\text{ mJ/cm}^2$）向 MOR（$35\text{–}45\text{ mJ/cm}^2$）** 的材料跃迁，才能把微缩护送至 2035 年。原图出自 ASML（Jan van Schoot 等）2024 EUVL Workshop 公开主题演讲（标记 Public）第 30 页。© ASML（[原演讲 PDF](https://euvlitho.com/2024/P3.pdf)）。[[8]](#ref-asml-euvl24)</figcaption>
</figure>

<figure class="technical-figure" id="fig-samsung-absorber">
  <div class="figure-image"><a href="/assets/images/references/dtco-2026/samsung_highna_absorber_nk_m3d.png" target="_blank" rel="noopener" aria-label="查看图 13：Samsung 公开的 High-NA EUV 低 n / 高 k 吸收层 n-k 材料映射与 M3D 联合仿真图原图"><img src="/assets/images/references/dtco-2026/samsung_highna_absorber_nk_m3d.png" alt="三星半导体研发中心展示的 High-NA EUV 吸收层 n-k 折射率与消光系数材料图谱，以及厚度优化反射率相位曲线、NILS 与最佳焦面漂移（BF Shift）仿真图" width="2400" height="1350" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 13．材料物理直通计算光刻：三星半导体研发中心公开的 High-NA EUV 新型吸收层协同优化方法——在折射率 $n$ 与消光系数 $k$ 平面筛选 Ru、Rh、Pt、Ir、Sn 等候选材料，通过第一步光学厚度仿真（反射率与相移角）与第二步光刻仿真（NILS 图谱与最佳焦面漂移 BF Map），定量揭示 **低 $n$ 抬高对比度 NILS、高 $k$ 抑制 M3D 最佳焦面漂移** 的双向权衡规律。原图出自 Samsung（In-Yong Kang 等）2024 EUVL Workshop 公开报告第 9 页。© Samsung Electronics（[原演讲 PDF](https://euvlitho.com/2024/P1.pdf)）。[[22]](#ref-samsung-euvl24)</figcaption>
</figure>

### 4.3 DUV vs. 0.33 NA EUV vs. 0.55 NA High-NA EUV 的 DTCO 全维速查表

| 对比维度 | DUV 193i 多重曝光（SADP / SAQP） | 0.33 NA Low-NA EUV（NXE） | 0.55 NA High-NA EUV（EXE） |
| :--- | :--- | :--- | :--- |
| **物理分辨率边界** | 单曝 ~39 nm HP；SAQP 工程止步 ~10.5 nm HP | 单曝 ~13.5 nm HP；双曝 ~8.5–9.0 nm HP | 单曝 **8.0 nm HP（16 nm Pitch）** |
| **主导失效机制** | **确定性误差主导**：多曝套刻叠加、Pitch Walking、Cut 掩模 EPE 爆炸 | **概率性随机缺陷主导**：91.84 eV 少光子散粒噪声、微桥连/断线/漏孔、LCDU | **随机缺陷 + 极浅焦深（DOF 降 64%）+ 半视场拼接误差** |
| **掩模物理与 M3D** | 透射式石英 + 铬（近似 2D 薄掩模，无几何阴影） | 反射式 Mo/Si + 60 nm Ta（$6^\circ$ 斜入射显著 M3D 阴影与 H–V 偏置） | 反射式 + **变形 $4\times/8\times$** + **Low-n / High-k 薄吸收层**压制 M3D |
| **版图与布线自由度** | 刚性 **1D 单向网格**，严禁任意 2D 拐弯，需解复杂多色着色冲突 | 单曝重获 **2D 双向布线** 与紧 Tip-to-Tip；双曝时部分退回 1D | 一步消除 0.33 NA 多曝套刻网，恢复紧节距单曝灵活性，但引入 **X/Y 放大率不对称** |
| **EDA 布局与签核新要求** | 着色感知 P&R、Cut 掩模合法化、严格 Forbidden Pitch DRC | **随机敏感度感知 DRC**、最小通孔面积/冗余双孔、曲线 ILT/SMO | **Block-and-Route 拼接感知 Floorplan**、拼接区 OPC 补偿（SZC）、严苛 CMP 密度均匀性 |
| **光刻胶与刻蚀协同** | 厚胶（80–150 nm），光刻与刻蚀耦合度相对宽松 | 中薄 CAR / 早期 MOR（20–30 nm），开始受 RLS 铁三角钳制 | **超薄 15 nm MOR / 干法胶**，必须与硬掩模及 ALE/DME 刻蚀强耦合共设计 |
| **典型晶圆厂定位** | 中上层金属、常规注入层、成熟节点（及 Micron 1β 为止极限 DRAM） | N3/N2/A16/A14 主力关键层、1α–1γ DRAM | Intel 14A / SK hynix 次世代 DRAM 先行导入，瞄准最密 16–20 nm 底层金属与通孔 |

---

## 五、当前发展趋势与未来演进：从 DTCO 迈向 AI 驱动的 STCO 与 CMOS 2.0

站在 2026 年底眺望未来十年，DTCO 正在沿着四条不可逆的趋势线发生深刻质变：

1. **边界上移：从 DTCO 到 STCO 与 CMOS 2.0**
   单靠把标准单元压到 3T（CFET）和把金属节距推到 12 nm（Hyper-NA），已经接近原子晶格与二次电子散射的终极墙。正如 imec 在 CMOS 2.0 中所揭示的，未来十年的核心竞争力在于 **STCO（System-Technology Co-Optimization）**：打破“整颗 SoC 只能使用同一套通用 FEOL/BEOL 工艺”的百年假设，利用 **400 nm 级亚微米混合键合**与**晶圆双面加工**，把计算密集型高速逻辑、高密度低漏电逻辑、超高密度片上缓存（SRAM / 3D DRAM）以及宽节距低阻全局互联网络（NoC）解耦到不同的三维叠层中，让**系统架构师、芯片设计团队与晶圆厂工艺集成团队在同一张三维蓝图上联合优化**。[[3]](#ref-imec-cmos20)
2. **目标函数扩容：从 PPAC 升级为 PPACT / PPACE（热墙与能效墙成为一票否决项）**
   在 AI 算力芯片单封装热设计功耗冲破 1000–2000 W、叠加背面供电晶圆减薄与 3D 堆叠的双重冲击下，**热学（Thermal）**已经从芯片封测阶段的“善后问题”前置为节点 Pathfinding 阶段的一票否决约束。自热效应（SHE）如何影响堆叠 CFET 顶层/底层沟道迁移率、背面供电热路径如何与微流道散热协同，正全面融入现代 DTCO 签核闭环（PPAC $\to$ PPACT）。[[3]](#ref-imec-cmos20) [[19]](#ref-intel-powervia)
3. **方法论加速：AI / 代理模型与 GPU 算力重构 DTCO 迭代速度**
   面对 CFET + BSPDN + High-NA + 3D 混合键合构成的超高维组合爆炸空间，传统纯物理仿真（一次三维 TCAD 需数小时、一次全芯片严密 M3D + 曲线 ILT 需数万 CPU 核小时）已无法支撑大范围探索。当前学术界与 EDA 巨头（Synopsys、Cadence、Siemens）及 NVIDIA 正全面推进三类加速引擎：
   * **物理信息图神经网络（GNN）与神经 TCAD 代理模型**：将器件与寄生预测提速 2–3 个数量级，实现秒级电学评估；[[7]](#ref-ml-dtco)
   * **SMT / 强化学习驱动的标准单元自动合成**：如 PROBE3.0 及其后继框架，自动探索数万种 CFET 轨高与布线拓扑组合；[[6]](#ref-probe30)
   * **GPU 加速计算光刻与 AI 随机热点预测**：将曲线 ILT、M3D 严密仿真与随机缺陷概率评估提速数十倍，让光刻制造性验证真正能够前移到标准单元与早期 PDK 寻优循环之中。[[13]](#ref-rayleigh-post) [[14]](#ref-curvilinear-post)
4. **组织形态演进：晶圆厂与头部系统大厂（Hyperscalers）的深度绑定**
   早期 DTCO 主要是晶圆厂内部工艺团队与库团队的闭门协作；而到了 STCO 时代，真正懂 AI 大模型访存特征、Chiplet 互联拓扑和散热边界的，往往是头部芯片与云计算系统厂商。因此，顶级晶圆厂（TSMC Open Innovation Platform、Intel Foundry Accelerator、Samsung SAFE）与 EDA/设备商、系统大厂之间，正在通过早期预测性 vPDK 与联合 Pathfinding 形成前所未有的“**深度技术共同体**”。

---

## 六、结语

回望过去二十年，DTCO 的诞生原本是半导体工业在 193 nm 光刻波长停滞后的一场“被迫自救”；但今天再看，它早已超越了应急补丁的范畴，进化成人类微纳工程史上最精密的跨学科协同范式。

从 14 nm 的 1D 规则网格，到 7 nm 的 SDB 与 COAG，到 3 nm/2 nm 的 FinFlex/NanoFlex、GAA 纳米片与背面供电 PowerVia/SPR，再到 High-NA EUV 的变形光学、Low-n 掩模、超薄 MOR 胶与 Block-and-Route 半视场拼接，直至迈向 CFET 与 CMOS 2.0——**芯片微缩的底层叙事已经彻底改写**：未来最先进的芯片，不再属于仅仅拥有最好晶体管或最贵光刻机的单一环节赢家，而属于能够把**凝聚态物理、极紫外波动光学、高分子材料化学、EDA 组合优化算法与三维系统架构**揉进同一个闭环里高速迭代的生态协同者。

---

## 参考文献与产业技术资料

资料按证据来源分为三类：**奠基与里程碑学术专著与论文（SPIE / IEEE）**、**EUV / High-NA 与先进光刻关键文献**，以及**头部晶圆厂、设备商与研发机构公开技术报告**。

### A. 奠基与里程碑 DTCO / STCO 学术专著与论文
1. <span id="ref-liebmann16"></span> Liebmann, L., Vaidyanathan, K. 与 Pileggi, L. *Design Technology Co-Optimization in the Era of Sub-Resolution IC Scaling*. Bellingham: SPIE Press, 2016. ISBN: 978-1-62841-912-2. [SPIE Press](https://spie.org/publications/book/2216466)
2. <span id="ref-imec-n7n5"></span> Ryckaert, J., Verkest, D., Horiguchi, N. 等 (imec). “imec N7, N5 and beyond: DTCO, STCO and EUV insertion strategy to maintain affordable scaling trend.” *Proc. SPIE* 10588, 105880N, 2018. [DOI](https://doi.org/10.1117/12.2293425)
3. <span id="ref-imec-cmos20"></span> Brunion, M., Purayil, N. K., Dell'Atti, F., Lam, S., Bilgic, R., Tahoori, M., Benini, L. 与 Ryckaert, J. (imec / ETH Zürich / KIT / Univ. of Bologna). “Invited Paper: CMOS 2.0 – Redefining the Future of Scaling.” *Proc. IEEE/ACM ICCAD 2025* (arXiv:2510.04535). [DOI](https://doi.org/10.1109/ICCAD66269.2025.11240655) · [arXiv](https://arxiv.org/abs/2510.04535)
4. <span id="ref-liebmann10"></span> Liebmann, L. 等 (IBM). “Demonstrating the benefits of template-based design-technology co-optimization.” *Proc. SPIE* 7641, Design for Manufacturability through Design-Process Integration IV, 2010. [DOI](https://doi.org/10.1117/12.848269)
5. <span id="ref-liebmann12"></span> Liebmann, L. 等 (IBM). “A designer's guide to subresolution lithography: Enabling the impossible to get to the 14-nm node.” *IEEE Solid-State Circuits Magazine* / IBM Research Technical Disclosures, 2012–2014.
6. <span id="ref-probe30"></span> Choi, S., Jung, J., Kahng, A. B., Kim, M., Park, C.-H., Pramanik, B. 与 Yoon, D. (UCSD VLSI CAD Lab). “PROBE3.0: A Systematic Framework for Design-Technology Pathfinding with Improved Design Enablement.” *IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems (TCAD)* (arXiv:2304.13215), 2023–2024. [arXiv](https://arxiv.org/abs/2304.13215)
7. <span id="ref-ml-dtco"></span> Yang, J. 等. “New-Generation Design-Technology Co-Optimization (DTCO): Machine-Learning Assisted Modeling Framework.” *IEEE Access* / arXiv:1904.11634, 2019（及 2024–2025 年基于 GNN/神经代理模型的 TCAD-DTCO 加速研究）. [arXiv](https://arxiv.org/abs/1904.11634)

### B. EUV / High-NA EUV 与计算光刻关键文献
8. <span id="ref-asml-euvl24"></span> van Schoot, J., van Kessel, L., Maas, R., Lok, S., van Ballegoij, R., van Setten, E., Graeupner, P., Kuerz, P. 等 (ASML & Carl Zeiss SMT). “The next step in Moore's Law: High NA EUV first imaging results.” *2024 EUVL Workshop & Supplier Showcase*（公开演讲 P3，含 Luc Van den hove / imec ITF 2024 逻辑路线图与 ASML NILS 对比度路线图）, June 2024. [PDF](https://euvlitho.com/2024/P3.pdf)
9. <span id="ref-vanschoot24"></span> van Schoot, J., van Ballegoij, R., Butler, H., van Setten, E., Graeupner, P. 等 (ASML & Carl Zeiss SMT). “Next step in Moore's law: high NA EUV system overview and first imaging and overlay performance.” *Journal of Micro/Nanopatterning, Materials, and Metrology (JM3)* 24(1), 011009, 2024. [DOI](https://doi.org/10.1117/1.JMM.24.1.011009)
10. <span id="ref-asml-stitch"></span> Davydova, N. 等 (ASML & imec / EDA 合作伙伴). “High-NA EUV Half-Field Stitching, Block-and-Route Floorplanning, and Stitching Zone Compensation (SZC).” *Proc. SPIE Advanced Lithography + Patterning*, 2024–2026.
11. <span id="ref-synopsys-highna"></span> Synopsys & ASML. *Full-Field Stitching-Aware High-NA EUV OPC, Curvilinear ILT, and DTCO Co-Optimization Frameworks*. SPIE Advanced Lithography + Patterning, 2025–2026. [Synopsys](https://www.synopsys.com)
12. <span id="ref-asml-holistic"></span> ASML. *Holistic Lithography & Brion Tachyon SMO / Computational Lithography Platform Overview*. [ASML 官网](https://www.asml.com/en/products/computational-lithography)
13. <span id="ref-rayleigh-post"></span> Mack, C. A. *Fundamental Principles of Optical Lithography: The Science of Microfabrication*. Wiley, 2007; 及 Gallatin, G. M. “Resist blur and line edge roughness.” *Proc. SPIE* 5754, 38–52, 2005（确立光刻瑞利成像方程与 EUV 散粒噪声 RLS 三角权衡物理口径）.
14. <span id="ref-curvilinear-post"></span> TSMC, ASML, Synopsys & NVIDIA. *GPU-Accelerated Computational Lithography (cuLitho) and Curvilinear Inverse Lithography Technology (ILT) Technical Disclosures*, SPIE Advanced Lithography, 2023–2025; 及 Micron & D2S. “Curvilinear mask metrology and multi-beam mask manufacturing.” *JM3*, 2024.

### C. 晶圆厂、设备商与研发机构官方技术报告与研讨会资料
15. <span id="ref-tsmc-dtco"></span> TSMC. *What is DTCO? An Introduction to Design-Technology Co-Optimization & TSMC Open Innovation Platform (OIP)* 技术白皮书与技术论坛披露. [TSMC 官网](https://www.tsmc.com)
16. <span id="ref-tsmc-finflex"></span> TSMC. *TSMC N3 Technology & FinFlex™ Innovation Architecture* (Symposium on VLSI Technology / TSMC Technology Symposium), 2022–2024. [TSMC 官网](https://www.tsmc.com)
17. <span id="ref-tsmc-a16-a14"></span> TSMC. *TSMC N2 (NanoFlex™), A16 (Super Power Rail™ Backside Power Delivery), and A14 (NanoFlex™ Pro) Process Roadmap Technical Disclosures* (TSMC Technology Symposium & IEEE IEDM), 2024–2026. [TSMC 官网](https://www.tsmc.com)
18. <span id="ref-intel-18a"></span> Intel Foundry. *Intel 18A (RibbonFET + PowerVia), Intel 18A-P, and Intel 14A (RibbonFET 2 + PowerDirect + Turbo Cells) Process Technology Briefings* (IEEE VLSI Symposium & Intel Foundry Direct Connect), 2024–2026. [Intel Newsroom](https://newsroom.intel.com)
19. <span id="ref-intel-powervia"></span> Intel Components Research / Logic Technology Development. *PowerVia Backside Power Delivery Silicon Validation, Thermal and IR-Droop Characteristics on Intel 18A* (IEEE Symposium on VLSI Technology and Circuits / IEDM), 2023–2025.
20. <span id="ref-intel-euvl24"></span> Carson, S. (Intel Foundry). “High-NA EUV: an update on introduction.” *2024 EUVL Workshop & Supplier Showcase*（公开演讲 P4，含 High-NA EPE 对比、半视场拼接与 Intel D1X EXE:5000 首批晶圆 SEM 实拍）, June 2024. [PDF](https://euvlitho.com/2024/P4.pdf)
21. <span id="ref-foundry-2025"></span> IEEE IEDM & Symposium on VLSI Technology 2024–2026 Foundry Comparisons: *TSMC N2/A16/A14, Intel 18A/14A, and Samsung SF2/SF2P MBCFET & Hyper Cells DTCO Divergence*.
22. <span id="ref-samsung-euvl24"></span> Kang, I.-Y., Bae, S., Park, S., Song, H. 与 Choi, J. (Mask Development Team, Semiconductor R&D Center, Samsung Electronics). “New development of EUV materials and MI solutions for High NA mask.” *2024 EUVL Workshop & Supplier Showcase*（公开演讲 P1）, June 2024. [PDF](https://euvlitho.com/2024/P1.pdf)
23. <span id="ref-imec-roadmap"></span> imec. *Logic Scaling Roadmap (Nanosheet, Forksheet, Monolithic & Sequential CFET), Backside Power Delivery (BSPDN / Direct Backside Contact / Backside NoC), and High-NA / Hyper-NA EUV Patterning*. [imec 官网](https://www.imec-int.com)
24. <span id="ref-synopsys-dtco"></span> Synopsys & Lam Research. *Virtual Fabrication (SEMulator3D / Process Explorer), Sentaurus TCAD, Compact Modeling, and Automated vPDK DTCO Flow Technical Documentation*. [Synopsys DTCO](https://www.synopsys.com/solutions/design-technology-co-optimization.html)
25. <span id="ref-lam-euvl24"></span> De Silva, A. 等 (Lam Research). “Dry Resist Patterning Readiness Towards High NA EUV Lithography.” *2024 EUVL Workshop & Supplier Showcase*（公开演讲 P51）, June 2024. [PDF](https://euvlitho.com/2024/P51.pdf)
