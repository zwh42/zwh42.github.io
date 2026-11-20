---
layout: post
read_time: true
show_date: true
title: "Nominal 条件下 CD 对了，为什么 common process window 还是很小？"
date: 2026-11-20 22:36:21 +0800
author: 端点星日志
description: "从 diffraction orders 的 defocus phase 推导 CD 对 focus 和 dose 的响应，再用可复算的 Bossung curves、focus–exposure matrix 和 High-NA EUV wafer 数据解释 common process window。"
categories: [计算光刻]
tags: [计算光刻, OPC, Bossung, Process Window, High-NA EUV]
toc: true
mathjax: true
---

在同一个 nominal focus 和 dose 下，一条 dense line 和一条 isolated line 都可以被 OPC 修到 target CD。把 wafer 稍微移出焦面，再把 dose 降一点，先失守的可能是 isolated line。换到高 dose 一侧，限制条件又可能来自 dense line。两条线在 nominal point 给出的答案几乎一样，能接受的 focus–dose 组合却不同。

原因在图形的衍射里。**CD 命中只约束了轮廓经过哪里。轮廓在 focus 和 dose 改变时往哪里走、走多快，由边缘的强度斜率和参与成像的 diffraction orders 共同决定。** 对一层需要同时打印的图形，common process window 取的是所有合格条件的交集。

## Defocus 怎样改变边缘

把 wafer 上的场拆成横向空间频率为 $$\nu$$ 的平面波。这里先用一维标量模型，$$\lambda$$ 是空气中的波长，$$z$$ 是沿传播方向的位移。横向频率为 $$\nu$$ 的分量在光轴方向走过 $$z$$ 时，会积累相位 $$k_z z$$，其中 $$k_z=2\pi\sqrt{\lambda^{-2}-\nu^2}$$。去掉所有分量共有的相位 $$2\pi z/\lambda$$，在 paraxial approximation 下得到

$$
\exp\!\left\{i z\left(k_z-\frac{2\pi}{\lambda}\right)\right\}
\simeq \exp(-i\pi\lambda z\nu^2).
$$

