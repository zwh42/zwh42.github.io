---
layout: post
read_time: true
show_date: true
title: "掩模 4 倍缩小，为什么 MEEF 反而能飙到 3 以上？"
date: 2026-11-23 23:20:00 +0800
last_modified_at: 2026-11-24
author: 端点星日志
description: "从衍射级次和轮廓微分推导 MEEF，结合论文与专利解释负 MEEF、矩阵 OPC，以及如何通过焦点—剂量—掩模偏置实验建立晶圆 CD 预算。"
categories: [计算光刻]
tags: [计算光刻, OPC, MEEF, 光学, 工艺窗口]
toc: true
mathjax: true
---

一张 $4\times$ 掩模上的线宽偏了 $4\,\mathrm{nm}$，折算到晶圆尺度就是 $1\,\mathrm{nm}$。如果该图形的 **MEEF 为 3**，晶圆线宽在标称工艺点附近就会偏约 $3\,\mathrm{nm}$。几何缩小决定了误差的输入尺度。衍射、光刻胶与轮廓提取共同决定这个输入会把晶圆边缘推多远。

同一套光源和光刻胶也可能给出很不同的结果。IBM 的 Wong 等人在 1998 年的对照中，对同为 $0.35\lambda/\mathrm{NA}$ 的线宽报告了孤立线 MEF 为 1.6、密集线为 4.3。相同剂量下，加宽某些相移掩模图形还会使其印出的暗线变窄。理解这些差异，要同时看**掩模变化在边缘引起的光强扰动**和**图像在同一处的空间斜率**。[[1]](#ref-wong98) [[2]](#ref-wong00) [[9]](#ref-resonance)

## MEEF 的分子和分母

MEEF（Mask Error Enhancement Factor，亦简称 MEF）是晶圆关键尺寸 $CD_w$ 对晶圆等效掩模尺寸 $w_m$ 的局部导数。设物理掩模 CD 为 $CD_m$，投影缩小倍率为 $R$，则 $w_m=CD_m/R$，有

$$
M = \frac{\partial CD_w}{\partial w_m}
= R\frac{\partial CD_w}{\partial CD_m}.
\tag{1}
$$

这个导数要注明 **扰动方式、测量量、工艺点**。例如，“固定焦点和剂量，同时外移该线的两条边，测显影后的线宽”。单边外移 $1\,\mathrm{nm}$ 与双边各外移 $1\,\mathrm{nm}$ 对线宽输入的定义不同。只扰动该线、同时偏置整个阵列、沿同一方向平移两边，也对应不同的灵敏度。线宽是右边缘位移减左边缘位移，线中心位移则取两者的平均。即使线宽几乎不变，两侧也可能同向移动并造成明显的位置误差。[[3]](#ref-mack) [[11]](#ref-matrix)

High-NA EUV 的非等倍率成像沿扫描方向缩小 $8\times$，垂直扫描方向缩小 $4\times$。直线 CD 按**测量宽度的方向**换算。对于斜边或曲线，先按两轴分别变换完整轮廓，再沿晶圆侧测量法向取边缘位移。比较两方向的结果时，物理掩模误差的几何缩放与成像造成的灵敏度变化应分别记录。[[7]](#ref-erdmann) [[17]](#ref-anamorphic)

### 用等值线求导

考虑关于原点对称的亮特征。在固定剂量、固定阈值模型中，右边缘 $x_e$ 满足 $I(x_e;w_m)=I_{\mathrm{th}}$，且 $CD_w=2x_e$。只要同一轮廓分支仍然存在、局部斜率非零，隐函数微分给出

$$
M = -2\,\frac{\partial I/\partial w_m}{\partial I/\partial x}\bigg|_{x_e}.
\tag{2}
$$

对一般二维轮廓，把分母改成沿测量方向的强度导数，分子改成指定掩模扰动造成的强度变化，就得到单个边缘的位移灵敏度。对称双边 CD 才有上式中的系数 2。若两边不对称，应分别求两条边的位置导数，再按测量定义组合。这个形式也适用于有可微轮廓条件的确定性光刻胶模型，只需把 $I-I_{\mathrm{th}}$ 换成该模型的轮廓函数。[[3]](#ref-mack) [[4]](#ref-schellenberg) [[11]](#ref-matrix)

归一化图像对数斜率（NILS）为 $CD_w\lvert\partial_x\ln I\rvert_{x_e}$。亮特征右边缘的 $\partial_x I<0$，所以

$$
M = \frac{2CD_w}{\mathrm{NILS}}\,
\frac{\partial\ln I}{\partial w_m}\bigg|_{x_e}.
\tag{3}
$$

同样的边缘强度扰动落到较缓的轮廓上，会造成更大的边缘位移。改光源、掩模材料或辅助图形时，分子和分母都可能变化。**NILS 升高能说明边缘变陡，能否降低 MEEF 还取决于掩模尺寸改变时注入了多少强度扰动。** 暗线用式（2）保留符号。常见情形是右边缘强度向外上升、加宽暗线使该处强度下降，得到正 MEEF。Chen 等人用理论和实验核查了这两个因素，并把线端附近的响应推广到二维。[[2]](#ref-wong00) [[3]](#ref-mack) [[24]](#ref-tensor)

### 1:1 密集线的解析特例

取无像差、均匀透过的圆形光瞳与标量二值薄掩模。下文的 $p$、$w_m$、$x$ 均以 $\lambda/\mathrm{NA}$ 为单位，其中 $p$ 是节距。对居中的周期亮缝，零级和一级的振幅系数为

$$
a_0=\frac{w_m}{p},\qquad
a_{\pm1}=\frac{\sin(\pi w_m/p)}{\pi}.
$$

固定节距、对称改变亮缝宽度。在 $w_m=p/2$ 处，$a_0'=1/p$，而 $a_{\pm1}'=\cos(\pi w_m/p)/p=0$。这里的一阶结论针对**零级和一级**，高阶系数并不都满足这个条件。

当 $p<1$ 且光源完全位于归一化光瞳内时，每个源点都能把零级送进光瞳，最多还能送进一个一级。设能收集到一级的源权重占比为 $\gamma$，则在零离焦处，按源点强度相加得到

$$
I(x)=a_0^2+\gamma a_1^2+2\gamma a_0a_1\cos(2\pi x/p).
\tag{4}
$$

对每个节距选定标称阈值，使 $w_m=p/2$ 时刚好印出 $CD_w=p/2$。之后改变该节距的掩模宽度时，阈值保持固定。此时 $x_e=p/4$，$\partial I/\partial w_m=1/p$，$\partial I/\partial x=-2\gamma/p$，因而

$$
M_{\mathrm{1:1}}=\frac{1}{\gamma}\qquad(\gamma>0).
\tag{5}
$$

节距靠近截止时，参与形成明暗调制的源点减少，零级仍由全部源点贡献。若 $\gamma=0.2$，该模型给出 $M=5$。若 $\gamma=0$，图像没有可供微分的周期轮廓。进入多级衍射区、改变占空比或改用相移掩模，均需回到式（2）计算。离焦时，对称双光束的调制系数换成 $\gamma_{\mathrm{eff}}=\int_{\Omega_2} S(\mathbf s)\cos\Delta\phi(\mathbf s)\,d\mathbf s$，其中 $\Omega_2$ 是双光束源点集合，$S$ 为归一化源强，$\Delta\phi$ 为两束相对离焦相位。若 $\gamma_{\mathrm{eff}}>0$，原阈值下的亮线分支保留，此时 $M=1/\gamma_{\mathrm{eff}}$，且 $\gamma_{\mathrm{eff}}\leq\gamma$。一般成像条件下，离焦还可能改变操作点或被量测的轮廓分支。[[4]](#ref-schellenberg) [[7]](#ref-erdmann)

<figure class="technical-figure" id="fig-pitch">
  <div class="figure-image"><a href="/assets/images/meef-first-principles/asml-meef-half-pitch-fig4.png" target="_blank" rel="noopener" aria-label="查看 ASML 专利中 MEF 随半节距变化的大图"><img src="/assets/images/meef-first-principles/asml-meef-half-pitch-fig4.png" alt="ASML 专利的两组柱形图，半节距从 100 nm 缩到 50 nm，两组 MEF 均上升" width="1535" height="986" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 1．ASML 专利中的工艺示例。在环形照明与 6% 衰减相移掩模条件下，半节距缩小时，两组 MEF 均上升。图中两组条件的 k₁ 分别为 0.31 和 0.35。式（5）采用二值掩模和 1:1 线空条件。[US7443486B2 原图 4](https://patents.google.com/patent/US7443486B2/en)裁切并旋正。[USPTO 专利图文转载说明](https://www.uspto.gov/terms-use-uspto-websites)。</figcaption>
</figure>

## 从直线到接触孔和线端

**孤立线与密集线。** 孤立图形的连续空间频谱与周期光栅的离散级次不同，单一衍射级次截止在两者上有不同影响。极窄亮缝在标量薄掩模下可近似为 $I(x)\propto w_m^2$ 乘一个与宽度无关的像形函数。只要轮廓仍存在，代入式（3）得 $M\approx 4(CD_w/w_m)/\mathrm{NILS}$。暗线的遮挡场与周围透光背景相干叠加，强度导数需单独计算。Wong 等人的对照中，衰减相移掩模虽改善了部分条件的工艺窗口，MEF 仍可能与二值掩模接近。[[1]](#ref-wong98) [[3]](#ref-mack) [[5]](#ref-mack-analytic)

**接触孔。** 设矩形亮孔的掩模尺寸为 $w_x,w_y$。测量晶圆 $x$ 向宽度时，只改变 $w_x$ 与同时改变 $w_x,w_y$ 是两组实验。后者对方孔的等量扰动得到

$$
M_{\mathrm{square},x}
= \frac{\partial CD_{w,x}}{\partial w_x}
 +\frac{\partial CD_{w,x}}{\partial w_y}.
\tag{6}
$$

在孤立小孔、薄掩模的近似下，像场振幅一阶正比于开孔面积 $w_xw_y$。方孔等量缩放时，强度近似正比于 $w_m^4$，得 $M\approx 8(CD_{w,x}/w_m)/\mathrm{NILS}_x$。倍数来自两个方向都改变了面积。实际接触孔还受节距、排列、极性及圆角影响。固定剂量一路减小开口，轮廓最终会消失，因此渐近式只描述仍能提取边缘的区间。局部 CDU 量测还需约定用 $CD_x,CD_y$ 或面积等效直径 $2\sqrt{A/\pi}$。Kim 等人在 30 nm 接触孔研究中发现，以一维 CD 代替面积定义会明显改变估出的全局 MEEF。[[5]](#ref-mack-analytic) [[7]](#ref-erdmann) [[16]](#ref-lcdu)

**线端与端到端间隙（tip-to-tip，T2T）。** 端部受自身长度、两侧宽度和对面线端共同影响。对 T2T 量测，至少分别扰动本侧线端、对面线端和线身宽度，并在同一个切线上读取间隙。晶圆间隙缩小，可能是本侧向前推、对侧向后推，或两者同时发生。若两端在工艺角下已经并接，间隙导数的工程意义也随之消失，应记为桥连失效。[[7]](#ref-erdmann) [[11]](#ref-matrix) [[18]](#ref-xu)

**胶效应。** Mack 分别讨论了光刻胶对比度和 PEB 扩散对 MEEF 的影响。对空中像做高斯卷积可演示扩散平滑，但卷积后边缘斜率和掩模扰动响应都会变，且重新打靶可能移动操作点。随文算例在圆盘照明 $\sigma=0.65$、固定阈值 0.30、目标 CD 为 $0.48\lambda/\mathrm{NA}$ 时，孤立暗线加模糊后 MEEF 约从 1.13 变为 1.12，密集亮线空从 1.34 变为 1.52，密集亮孔从 2.53 变为 2.84。末项中的 X、Y 偏导约为 1.52 和 1.02，差异来自同一孔的两个扰动方向。剂量、焦点、胶反应和显影效应需要通过晶圆数据标定。[[3]](#ref-mack) [[6]](#ref-resist) [算例与参数](#numerical-examples)

## 负 MEEF 的三个读法

判读负值前先核对极性、被扰动图形和晶圆量测对象。例如，固定节距时，把掩模亮缝宽度当输入、晶圆暗线宽度当输出，会因互补而引入负号。研究同一图形的负 MEEF 时，应始终跟踪对应的明暗轮廓。

### 同一个图形变宽，印出来却变窄

无铬相移光刻（CPL）可在薄掩模模型里实现真正的负 CD 斜率。将周期中的一段透射振幅取为 $-1$、背景取为 $+1$，则 $a_0=1-2w_m/p$、$a_1=-2\sin(\pi w_m/p)/\pi$。在双光束条件且 $w_m<p/2$ 时，中心为暗谷。初始加宽相移区可以使暗谷加深。当 $w_m$ 继续逼近 $p/2$，$a_0$ 趋近零，零级与一级的干涉调制消失。若残留均匀强度 $\gamma(2/\pi)^2$ 高于阈值，且此前已经印出了暗线，就会出现暗线收缩、最后消失的分支。跨过轮廓消失点后，MEEF 无定义。[[7]](#ref-erdmann) [[8]](#ref-cpl)

<figure class="technical-figure" id="fig-cpl">
  <div class="figure-image"><a href="/assets/images/meef-first-principles/asml-cpl-linearity-fig5.png" target="_blank" rel="noopener" aria-label="查看 ASML MaskTools 专利中无铬相移版的 CD 线性度大图"><img src="/assets/images/meef-first-principles/asml-cpl-linearity-fig5.png" alt="无铬相移专利的掩模宽度与像面 CD 曲线，多条曲线先上升、接近平坦、随后下降" width="1703" height="1156" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 2．CPL 在 300 nm 节距、Quasar 照明和 0.3 强度阈值下的像面 CD，按不同 NA 绘制。横轴为折算到 1× 的掩模宽度，局部斜率即该阈值模型下的 MEEF。多条曲线在第 2 段趋平，在第 3 段转负。[ASML MaskTools US7211815B2 原图 5](https://patents.google.com/patent/US7211815B2/en)裁切并旋正。[USPTO 专利图文转载说明](https://www.uspto.gov/terms-use-uspto-websites)。</figcaption>
</figure>

### 厚掩模透射共振会在 dose-to-size 曲线上留下痕迹

Philipsen、De Bisschop 与 Mesuda 在双层掩模的线空光栅上，通过实验与严格电磁仿真观察到传播衍射级次的局部透射损失。对固定 pitch 和固定目标晶圆 CD，打到目标所需的剂量 $D_*(w_m)$ 在共振附近局部升高，MEEF 也随掩模宽度快速变化，部分区间为负。论文比较了材料、pitch、入射角和偏振。检验这类负值时，可以在同一个焦点测两条曲线，再用链式法则交叉核对。[[9]](#ref-resonance)

$$
M=-\left.\frac{\partial CD_w}{\partial\ln D}\right|_{w_m}
       \frac{d\ln D_*}{d w_m}.
\tag{7}
$$

第一项来自打靶点的 CD–dose 斜率，第二项来自不同实测掩模 CD 的 dose-to-size 曲线。例如，晶圆开口每增加约 1% 剂量变宽 $0.30\,\mathrm{nm}$。若掩模开口每加宽 $1\,\mathrm{nm}$（晶圆等效），打靶剂量约增 2%，两项相乘给出 $M\approx-0.60$。反极性量测应保留第一项的实际符号。要判断透射共振，再比对空中像、掩模三维电磁模型（如 RCWA/FEM）及同一分支的晶圆数据。在低对比度、轮廓合并或亮暗反转附近，先确认前后量测跟踪的还是同一条边。[[7]](#ref-erdmann) [[9]](#ref-resonance)

### 邻边扰动也可能产生负系数

加宽一条邻线或亚分辨率辅助图形（SRAF），可能让主线变窄。这是交叉 MEEF。随文薄掩模算例的两根辅助条等量加宽时，主暗线的 CD 响应随距离变号。符号和幅度取决于照明、间距和扰动方向。Liubich 等人的工作把交叉灵敏度用于 SRAF 误打印规避。工程上应分别验证主图形掩模误差、SRAF 的独立误差及共偏置，并在焦点—剂量工艺角单独检查 SRAF 是否显影出来。[[11]](#ref-matrix) [[13]](#ref-sraf) [负值算例](#numerical-examples)

## OPC 如何使用 MEEF

把掩模分成沿法向移动的边段，令 $m_j$ 为第 $j$ 段的晶圆等效位移，$e_i$ 为第 $i$ 个量测点的有符号边缘放置误差（EPE）。在线性化范围内，

$$
\mathbf e(\mathbf m+\Delta\mathbf m)
\simeq \mathbf e(\mathbf m)+\mathbf J\Delta\mathbf m,\qquad
J_{ij}=\frac{\partial e_i}{\partial m_j}.
\tag{8}
$$

Granik 与 Cobb 把这个灵敏度写成 MEEF 矩阵。每一列回答“移动一段掩模边，哪些晶圆量测点会变”。圆角、线端或多边图形会让矩阵明显偏离对角。若量测点与掩模边段数量不同，矩阵也可以是长方形。图 3 的专利还把像斜率的灵敏度单独列为另一张矩阵，使优化器可以分别观察轮廓位置和斜率。[[11]](#ref-matrix) [[12]](#ref-matrix-patent)

<figure class="technical-figure" id="fig-matrix">
  <div class="figure-image"><a href="/assets/images/meef-first-principles/granik-cobb-matrix-opc-fig3b.png" target="_blank" rel="noopener" aria-label="查看 Granik 与 Cobb 专利中边段和 MEEF 矩阵的大图"><img src="/assets/images/meef-first-principles/granik-cobb-matrix-opc-fig3b.png" alt="左边为编号的掩模边段，右边分别是像斜率和边缘放置误差对各边段位移的偏导矩阵" width="1215" height="1437" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 3．矩阵 OPC 的量测和边段。右侧两张矩阵分别记录像斜率和边缘误差对各掩模边段位移的偏导。列横跨相邻图形，因而能保留交叉耦合。[Granik 与 Cobb 的 US7237221B2 原图 3B](https://patents.google.com/patent/US7237221B2/en)裁切。[USPTO 专利图文转载说明](https://www.uspto.gov/terms-use-uspto-websites)。</figcaption>
</figure>

### 先把迭代跑稳

当一条边或一个 CD 可以近似单独求解，固定反馈 $\Delta m=-\alpha e$ 的局部更新为 $e_{k+1}=(1-\alpha M)e_k$。固定线性迭代的收敛要求 $0<\alpha M<2$。比如 $\alpha=0.65$ 时，$M=1$ 的误差每轮乘以 0.35，$M=3.4$ 时每轮乘以 $-1.21$，于是来回振荡且幅值增长。若同一分支的 $M<0$，按正增益更新会朝错误方向走。$M$ 接近零时，直接除以它又会建议过大的位移。Choi 等人在强离轴照明下把 MEEF 用于改善低 $k_1$ 图形的 OPC 收敛。实际使用时仍需限制最大位移，并在试探更新后重算轮廓。[[11]](#ref-matrix) [[12]](#ref-matrix-patent) [[25]](#ref-choi)

对有耦合的热点，局部方阵且采用更新 $\Delta\mathbf m=-\mathbf B\mathbf e$ 时，误差更新为 $(\mathbf I-\mathbf J\mathbf B)\mathbf e$，其谱半径小于 1 才保证固定线性迭代的渐近收敛。单看 $J_{ii}$ 无法判断这一点。一种可实现的加权正则化更新为

$$
\begin{aligned}
\min_{\Delta\mathbf m}\;&
\left\|\mathbf W^{1/2}(\mathbf e+\mathbf J\Delta\mathbf m)\right\|_2^2
+\lambda\|\mathbf L\Delta\mathbf m\|_2^2,\\
&\|\Delta\mathbf m\|_\infty\leq t.
\end{aligned}
\tag{9}
$$

$\mathbf W$ 给关键边分配权重，$\mathbf L$ 可选择惩罚位移或相邻片段之间的位移差，$t$ 限制线性模型的试探距离。相邻切段过细时，其灵敏度列可能高度相似，弱奇异值方向会消耗很大的掩模位移才换来一点晶圆变化。先检查分段和邻域范围，再决定是否需要正则化。全芯片逐段重算偏导成本高，KAIST 的 Kwon 与 Shin 用局部几何预测矩阵元素，报告其实验中的矩阵 OPC 运行时间比精确计算矩阵的版本缩短 30%。在产线复核时，热点仍需用正式模型验证 EPE、SRAF 误打印和掩模规则检查（MRC）。[[11]](#ref-matrix) [[12]](#ref-matrix-patent) [[15]](#ref-kaist)

### 把掩模误差放进工艺窗口

标称轮廓达标后，应继续施加焦点、剂量和掩模偏置的组合扰动。Wong 等人把传统的曝光—离焦窗口扩成含掩模容差的一维外加轴，称为 **mask–exposure–defocus（MED）体积**。Pang 等人则在 ILT/SMO 中把掩模误差纳入目标。同一种全局偏置只探测 $\mathbf J$ 的一个方向。至少分开验证主图形单独偏置、SRAF 单独偏置和共偏置。对于线端或孔，再加入方向独立的误差及已知的掩模圆角模式，使用真实掩模能力确定幅度。焦点和剂量会改变 $\mathbf J$，因此要在组合工艺角复查，并同时限制标称 EPE、最差 CD 或间隙、位置误差及缺陷风险。[[2]](#ref-wong00) [[14]](#ref-ilt) [[21]](#ref-process-patent)

## 在晶圆上测出可信的斜率

1. **做掩模 CD 梯度。** 在代表性 pitch、极性和邻域下布置同拓扑的 CD 梯度。从标称点及两侧各两档开始，覆盖可分辨的变化量和实际制造公差。分别设计“邻居保持不变”和“同类图形共偏置”的条目。用掩模 CD-SEM 实测尺寸作横轴，保留画图值和量测配方。光学掩模量测给出的等效 CD 要注明阈值和校准关系。
2. **在每个焦点—剂量点重复读取同一量。** 固定该点的曝光剂量，以物理掩模 CD 换算到 1× 后拟合晶圆 CD。近标称、掩模偏置对称时，可取 $M\simeq (CD_{w,+}-CD_{w,-})/(w_{m,+}-w_{m,-})$。做一大一小两组扰动，记录拟合区间、残差和置信区间。若掩模量测误差相对梯度间距不可忽略，使用考虑横轴误差的回归。跨不同偏置逐点调剂量打靶属于式（7）的另一项，应单独记录。
3. **跟踪同一个量测点和轮廓分支。** 报告 pitch、方向、狭缝位置、焦点、剂量和量测阶段。ADI（显影后）与 AEI（刻蚀后）可配对建立各自的斜率。对接触孔同时保留 X、Y 和面积指标。若轮廓断裂、桥连或消失，标成失效，避免把缺失 CD 当成 0 混入回归。
4. **模型用同样的掩模扰动做一遍。** 对同一边段在两个步长下做中心差分。若结果随网格、步长或分段明显变化，先确认轮廓提取和模型精度。对实测斜率出现转折的条件，加密掩模 CD 梯度，再比较薄掩模与 M3D 模型及 dose-to-size 曲线。ASML 的公开申请也描述了在经典焦点—剂量矩阵中增加掩模偏置和重复量测，以分辨非线性和变异来源。[[9]](#ref-resonance) [[10]](#ref-cdu-patent) [[21]](#ref-process-patent)

例如，$4\times$ 掩模的两档实测线宽相差 $8\,\mathrm{nm}$，同剂量、同焦点的晶圆线宽相差 $6\,\mathrm{nm}$，区间斜率就是 $6/(8/4)=3$。可进一步看靠近标称的两侧斜率是否一致。若该图形分得的晶圆掩模项预算为 $1.5\,\mathrm{nm}$（$3\sigma$），且单一 CD 共偏置足以描述掩模误差，则物理掩模侧 $3\sigma$ 上限约为 $4\times1.5/3=2.0\,\mathrm{nm}$。这个算例给的是该图形、该工艺点的掩模项预算。

### 从单一 CD 预算到局部 CDU

若 $\boldsymbol{\Sigma}_m$ 为晶圆等效掩模边段误差的协方差，一阶晶圆误差协方差为

$$
\boldsymbol{\Sigma}_{w,\mathrm{mask}}
\simeq \mathbf J\boldsymbol{\Sigma}_m\mathbf J^{\mathsf T}.
\tag{10}
$$

例如，同一晶圆量测对两类掩模误差的灵敏度为 $[2,-0.5]$，两者的晶圆等效标准差均为 $0.5\,\mathrm{nm}$。若完全同向变化，晶圆标准差为 $0.75\,\mathrm{nm}$。若两者独立，则为 $1.03\,\mathrm{nm}$。若完全反向，则为 $1.25\,\mathrm{nm}$。这解释了为什么共偏置中看起来有利的负交叉项，仍可能在局部 CDU 里贡献明显方差。[[11]](#ref-matrix) [[16]](#ref-lcdu)

如果手上只有几何公差上限，还可算一个最坏方向。设每个边段满足 $|\Delta m_j|\leq b_j$，则第 $i$ 个量测的一阶最坏偏差是 $\sum_j |J_{ij}|b_j$。这个值假设各边段能独立达到公差上限。若制造误差只有共偏置，实际应沿共偏置方向相乘。在 Granik 的广义 MEEF 理论中，正是对掩模形变空间施加不同约束，才把局部、全局与一般二维灵敏度联系起来。[[26]](#ref-gmeef)

EUV 接触孔的晶圆局部 CD 均匀性（LCDU）可借助**同一掩模位置在多次曝光中的重复性**分解。跨曝光的站点均值反映掩模和扫描机的可重复成分，同站点的分散还包含随机成分和量测噪声。可以对同一批孔二次做 SEM 量测，用两次量测差的标准差除以 $\sqrt 2$ 估计单次量测噪声，两次误差需近似独立且同方差。Kim 等人用移位平均多重曝光（n-SAME）及站点方差等独立方法分解了 30 nm 孔的贡献。imec 与 ASML 也用 40 nm pitch 六角孔阵列的编程掩模变异来测量局部 MEEF。[[16]](#ref-lcdu) [[27]](#ref-supercell) [[28]](#ref-local-meef)

**实际排查案例。** Franke 等人比较 48 nm pitch 孔阵列的七种照明时，发现其中一种靠光瞳内侧的照明在周期单胞里算出的 MEEF 较低，实测系统性 LCDU 却偏高。他们把仿真单胞放大至 $2\times2$ 或 $3\times3$，每次只扰动一个孔，检查不同照明对较低空间频率误差的传递。这个排查适用于全局共偏置斜率正常、同一批孔却在多个曝光场反复偏大或偏小的情形。同一研究对照了两种刻蚀流程，在所测条件下，孔中心和孔间的强度裕量分别与孔缺失和并孔的缺陷率最吻合。对于连续线边粗糙度（LER），可以进一步比较掩模与晶圆的功率谱密度（PSD）。Wang 等人的 36 nm pitch 编程 LER 实验就观察到了光学滤波。[[19]](#ref-ler) [[27]](#ref-supercell)

## EUV 实例怎样指导选型

- **0.33 NA，28 nm pitch 逻辑金属。** Xu 等人的仿真对照中，low-n 衰减相移掩模使沟槽 MEEF 相对参考二值掩模改善约 20%。但在同一掩模极性方案内，三种吸收体的 T2T MEEF 很接近。无 SRAF 的亮场方案比带 SRAF 的暗场方案更有利于该算例的 T2T。这两套方案同时改变了掩模极性、辅助图形和显影方案。选材料前先用沟槽、短线和 T2T 各自的工艺窗口确定限制条件。论文的分布图可直接对照。[[18]](#ref-xu) [Xu 等原文图 12–13](https://imec-publications.be/bitstream/handle/20.500.12860/40250.2/Dongbo_2022_JM3-21089G.pdf?sequence=1#page=10)
- **0.33 NA，晶圆实测。** Takahata 等人在 NXE:3400B 上比较 Ta 基掩模和 low-n 衰减相移掩模，发现 low-n 掩模通过抑制垂直线空图形的最佳焦点随 pitch 漂移，能够改善跨 pitch 的 MEEF 平衡。论文针对 0.55 NA 的吸收体参数比较来自仿真。移用这些结论时，要按方向、pitch 和产品实际焦面分别核查。[[22]](#ref-takahata)
- **0.55 NA，晶圆实测。** Van Look 等人 2026 年在 EXE:5000 上比较了 6% 反射率 low-n 亮场掩模与标准 Ta 基掩模，覆盖 20 nm pitch 逻辑金属和 28 nm pitch DRAM 的代表性图形。这项研究把 MEEF 和跨 pitch 最佳焦点、光刻窗口、线宽粗糙度一起列入评估，为 High-NA 材料对照提供了实测依据。[[29]](#ref-vanlook-high-na)
- **0.55 NA，局部缺陷。** Melvin 与 Jonckheere 对 22 nm pitch、非等倍率条件做的随机仿真里，水平和垂直线空图形的缺陷失效概率曲线不同，而 CD 的 $3\sigma$ 曲线相近。两个方向都应报告 CD 和缺陷概率。用于缺陷放行的轮廓和失效风险，需要与缺陷类型、方位及工艺点一起评估。[[17]](#ref-anamorphic) [[20]](#ref-stochastic)

<figure class="technical-figure" id="fig-stochastic">
  <div class="figure-image"><a href="/assets/images/meef-first-principles/melvin-high-na-fig17.jpeg" target="_blank" rel="noopener" aria-label="查看 High-NA EUV 随机失效仿真论文原图"><picture><source media="(max-width: 580px)" srcset="/assets/images/meef-first-principles/melvin-high-na-fig17-stacked.png" width="819" height="1008"><img src="/assets/images/meef-first-principles/melvin-high-na-fig17.jpeg" alt="22 nm pitch 的 High-NA 模型中，水平和垂直线空的晶圆失效概率曲线分开，CD 三倍标准差曲线相近" width="1582" height="486" loading="lazy" decoding="async"></picture></a></div>
  <figcaption markdown="span">图 4．0.55 NA 下 22 nm pitch 线空图形的随机仿真。两图横轴为掩模缺陷导致的<strong>晶圆 CD 相对偏差</strong>，纵轴分别是失效概率的常用对数和晶圆 CD 的三倍标准差。[Melvin 与 Jonckheere，2021，原图 17](https://doi.org/10.1117/1.JMM.20.2.021003)，按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 转载。小屏上将两幅子图上下排列。</figcaption>
</figure>

曲线掩模也面临同样的验证问题。He 等人 2026 年采用含三维掩模效应的前向模型与伴随梯度优化曲线轮廓，通过增加源点逐步精化。在论文的 BigMaC 算例中，参考模型复核了优化后的晶圆轮廓。用于签核时，可在最终候选掩模上另施加法向偏置、局部圆角和写掩模误差，检查多工艺角的灵敏度、MRC 与剩余间隙。[[23]](#ref-he)

<figure class="technical-figure" id="fig-he">
  <div class="figure-image"><a href="/assets/images/meef-first-principles/he-euv-mask-optimization-fig4.jpg" target="_blank" rel="noopener" aria-label="查看三维 EUV 曲线掩模优化的完整论文原图"><img src="/assets/images/meef-first-principles/he-euv-mask-optimization-fig4c.jpg" alt="EUV 曲线掩模优化前后的晶圆轮廓对比，右图放大一个线端及相邻图形，优化后的轮廓和参考模型结果接近目标轮廓" width="1424" height="789" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 5．EUV 曲线掩模优化后的晶圆仿真轮廓。左图编号标出 CD 量测位置，右图放大线端和邻近结构。红线是目标，黄线来自参考模型复核。[He 等，2026，原图 4c](https://www.light-am.com/article/doi/10.37188/lam.2026.049#Figure4)，按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 裁切转载。点击图可查看完整三联图。</figcaption>
</figure>

工程交接的表格应保留**图形与量测方向、掩模扰动方式和单位、焦点和剂量、标称 CD 及斜率、拟合区间、对应的掩模公差和晶圆失效判据**。同一个热点可以同时有很高的 CD 灵敏度、很低的位置灵敏度，以及一段必须独立检查的随机失效边界。

<h2 id="numerical-examples">可复算的教学算例</h2>

[Python 脚本](/assets/images/meef-first-principles/simulate.py)和[结果数据](/assets/images/meef-first-principles/results.json)使用标量薄掩模、Abbe 源点积分与阈值轮廓。光学算例的横向长度以 $\lambda/\mathrm{NA}$ 归一化，离焦量以 $\lambda/\mathrm{NA}^2$ 归一化。光刻胶模糊以空中像的高斯卷积模拟。下载脚本后可用 `uv run simulate.py` 重新计算并生成图表。

| 算例 | 读图口径 |
| --- | --- |
| [双光束与相移掩模](/assets/images/meef-first-principles/meef-pitch-mechanism.png) | 左图比较逐节距设定标称阈值后的数值斜率与 $1/\gamma$。解析线止于双光束区，两者在共同区间的最大差异约为 $9.3\times10^{-6}$，共享同一离散光源。右图另用固定阈值 0.25，分别偏置二值与 6% 衰减相移掩模后比较。 |
| [五类图形与同一模糊核](/assets/images/meef-first-principles/meef-feature-types.png) | 每种图形在每个模糊条件下分别命中同一目标 CD，再加减掩模宽度求斜率。模糊标准差为 $0.075\lambda/\mathrm{NA}$。接触孔以正方形开口等量改变 X/Y 尺寸，“密集 1:1”指目标 CD 为半节距。$k_1=0.48$ 处，加密采样后密集线与密集孔的空中像 MEEF 分别变化约 0.009 和 0.028。 |
| [CPL 与负交叉 MEEF](/assets/images/meef-first-principles/negative-meef.png) | 左图的周期 CPL 在 $w_m$ 约为 0.30 处印出 CD 最大，$w_m=0.34$ 时 MEEF 约为 $-0.88$。右图的输入是两条对称邻线的共同宽度，输出是主线宽度。两图的负斜率对应不同的掩模扰动。 |
| [固定步长、自 MEEF 与矩阵更新](/assets/images/meef-first-principles/opc-meef-convergence.png) | 左图为线性标量更新的有符号 EPE，采用对称对数纵轴。右图为耦合双线模型的非线性 CD 误差，轮廓失效后中断绘制。矩阵法在该算例第 5 轮达到约 $3.2\times10^{-6}\lambda/\mathrm{NA}$，读数反映教学模型的迭代残差。 |

## 参考文献与专利

资料按证据类型使用。历史 DUV 结果主要来自 IBM 与 SPIE 文献，EUV 部分区分晶圆实测、确定性仿真和随机仿真，专利用于追溯公开工艺或算法方案。检索覆盖 MEF/MEEF、mask transmission resonance、matrix OPC、dose-to-size、mask LCDU、EUV absorber 和 anamorphic imaging，并沿早期文献追溯后续验证。

1. <span id="ref-wong98"></span> Wong, A. K. K. 等. “Lithographic effects of mask critical dimension error.” *Proc. SPIE* 3334, 106–116, 1998. [DOI](https://doi.org/10.1117/12.310718) · [IBM Research](https://research.ibm.com/publications/lithographic-effects-of-mask-critical-dimension-error)
2. <span id="ref-wong00"></span> Wong, A. K., Ferguson, R. A. 与 Mansfield, S. M. “The mask error factor in optical lithography.” *IEEE Transactions on Semiconductor Manufacturing* 13(2), 235–242, 2000. [DOI](https://doi.org/10.1109/66.843639)
3. <span id="ref-mack"></span> Mack, C. A. *Fundamental Principles of Optical Lithography*, §8.7. Wiley, 2007. [Wiley 目录](https://www.wiley-vch.de/en/?isbn=978-0-470-01893-4&option=com_eshop&view=product)
4. <span id="ref-schellenberg"></span> Schellenberg, F. M. 与 Mack, C. A. “MEEF in theory and practice.” *Proc. SPIE* 3873, 189–202, 1999. [作者公开版](https://www.lithoguru.com/scientist/litho_papers/1999_91_MEEF%20in%20Theory%20and%20Practice.pdf)
5. <span id="ref-mack-analytic"></span> Mack, C. A. “Analytic approach to understanding the impact of mask errors on optical lithography.” *Proc. SPIE* 4000, 215–227, 2000. [DOI](https://doi.org/10.1117/12.389011)
6. <span id="ref-resist"></span> Mack, C. A. “Impact of resist on the mask error enhancement factor.” *The Lithography Expert*, Winter 2000. [作者公开版](https://www.lithoguru.com/scientist/litho_tutor/TUTOR28%20%28Winter%2000%29.pdf)
7. <span id="ref-erdmann"></span> Erdmann, A. *Optical and EUV Lithography: A Modeling Perspective*. SPIE Press, 2021，见第 4、5、9 章。 [DOI](https://doi.org/10.1117/3.2576902)
8. <span id="ref-cpl"></span> Van Den Broeke, D., Hsu, C. 与 Chen, J. F. “Method of achieving CD linearity control for full-chip CPL manufacturing.” ASML MaskTools, 2007. [US7211815B2](https://patents.google.com/patent/US7211815B2/en)
9. <span id="ref-resonance"></span> Philipsen, V., De Bisschop, P. 与 Mesuda, K. “Observation of negative mask error enhancement factor due to mask transmission resonance.” *JM3* 7(2), 020501, 2008. [DOI](https://doi.org/10.1117/1.2938993) · [SPIE 摘要](https://proceedings.spiedigitallibrary.org/journalIssue/Download?downloadType=journal%20article&isResultClick=True&urlId=10.1117%2F1.2909274)
10. <span id="ref-cdu-patent"></span> Van Ingen Schenau, K. 等. “Method for predicting a critical dimension of a feature imaged by a lithographic apparatus.” ASML, 2008. [US7443486B2](https://patents.google.com/patent/US7443486B2/en)
11. <span id="ref-matrix"></span> Granik, Y. 与 Cobb, N. B. “MEEF as a matrix.” *Proc. SPIE* 4562, 980–991, 2002. [DOI](https://doi.org/10.1117/12.458262) · Cobb, N. B. 与 Granik, Y. “Model-based OPC using the MEEF matrix.” *Proc. SPIE* 4889, 1281–1292, 2002. [DOI](https://doi.org/10.1117/12.467435)
12. <span id="ref-matrix-patent"></span> Granik, Y. 与 Cobb, N. B. “Matrix optical process correction.” 2007. [US7237221B2](https://patents.google.com/patent/US7237221B2/en)
13. <span id="ref-sraf"></span> Liubich, V. 等. “Cross-MEEF assisted SRAF print avoidance approach.” *Proc. SPIE* 10588, 1058828, 2018. [DOI](https://doi.org/10.1117/12.2297227)
14. <span id="ref-ilt"></span> Pang, L. 等. “Considering MEEF in inverse lithography technology (ILT) and source mask optimization (SMO).” *Proc. SPIE* 7122, 71221W, 2008. [DOI](https://doi.org/10.1117/12.803801)
15. <span id="ref-kaist"></span> Kwon, Y. 与 Shin, Y. “Matrix-OPC with fast MEEF prediction using artificial neural network.” *Proc. SPIE* 12052, 120520Y, 2022. [KAIST](https://pure.kaist.ac.kr/en/publications/matrix-opc-with-fast-meef-prediction-using-artificial-neural-netw/)
16. <span id="ref-lcdu"></span> Kim, I. 等. “Model-based breakdown of resist and mask contributions to local CDU for sub-30-nm contact holes in EUV lithography.” *Microelectronic Engineering* 123, 48–53, 2014. [DOI](https://doi.org/10.1016/j.mee.2014.05.012)
17. <span id="ref-anamorphic"></span> Bottiglieri, G. 等. “Anamorphic imaging at high-NA EUV: mask error factor and interaction between demagnification and lithographic metrics.” *Proc. SPIE* 10032, 100320B, 2016. [DOI](https://doi.org/10.1117/12.2250630)
18. <span id="ref-xu"></span> Xu, D. 等. “Exploration of alternative mask for 0.33NA extreme ultraviolet single patterning at pitch 28-nm metal design.” *JM3* 21(2), 024401, 2022. [DOI](https://doi.org/10.1117/1.JMM.21.2.024401) · [imec 全文](https://imec-publications.be/bitstream/handle/20.500.12860/40250.2/Dongbo_2022_JM3-21089G.pdf?sequence=1)
19. <span id="ref-ler"></span> Wang, J. 等. “EUV lithography: LER design, mask, and wafer impact.” *Proc. SPIE* 12953, 129530A, 2024. [imec 记录](https://imec-publications.be/entities/publication/3dd75fc1-e560-4056-ad0f-823ee145e4d2)
20. <span id="ref-stochastic"></span> Melvin, L. S. III 与 Jonckheere, R. “Contribution of mask defectivity in stochastics of EUVL-based wafer printing.” *JM3* 20(2), 021003, 2021. [DOI](https://doi.org/10.1117/1.JMM.20.2.021003) · [imec 全文](https://imec-publications.be/server/api/core/bitstreams/247b0b6e-f8a2-496a-9f25-6f9a41f9d94b/content)
21. <span id="ref-process-patent"></span> “Process window based on defect probability.” 美国专利公开申请，2024. [US20240126181A1](https://patents.google.com/patent/US20240126181A1/en)
22. <span id="ref-takahata"></span> Takahata, Y. 等. “Study of mask error enhancement factor improvement with low-n absorber extreme ultraviolet lithography mask.” *JM3* 23(4), 044401, 2024. [DOI](https://doi.org/10.1117/1.JMM.23.4.044401)
23. <span id="ref-he"></span> He, P. 等. “Full-chip EUV curvilinear mask optimization.” *Light: Advanced Manufacturing* 7(2), 507–517, 2026. [DOI](https://doi.org/10.37188/lam.2026.049)
24. <span id="ref-tensor"></span> Chen, C.-K. 等. “Mask error tensor and causality of mask error enhancement for low-k1 imaging: theory and experiments.” *JM3* 3(2), 269–275, 2004. [DOI](https://doi.org/10.1117/1.1669508)
25. <span id="ref-choi"></span> Choi, S.-H. 等. “MEEF-based correction to achieve OPC convergence of low-k1 lithography with strong OAI.” *Proc. SPIE* 6154, 61540P, 2006. [DOI](https://doi.org/10.1117/12.656894)
26. <span id="ref-gmeef"></span> Granik, Y. “Generalized mask error enhancement factor theory.” *JM3* 4(2), 023001, 2005. [DOI](https://doi.org/10.1117/1.1898066)
27. <span id="ref-supercell"></span> Franke, J.-H. 等. “Elucidating the role of imaging metrics for variability and after etch defectivity.” *JM3* 21(2), 023201, 2022，见 §4.2。 [imec 全文](https://imec-publications.be/bitstream/handle/20.500.12860/40251.2/023201_1.pdf?isAllowed=y&sequence=2)
28. <span id="ref-local-meef"></span> Van Look, L. 等. “Experimental local MEEF study using programmed mask variability on hexagonal pitch 40 nm contact hole arrays.” *Proc. SPIE* 12494, 124940N, 2023. [DOI](https://doi.org/10.1117/12.2658714)
29. <span id="ref-vanlook-high-na"></span> Van Look, L. 等. “Experimental imaging comparison at 0.55 NA of a low-reflectivity low-n mask to a standard Ta-based EUV mask.” *Proc. SPIE* 13979, 139791I, 2026. [imec 摘要](https://imec-publications.be/entities/publication/e77166ea-1135-488d-9702-e0a5d94de197)