令 $$f=z/(\lambda/\mathrm{NA}^2)$$ 为归一化 defocus，$$u=\nu/(\mathrm{NA}/\lambda)$$ 为归一化频率。相位因子就是 $$\exp(-i\pi f u^2)$$。$$\lambda/\mathrm{NA}^2$$ 是从传播相位得到的轴向尺度。实际 DOF 还取决于 source、mask、resist 和验收规格。高 NA 条件下，定量模型还需要处理非近轴传播、偏振及 mask 3D response。[[1]](#ref-1)

对于 pitch 为 $$p$$ 的线栅，$$p$$ 和 wafer 横坐标 $$x$$ 都以 $$\lambda/\mathrm{NA}$$ 为单位。第 $$n$$ 个 diffraction order 的频率是 $$u_n=n/p$$。一个归一化 source point $$s$$ 把它移到 pupil 上的 $$u_n+s$$。在理想 slit pupil 中，只有 $$\lvert u_n+s\rvert\le 1$$ 的级次进入投影系统。设 $$a_n$$ 是 mask 的复振幅 Fourier coefficient。忽略每个 source point 共同的横向载波，aerial image 可写成

$$
\begin{aligned}
U_s(x,f) &=
\sum_{|u_n+s|\le 1}
a_n e^{\,i2\pi u_n x}
e^{-i\pi f(u_n+s)^2},\\
I(x,f) &= \int S(s)\,|U_s(x,f)|^2\,\mathrm ds.
\end{aligned}
$$

同一 source point 下先把电场相加，再取模平方。彼此非相干的 source points 以强度相加，$$S(s)$$ 是积分为 1 的相对权重。将模平方展开，一对级次 $$j,k$$ 的干涉项带着相位差

$$
\Delta\phi_{jk}=\pi f\big[(u_j+s)^2-(u_k+s)^2\big].
$$

如果只有两束光，且它们正好落在 pupil 上距轴相同的位置，defocus 给两束光加的是同一个相位，干涉条纹在这个近似下可以保持不变。换一个 pitch，进入 pupil 的级次、级次的间隔和振幅都可能改变。换一个 source point，同一对级次在 pupil 上的相对位置也会变。由此，即使两类图形有相同的 target CD，也可以有不同的 through-focus response。[[1]](#ref-1)

接下来把强度换成边缘位置。令 $$d=D/D_0$$，其中 $$D_0$$ 是整个比较共用的 reference dose。把 open-field intensity 归一化为 1，在固定 threshold 模型下，$$x_e$$ 是满足 $$d I(x_e,f)=T$$ 的边缘，$$T$$ 是无量纲 threshold。在边缘可追踪且 $$\partial_x I\ne 0$$ 时，对这条等值线做局部微分

$$
\delta x_e=
-\frac{\partial_f I}{\partial_x I}\,\delta f
-\frac{1}{\partial_x\ln I}\,\delta\ln d .
$$

第一项看 defocus 把边缘附近的强度改变多少，第二项看 dose 如何改变所需的等值线高度。边缘越平，同样的强度扰动需要移动越远才能回到 threshold。若两侧边缘对称，右侧强度向外递减，以 target CD $$L$$ 定义 $$\mathrm{NILS}=L\lvert\partial_x\ln I\rvert$$，则 $$\partial CD/\partial\ln d=2L/\mathrm{NILS}$$。这个导数描述一个工艺点附近的 dose sensitivity。要看远一点的 focus 还剩多少余量，需要重新计算该位置的 aerial image。

在下面的实振幅、对称成像模型里，$$I(x,f)=I(x,-f)$$。所以 $$f=0$$ 处的一阶 focus sensitivity 为零；两条线仍可有不同的 Bossung 曲率。此时边缘的二阶响应为 $$\partial^2 x_e/\partial f^2=-\partial^2_f I/\partial_x I$$。到真实 wafer 上，mask 也可能引入随 pitch、方向和入射角变化的 diffraction phase，Bossung 曲线就可以出现不对称或 best focus 偏移。[[1]](#ref-1) [[5]](#ref-5)

## 从 Bossung curves 到 common process window

把一组相同的图形放在不同 focus 和 dose 下成像，就得到 focus–exposure matrix（FEM）。固定 dose，看 CD 随 focus 怎么变，是一条 Bossung curve。对每个 focus，找出 CD 仍在规格内的 dose，则得到 focus–dose 平面上的合格区域。Bossung 的 projection-printing 方法和 Mack 的教材提供了这套分析的经典背景。[[1]](#ref-1) [[2]](#ref-2)

在本文的一维算例里，可以从边缘强度直接求出两条 dose boundary。令 $$C_-$$、$$C_+$$ 为 CD 规格的下限和上限，$$i$$ 为图形索引。如果每半个周期只有一个有效的亮区边缘，且外移方向的强度在规格附近单调下降，那么

$$
\begin{aligned}
d_i^-(f) &= \frac{T}{I_i(C_-/2,f)},\\
d_i^+(f) &= \frac{T}{I_i(C_+/2,f)}.
\end{aligned}
$$

低于 $$d_i^-$$，亮区偏窄；高于 $$d_i^+$$，亮区偏宽。这种从两个 gauge 直接求边界的办法依赖于单一 contour 和单调性的假设。出现额外轮廓、断线或桥连时，就需要单独判断图形是否合格。

同一曝光条件必须服务于所有图形，因此 common process window 的 dose 下边界取所有下界中的最大值，上边界取所有上界中的最小值。

$$
d_{\mathrm{low}}(f)=\max_i d_i^-(f), \qquad
d_{\mathrm{high}}(f)=\min_i d_i^+(f).
$$

如果 $$d_{\mathrm{low}}>d_{\mathrm{high}}$$，这个 focus 下没有共同可用的 dose。即使还有交集，dose 的操作区间也可能已经离开设定值。比如窗口整个移到高 dose 一侧，面积还在，但以 $$D_0$$ 为中心的 dose margin 会先耗尽。图形增多时，可以在窗口边界标出是哪一个 gauge 在限制某一段；上、下边界可以各由不同图形决定。

工程上常见的读法是给定 exposure latitude（EL），再报告在该 EL 下的 depth of focus（DOF）。本文把 centered 6% EL 定义为 $$d\in[0.97,1.03]$$ 的全宽，DOF 是围绕 $$f=0$$ 且整个 dose band 都合格的 focus 全宽。实际报告还可选择移动操作中心，或按设备 focus 和 dose 的误差模型用 ellipse 等方式度量。比较两个窗口时，中心、EL 的定义、规格和量测平面都要对齐。[[1]](#ref-1) [[3]](#ref-3)

## 两条命中同一 CD 的线怎样失守

用两个一维周期图形做比较。Dense line 的 pitch 为 1.20，isolated-line proxy 的 pitch 为 6.00。后者用大 pitch 周期阵列近似孤立线。两者的 target CD 都是 0.52，规格是 ±5%，即 0.494–0.546。所有横向尺寸都用 $$\lambda/\mathrm{NA}$$ 表示。照明是 $$s\in[-0.65,0.65]$$ 上均匀的 slit source，mask 是 0/1 thin mask，threshold 为 0.25。每种图形仅允许调整 mask line width。

**Nominal-only fit** 在 $$f=0,d=1$$ 调两个 mask width，使各自的 contour 尽量经过 target edge。所得 wafer CD 为 0.52011 和 0.51997。把 focus 推到 $$+0.40$$，仍用原来的 dose，两条曲线都发生变化，isolated-line proxy 的 threshold 交点向内移动得更多。

<figure class="technical-figure" id="fig-aerial">
  <div class="figure-image"><a href="/assets/images/common-process-window/aerial-image.png" target="_blank" rel="noopener"><img src="/assets/images/common-process-window/aerial-image.png" alt="Dense line 和 isolated-line proxy 在零 defocus、正 defocus 下的 aerial image 和 threshold 交点" width="1296" height="1197" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 1　Nominal-only masks 在 $$f=0$$ 和 $$f=+0.40$$ 下的 aerial image。水平点线是 $$d=1$$ 时的 threshold，竖直点线为 target edges。两幅图使用同一个 open-field intensity 基准。端点星日志根据[计算脚本](/assets/images/common-process-window/simulate.py)绘制，图表以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。</figcaption>
</figure>

把各个 dose 的 CD 都画出来，便能看见 nominal point 之外的变化。Dose 从 $$D_0$$ 降到 $$0.95D_0$$ 时，两类图形在远离 $$f=0$$ 后更早低于 CD 下限。反过来，提高 dose 可以在 defocus 处把 CD 拉回来，但在零 defocus 附近也可能用掉高 dose 一侧的余量。

<figure class="technical-figure" id="fig-bossung">
  <div class="figure-image"><a href="/assets/images/common-process-window/bossung.png" target="_blank" rel="noopener"><img src="/assets/images/common-process-window/bossung.png" alt="三个 dose 下两类图形的 Bossung curves，灰色 CD 规格带标出过宽和过窄的边界" width="1296" height="1197" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 2　Nominal-only masks 的 Bossung curves。纵轴按同一个 target CD 归一化，浅色带为 ±5% CD spec。端点星日志根据[计算脚本](/assets/images/common-process-window/simulate.py)绘制，图表以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。</figcaption>
</figure>

回到二维窗口更容易看出谁先失守。Nominal-only fit 在 $$f=0$$ 的低 dose 边界由 dense line 决定。走到 $$f=+0.45$$，dense line 的合格 dose 为 $$[0.969,1.103]D_0$$，isolated-line proxy 则为 $$[0.992,1.157]D_0$$。这时 **$$0.98D_0$$ 能印出合格的 dense line，却印不出合格的 isolated-line proxy**。交集的下边界已经由后者接管，上边界仍由 dense line 决定。

再做一次 **through-process fit**。保持照明、target、threshold 和 reference dose 一致，选 mask width，使五个 focus cuts（0、±0.16、±0.32）共同通过的、以 $$D_0$$ 为中心的 dose band 尽可能宽。两个 fit 都从 0.3400 到 0.5700、步长 0.0005 的同一组候选 mask width 中取值。选好后，用 $$f=-0.65$$ 到 $$+0.65$$ 的 261 个 focus 点、$$d=0.80$$ 到 $$1.20$$ 的 81 个 dose 点检查。

<figure class="technical-figure" id="fig-windows">
  <div class="figure-image"><a href="/assets/images/common-process-window/process-window.png" target="_blank" rel="noopener"><img src="/assets/images/common-process-window/process-window.png" alt="Nominal-only 和 through-process 两组 focus–dose 窗口，标出每类图形的边界、共同区域和 6% EL 矩形" width="1296" height="1305" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 3　蓝色实线和棕色虚线分别勾勒两类图形的合格区域，绿色为交集，白点为固定的 nominal point。黑色点线框表示 centered 6% EL 下的可用 DOF。曲线由 threshold 边界公式得到，[FEM 数据](/assets/images/common-process-window/focus-exposure-matrix.csv)覆盖 $$d=0.80$$ 至 $$1.20$$。端点星日志根据[计算脚本](/assets/images/common-process-window/simulate.py)绘制，图表以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。</figcaption>
</figure>

表中 A 为 nominal-only fit，B 为 through-process fit。

| 同一套 CD 规格与参考条件 | A | B |
|---|---:|---:|
| Dense line 的 nominal CD error（%） | <span style="white-space: nowrap">+0.02</span> | <span style="white-space: nowrap">+0.98</span> |
| Isolated-line proxy 的 nominal CD error（%） | <span style="white-space: nowrap">−0.01</span> | <span style="white-space: nowrap">+1.41</span> |
| 零 defocus 时的 centered EL（%） | <span style="white-space: nowrap">14.86</span> | <span style="white-space: nowrap">13.56</span> |
| 覆盖 $$f=\pm 0.32$$ 时的 centered EL（%） | <span style="white-space: nowrap">9.47</span> | <span style="white-space: nowrap">13.18</span> |
| Centered 6% EL 下的 DOF，单位 $$\lambda/\mathrm{NA}^2$$ | <span style="white-space: nowrap">0.767</span> | <span style="white-space: nowrap">0.922</span> |
| 扫描范围内的 common window 面积，归一化 | <span style="white-space: nowrap">0.163</span> | <span style="white-space: nowrap">0.167</span> |

第二个 fit 允许两条线在 nominal point 略微偏宽，以换取偏离焦面后的低 dose 余量。表里的变化也有代价。零 defocus 时的 centered EL 缩小，共同区域的扫描内面积只增加约 2.7%，而固定 6% EL 下的 centered DOF 增加约 20%。如果 scanner 的主要限制来自 focus drift，最后这项改善比面积更贴近实际操作条件。

这是一组归一化的教学计算。程序用矩形 mask 的精确 Fourier coefficients 和均匀 slit source 的级次对积分，再用独立的 Abbe source-point quadrature 核对强度。将 contour 网格加密一倍，扫点 CD 的最大变化约为 $$2.7\times10^{-6}\lambda/\mathrm{NA}$$；从 contour 得到的合格判断和两条 dose boundary 在 FEM 采样点上一致。模型保持一维、对称与 deterministic，数据适用于比较两种 fit。二维 line end、resist profile、etch 和 stochastic defects 需要额外的模型与量测。[计算脚本](/assets/images/common-process-window/simulate.py) · [FEM 数据](/assets/images/common-process-window/focus-exposure-matrix.csv) · [参数与结果](/assets/images/common-process-window/results.json)

## Wafer 上的窗口由什么限制

### 同一组 pitch，换 source 后交集会变

Libeert 等人在 2026 年的 SPIE 期刊论文中，用 0.55 NA EXE:5000 比较不同照明下的 P20、P40、P60 horizontal line/space。对 Fig. 5 的比较，他们保持 target CD 一致，并调整 mask bias 来改善各 pitch 的重叠。作者报告，在 **10% EL** 下，small dipole 的 overlapping DOF 为 **32 nm**，telecentric pencil 为 **52 nm**，利用 central obscuration 的 CO dipole 为 **60 nm**。从 small dipole 换到 telecentric pencil 时，P40 自身的 EL 却从 29% 降到 18%。单个 pitch 的 EL 和三个 pitch 在指定 EL 下的共同 DOF，确实可以向不同方向变化。[[4]](#ref-4)

这个例子还能从级次的位置读回去。High-NA projection pupil 有 central obscuration。Libeert 等人在特定 source 位置利用它挡掉 0th order，并让较大 pitch 的 $$-1$$ 和 $$+1$$ orders 进入 pupil，叠加到常规 dipole 的图像上。收益取决于 pitch 和 source 位置，进入 obscuration 而无法对成像作有效贡献的光也会带来 throughput 代价。论文另外用 hammerhead 改变 line end 的衍射，在 tip-to-tip（T2T）结构上检查 CD 和 local CD uniformity（LCDU）。这些是线栅的 centered CD 所没有覆盖的自由度。[[4]](#ref-4)

### Mask 3D phase 会把 best focus 错开

对反射式 EUV mask，absorber 的折射率、厚度和斜入射会改变各级次的复振幅。把实数 $$a_n$$ 改成随 pitch 和 source point 变化的复数以后，projection defocus 补偿的是一组原本就不同的相位差。一个 pitch 所需的补偿可以和另一个 pitch 不同，因而它们的可用 focus 区间会错开。

Lee 等人在 SPIE 2026 中把 sub-resolution grating（SRG）加入 low-n mask，实际制造 mask，并在 High-NA scanner 上曝光。他们检查了 pitch 20–200 nm 的 vertical line/space 及 horizontal two-bar structures。公开摘要报告了 through-pitch best focus variation、contrast loss 和 Bossung tilt 的改善，方向与仿真一致。这里的物理重点是，SRG 改变了进入成像的场及背景强度。对准不同图形的 best focus，和在同一个 nominal focus 上给每条线做 mask bias，是两种不同的控制手段。[[5]](#ref-5)

算法也可以把交集直接放进目标。He 等人在 DAC 2026 的 CPW-SMO 中，给多个 layout clips 一起求一套 shared source 和各自的 mask，用仿真评估每个 focus–dose 条件能否同时满足这些图形的规格。这个 benchmark 把评价单位从单个 clip 扩大到整组图形，对应的正是 common process window 要回答的问题。[[6]](#ref-6)

### 量测对象和失效判据也会移动窗口

实际 FEM 要先规定量什么。下面的 top-down SEM 来自 Pak 等人的 pillar 研究，用于说明 CD 与 LCDU 的量测对象。同一篇工作在 NXE:3400 上比较了两套照明，在同为 42 nm pitch、21 nm target CD 的 EUV pillar 测试中，作者报告的 DOF 分别约为 115 nm 和 154 nm，均取 10% EL。原论文的 Fig. 14 和 Fig. 15 给出了这两组 FEM 窗口。[[7]](#ref-7)

<figure class="technical-figure" id="fig-pillar-sem">
  <div class="figure-image"><a href="/assets/images/references/common-process-window/pak-fig4-sem.jpeg" target="_blank" rel="noopener"><img src="/assets/images/references/common-process-window/pak-fig4-sem.jpeg" alt="Pak 等人发表的 top-down SEM 原图，可见阵列中的 MTJ pillar 测试图形" width="833" height="776" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 4　用于说明 LCDU 量测的 pillar array top-down SEM。M. Pak、W. Zanders、P. Wong、S. Halder，<i>Micro and Nano Engineering</i> 10, 100082（2021），[原文 Fig. 4，第 3 页](https://imec-publications.be/bitstream/handle/20.500.12860/38975/1-s2.0-S2590007221000034-main.pdf?isAllowed=y&amp;sequence=1#page=3)，[DOI: 10.1016/j.mne.2021.100082](https://doi.org/10.1016/j.mne.2021.100082)。原文 Fig. 4 未标识对应 PR、illumination 或 pitch。图像对象从原 PDF 提取，原样保留。[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。</figcaption>
</figure>

对 line end、contact 或 via，几个 CD gauge 合格时，局部仍可能有断线、桥连或未开孔。侧向移动甚至可以保持 CD 一致，同时把两侧的 edge placement 都移离 target。验收因此可以同时包含 CD、edge placement error（EPE）、图形连通性和 defectivity。量测平面也要写清楚。Libeert 等人的 Fig. 6 在相同 P20 L/S 条件下，分别用零断线、零桥连检查 after-development inspection（ADI）与 after-etch inspection（AEI），得到 49 和 82 个通过的 die，AEI 的合格区还向较高 dose 偏移。作者用 resist profile 仿真解释为什么 etch 可能清除顶部桥连，同时让部分底部过窄的线断开。这个观察属于该 mask、resist 与 etch 条件。[[4]](#ref-4)

再往下，几何窗口描述的是一组规格的合格区域；wafer 上还要面对计量不确定性、focus–dose 漂移和单个图形的随机失效。Mack 等人的 probabilistic process window 将 dose/focus 波动和计量不确定性引入 in-spec fraction 的估计。2026 年 10 月刊出的 SPIE 会议论文中，Latypov 等人进一步以 ADI SEM 量化 stochastic failure probability，用于验证 stochastic OPC 的修正效果。这类失效判据需要自己的 sample count、量测方法和统计置信度。[[3]](#ref-3) [[8]](#ref-8)

看一张 common process window，先看 **哪个图形、哪条规格、在什么量测平面限制了边界**。如果中间是 dense line 在限制，远一点换成 isolated line，就有理由检查 through-focus response、source 与 mask phase。如果 CD 都过了，实际失效仍集中在线端或孔间，就应把这些局部失效带入 FEM 的判定。把边界对应回具体的物理机制，才知道下一步该改 mask bias、改 source，还是重新定义需要量测的对象。

## 参考文献

1. <span id="ref-1"></span> Mack, C. A. *Inside PROLITH: A Comprehensive Guide to Optical Lithography Simulation*. FINLE Technologies, 1997。第 2 章 D 节（Defocus）及第 10 章 A 节（Focus Effects）。[作者公开 PDF](https://www.lithoguru.com/scientist/litho_papers/Inside_PROLITH.pdf)
2. <span id="ref-2"></span> Bossung, J. W. “Projection Printing Characterization.” *Developments in Semiconductor Microlithography II*, Proc. SPIE 100, 80–85, 1977。[DOI: 10.1117/12.955357](https://doi.org/10.1117/12.955357)
3. <span id="ref-3"></span> Mack, C. A., Yannuzzi, J., and Lorusso, G. F. “Probabilistic process window: a new approach to focus-exposure analysis.” *Journal of Micro/Nanopatterning, Materials, and Metrology* 22(2), 021007, 2023。[DOI: 10.1117/1.JMM.22.2.021007](https://doi.org/10.1117/1.JMM.22.2.021007)
4. <span id="ref-4"></span> Libeert, G., Franke, J.-H., Leitao, S., et al. “Depth-of-focus enhancement in high–numerical aperture EUV lithography by source and mask optimization.” *Journal of Micro/Nanopatterning, Materials, and Metrology* 25(2), 021208, 2026。[DOI: 10.1117/1.JMM.25.2.021208](https://doi.org/10.1117/1.JMM.25.2.021208) · [作者稿，Figs. 2、5、6、7、11–12](https://zenodo.org/records/21416131)
5. <span id="ref-5"></span> Lee, I., Franke, J.-H., Libeert, G., et al. “Printing verification of the improved performance of low-n mask with sub-resolution grating (SRG) in high-NA EUVL.” *Optical and EUV Nanolithography XXXIX*, Proc. SPIE 13979, 1397914, 2026。[DOI: 10.1117/12.3091543](https://doi.org/10.1117/12.3091543) · [imec 原始摘要](https://imec-publications.be/entities/publication/740fa17b-f3d4-450e-b679-22701dc0f236/full)
6. <span id="ref-6"></span> He, H., Yu, Z., Liu, J., Yu, B., Yu, J., and Geng, H. “CPW-SMO: Generating Mask Sets and Common Source for Maximum Common Process Window.” *Proceedings of the 63rd ACM/IEEE Design Automation Conference*, 2026。[DOI: 10.1145/3770743.3804123](https://doi.org/10.1145/3770743.3804123) · [作者公开 PDF](https://www.cse.cuhk.edu.hk/~byu/papers/C348-DAC2026-CPW-SMO.pdf)
7. <span id="ref-7"></span> Pak, M., Zanders, W., Wong, P., and Halder, S. “Screening of 193i and EUV lithography process options for STT-MRAM orthogonal array MTJ pillars.” *Micro and Nano Engineering* 10, 100082, 2021。[DOI: 10.1016/j.mne.2021.100082](https://doi.org/10.1016/j.mne.2021.100082) · [全文](https://imec-publications.be/bitstream/handle/20.500.12860/38975/1-s2.0-S2590007221000034-main.pdf?isAllowed=y&sequence=1)
8. <span id="ref-8"></span> Latypov, A. M., Zhang, X., Shahidi, F., et al. “Stochastic OPC reducing EUVL failure probabilities by orders of magnitude in computational and in-the-fab experimental validation: learning from the experience.” *International Conference on Extreme Ultraviolet Lithography 2026*, Proc. SPIE 14272, 23 October 2026。[DOI: 10.1117/12.3118311](https://doi.org/10.1117/12.3118311)
