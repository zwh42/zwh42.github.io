---
layout: post
read_time: true
show_date: true
title: "从第一性原理拆解光刻公式 CD = k₁λ/NA：DUV 与 EUV 的物理和工程极限"
date: 2026-12-03 23:55:00 +0800
last_modified_at: 2026-12-05
author: 端点星日志
description: "从麦克斯韦角谱传播、阿贝-霍普金斯部分相干成像与精确高 NA 焦深推导经典光刻公式 CD = k₁λ/NA；逐层拆解 DUV 波长、数值孔径与 k₁ 的凝聚态物理、热力学与电磁学天花板；结合 ASML、Nikon、Canon、Carl Zeiss、Cymer、Gigaphoton 设备资料与 imec、Intel、TSMC、Samsung、SK hynix、Micron 工艺路线，定量推导出 DUV 与 EUV 的终极物理与工程极限。"
categories: [光学成像]
tags: [光学, 计算光刻, DUV, EUV, High-NA EUV, 工艺窗口]
toc: true
mathjax: true
---

半导体光刻分辨率的浓缩表达，是几乎所有微纳制造教材扉页都会印上的**瑞利第一公式**：

$$
CD = k_1 \frac{\lambda}{\mathrm{NA}}.
\tag{1}
$$

其中 $CD$（Critical Dimension）代表最小可分辨特征尺寸（在周期性等线宽/线距图形中定义为**半节距 Half-Pitch**，$CD = P/2$），$\lambda$ 为曝光光源真空波长，$\mathrm{NA}$ 为投影物镜数值孔径，$k_1$ 为打包了照明形态、掩模相位、矢量偏振与光刻胶非线性显影响应的无量纲工艺因子。

然而在真实晶圆厂里，脱离焦深谈分辨率毫无工程意义。式（1）始终被它的孪生方程——**瑞利第二公式（焦深 Depth of Focus, DOF）**死死钳制：

$$
\mathrm{DOF} = \frac{k_2 \lambda}{2\left(n - \sqrt{n^2 - \mathrm{NA}^2}\right)} \xrightarrow{\mathrm{NA}\ll n} k_2 \frac{n\lambda}{\mathrm{NA}^2}.
\tag{2}
$$

半个世纪以来，芯片微缩史表面上是制程节点数字的更迭，底层却是人类工程界在 $\lambda$、$\mathrm{NA}$、$k_1$ 与 $\mathrm{DOF}$ 构成的刚性物理囚笼里，向麦克斯韦方程、凝聚态带隙、量子能级跃迁与泊松统计发出的连续突围。本文从波动光学与第一性原理出发，完整推导光刻成像与焦深方程，逐一拆解当前 DUV 波长与数值孔径被锁死的底层物理和产业链机制，系统剖析 $k_1$ 压榨技术栈与 $0.25$ 绝对下限，并融合 **ASML、Nikon、Canon、Carl Zeiss SMT、Cymer、Gigaphoton** 等设备巨头及 **imec、Intel、TSMC、Samsung、SK hynix、Micron** 等研发机构与晶圆厂的公开技术资料，定量推导出 **DUV 与 EUV 各自的终极物理和工程极限**。

---

## 一、第一性原理推导：从麦克斯韦角谱传播到 $CD = k_1 \lambda/\mathrm{NA}$

### 1.1 几何阴影为何失效：角谱传播与阿贝二次傅里叶变换

当掩模版（Reticle / Mask）上的图形特征尺度缩减到接近甚至小于照明光波长 $\lambda$ 时，电磁场在金属铬层或吸收层边缘发生剧烈衍射，光线不再沿直线投射几何影子。描述投影光刻成像的严格物理基础，是单色标量亥姆霍兹方程 $(\nabla^2 + k^2)U(\mathbf{r}) = 0$（高 $\mathrm{NA}$ 下推广为矢量麦克斯韦方程）下的**角谱传播（Angular Spectrum Propagation）**与 1873 年恩斯特·阿贝（Ernst Abbe）确立的**相干衍射成像理论**。[[1]](#ref-abbe) [[2]](#ref-born-wolf) [[3]](#ref-goodman)

在折射率为 $n$ 的均匀介质中，波数 $k = 2\pi n/\lambda$。将掩模出射面（$z=0$）的复振幅光场 $U(x, y, 0)$ 按二维空间频率 $\boldsymbol{\nu} = (f_x, f_y)$ 作空间傅里叶分解，每个平面波分量沿光轴 $z$ 传播的纵向空间频率为：

$$
f_z(\boldsymbol{\nu}) = \sqrt{\left(\frac{n}{\lambda}\right)^2 - f_x^2 - f_y^2}.
\tag{3}
$$

由此可见，光场在自由传播过程中被天然分割为两类波：
* **远场传播波（Propagating Waves）**：满足 $\lvert\boldsymbol{\nu}\rvert = \sqrt{f_x^2 + f_y^2} \le n/\lambda$，$f_z$ 为实数，电磁波携带能量传向远场并积累传播相位 $\exp(i 2\pi f_z z)$；
* **近场倏逝波（Evanescent Waves）**：满足 $\lvert\boldsymbol{\nu}\rvert > n/\lambda$，$f_z$ 为纯虚数，振幅沿 $z$ 轴按 $\exp\!\left(-2\pi z\sqrt{\lvert\boldsymbol{\nu}\rvert^2 - (n/\lambda)^2}\right)$ 呈纳米级指数衰减，**永远无法穿过数十厘米厚的投影物镜到达晶圆**。[[3]](#ref-goodman)

进一步地，有限尺寸的投影物镜只能收集半孔径角 $\theta \le \theta_{\max}$ 范围内的传播波。由空间频率与传播倾角的几何关系 $\lvert\boldsymbol{\nu}\rvert = (n\sin\theta)/\lambda$，投影物镜在傅里叶频谱面（即**光瞳面 Pupil Plane**）构成一个**硬截断圆形低通滤波器**，其截止频率严格等于 $\mathrm{NA}/\lambda$（其中 $\mathrm{NA} = n\sin\theta_{\max}$）：[[3]](#ref-goodman) [[4]](#ref-mack)

$$
P(\boldsymbol{\nu}; \Delta z) = \operatorname{circ}\!\left(\frac{\lvert\boldsymbol{\nu}\rvert}{\mathrm{NA}/\lambda}\right)\,\exp\!\left[i 2\pi \Delta z\sqrt{\left(\frac{n}{\lambda}\right)^2 - \lvert\boldsymbol{\nu}\rvert^2} + i\Phi_{\mathrm{aberr}}(\boldsymbol{\nu})\right].
\tag{4}
$$

整个投影光刻机本质上是一台**模拟式二维傅里叶光学处理器**：
1. **第一次傅里叶变换（掩模面 $\to$ 物镜光瞳面）**：照明光穿过掩模，掩模几何图形被分解为空间频谱 $\tilde{M}(\boldsymbol{\nu})$；
2. **光瞳面滤波**：频谱与光瞳函数 $P(\boldsymbol{\nu}; \Delta z)$ 相乘，所有高于 $\mathrm{NA}/\lambda$ 的高频分量被彻底切掉；
3. **第二次傅里叶变换（物镜光瞳面 $\to$ 晶圆像面）**：幸存的低频平面波重新汇聚、相干叠加，在晶圆光刻胶内干涉重建出空中像（Aerial Image）光强分布 $I(x, y)$。

### 1.2 部分相干成像：霍普金斯方程与双线性二次型

真实光刻机并非采用理想单点相干光源（否则会产生严重激光散斑与强振铃效应），而是使用具有有限角展度（由部分相干因子 $\sigma = \mathrm{NA}_{\mathrm{condenser}} / \mathrm{NA}_{\mathrm{obj}}$ 表征）的扩展非相干光源。按照**阿贝方法（Abbe Formulation）**，扩展光源上不同源点 $\mathbf{s} = (s_x, s_y)$ 之间彼此非相干，但来自同一源点 $\mathbf{s}$ 的所有衍射级次彼此完全相干——先对同一源点做电场复振幅叠加再取模平方，最后对所有源点光强积分：[[4]](#ref-mack) [[5]](#ref-levinson)

$$
I(\mathbf{r}) = \iint S(\mathbf{s})\left\lvert \iint \tilde{M}(\boldsymbol{\nu})\,P(\boldsymbol{\nu} + \mathbf{s})\,e^{i 2\pi \boldsymbol{\nu}\cdot\mathbf{r}}\,\mathrm{d}\boldsymbol{\nu} \right\rvert^2 \mathrm{d}\mathbf{s}.
\tag{5}
$$

交换积分次序即可得到计算光刻的核心方程——**霍普金斯部分相干成像方程（Hopkins Formulation）**：[[2]](#ref-born-wolf) [[4]](#ref-mack)

$$
I(\mathbf{r}) = \iiiint \mathrm{TCC}(\boldsymbol{\nu}_1, \boldsymbol{\nu}_2)\,\tilde{M}(\boldsymbol{\nu}_1)\,\tilde{M}^*(\boldsymbol{\nu}_2)\,e^{i 2\pi(\boldsymbol{\nu}_1 - \boldsymbol{\nu}_2)\cdot\mathbf{r}}\,\mathrm{d}\boldsymbol{\nu}_1\,\mathrm{d}\boldsymbol{\nu}_2,
\tag{6}
$$

其中**透射交叉系数（Transmission Cross-Coefficient, TCC）**仅由光源分布 $S(\mathbf{s})$ 与投影物镜光瞳 $P(\boldsymbol{\nu})$ 决定：

$$
\mathrm{TCC}(\boldsymbol{\nu}_1, \boldsymbol{\nu}_2) = \iint S(\mathbf{s})\,P(\boldsymbol{\nu}_1 + \mathbf{s})\,P^*(\boldsymbol{\nu}_2 + \mathbf{s})\,\mathrm{d}\mathbf{s}.
\tag{7}
$$

式（6）揭示了一个至关重要的物理事实：**光刻成像既不是纯粹的线性光强卷积，也不是简单的线性振幅卷积，而是关于掩模频谱的非线性（双线性二次型）映射**。这也是为什么后续 OPC、SMO 与 ILT 属于高度非凸反问题的数学根源。

### 1.3 1:1 密集光栅的解析推导：正入射、部分相干与极限离轴照明

为了从第一性原理精确导出 $CD = k_1\lambda/\mathrm{NA}$ 中 $k_1$ 的数值来历，考察一维周期为 $P$ 的 1:1 二元透射光栅（透光缝宽 $P/2$，半节距 $CD = P/2$）。其复振幅透过率的傅里叶级数为：

$$
M(x) = a_0 + \sum_{m \neq 0} a_m e^{i 2\pi m x / P}, \qquad
a_0 = \frac{1}{2}, \qquad
a_m = \frac{\sin(m\pi/2)}{m\pi} = \begin{cases} \frac{1}{\pi}, & m = \pm 1, \\ -\frac{1}{3\pi}, & m = \pm 3, \\ 0, & m\text{ 为非零偶数}. \end{cases}
\tag{8}
$$

在归一化光瞳坐标 $u = \nu / (\mathrm{NA}/\lambda)$ 下（光瞳通带为 $\lvert u\rvert \le 1$），第 $m$ 级衍射光的归一化频移为：

$$
\Delta u_m = \frac{m / P}{\mathrm{NA}/\lambda} = \frac{m}{2 k_1}, \qquad \text{其中 } k_1 \equiv \frac{P/2}{\lambda/\mathrm{NA}} = CD\cdot\frac{\mathrm{NA}}{\lambda}.
\tag{9}
$$

现在逐一考察三种典型照明条件下的成像解析解：

1. **正入射相干照明（$s = 0$）**：
   $0$ 级光在光瞳中心（$u_0 = 0$），$\pm 1$ 级光落在 $u_{\pm 1} = \pm \frac{1}{2k_1}$。要让 $\pm 1$ 级光通过光瞳（$\lvert u_{\pm 1}\rvert \le 1$），必须满足 $\frac{1}{2k_1} \le 1 \implies \mathbf{k_1 \ge 0.50}$。此时三光束（$0, \pm 1$ 级）干涉给出像面光强：
   $$
   I_{\mathrm{coh}}(x) = \left\lvert a_0 + 2 a_1 \cos\!\left(\frac{2\pi x}{P}\right) \right\rvert^2 = \left[\frac{1}{2} + \frac{2}{\pi}\cos\!\left(\frac{2\pi x}{P}\right)\right]^2.
   \tag{10}
   $$
   一旦 $k_1$ 跌破 $0.50$，$\pm 1$ 级光瞬间全部被光瞳边缘挡住，仅剩 $0$ 级光，像面退化为常数 $I(x) = 1/4$，对比度瞬间归零（呈现图 5a 中灰虚线的垂直陡崖）。

2. **部分相干圆盘照明（$\lvert s\rvert \le \sigma$）**：
   偏移量为 $s$ 的源点将 $-1$ 级光移至 $s - \frac{1}{2k_1}$。只要存在至少一个源点使 $0$ 级与 $-1$ 级同时落入 $[-1, 1]$，就能产生周期调制，截止条件变为 $\sigma - \frac{1}{2k_1} \ge -1$，即：
   $$
   k_{1,\mathrm{cutoff}}(\sigma) = \frac{0.5}{1 + \sigma}.
   \tag{11}
   $$
   例如当 $\sigma = 0.60$ 时，理论截止延伸至 $k_1 = 0.5 / 1.6 = \mathbf{0.3125}$。但注意其代价：在靠近截止的区间，**圆盘中央绝大部分源点依然只能把 $0$ 级光送进光瞳**，沦为纯粹拉低对比度的直流背景噪声！设能收集到一级衍射光的源强占比为 $\gamma \in (0, 1]$，则双光束区光强为 $I(x) = a_0^2 + \gamma a_1^2 + 2\gamma a_0 a_1\cos(2\pi x/P)$，对比度与归一化图像对数斜率（NILS）随 $\gamma \to 0$ 线性崩溃，同时掩模误差增强因子飙升为 $\mathrm{MEEF} = 1/\gamma \to \infty$。[[4]](#ref-mack) [[35]](#ref-wong00)

3. **极限离轴偶极照明（Dipole OAI）与“黄金零离焦角”**：
   既然中心源点只贡献有害直流背景，直接把圆盘中央全部挖空，只保留靠近边缘的对称双极源点 $s = \pm s_0$（$s_0 \to 1$）！此时**每一个源点都 100% 参与 $0$ 级与 $\mp 1$ 级的双光束干涉（$\gamma = 1$）**，截止极限被直接推至 $k_{1,\min} = \frac{0.5}{1 + 1} = \mathbf{0.25}$！此时像面光强与理想对比度为：
   $$
   I_{\mathrm{2-beam}}(x) = a_0^2 + a_1^2 + 2 a_0 a_1 \cos\!\left(\frac{2\pi x}{P}\right), \qquad
   C_{\mathrm{2-beam}} = \frac{2 a_0 a_1}{a_0^2 + a_1^2} = \frac{2\cdot\frac{1}{2}\cdot\frac{1}{\pi}}{\frac{1}{4}+\frac{1}{\pi^2}} \approx \mathbf{0.906}.
   \tag{12}
   $$
   更神奇的是**焦深红利**：若精确调节斜入射角使 $0$ 级光与 $-1$ 级光在光瞳上关于光轴**严格对称**，即：
   $$
   s_0 = \frac{1}{4 k_1} \iff n\sin\theta_{\mathrm{in}} = \frac{\lambda}{2 P},
   \tag{13}
   $$
   则两束光离光轴距离完全相等（$\lvert u_0\rvert = \lvert u_{-1}\rvert = \frac{1}{4k_1}$），代入式（4）可知它们在任意离焦量 $\Delta z$ 下积累的纵向传播相位**严格相等、相减恒为零**！理论上单点偶极照明在黄金角处拥有**无穷大焦深**（实际受限于有限源极张角 $\Delta s$）。[[4]](#ref-mack) [[19]](#ref-wong01)

> **辨析：瑞利 0.61、斯派洛 0.47 与光刻 0.50 / 0.25 的关系**
> 许多初学者常把显微术的 $0.61\lambda/\mathrm{NA}$ 与光刻的 $k_1\lambda/\mathrm{NA}$ 混为一谈：
> * **$0.61\lambda/\mathrm{NA}$** 是 1879 年瑞利针对**两个非相干自发光点源**，以一个艾里斑主峰落于另一个艾里斑第一暗环（$J_1$ 贝塞尔函数第一零点 $3.8317/\pi \approx 1.2197$，除以 2 得 $0.61$）定义的经验判据（两峰间凹谷光强约 $73.5\%$）；[[6]](#ref-rayleigh)
> * **$0.47\lambda/\mathrm{NA}$** 是**斯派洛判据（Sparrow Limit）**，对应双艾里斑叠加中心二阶导数归零（凹谷彻底抹平）；
> * **$0.50\lambda/\mathrm{NA}$ 与 $0.25\lambda/\mathrm{NA}$** 则是针对**周期性光栅半节距**在相干正入射与极限离轴双光束干涉下的严格空间频率截止值。光刻界保留瑞利公式形式，将具体照明、掩模与显影阈值能力全部封装进 $k_1$。

<figure class="technical-figure" id="fig-abbe-rayleigh">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig1_abbe_rayleigh_first_principles.png" target="_blank" rel="noopener" aria-label="查看图 1：阿贝光瞳滤波与空间像数值仿真大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig1_abbe_rayleigh_first_principles.png" alt="左图展示正入射与极限离轴照明下的物镜光瞳滤波几何，右图展示一维傅里叶光学仿真中 k1 从 0.80 降至 0.26 时空中像对比度的演化" width="3715" height="1495" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 1．阿贝光瞳空间频谱滤波与一维傅里叶光学仿真。(a) 正入射三光束干涉最大频移为 $\mathrm{NA}/\lambda$（$k_{1,\min}=0.50$），极限离轴双光束干涉跨满光瞳直径 $2\mathrm{NA}/\lambda$（$k_{1,\min}=0.25$）；(b) 基于阿贝源点积分对 1:1 二元光栅的精确数值仿真：传统圆盘照明（$\sigma=0.6$）在 $k_1$ 从 $0.80$ 降至 $0.40$ 时对比度由 $0.96$ 跌至 $0.52$，引入偶极离轴照明后 $k_1=0.30$ 对比度回升至 $0.91$（与式 12 解析值 $0.906$ 吻合），但在 $k_1=0.26$ 逼近 $0.25$ 物理墙时对比度骤降至 $0.37$。自绘仿真图（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

### 1.4 精确非近轴焦深推导与浸没式焦深的超线性红利

由角谱传播因子（4），在离焦量 $\Delta z$ 下，轴向光线（$\theta = 0$）与物镜边缘光线（$\sin\theta_{\max} = \mathrm{NA}/n$）之间的波前光程差（OPD）为：[[4]](#ref-mack) [[7]](#ref-lin04)

$$
\mathrm{OPD}(\Delta z) = n\Delta z (1 - \cos\theta_{\max}) = \Delta z\left(n - \sqrt{n^2 - \mathrm{NA}^2}\right).
\tag{14}
$$

按瑞利四分之一波长容限推广为 $|\mathrm{OPD}| \le k_2 \lambda/4$（全焦深 $\mathrm{DOF} = 2|\Delta z_{\max}|$，量产严苛工艺一般取 $k_2 \approx 0.5$，对应 $\pm\lambda/8$ 像差余量），即得精确非近轴焦深公式（2）。将其对 $\mathrm{NA}/n$ 作泰勒展开：

$$
n - \sqrt{n^2 - \mathrm{NA}^2} = \frac{\mathrm{NA}^2}{2n}\left[1 + \frac{1}{4}\left(\frac{\mathrm{NA}}{n}\right)^2 + \frac{1}{8}\left(\frac{\mathrm{NA}}{n}\right)^4 + \cdots\right].
\tag{15}
$$

高阶项的存在意味着一个常被低估的物理事实：**当 $\mathrm{NA}$ 逼近介质折射率 $n$ 时，真实焦深的衰减比近轴 $1/\mathrm{NA}^2$ 更加惨烈**；反过来，水浸没光刻在同等 $\mathrm{NA}$ 下的焦深增益也远超近轴估计的 $n = 1.437$ 倍！以干式与浸没式均能实现的 **$\mathrm{NA} = 0.90$** 为例：

$$
\frac{\mathrm{DOF}_{\mathrm{water}}(\mathrm{NA}=0.90)}{\mathrm{DOF}_{\mathrm{dry}}(\mathrm{NA}=0.90)}
= \frac{1 - \sqrt{1 - 0.90^2}}{1.4366 - \sqrt{1.4366^2 - 0.90^2}}
= \frac{0.5641}{0.3169} = \mathbf{1.780\times}.
\tag{16}
$$

正是高达 **1.78 倍的实打实焦深红利**，让 193i 水浸没在 65 nm 节点（甚至在 $\mathrm{NA}$ 尚未突破 $1.0$ 时）就已经凭借工艺窗口优势碾压了干式 ArF 机台。[[7]](#ref-lin04)

---

## 二、波长 $\lambda$ 的物理枷锁：为何 DUV 锁死于 248/193 nm 并直跃 13.5 nm？

光刻波长并非工程师在光谱仪上连续拧出来的，而是被**原子/分子量子能级、固体电子带隙吸收边、空气紫外吸收与纳米多层膜布拉格窗口**四道自然法则锁死在寥寥数个孤立波长点上：

| 光刻世代 | 光源物理机制与核心供应商 | 精确真空波长 $\lambda$ | 单光子能量 $E_\gamma$ | 光学体系与关键材料 | 工业归宿 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| UV 紫外 | 高压汞灯原子特征谱线 | g-line **435.8 nm** / i-line **365.4 nm** | 2.84 / 3.39 eV | 传统多组分光学玻璃透射 | 成熟服役（功率器件/封装/MEMS） |
| DUV 深紫外 | **KrF** 准分子激光（Cymer / Gigaphoton） | **248.35 nm** | 4.99 eV | 合成熔融石英（$\mathrm{SiO}_2$）透射 | 3D NAND、非关键层主力 |
| DUV 深紫外 | **ArF** 准分子激光（Cymer / Gigaphoton） | **193.368 nm** | 6.41 eV | $\mathrm{SiO}_2$ + $\mathrm{CaF}_2$ 折反式物镜 | **透射光学终极终点**（水浸没等效 134.6 nm） |
| VUV 真空紫外 | **$\mathrm{F}_2$** 分子激光 | **157.63 nm** | 7.87 eV | 全单晶 $\mathrm{CaF}_2$ + 全氮气吹扫 | **2003–2004 年全行业放弃** |
| EUV 极紫外 | 锡（Sn）激光等离子体（ASML Cymer） | **13.50 nm** | 91.84 eV | 高真空 + Mo/Si 多层布拉格反射镜 | 先进逻辑（$\le 7\text{ nm}$）与前沿 DRAM 核心 |
| BEUV 超极紫外 | 钆/铽（Gd/Tb）等离子体 | **~6.70 nm** | 185.05 eV | 高真空 + $\mathrm{La/B}_4\mathrm{C}$ 多层反射镜 | 多层镜 $R^N$ 透过率与散粒噪声双死结 |

### 2.1 光源物理锁：准分子能级与双腔窄线宽激光器的千倍压缩

量产光刻光源必须同时跨越三道极高门槛：[[4]](#ref-mack) [[5]](#ref-levinson)
1. **高平均功率**（数十至上百瓦，直接决定晶圆厂每小时吞吐量 WPH 与单芯片摊销成本）；
2. **皮米级极窄光谱线宽**（抑制透射镜头轴向色差）；
3. **低空间相干性**（抑制高相干激光造成的散斑 Speckle 与线宽粗糙度恶化）。

为什么非要使用离散波长的**准分子激光器（Excimer Laser）**？在高压放电腔内，惰性气体（Kr / Ar）与卤素气体（$\mathrm{F}_2$）在激发态形成短寿命束缚二聚体（$\mathrm{KrF}^* / \mathrm{ArF}^*$），跃迁辐射光子后回到排斥势能曲线的基态并在飞秒级瞬间解离——下能级粒子数天然恒为零，从而能以极高电光效率和重复频率（4–6 kHz）实现大功率激光输出。自然界中满足大跨度、高效率的准分子跃迁恰好孤立分布在 **308 nm（XeCl，相对 365 nm 缩幅不足 16% 被跳过）、248 nm（KrF）、193 nm（ArF）与 157 nm（$\mathrm{F}_2$）**。

更苛刻的是**色差（Chromatic Aberration）锁死线宽**。在 193 nm 处，熔融石英已极其逼近其电子吸收边，折射率色散异常陡峭（$\mathrm{d}n/\mathrm{d}\lambda \approx -1.6\times 10^{-3}\text{ nm}^{-1}$，约为可见光区的十倍以上）。投影物镜焦点随波长的轴向漂移近似满足 $\Delta z_{\mathrm{chrom}} \propto \frac{f}{n-1}\frac{\mathrm{d}n}{\mathrm{d}\lambda}\Delta\lambda$。自由运转的 ArF 准分子荧光带宽高达 **300–500 pm**，若直接入射 1.35 NA 镜头，焦点会被色散抹糊到完全无法成像！要使轴向色差远小于 50 nm 焦深，光源 $E_{95}$ 带宽必须被压缩 **1000 倍以上**至 **$\le 0.30\text{ pm}$（300 fm）**。

单腔激光器在塞入高损耗选频光栅后功率会暴跌至不可用。为此，全球两大 DUV 光源垄断厂商 **Cymer（已被 ASML 收购）** 与 **Gigaphoton（日本小松旗下）** 全面演进至**双腔解耦架构**：[[29]](#ref-cymer) [[30]](#ref-gigaphoton)
* **Cymer XLR 860ix** 采用**主振荡器 + 功率环形放大器（MO/PRA）**双腔设计：低功率 MO 腔内部署多级棱镜扩束器与高精度闪耀光栅（LNM 线宽压窄模块），专职产生 $E_{95} \approx 0.3\text{ pm}$ 的超纯种子光；随后注入 PRA 放大腔倍增至 **60–120 W 级输出**，并通过 DynaPulse / ADAPT 电子脉宽与带宽闭环实时消除脉间色差漂移；[[29]](#ref-cymer)
* **Gigaphoton GT65A / GT66A**（GigaTwin 注入锁定双腔平台）在 **6,000 Hz** 脉冲重频下输出 **60–90 W**，将晶圆平均 $E_{95}$ 光谱带宽死死锁在 **$300 \pm 1.5\text{ fm}$**，同时在 GT66A 中集成新型降散斑光学模块，使散斑对比度再降约 **30%**，直接降低先进多重曝光层的 LER/LWR 与 EPE。[[30]](#ref-gigaphoton)

### 2.2 材料吸收悬崖与 157 nm ($\mathrm{F}_2$) 惨败的凝聚态物理复盘

随着波长变短，单光子能量按 $E_\gamma = 1239.842 / \lambda\text{ (eV)}$ 急剧拉升，迅速触及人类所有可用光学透明固体的电子带隙（Bandgap）：
* **传统光学玻璃（硼硅酸盐等）**：带隙约 3.5–4.0 eV，365 nm 以下即完全不透明；
* **高纯合成熔融石英（$\mathrm{SiO}_2$）**：光学带隙约 $8.9\text{ eV}$，受 Urbach 吸收尾限制，透射悬崖落在 **~160 nm**。它在 248 nm（4.99 eV）堪称完美；到 **193.37 nm（6.41 eV）** 依然高度透明，但双光子吸收（$2 \times 6.41 = 12.82\text{ eV} > E_g$）会在数十亿次脉冲轰击下诱发硅氧键重组致密化（Compaction）与 E' 色心吸收，因此 ArF 镜头光通量最密集区域必须混用更耐辐照的单晶 $\mathrm{CaF}_2$；[[5]](#ref-levinson)
* **空气紫外吸收壁（~190 nm）**：波长低于 190 nm 即跨入**真空紫外（VUV）**，大气中 $\mathrm{O}_2$（Schumann-Runge 吸收带）与水蒸气剧烈吸光，整机光路被迫全密封充高纯氮气。

2000–2003 年，全球半导体联盟投入数十亿美元押注 **157.63 nm（$\mathrm{F}_2$，7.87 eV）**，最终遭遇“教科书式”的全线崩盘，背后是三道不可逾越的物理与产业死墙：
1. **$\mathrm{CaF}_2$ 空间色散本征双折射（NIST, 2001）**：157 nm 下熔融石英完全不透明，全部镜片只能改用高带隙（$E_g \approx 12.1\text{ eV}$）的单晶氟化钙 $\mathrm{CaF}_2$。经典晶体光学认为立方晶系（$O_h$ 点群）介电张量 $\varepsilon_{ij}(\omega)$ 必为各向同性标量。但 2001 年 NIST 的 Burnett、Levine 与 Shirley 通过精密实测与第一性原理计算震惊了全行业：当波长 $\lambda$ 缩短至接近晶格常数 $a$ 时，介电张量对波矢 $\mathbf{q}$ 的二阶**四极空间色散展开项 $O((a/\lambda)^2)$** 不再可忽略，导致立方 $\mathrm{CaF}_2$ 沿 $\langle 110\rangle$ 方向表现出高达 **$\sim 11\text{ nm/cm}$** 的**本征双折射（Intrinsic Birefringence）**——超出光刻投影物镜容限（$<1\text{ nm/cm}$）逾十倍！（而在 193 nm 下该效应随 $1/\lambda^2$ 衰减至约 $3.4\text{ nm/cm}$，尚可通过简单补偿克服）。[[8]](#ref-burnett01)
2. **防尘膜（Pellicle）键能崩溃**：7.87 eV 光子能量远超碳-碳键（~3.6 eV）与碳-氟键（~5.0 eV）的解离能，所有有机含氟聚合物防尘膜仅经受 **$\sim 5\text{--}10\text{ mJ/cm}^2$** 曝光即发生光解变黑碎裂，距量产寿命门槛（$\ge 1\text{ kJ/cm}^2$）相差五个数量级；转而研发数百微米厚的无机“硬质改性石英防尘膜”又引入了不可控的楔角光学畸变、重影与极高成本；[[7]](#ref-lin04)
3. **193 nm 水浸没式的降维绝杀（Burn J. Lin, TSMC 2004）**：2002–2004 年台积电林本坚力排众议推演并证实，只需在成熟 193 nm 末片透镜与晶圆之间注入折射率 $n = 1.4366$ 的超纯水，水中等效波长便直接降至 **$\lambda_{\mathrm{eff}} = 193.368/1.4366 = \mathbf{134.6\text{ nm}}$**，同时带来更宽的焦深，并 100% 沿用现成的 193 nm 激光器、石英镜头、有机防尘膜与光刻胶生态。157 nm 由此一夜出局。[[7]](#ref-lin04)

### 2.3 150–15 nm “光学吸收荒漠”与 13.5 nm EUV 唯一反射窗口

为何波长不能选在 100 nm、50 nm 或 30 nm？在极紫外至软 X 射线波段，物质的复折射率写为 $N(\lambda) = 1 - \delta(\lambda) + i\beta(\lambda)$，其中色散偏移量 $\delta$ 与吸收消光系数 $\beta$ 均极小（$n \approx 1$，无法做成折射透镜），同时由于光子能量正好落在几乎所有原子的价电子与浅芯电子电离连续谱中，几十纳米厚的任何固体薄膜都能将光吸收殆尽，而单界面正入射菲涅尔反射率 $R_0 \approx (\delta^2 + \beta^2)/4$ 低至 $10^{-4}$ 量级。[[9]](#ref-bakshi)

唯一出路是利用**周期性纳米多层膜的布拉格相长干涉**（$2 d_{\mathrm{eff}}\cos\theta = m\lambda$）：寻找一对在特定波长处“一种材料低吸收（作间隔层 Spacer）、另一种材料高光学反差（作反射层 Absorber）”的元素组合。在漫长的 150–15 nm 荒漠尽头，人类在 **13.5 nm** 处找到了一个堪称奇迹的物理窗口：[[9]](#ref-bakshi)
* **硅（Si）的 L 吸收边位于 12.4 nm**：在略长于 12.4 nm 的 **13.5 nm** 处，硅对极紫外光的吸收骤降至极低（完美 Spacer），与高电子密度的**钼（Mo）**交替沉积约 40–50 对周期 $d \approx 6.9\text{ nm}$（Mo 占比 $\Gamma \approx 0.4$，界面辅以原子级 $\mathrm{B}_4\mathrm{C}$ 阻挡层抑制 $\mathrm{MoSi}_2$ 互扩散）后，近法向峰值反射率可达 **~70%**；
* **锡（Sn）等离子体发射峰精准匹配**：激光轰击锡液滴产生电离态为 $\mathrm{Sn}^{8+}\text{--}\mathrm{Sn}^{14+}$ 的高温等离子体，其 $4d\text{--}4f$ 未分辨跃迁阵列（UTA）恰好在 **$13.5\text{ nm} \pm 1\%$** 窄带内集中释放辐射，转换效率（CE）高达 **5%–6%**（远超早期 Xe 气体源的 ~0.8%）。

**EUV 整机光能预算链（为什么 500 W 光源落到晶圆只剩几瓦？）**：
以 ASML **NXE:3800E** 为例：[[12]](#ref-asml-products) [[34]](#ref-asml-euv-specs)
1. 驱动激光：约 **30–40 kW** 工业 $\mathrm{CO}_2$ 激光器以 **62 kHz** 双脉冲模式击打直径 ~25–30 $\mu\mathrm{m}$ 的高速飞行熔融锡滴（预脉冲将其压扁为薄饼以提高吸收率，主脉冲激发等离子体）；
2. 中间焦点（IF）收集功率：经大型椭球收集镜汇聚后得到约 **~500 W** 可用 13.5 nm EUV 功率；
3. 整机多镜反射衰减：穿过照明光学、反射式掩模（含防尘膜双程透过率 $T_{\mathrm{pel}}^2 \approx 0.80$）与投影物镜共约 **$N = 10\text{--}11$ 片 Mo/Si 反射镜**，总光学透过率按 $0.70^{11} \approx \mathbf{1.98\%}$ 衰减；
4. 最终到达晶圆光刻胶表面的有效光功率仅剩 **~6–8 W**！

这也从第一性原理彻底解释了**为什么 6.7 nm 超极紫外（BEUV）长期停滞**（见图 5b）：6.7 nm 只能采用 **$\mathrm{La/B}_4\mathrm{C}$ 或 $\mathrm{LaN/B}$** 多层镜，其单周期厚度仅 ~3.4 nm（单层厚仅 1.7 nm，不过寥寥数层原子！），受严重的界面互扩散与化学反应制约，实验峰值反射率长期困在 **$R \approx 45\%\text{--}60\%$**。[[10]](#ref-beuv) 经过 11 面反射镜后，取典型 $R = 55\%$ 得 $0.55^{11} \approx \mathbf{0.14\%}$——**总光学透过率相对 Mo/Si 骤降 14.2 倍**；叠加 6.7 nm 更窄的布拉格反射带宽（$<0.6\%$ 导致 Gd/Tb 等离子体转换效率大跌）以及单光子能量翻倍（185.05 eV）引发的 $2\times$ 散粒噪声恶化，使得 ASML 与 Carl Zeiss 坚定选择了留在 13.5 nm 推进 High-NA / Hyper-NA。[[10]](#ref-beuv) [[11]](#ref-hyperna)

<figure class="technical-figure" id="fig-wavelength-cliffs">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig2_wavelength_material_cliffs.png" target="_blank" rel="noopener" aria-label="查看图 2：光刻波长演进与材料吸收悬崖大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig2_wavelength_material_cliffs.png" alt="对数坐标展示从 436 nm 到 6.7 nm 的光刻波长演进、单光子能量、熔融石英与氟化钙透射崖、150至15纳米光学吸收荒漠以及 13.5 nm Mo/Si 与 6.7 nm La/B4C 反射窗口" width="3570" height="1589" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 2．光刻波长演进的物理枷锁：光源离散能级、固体/气体吸收悬崖（$\mathrm{O}_2$ 190 nm、$\mathrm{SiO}_2$ 160 nm）、193i 水浸没等效波长跃迁（193 nm $\to$ 134.6 nm 绕开并终结 157 nm）、150–15 nm 全物质吸收荒漠，以及 13.5 nm Mo/Si 与 6.7 nm $\mathrm{La/B}_4\mathrm{C}$ 布拉格反射窗口。数据依据 NIST 光学常数、Burnett (2001) [[8]](#ref-burnett01)、Lin (2004) [[7]](#ref-lin04) 与 Bakshi (2018) [[9]](#ref-bakshi) 综合绘制（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

---

## 三、为什么 $\mathrm{NA}$ 锁定在当前数值？光刻机巨头架构拆解与物理极限

### 3.1 干式 0.93 与浸没式 1.35：几何墙、斯涅尔木桶效应与高折射率浸没流产核算

1. **干式 DUV 极限（$\mathrm{NA} = 0.93$）**：
   空气中 $n \approx 1.0$，$\mathrm{NA} = \sin\theta_{\max} < 1$ 是死物理上限。ASML 干式 KrF（XT:1060K）与干式 ArF（XT:1460 / NXT:1470）均锁定于 **0.93**（Canon FPA-6300ES6a KrF 为 0.86，FPA-5550iZ2 i-line 为 0.57）。[[12]](#ref-asml-products) [[32]](#ref-canon-duv) 当 $\mathrm{NA}=0.93$ 时，$\theta_{\max} = \arcsin(0.93) = \mathbf{68.4^\circ}$，若再推向 0.96–0.98，末片透镜口径按 $\tan\theta$ 发散、镜片-晶圆工作距离压缩至亚毫米级极易撞片、大掠射角在空气-光刻胶界面菲涅尔反射剧增，像差与玻璃成本失控。

2. **浸没式 DUV 极限（$\mathrm{NA} = 1.35$）的“木桶效应”**：
   光线依次穿越**末片透镜 $\to$ 浸没液体 $\to$ 光刻胶**时，依据斯涅尔定律（Snell's Law），光学不变量严格守恒：[[4]](#ref-mack) [[7]](#ref-lin04)
   $$
   n_{\mathrm{lens}}\sin\theta_{\mathrm{lens}} = n_{\mathrm{fluid}}\sin\theta_{\mathrm{fluid}} = n_{\mathrm{resist}}\sin\theta_{\mathrm{resist}} = \mathrm{NA}
   \implies \mathrm{NA}_{\max} < \min\!\left(n_{\mathrm{lens}},\, n_{\mathrm{fluid}},\, n_{\mathrm{resist}}\right).
   \tag{17}
   $$
   在 193.368 nm 处，各层折射率实测值为：
   * **超纯水（$\mathrm{H}_2\mathrm{O}$）**：$n \approx \mathbf{1.4366}$（**木桶最低短板**）；
   * **氟化钙（$\mathrm{CaF}_2$）**：$n \approx 1.5014$；
   * **合成熔融石英（$\mathrm{SiO}_2$）**：$n \approx 1.5608$；
   * **ArF 光刻胶**：$n \approx 1.70$；
   * **候选高折射率晶体 LuAG（$\mathrm{Lu}_3\mathrm{Al}_5\mathrm{O}_{12}$）**：$n \approx 2.14$。

   在 ASML **NXT:2100i** 与 Nikon **NSR-S636E** 上，$\mathrm{NA} = 1.35$ 对应的水中最大光线倾角为 $\theta_{\mathrm{water}} = \arcsin(1.35/1.4366) = \mathbf{70.0^\circ}$——恰好再次精准触碰与干式 0.93 完全一致的几何角度死线。[[12]](#ref-asml-products) [[31]](#ref-nikon)

3. **定量复盘：为何 Gen-2/Gen-3 高折射率浸没（$\mathrm{NA} = 1.55\text{--}1.65$）彻底失败？**
   2005–2008 年间，ASML、Carl Zeiss、DuPont 与 JSR 曾全力研发第二代环烷烃有机高折射率浸没液（如十氢化萘衍生物，$n \approx 1.64$）与第三代高折射率末片透镜晶体（HILLE，如 LuAG $n \approx 2.14$、尖晶石 $\mathrm{MgAl}_2\mathrm{O}_4$ $n \approx 1.92$），最终全线叫停，源于四重难以逾越的材料物理壁垒：[[13]](#ref-burnett05) [[14]](#ref-french07)
   * **热光像差（$\mathrm{d}n/\mathrm{d}T$）灾难**：液膜温度波动 $\Delta T$ 在厚度为 $t_{\mathrm{gap}}$（典型 ~1–2 mm）的间隙内引入波前光程误差 $\Delta W = t_{\mathrm{gap}} \left\lvert\frac{\mathrm{d}n}{\mathrm{d}T}\right\rvert \Delta T$。超纯水在 193 nm 处的 $|\mathrm{d}n/\mathrm{d}T| \approx 1.0\times 10^{-4}\text{ K}^{-1}$；而环烷烃有机液体高达 **$(5\text{--}8)\times 10^{-4}\text{ K}^{-1}$**（且热容低、吸收大，综合温漂敏感度高达水的 **8–15 倍**）。要使波前像差控制在 $\lambda/100 \approx 1.9\text{ nm}$ 以内，高速扫描晶圆表面微水膜内的局部温控精度必须优于 **$< 1\text{ mK}$（千分之一开尔文）**，工程上无法承受；[[14]](#ref-french07)
   * **193 nm 光化学分解与污染**：6.41 eV 强激光直接打断环烷烃 C–H / C–C 键，导致液体发黄吸光、在镜头底面沉积不可逆碳膜并产生纳米微气泡，同时与有机光刻胶互溶；
   * **高折射率晶体本征双折射**：NIST 实测证实，LuAG 在 193 nm 下的本征双折射高达 **$>30\text{--}50\text{ nm/cm}$**（是 157 nm $\mathrm{CaF}_2$ 的数倍！），且吸收损耗高、无法生长大尺寸无缺陷单晶；[[13]](#ref-burnett05)
   * **多重曝光 + EUV 截胡**：1.35 NA 水浸没叠加 SADP/SAQP 无需更换任何液体与镜头即已覆盖至 7 nm 节点，彻底终结了高折射率浸没路线。

### 3.2 光刻机巨头架构横评：ASML、Nikon、Canon 的三条工程道路

当 $\mathrm{NA}$ 突破 0.93 迈向 1.35 时，传统**全折射式（Dioptric）**物镜因所需的超高纯石英/$\mathrm{CaF}_2$ 镜片口径超过 350 mm、总玻璃厚度超 1 米而变得无法制造与消色差。**ASML（+ Carl Zeiss SMT）**与 **Nikon** 不约而同全面转向**同轴折反式（In-line Catadioptric）**投影物镜——在光路中引入精密凹面反射镜承担主要光焦度（反射镜天然零色差！），从而将高折射率玻璃口径与双折射风险大幅压缩。但三家光刻机巨头走出了极具特色的工程分支：[[12]](#ref-asml-products) [[31]](#ref-nikon) [[32]](#ref-canon-duv) [[33]](#ref-canon-nil) [[34]](#ref-asml-euv-specs)

| 厂商与旗舰机型 | 技术路线与波长 | $\mathrm{NA}$ / 缩小倍率 | 单曝分辨率 / 产能 / 套刻 | 核心光学、工件台与工程技术亮点 |
| :--- | :--- | :--- | :--- | :--- |
| **ASML TWINSCAN NXT:2100i** [[12]](#ref-asml-products) | ArF 水浸没 DUV（193 nm） | **1.35** / 4× | $\le 38\text{ nm}$ / **~295 wph** / 超高精度匹配 EUV | ZEISS 折反式 Starlith 物镜、双工件台（Dual-Stage 并行量测与曝光）、FlexRay 自由形态光源、多色对准与热控掩模台，外接 Cymer/Gigaphoton 90–120 W 窄线宽激光 |
| **Nikon NSR-S636E / S635E** [[31]](#ref-nikon) | ArF 水浸没 DUV（193 nm） | **1.35** / 4× | $\le 38\text{ nm}$ / **$\ge 280\text{ wph}$** / MMO $\le 2.1\text{ nm}$ | **Streamlign 平台**、同轴折反式物镜、**Local Fill 局部充水喷嘴**（高速扫描防拖尾滴漏）、Bird's Eye 编码器-干涉仪混合测距、增强型在线对准站 **iAS**（逐场前馈补偿 3D NAND 与 3D-IC 严重晶圆翘曲） |
| **Canon FPA-6300ES6a / 5550iZ2** [[32]](#ref-canon-duv) | KrF 248 nm / i-line 365 nm | **0.86** / **0.57**（4×） | $\le 90\text{ nm}$ / $\le 350\text{ nm}$ | 退出高风险 ArF-i 与 EUV 竞赛，深耕高性价比成熟逻辑、存储非关键层与先进封装市场 |
| **Canon FPA-1200NZ2C (NIL)** [[33]](#ref-canon-nil) | **纳米压印**（J-FIL 喷墨压印 + UV 固化） | **绕开瑞利公式** / **1:1** | **$\le 14\text{--}15\text{ nm}$**（5nm 级，目标 10 nm / 2nm 级）/ $\ge 80\text{ wph}$ / $\le 4\text{ nm}$ 套刻 | **彻底抛弃投影物镜与衍射极限**，采用 1:1 机械接触压印 + 压电/热控网格倍率修正，整机功耗仅为 EUV 约 1/10；核心挑战从光学转向 **1:1 电子束母版制造、模板寿命与接触式亚微米颗粒零缺陷控制** |
| **ASML TWINSCAN NXE:3800E** [[12]](#ref-asml-products) [[34]](#ref-asml-euv-specs) | Low-NA EUV（13.5 nm） | **0.33** / 4× | **~13.5 nm** / **~220 wph**（@30 mJ/cm²） | ~500 W 62 kHz Sn 液滴 LPP 光源、全反射 Mo/Si ZEISS 物镜，当前先进逻辑与 DRAM 绝对主力 |
| **ASML TWINSCAN EXE:5000 / 5200B** [[17]](#ref-vanschoot24) [[34]](#ref-asml-euv-specs) | High-NA EUV（13.5 nm） | **0.55** / **4×/8× 变形** | **~8.0 nm** / **175 wph**（EXE:5200B @50 mJ/cm²） | 首次采用 ZEISS **变形光学（Anamorphic Optics）**抑制掩模 3D 阴影，代价为半视场（$26\times 16.5\text{ mm}$），超大芯片需拼接曝光（Field Stitching） |

### 3.3 矢量偏振反转与焦深雪崩：高 $\mathrm{NA}$ 的电磁学惩罚

标量衍射理论假设任意角度汇聚的光束电场总是同向叠加。但当光刻胶内光线倾角 $\theta_{\mathrm{resist}} = \arcsin(\mathrm{NA}/n_r)$ 增大后，必须回归麦克斯韦矢量叠加：[[4]](#ref-mack) [[15]](#ref-flagello04)
* **TE 偏振**（电场垂直于入射面，即平行于线条方向）：两束对称光电场始终平行，$\vec{E}_1 \cdot \vec{E}_2 = 1$，干涉对比度恒保持 $100\%$；
* **TM 偏振**（电场在入射面内，即垂直于线条方向）：两束对称光电场夹角为 $2\theta_{\mathrm{resist}}$，干涉项乘以矢量因子：
  $$
  V_{\mathrm{TM}} = \vec{E}_1 \cdot \vec{E}_2 = \cos(2\theta_{\mathrm{resist}}) = 1 - 2\left(\frac{\mathrm{NA}}{n_r}\right)^2.
  \tag{18}
  $$
若不加偏振控制而使用自然非偏振光（50% TE + 50% TM），相对调制对比度退化为：

$$
C_{\mathrm{unpol}} = \frac{1 + \cos(2\theta_{\mathrm{resist}})}{2} = \cos^2\theta_{\mathrm{resist}} = 1 - \left(\frac{\mathrm{NA}}{n_r}\right)^2.
\tag{19}
$$

代入具体数值触目惊心（见图 3a）：
* **ArF-i 1.35 NA**（光刻胶 $n_r \approx 1.70$）：在 $\mathrm{NA} = 1.20$ 时 $\theta_{\mathrm{resist}}=45^\circ$、$V_{\mathrm{TM}}=0$（TM 条纹完全消失）；在 **$\mathrm{NA}=1.35$** 时 **$V_{\mathrm{TM}} = -0.261$**（发生**明暗对比度反转**！），若使用非偏振光，对比度直接暴跌至 **$C_{\mathrm{unpol}} = 0.369$**（损失 63.1% 调制深度）！因此所有 1.35 NA 浸没机台都必须配备高纯度方位角/切向 TE 偏振照明。[[15]](#ref-flagello04)
* **EUV 13.5 nm**（光刻胶折射率 $n_r \approx 0.97$）：在 0.33 NA 时 $V_{\mathrm{TM}} = +0.768$（偏振影响尚小）；到 High-NA 0.55 时跌至 $+0.357$；而到 **Hyper-NA 0.75** 时直接跌穿零点至 **$V_{\mathrm{TM}} = -0.196$**——跨入对比度反转区！更棘手的是，EUV 缺乏类似 DUV 的简单透射偏振波片，且 Mo/Si 多层镜本身在大入射角下对 s/p 偏振具有不同反射率与相位延迟（Retardance），极大推高了 Hyper-NA 光学设计难度。[[11]](#ref-hyperna)

与此同时，焦深发生二次方雪崩（图 3b，按精确式 2 取 $k_2=0.5$）：ArF Dry 0.93 为 **76.4 nm**，ArF-i 1.35 为 **51.1 nm**，EUV 0.33 NA 为 **60.2 nm**，**High-NA 0.55** 骤降至 **20.5 nm**（暴跌 $2.94\times$），**Hyper-NA 0.75** 更是压缩至仅 **10.0 nm**（暴跌 $6.02\times$）！

### 3.4 EUV 的专属 $\mathrm{NA}$ 枷锁：掩模三维阴影、变形光学与中心遮挡

反射式 EUV 掩模必须采用斜入射照明，主光线角（CRAO）需大于掩模端物镜孔径半角 $\arcsin(\mathrm{NA}/M)$ 才能避免入射光锥与反射光锥在空间重叠。[[16]](#ref-migura15)
* **0.33 NA（4× 等比缩小）**：掩模端孔径半角为 $\arcsin(0.33/4) = 4.73^\circ$，主光线角 $\mathrm{CRAO} = 6.0^\circ$，60–70 nm 厚 TaBN 吸收层的三维阴影（Mask 3D Shadowing）尚可通过 OPC 偏置与焦点微调补偿；
* **High-NA 0.55（4×/8× 变形缩小）**：若沿用 4× 等比缩小，掩模端半角飙升至 $\arcsin(0.55/4) = 7.90^\circ$，迫使 $\mathrm{CRAO} > 9^\circ\text{--}10^\circ$，TaBN 吸收层几何阴影将引发灾难性的横纵线条偏差（H-V Bias）、最佳焦面漂移（Telecentricity Error）与非对称对比度崩塌！因此 ZEISS 与 ASML 在 EXE:5000/5200 上将扫描方向（Y 轴）缩小倍率翻倍至 **8×**（非扫描 X 轴保持 4×），把 Y 方向掩模端半角压降至 $\arcsin(0.55/8) = 3.94^\circ$，成功将 $\mathrm{CRAO}$ 压回 **$5.3^\circ$**。[[16]](#ref-migura15) [[17]](#ref-vanschoot24) 配合 imec 与掩模供应链正在导入的**低 $n$ 相移吸收层（Low-n / Attenuated EUV Mask，如 Ru-Ta 或 TaCo 替代 TaBN）**，可显著压薄吸收层厚度、减弱 3D 阴影并提升 NILS；[[36]](#ref-lown-mask)
* **Hyper-NA 0.75 的四重光学噩梦**：除 10 nm 焦深与 TM 偏振反转外，大口径非球面反射镜（直径近 1 米、面形误差优于数十皮米）被迫采用**中心遮挡（Central Obscuration）**光瞳设计——光瞳中心被挖空会直接切掉特定中频衍射级次，诱发棘手的“禁戒节距（Forbidden Pitch）”问题。[[11]](#ref-hyperna) [[18]](#ref-imec-roadmap)

<figure class="technical-figure" id="fig-na-polarization-dof">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig3_na_vector_polarization_dof.png" target="_blank" rel="noopener" aria-label="查看图 3：高 NA 矢量偏振退化与焦深二次方雪崩大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig3_na_vector_polarization_dof.png" alt="左图展示 TE 与 TM 偏振矢量干涉因子随 NA 变化曲线，标出 ArF-i 1.35 与 EUV Hyper-NA 0.75 落入对比度反转区；右图展示精确非近轴焦深随 NA 呈超二次方衰减" width="3655" height="1465" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 3．高数值孔径 $\mathrm{NA}$ 的两大电磁反噬。(a) 矢量偏振干涉因子 $\cos(2\theta_{\mathrm{resist}})$ 随 $\mathrm{NA}$ 演化曲线，定量展示 ArF-i 1.35（$V_{\mathrm{TM}}=-0.261$，非偏振对比度腰斩至 $0.369$）与 EUV Hyper-NA 0.75（$V_{\mathrm{TM}}=-0.196$）的对比度反转；(b) 基于精确非近轴公式（2）（取 $k_2=0.5$）计算的实用焦深衰减曲线，标示出 High-NA 0.55（20.5 nm）与 Hyper-NA 0.75（10.0 nm）触发超薄光刻胶—散粒噪声正反馈的临界区域。自绘仿真图（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

---

## 四、工艺系数 $k_1$：演变规律、五大 RET 数学机制与 0.25 绝对极限证明

### 4.1 $k_1$ 的历史演变与“低 $k_1$ 惩罚”

$k_1 = CD\cdot\mathrm{NA}/\lambda$ 的本质是**把图形空间频率推向光学低通滤波截止边缘的激进程度**。其历史演变分为三个截然不同的物理阶段：[[4]](#ref-mack) [[5]](#ref-levinson)
* **超波长期（1980s–1990s，$k_1 \approx 0.70\text{--}0.85$）**：$0, \pm 1, \pm 3$ 等多级衍射光均入瞳，空中像陡峭如方波，$\mathrm{MEEF} \approx 1.0$，掩模版画什么晶圆就印什么；
* **亚波长 RET 期（2000s，$0.35 < k_1 < 0.50$）**：高阶衍射光全部被截断，拐角圆化、线端回缩与疏密偏差全面爆发，必须引入离轴照明、相移掩模与模型 OPC；
* **极限单次曝光期（当今先进制程，$k_1 \approx 0.27\text{--}0.33$）**：193i 1.35 NA 单曝 38–40 nm HP 对应 $k_1 = \mathbf{0.265\text{--}0.280}$；EUV 0.33 NA 单曝 13.5 nm HP 对应 $k_1 = \mathbf{0.330}$。此时 $\mathrm{MEEF}$ 飙升至 $3\text{--}5+$，工艺窗口面积急剧萎缩。

### 4.2 学术界与工业界压低 $k_1$ 的五大核心技术柱（数学机制剖析）

1. **离轴照明（OAI）与自由形态光源（FlexRay）**：
   由式（12）与式（13）已知，环形（Annular）、四极（Quadrupole）、偶极（Dipole）乃至由数千个可编程微镜构成的自由形态光源（如 ASML FlexRay），通过移除不产生一阶衍射调制的中心源点，将对比度与焦深同步拉升至极限。如图 5(a) 数值仿真所示，在 $k_1 = 0.30$ 处，传统圆盘照明（$\sigma=0.60$）对比度已彻底归零，而强偶极照明仍能保持 **$0.906$** 的超高对比度！[[19]](#ref-wong01)

2. **相移掩模（PSM，Levenson et al. 1982）的振幅匹配奇迹**：[[20]](#ref-levenson82)
   * **交替型相移掩模（Alt-PSM）**：让相邻透光缝产生 $\pi$ 相位差（振幅 $+1, -1$ 交替），周期翻倍为 $2P$，其直流分量 $a_0 \equiv 0$ 彻底消失！仅剩对称的 $\pm 1$ 级光在正入射下即实现空间频率倍增，直接将正入射极限从 $k_1=0.50$ 推至 $0.25$（工程痛点在于复杂二维版图存在相位分配冲突与双次曝光修剪成本）；
   * **衰减型相移掩模（Att-PSM，如 6% 透光率 MoSi）**：用复振幅透过率 $t_d = -\sqrt{0.06} \approx -0.245$ 的半透明相移膜取代完全不透明铬层。重新计算 1:1 光栅的傅里叶级数：
     $$
     a_0 = \frac{1 + t_d}{2} \approx \mathbf{0.378}, \qquad
     a_1 = \frac{1 - t_d}{\pi} \approx \mathbf{0.396}.
     \tag{20}
     $$
     惊人的巧合出现了——**6% Att-PSM 恰好令 $a_0$ 与 $a_1$ 几乎完全相等**！代入双光束对比度公式 $C = \frac{2 a_0 a_1}{a_0^2 + a_1^2} = \mathbf{0.999}$（见图 5a 顶部的红实线，暗谷光强几乎归零，NILS 飙升），且完全没有 Alt-PSM 的相位冲突问题，由此成为 DUV 工业界的绝对黄金标准！

3. **模型驱动 OPC 与亚分辨辅助图形（SRAF）**：
   孤立线条的傅里叶频谱是连续的 $\operatorname{sinc}$ 函数，在强离轴照明下因不同频率分量离焦相位无法互消而焦深极差（所谓“孤立-密集图形共同工艺窗口坍塌”）。通过在孤立线两侧精准排布细到自身不会显影的**亚分辨辅助图形（SRAF / Scattering Bars）**，强行将孤立线的连续频谱重塑为类周期离散级次，从而“借来”离轴照明的黄金角焦深红利。[[4]](#ref-mack) [[5]](#ref-levinson)

4. **计算光刻巅峰——SMO 与逆向光刻（ILT / cuLitho）**：
   * **光源-掩模联合优化（SMO）**：把自由形态光源像素权重 $S(\mathbf{s})$ 与掩模边段/像素联合作为优化变量，在霍普金斯/矢量成像正向模型下求解最大化公共工艺窗口（Common Process Window）与最小化 EPE 的非凸优化问题；
   * **逆向光刻技术（ILT）**：彻底抛弃沿用半个世纪的“曼哈顿横平竖直多边形”掩模，采用像素化或水平集（Level Set）梯度流反演麦克斯韦矢量方程，生成如等高线水波纹般的**曲线掩模（Curvilinear Mask）**（配合多电子束掩模写绘机 MBMW 消除传统 VSB 写绘时间爆炸，并依托 TSMC、ASML、Synopsys 与 NVIDIA 的 **cuLitho** GPU 平台实现全芯片加速），将单次曝光的 $k_1$ 工艺裕度榨干至物理天花板。[[19]](#ref-wong01) [[21]](#ref-culitho)

5. **材料非线性切割与多重曝光（Multiple Patterning）**：
   在材料端，利用化学放大胶（CAR）的陡峭溶解度曲线、负显影（NTD，发挥暗场掩模对窄沟槽与接触孔更高的 NILS 优势）以及高吸收金属氧化物胶（MOR）在模糊正弦光强下硬切垂直侧壁；[[22]](#ref-gallatin05) [[23]](#ref-imec-stochastics) 在工艺架构端，通过 **LELE / SADP / SAQP** 将空间频谱拆分至多张掩模，将 193i 的等效 $k_{1,\mathrm{eff}}$ 压低至 **$0.07\text{--}0.125$**。

### 4.3 严格证明：$k_{1,\min} = 0.25$ 绝对下限及其四重可突破边界

**定理**：在经典远场线性单次曝光光学系统中，无论照明光源形态与掩模复透过率函数如何任意构造，周期性等线宽/线距图形的工艺因子严格满足 $k_1 \ge 0.25$。[[3]](#ref-goodman) [[4]](#ref-mack)

**证明**：设自由空间波数 $k_0 = 2\pi/\lambda$。所有能穿过数值孔径为 $\mathrm{NA}$ 的投影物镜并在晶圆像面形成传播波的平面波分量，其横向波矢必受限于光瞳低通截止：

$$
\lvert k_x \rvert \le k_0 \mathrm{NA} = \frac{2\pi\mathrm{NA}}{\lambda}.
\tag{21}
$$

任意两束入瞳平面波 $E_1 e^{i k_{x,1} x}$ 与 $E_2 e^{i k_{x,2} x}$ 干涉产生的光强分布为：

$$
I(x) = \lvert E_1\rvert^2 + \lvert E_2\rvert^2 + 2\lvert E_1\rvert\lvert E_2\rvert\cos\!\big((k_{x,1}-k_{x,2})x + \Delta\phi\big).
\tag{22}
$$

因此，像面光强中可能出现的**最高空间角频率**严格受限于光瞳直径两端的最大波矢差：

$$
K_{\max} = \max\lvert k_{x,1} - k_{x,2}\rvert = 2 k_0 \mathrm{NA} = \frac{4\pi\mathrm{NA}}{\lambda}.
\tag{23}
$$

对应的最小光强空间周期为 $P_{\min} = 2\pi/K_{\max} = \lambda/(2\mathrm{NA})$，故等线宽半节距的绝对理论极限为：

$$
CD_{\min} = \frac{P_{\min}}{2} = \frac{\lambda}{4\mathrm{NA}} \implies \mathbf{k_{1,\min} = 0.25}. \qquad \square
\tag{24}
$$

在精确等于 $0.25$ 这一数学奇点上，光瞳有效重叠面积与调制传递函数 $\mathrm{MTF}$ 同步归零（图 5a 所有曲线最终全部汇聚归零于 $k_1 = 0.25$ 竖线），有效光通量与工艺窗口完全消失。上述铁律建立在四个隐含物理前提之上——**只要打破其中任意一项，即可在等效意义下突破 $0.25$**：

| 被打破的物理前提 | 代表技术路线 | 等效 $k_1$ 理论下限 | 产业量产现状与核心瓶颈 |
| :--- | :--- | :--- | :--- |
| **① 单次曝光** | 多重曝光（LELE / SADP / SAQP） | $0.25 / N$ | **唯一实现超大规模芯片量产的路径**；受制于多层套刻 EPE 与掩模成本暴增 |
| **② 光学投影衍射** | 纳米压印（Canon FPA-1200NZ2C NIL）[[33]](#ref-canon-nil) | 无光学衍射限制（取决于 1:1 电子束母版） | 已实现 14–15 nm 线宽（5nm 级）；受制于接触式颗粒缺陷与 1:1 模板制造 |
| **③ 线性单光子吸收** | 双光子/多光子光刻、STED 超分辨双光束光刻、光致变色吸收调制（AMOL） | 可远低于 $0.25$（受限于光化学模糊） | 实验室可刻出亚 10 nm 孤立结构；但需极高激光峰值功率或逐点扫描，吞吐量比芯片量产低数个数量级 |
| **④ 远场传播光 / 经典光场** | 表面等离激元近场倏逝波光刻（$|k_x| > k_0 n$）；$N$ 光子纠缠 NOON 态量子光刻 | 等效波长 $\lambda/N$，量子极限 $0.25/N$ | 倏逝波工作距离仅数纳米无法防碰撞高速扫描；纠缠光源功率与多光子吸收效率极低，仍处基础物理阶段 |

<figure class="technical-figure" id="fig-ret-throughput">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig5_k1_ret_euv_throughput.png" target="_blank" rel="noopener" aria-label="查看图 5：不同 RET 策略对比度演化与 EUV 多层镜透过率雪崩大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig5_k1_ret_euv_throughput.png" alt="左图展示五种 RET 照明与相移掩模策略下像面对比度随 k1 变化并全部汇聚归零于 k1=0.25 的曲线，右图展示 13.5 nm Mo/Si 与 6.7 nm La/B4C 光学链路总透过率随反射镜数 N 的指数衰减" width="3715" height="1465" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 5．低 $k_1$ 对比度挽救与 EUV 多层镜指数透过率墙。(a) 精确一维阿贝仿真展示五类 RET 策略的像面对比度随 $k_1$ 演化：正入射相干照明在 $k_1=0.50$ 垂直跌落，圆盘（$\sigma=0.6$）在 $0.3125$ 归零，强偶极将 $0.91$ 对比度维持至 $k_1=0.275$，叠加 6% Att-PSM 后因 $a_0\approx a_1$ 将对比度推至 $1.00$，但所有线性单曝曲线最终全部在 $k_1=0.25$ 物理奇点归零；(b) 多层布拉格镜总透过率 $R^N$ 随镜片数 $N$ 的指数雪崩，在 $N=11$ 处 13.5 nm Mo/Si（$1.98\%$）比 6.7 nm $\mathrm{La/B}_4\mathrm{C}$（$0.14\%$）高出 $14.2$ 倍。自绘仿真图（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

---

## 五、从第一性原理与晶圆厂实战定量推导 DUV 与 EUV 的终极极限

### 5.1 DUV（193i）的终极极限推导：从 39 nm 光学墙到 10 nm EPE/成本墙

1. **光学单次曝光天花板**：
   综合前文，DUV 的波长被 $\mathrm{SiO}_2$ 带隙与 157 nm 死局锁死在 $\lambda = 193.368\text{ nm}$，数值孔径被超纯水折射率 $n=1.4366$ 与高折射率液热光灾难锁死在 $\mathrm{NA} = 1.35$：
   * 纯光学绝对底线（$k_1=0.25$）：$CD_{\mathrm{th}} = 0.25 \times 193.368 / 1.35 = \mathbf{35.8\text{ nm}}$（Pitch 71.6 nm）；
   * 工业量产天花板（$k_1 \approx 0.272\text{--}0.280$，ASML NXT:2100i / Nikon NSR-S636E）：**$CD_{\mathrm{HVM}} \approx 38\text{--}40\text{ nm}$**（Pitch 76–80 nm）。[[12]](#ref-asml-products) [[31]](#ref-nikon)

2. **多重曝光（SAQP）的 EPE 定量预算与为何止步于 ~10 nm 半节距**：
   借助自对准双重成像（SADP，节距 ÷2）可印制 **~19.5–20 nm HP**（Pitch ~39–40 nm）；借助自对准四重成像（SAQP，节距 ÷4）可印制 **~10.0–10.5 nm HP**（Pitch ~20–21 nm，等效 $k_{1,\mathrm{eff}} \approx 0.07$）。

   为什么 DUV 不能继续靠八重成像（SAOP）或更多次 LELE 永远微缩？芯片良率的铁律是**边缘放置误差预算（Edge Placement Error, EPE）**：[[18]](#ref-imec-roadmap) [[23]](#ref-imec-stochastics)
   $$
   \mathrm{EPE} = \sqrt{\left(\frac{3\sigma_{\mathrm{CD}}}{2}\right)^2 + (3\sigma_{\mathrm{OVL,eff}})^2 + (3\sigma_{\mathrm{LWR}})^2 + (3\sigma_{\mathrm{spacer}})^2} + \Delta_{\mathrm{sys}}.
   \tag{25}
   $$
   对一层典型的 193i SAQP 关键金属或 DRAM 阵列表层做定量核算：
   * 即使顶配 193i 机台（NXT:2100i / NSR-S636E）单机套刻达 $1.1\text{--}2.1\text{ nm}$，但 SAQP 制作复杂二维电路需要 **1 张心轴掩模 + 两次 ALD 侧墙沉积刻蚀 + 3 至 5 张 Cut/Block 切断掩模**。多层 Cut 掩模叠加使有效套刻误差放大至 $3\sigma_{\mathrm{OVL,eff}} \approx 2.2\text{--}2.8\text{ nm}$；
   * 叠加上心轴与两次侧墙沉积/刻蚀传递的线宽误差 $3\sigma_{\mathrm{CD}}/2 \approx 1.0\text{ nm}$、线宽粗糙度 $3\sigma_{\mathrm{LWR}} \approx 1.8\text{ nm}$、两次侧墙交替产生的步进误差（Pitch Walking）$3\sigma_{\mathrm{spacer}} \approx 1.2\text{ nm}$ 以及系统偏置 $\Delta_{\mathrm{sys}} \approx 1.0\text{ nm}$；
   * 代入式（25）得总 $\mathrm{EPE} \approx \sqrt{1.0^2 + 2.5^2 + 1.8^2 + 1.2^2} + 1.0 \approx \mathbf{4.5\text{ nm}}$！

   在 **10 nm 半节距（10 nm 线宽 / 10 nm 间距）** 下，单边 $4.5\text{ nm}$ 的 EPE 意味着相邻两条金属线相向偏移即会直接撞击短路，良率断崖式归零！与此同时，单层掩模套数从 1 套暴增至 4–6 套，刻蚀与沉积步骤翻 4 倍，制造成本与周期彻底失控。

   * **晶圆厂实战印证**：全球存储三巨头中，**Micron（美光）** 是坚守纯 DUV 多曝最久的厂商，用 193i + SAQP 榨干至 **1β（1-beta）DRAM**（HBM3E / LPDDR5X 主力）；但跨越至下一代 **1γ（1-gamma）DRAM** 时，纯 DUV SAQP 彻底触顶，美光正式在 1γ 导入 13.5 nm EUV，一口气带来 ~30% 位密度跃升。[[24]](#ref-micron) 逻辑端的 **TSMC（N7+ $\to$ N5）** 与存储端的 **Samsung / SK hynix（1z / 1α DRAM）** 均在完全相同的 ~10–12 nm 半节距红线完成了向 EUV 的历史性切换。[[25]](#ref-tsmc-samsung-duv-euv)

### 5.2 EUV（13.5 nm）的终极极限推导：四重微观耦合物理壁垒

在纯光学维度，13.5 nm EUV 展现出清晰的演进阶梯：
* **Low-NA 0.33（NXE:3600D / 3800E）**：理论底线 $CD(0.25) = 10.2\text{ nm}$，量产单曝 **$13.5\text{ nm}$ HP**（Pitch 27 nm）；结合 EUV 双重曝光（DP）可推至 **~8.5–9.0 nm HP**（Pitch 17–18 nm）；
* **High-NA 0.55（EXE:5000 / 5200B）**：理论底线 $CD(0.25) = 6.1\text{ nm}$，量产单曝 **$8.0\text{ nm}$ HP**（Pitch 16 nm）；[[17]](#ref-vanschoot24)
* **Hyper-NA 0.75（ASML / ZEISS / imec 远期路线）**：理论底线 $CD(0.25) = 4.5\text{ nm}$，量产单曝 **~6.0 nm HP**（Pitch 12 nm）。[[11]](#ref-hyperna) [[18]](#ref-imec-roadmap)

然而从第一性原理出发，**EUV 的终极极限不再由经典阿贝衍射主导，而是撞上了四重高度耦合的量子、化学、力学与原子尺度壁垒**：

#### 壁垒一：光子散粒噪声（Photon Shot Noise）与亿级晶体管 $6\sigma$ 剂量墙
13.5 nm 单光子能量高达 **$E_\gamma = 91.84\text{ eV}$**，是 193.37 nm ArF 光子（$6.41\text{ eV}$）的 **$14.32$ 倍**。在标准剂量 $D = 30\text{ mJ/cm}^2 = 3.0\times 10^{-16}\text{ J/nm}^2$ 下，入射光子面密度为：

$$
\Phi_{\mathrm{EUV}} = \frac{D}{E_\gamma} = \frac{3.0\times 10^{-16}}{1.4714\times 10^{-17}} = \mathbf{20.39\text{ photons/nm}^2}
\qquad \big(\text{对比 ArF：}\mathbf{292.03\text{ photons/nm}^2}\big).
\tag{26}
$$

与此同时，High-NA（$\mathrm{DOF}\approx 20.5\text{ nm}$）与 Hyper-NA（$\mathrm{DOF}\approx 10.0\text{ nm}$）的浅焦深与显影毛细力倒塌限制（宽高比 $AR \le 2.0\text{--}2.5$）迫使光刻胶减薄至 **$h \approx 15\text{ nm}$**。[[23]](#ref-imec-stochastics) 由比尔-朗伯定律，实际吸收比例 $A_{\mathrm{abs}} = 1 - e^{-\alpha h}$：
* **传统化学放大胶 CAR**（$\alpha \approx 4.5\ \mu\mathrm{m}^{-1}$）：15 nm 膜厚仅吸收 **$6.5\%$** 光子；
* **金属氧化物胶 MOR**（含锡等高 EUV 吸收原子，$\alpha \approx 18\ \mu\mathrm{m}^{-1}$）：15 nm 膜厚吸收 **$23.7\%$** 光子。

更进一步，一块先进芯片包含数十亿个接触孔与晶体管栅极，随机缺陷率必须压至 $< 10^{-9}$（超过 $6\sigma$ 统计安全裕度）。设单像素（面积 $CD^2$）吸收光子泊松相对涨落需控制在 $\sigma_N/N_{\mathrm{abs}} \le 4.5\%$ 以内（对应 $N_{\mathrm{abs}} \ge 500$ 颗吸收光子），则可反推出维持良率所需的**最低曝光剂量 $D_{\min}(CD)$**（精确计算结果见表 3 与图 4b）：

$$
D_{\min}(CD) = \frac{N_{\mathrm{req}}\,E_\gamma}{CD^2\,(1 - e^{-\alpha h})} \propto \frac{1}{CD^2\,(1 - e^{-\alpha h})}.
\tag{27}
$$

| 特征半节距 $CD$（代表技术节点） | $30\text{ mJ/cm}^2$ 下 CAR ($15\text{ nm}$) $N_{\mathrm{abs}}$ / $1\sigma$ 涨落 | $30\text{ mJ/cm}^2$ 下 MOR ($15\text{ nm}$) $N_{\mathrm{abs}}$ / $1\sigma$ 涨落 | 达标 $N_{\mathrm{abs}}=500$ 所需 CAR 最低剂量 | 达标 $N_{\mathrm{abs}}=500$ 所需 MOR 最低剂量 |
| :--- | :--- | :--- | :--- | :--- |
| **13.0 nm**（0.33 NA SE） | $224.9$ / **$6.7\%$** | $815.3$ / **$3.5\%$** | $66.7\text{ mJ/cm}^2$ | **$18.4\text{ mJ/cm}^2$** |
| **8.0 nm**（High-NA 0.55 SE） | $85.2$ / **$10.8\%$** | $308.8$ / **$5.7\%$** | $176.1\text{ mJ/cm}^2$ | **$48.6\text{ mJ/cm}^2$** |
| **6.0 nm**（Hyper-NA 0.75 SE） | $47.9$ / **$14.4\%$** | $173.7$ / **$7.6\%$** | **$313.1\text{ mJ/cm}^2$** | **$86.4\text{ mJ/cm}^2$** |

**一个极其震撼的第一性原理验证**：对照上表与 ASML 官方机台标称规格——ASML Low-NA **NXE:3800E** 产能标定在 **$30\text{ mJ/cm}^2$**，而 High-NA **EXE:5200B**（8 nm 节点）官方标定剂量恰好拉升到了 **$50\text{ mJ/cm}^2$**——与我们从第一性原理推导出的 15 nm MOR 达标剂量 **$48.6\text{ mJ/cm}^2$** 误差不到 **3%**！[[34]](#ref-asml-euv-specs) 而当微缩逼近 Hyper-NA 6 nm 时，CAR 所需剂量暴涨至 $>300\text{ mJ/cm}^2$（机台产能直接瘫痪），即便 MOR 也需要 $86\text{--}100\text{ mJ/cm}^2$，倒逼 EUV 源功率冲向 **800–1000 W+**，直撞锡液滴热力学与收集镜寿命上限。这正是 Gallatin（2005）确立的 **RLS 铁三角定律** $D\cdot B^3\cdot\mathrm{LER}^2 \approx \mathrm{Constant}$ 的残酷体现。[[22]](#ref-gallatin05) [[23]](#ref-imec-stochastics)

#### 壁垒二：二次电子化学模糊的傅里叶调制衰减（Secondary Electron Blur）
与 DUV 光子（6.41 eV）直接共振激发特定化学键不同，**91.84 eV 的 EUV 光子远高于物质电离能（~10 eV）**。被吸收的光子电离原子并轰出 ~80 eV 初级光电子，在光刻胶内经非弹性级联碰撞产生 3–5 个低能二次电子，其空间热化扩散半径叠加光生酸扩散，形成标准差 $\sigma_{\mathrm{blur}} \approx \mathbf{1.5\text{--}2.5\text{ nm}}$ 的固有高斯模糊核（imec 专设 **AttoLab** 阿秒-皮秒实验室攻关这一微观物理过程）。[[23]](#ref-imec-stochastics)

在频域上，空中像与高斯化学模糊核卷积，使周期为 $P$ 的基频调制对比度乘以**不可逆的高斯衰减因子**：

$$
\mathrm{MTF}_{\mathrm{blur}}(P) = \exp\!\left[-2\pi^2 \left(\frac{\sigma_{\mathrm{blur}}}{P}\right)^2\right].
\tag{28}
$$

取典型有效模糊 $\sigma_{\mathrm{blur}} = 2.0\text{ nm}$ 定量代入式（28）：
* **0.33 NA（$P = 27\text{ nm}, CD = 13.5\text{ nm}$）**：$\mathrm{MTF}_{\mathrm{blur}} = \mathbf{89.7\%}$（轻微衰减）；
* **High-NA 0.55（$P = 16\text{ nm}, CD = 8.0\text{ nm}$）**：$\mathrm{MTF}_{\mathrm{blur}} = \mathbf{73.5\%}$（损失超四分之一对比度）；
* **Hyper-NA 0.75（$P = 12\text{ nm}, CD = 6.0\text{ nm}$）**：$\mathrm{MTF}_{\mathrm{blur}} = \mathbf{57.8\%}$（对比度近乎腰斩）；
* **假设强行推至 $P = 8\text{ nm}, CD = 4.0\text{ nm}$**：$\mathrm{MTF}_{\mathrm{blur}} = \mathbf{29.1\%}$——**即便投影物镜拥有无穷大 $\mathrm{NA}$，二次电子的随机散射也已将纳米线条彻底糊成一片**！

#### 壁垒三：焦深—超薄胶—毛细力倒塌三角与 壁垒四：硅原子晶格尺度
10–20 nm 焦深与毛细力高宽比上限（$AR = h/CD \le 2.0\text{--}2.5$）共同把光刻胶压薄至 $10\text{--}15\text{ nm}$，不仅恶性放大壁垒一的散粒噪声，还使光刻胶丧失传统干法刻蚀阻挡能力（迫使 imec 与晶圆厂导入直接金属刻蚀 DME、干法沉积金属氧化物光刻胶 Dry Resist 与低温硬掩模转移）。[[23]](#ref-imec-stochastics) 最后，单晶硅的晶格常数是 $a_0 = \mathbf{0.543\text{ nm}}$——6 nm 线宽仅跨越约 **11 个硅晶胞**，单原子台阶涨落即可引起近 $10\%$ 的尺寸抖动。

**终极推导结论**：四重微观壁垒协同锁死了 **13.5 nm EUV 单次曝光的终极物理与工程实用边界——收敛于 ~5.5–6.0 nm 半节距（11–12 nm 节距，即 Hyper-NA 0.75 附近）**。更深层次的芯片密度微缩将不再单纯依靠二维光刻平面压缩，而转向三维器件与系统集成（**CFET 互补场效应晶体管、背面供电 BSPDN、3D DRAM 与混合键合先进封装**）。[[18]](#ref-imec-roadmap) [[23]](#ref-imec-stochastics)

<figure class="technical-figure" id="fig-duv-euv-limits">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig4_duv_euv_physical_limits.png" target="_blank" rel="noopener" aria-label="查看图 4：DUV 与 EUV 终极极限全景与 EUV 光子散粒噪声墙大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig4_duv_euv_physical_limits.png" alt="左图对比 DUV 193i 与 EUV 0.33/0.55/0.75 NA 的光学理论底线与晶圆厂量产极限，右图展示 15 nm CAR 与 MOR 光刻胶在不同曝光剂量下吸收 EUV 光子泊松涨落随 CD 缩小的曲线" width="3774" height="1555" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 4．DUV 与 EUV 终极物理和工程极限全景。(a) DUV 193 nm（止步于 SAQP ~10.5 nm HP 的 EPE/成本墙）与 EUV 13.5 nm（0.33 SE/DP $\to$ High-NA 0.55 SE $\to$ Hyper-NA 0.75 SE）的纯光学理论底线与晶圆厂量产路线对比；(b) 基于式（26）泊松统计计算的 15 nm 光刻胶（CAR vs MOR）单像素吸收 EUV 光子散粒噪声曲线，标注随机缺陷高危墙（$>10\%$）与二次电子模糊/原子尺度下限。自绘仿真图（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

### 5.3 全球头部晶圆厂与研发机构在极限前沿的战略博弈全景

站在 0.33 NA EUV 多重曝光与单台造价 3.5–4.0 亿美元的 High-NA EUV（EXE:5200B）的十字路口，叠加半视场拼接（对 800 mm² 级超大 AI GPU Die 的产能折损与拼接带套刻挑战），全球五大晶圆厂与 imec 展现出截然不同的工程经济学判断：[[18]](#ref-imec-roadmap) [[23]](#ref-imec-stochastics) [[24]](#ref-micron) [[26]](#ref-intel-highna) [[27]](#ref-skhynix-highna) [[28]](#ref-tsmc-samsung-highna)

| 晶圆厂 / 研发机构 | 关键节点与目标产品 | 光刻战略选择 | 底层物理与工程经济逻辑 |
| :--- | :--- | :--- | :--- |
| **Intel Foundry** [[26]](#ref-intel-highna) | Intel 18A $\to$ **14A**（RibbonFET + PowerDirect） | **最激进导入 High-NA 0.55**（全球率先装机 EXE:5000 与生产级 EXE:5200） | 用单次曝光（8 nm HP / 16 nm Pitch）一步砍掉 0.33 NA EUV 多曝的套刻误差、随机缺陷累积与掩模周期，力争在 14A 实现工艺反超 |
| **SK hynix** [[27]](#ref-skhynix-highna) | 1c / 1d DRAM $\to$ **HBM4/5、DDR6** | **存储界首家装机生产级 EXE:5200B**（利川 M16 工厂） | DRAM 单元阵列极度规整且电容/位线接触密度压迫剧烈，High-NA 单曝可释放最高 ~1.7× 特征微缩与 ~2.9× 密度潜力，为 2028 年后次世代 AI 内存抢跑验证 |
| **TSMC** [[28]](#ref-tsmc-samsung-highna) | N2 / A16 $\to$ **A14** 初期 | **初期坚持 0.33 NA EUV 双重曝光 + ILT/cuLitho**，审慎延后 High-NA 全面量产 | 拥有全球最大规模的已折旧 0.33 NA EUV 机群与极致成熟的套刻/多曝良率控制；在 High-NA MOR 光刻胶、12 英寸掩模与半视场拼接生态完全降本前，0.33 NA DP 具备最优单位晶圆 ROI |
| **Samsung Foundry / Memory** [[28]](#ref-tsmc-samsung-highna) | 逻辑 SF2 / SF1.4；DRAM 1c | 逻辑 2nm/1.4nm 延续 **0.33 NA EUV 多曝**，计划 **~2030 年 1nm（A10）** 商用 High-NA；DRAM 端并行筹备 | 严控巨额资本开支与早期良率风险，等待 High-NA 掩模与防尘膜供应链成熟 |
| **Micron** [[24]](#ref-micron) | 1α / **1β** $\to$ **1γ DRAM** | 1β 为止**榨干纯 193i DUV SAQP**；**1γ 正式导入 0.33 NA EUV** | 以高良率量产实战精准划定了纯 193i DUV SAQP 在 ~10–12 nm 半节距处的 EPE 与成本终极死线 |
| **imec** [[18]](#ref-imec-roadmap) [[23]](#ref-imec-stochastics) | A14 / A10 / A7（CFET） | 300 mm 洁净室落地 **ASML EXE:5200**，联合 ASML/ZEISS 推进 **Hyper-NA 0.75** 与 **AttoLab** | 集中攻克 High/Hyper-NA 的底层物理死结：低 $n$ 相移掩模、MOR/干法光刻胶、直接金属刻蚀（DME）与 AI 随机缺陷热点预测 |

---

## 六、复算说明与读图口径

本文全部 5 张科学配图及所有定量推导（非近轴焦深增益 $1.780\times$、ArF-i 非偏振对比度 $0.369$、6% Att-PSM 对比度 $0.999$、二次电子高斯衰减 $\mathrm{MTF}_{\mathrm{blur}}$、$N_{\mathrm{abs}}=500$ 最低剂量曲线及 11 镜 $R^N$ 透过率）均由随文开源脚本 [simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py) 直接计算生成，下载后执行 `python3 simulate.py` 即可完整复现：

| 图表 | 物理模型与关键参数口径 |
| :--- | :--- |
| [图 1：阿贝光瞳与空间像仿真](/assets/images/rayleigh-duv-euv-limits/fig1_abbe_rayleigh_first_principles.png) | 一维标量薄掩模 1:1 周期光栅（$m \in [-15, 15]$），阿贝相干源点离散求和；圆盘照明 $\sigma=0.6$（2D 弦长权重），偶极照明 $\sigma \in [0.84, 0.96]$。 |
| [图 2：波长演进与材料吸收崖](/assets/images/rayleigh-duv-euv-limits/fig2_wavelength_material_cliffs.png) | 单光子能量精确取 $hc/e = 1239.842\text{ eV}\cdot\text{nm}$；材料透射/反射包络对应 $\mathrm{SiO}_2$（~160 nm）、$\mathrm{CaF}_2$（~130 nm）、Mo/Si（13.5 nm 峰值 ~70%，Si L-edge 12.4 nm）与 $\mathrm{La/B}_4\mathrm{C}$（6.7 nm 峰值 ~55%）。 |
| [图 3：矢量偏振与精确高 NA 焦深](/assets/images/rayleigh-duv-euv-limits/fig3_na_vector_polarization_dof.png) | 左图按 $V_{\mathrm{TM}} = 1 - 2(\mathrm{NA}/n_r)^2$ 计算（ArF 胶 $n_r=1.70$，EUV 胶 $n_r=0.97$）；右图按精确非近轴焦深 $\mathrm{DOF} = k_2\lambda/[2(n-\sqrt{n^2-\mathrm{NA}^2})]$ 取 $k_2=0.5$（水 $n=1.4366$，空气/真空 $n=1.0$）。 |
| [图 4：DUV/EUV 极限与散粒噪声墙](/assets/images/rayleigh-duv-euv-limits/fig4_duv_euv_physical_limits.png) | 左图纯光学底线取 $k_1=0.25/N$；右图取 $h=15\text{ nm}$，CAR $\alpha=4.5\ \mu\mathrm{m}^{-1}$（吸收率 6.5%），MOR $\alpha=18\ \mu\mathrm{m}^{-1}$（吸收率 23.7%），按 $1/\sqrt{\Phi_{\mathrm{EUV}}\cdot CD^2 \cdot (1-e^{-\alpha h})}$ 计算相对泊松涨落。 |
| [图 5：RET 对比度演化与 EUV $R^N$ 雪崩](/assets/images/rayleigh-duv-euv-limits/fig5_k1_ret_euv_throughput.png) | 左图在 $k_1 \in [0.252, 0.72]$ 逐点数值积分五类 RET 照明/相移掩模（6% Att-PSM 取 $t_d=-\sqrt{0.06}$）；右图按 $T=R^N$ 对数绘制 $N\in[1,13]$ 的总光强透过率。 |

---

## 参考文献与产业技术资料

资料按证据来源分为三类：**经典权威教材与光学专著**、**里程碑学术论文（PRB/IEEE/SPIE/JM3）**，以及**光刻机/光源设备厂商与晶圆厂/研发机构官方技术文档**。

### A. 经典权威教材与光学专著
1. <span id="ref-abbe"></span> Abbe, E. “Beiträge zur Theorie des Mikroskops und der mikroskopischen Wahrnehmung.” *Archiv für mikroskopische Anatomie* 9, 413–468, 1873.
2. <span id="ref-born-wolf"></span> Born, M. 与 Wolf, E. *Principles of Optics: Electromagnetic Theory of Propagation, Interference and Diffraction of Light*, 7th ed. Cambridge University Press, 1999.
3. <span id="ref-goodman"></span> Goodman, J. W. *Introduction to Fourier Optics*, 4th ed. W. H. Freeman / Macmillan Learning, 2017.
4. <span id="ref-mack"></span> Mack, C. A. *Fundamental Principles of Optical Lithography: The Science of Microfabrication*. Chichester: John Wiley & Sons, 2007. ISBN: 978-0-470-01893-4.
5. <span id="ref-levinson"></span> Levinson, H. J. *Principles of Lithography*, 4th ed. Bellingham: SPIE Press, 2019. [DOI](https://doi.org/10.1117/3.2528557)
6. <span id="ref-rayleigh"></span> Lord Rayleigh (Strutt, J. W.). “Investigations in optics, with special reference to the spectroscope.” *Philosophical Magazine* Series 5, 8(49), 261–274, 1879.
7. <span id="ref-lin04"></span> Lin, B. J. “Immersion lithography and its impact on semiconductor manufacturing.” *JM3* 3(3), 377–395, 2004. [DOI](https://doi.org/10.1117/1.1756917)
8. <span id="ref-burnett01"></span> Burnett, J. H., Levine, Z. H. 与 Shirley, E. L. “Intrinsic birefringence in calcium fluoride and barium fluoride.” *Physical Review B* 64(24), 241102(R), 2001. [DOI](https://doi.org/10.1103/PhysRevB.64.241102)
9. <span id="ref-bakshi"></span> Bakshi, V. (Ed.). *EUV Lithography*, 2nd ed. Bellingham: SPIE Press, 2018. [DOI](https://doi.org/10.1117/3.2305675)

### B. 里程碑学术论文（SPIE / IEEE / Optics Letters / JM3）
10. <span id="ref-beuv"></span> Kuznetsov, D. S., Yakshin, A. E., Sturm, J. M. 等. “High-reflectance La/B-based multilayer mirror for 6.x nm wavelength.” *Optics Letters* 40(16), 3778–3781, 2015（及 Beyond-EUV 6.7 nm 多层膜反射率与界面互扩散研究）.
11. <span id="ref-hyperna"></span> ASML & Carl Zeiss SMT. *Hyper-NA (0.75 NA) EUV Lithography Feasibility and Optics Roadmap*. SPIE Advanced Lithography + Patterning, 2024–2026.
12. <span id="ref-asml-products"></span> ASML. *Official Product Specifications: TWINSCAN XT:1060K (KrF 0.93 NA), NXT:1470 (ArF Dry 0.93 NA), NXT:2100i (ArF Immersion 1.35 NA), NXE:3800E (0.33 NA EUV), EXE:5000 / EXE:5200 (0.55 NA High-NA EUV)*. [ASML 官网](https://www.asml.com/en/products)
13. <span id="ref-burnett05"></span> Burnett, J. H., Kaplan, S. G., Shirley, E. L. 等. “High-index optical materials for 193-nm immersion lithography.” *Proc. SPIE* 5754, 611–621, 2005（LuAG $n\approx 2.14$ 与本征双折射实测评估）.
14. <span id="ref-french07"></span> French, R. H. 等. “High-index immersion lithography with second-generation immersion fluids to enable numerical apertures of 1.55 for cost-effective 32-nm half-pitches.” *JM3* 6(3), 031002, 2007（环烷烃高折射率液体热光系数与光解稳定性分析）.
15. <span id="ref-flagello04"></span> Flagello, D. G., Arnold, B., Hansen, S. 等. “Optical lithography in the sub-50nm regime.” *Proc. SPIE* 5377, 2004（Hyper-NA 矢量偏振成像与 TE/TM 对比度反转分析）.
16. <span id="ref-migura15"></span> Migura, S., Kneer, B., Neumann, J. T., Kaiser, W. (Carl Zeiss SMT) 与 van Schoot, J. (ASML). “Anamorphic high-NA EUV lithography optics.” *Proc. SPIE* 9661, 96610T, 2015.
17. <span id="ref-vanschoot24"></span> van Schoot, J., van Ballegoij, R., Butler, H. 等 (ASML & Carl Zeiss SMT). “Next step in Moore's law: high NA EUV system overview and first imaging and overlay performance.” *JM3* 24(1), 011009, 2024. [DOI](https://doi.org/10.1117/1.JMM.24.1.011009)
18. <span id="ref-imec-roadmap"></span> imec. *Patterning Roadmap: Extending EUV Lithography with High-NA (0.55) and Hyper-NA (0.75) into the Ångström Era*. [imec 官网](https://www.imec-int.com)
19. <span id="ref-wong01"></span> Wong, A. K. *Resolution Enhancement Techniques in Optical Lithography*. Bellingham: SPIE Press, 2001. [DOI](https://doi.org/10.1117/3.401208)
20. <span id="ref-levenson82"></span> Levenson, M. D., Viswanathan, N. S. 与 Simpson, R. A. “Improving resolution in photolithography with a phase-shifting mask.” *IEEE Transactions on Electron Devices* 29(12), 1828–1836, 1982. [DOI](https://doi.org/10.1109/T-ED.1982.21037)
21. <span id="ref-culitho"></span> TSMC, ASML, Synopsys & NVIDIA. *GPU-Accelerated Computational Lithography (cuLitho) and Curvilinear Inverse Lithography Technology (ILT) Technical Disclosures*. SPIE Advanced Lithography / TSMC Technology Symposium, 2023–2025.
22. <span id="ref-gallatin05"></span> Gallatin, G. M. “Resist blur and line edge roughness.” *Proc. SPIE* 5754, 38–52, 2005（奠定光刻 RLS 三角权衡定律）.

### C. 晶圆厂、研发机构与光刻机/光源厂商官方技术资料
23. <span id="ref-imec-stochastics"></span> imec. *Tackling EUV Stochastics, Thin-Resist Metal-Oxide Photoresists (MOR), Direct Metal Etching (DME), and AttoLab EUV Ionization Physics*（含 300 mm 洁净室 ASML EXE:5200 集成技术报告）. [imec 官网](https://www.imec-int.com)
24. <span id="ref-micron"></span> Micron Technology. *1β (1-beta) DRAM Advanced DUV Multi-Patterning Architecture* & *1γ (1-gamma) DRAM Node Transition to EUV Lithography*. [Micron 官网](https://www.micron.com)
25. <span id="ref-tsmc-samsung-duv-euv"></span> TSMC Technology Symposium & Samsung Foundry / Memory Technical Disclosures: *Logic and DRAM Transition from 193i SAQP to 0.33 NA EUV Lithography (N7+/N5 & 1z/1α DRAM)*.
26. <span id="ref-intel-highna"></span> Intel Foundry. *ASML TWINSCAN EXE:5000 / EXE:5200 High-NA EUV Deployment for Intel 14A RibbonFET and PowerDirect Nodes*. [Intel Newsroom](https://www.intel.com)
27. <span id="ref-skhynix-highna"></span> SK hynix. *Installation of Industry's First Production-Grade High-NA EUV System (ASML TWINSCAN EXE:5200B) at M16 Fab for Next-Generation DRAM and HBM Scaling*. [SK hynix Newsroom](https://news.skhynix.com)
28. <span id="ref-tsmc-samsung-highna"></span> TSMC (N2 / A14) & Samsung Foundry (SF2 / SF1.4 / 1nm). *Official Process Roadmap Disclosures on 0.33 NA EUV Multi-Patterning vs. High-NA 0.55 EUV Adoption Timing*, 2024–2026.
29. <span id="ref-cymer"></span> Cymer (an ASML company). *XLR 860ix / XLR Series ArF Immersion Dual-Chamber Excimer Laser Technical Specifications (60–120 W, ~0.3 pm E95 Bandwidth, DynaPulse/ADAPT)*. [ASML / Cymer](https://www.asml.com)
30. <span id="ref-gigaphoton"></span> Gigaphoton Inc. (Komatsu Group). *GT65A / GT66A GigaTwin ArF Immersion Excimer Laser Technical Releases (6 kHz, 60–90 W, 300 ± 1.5 fm E95, Speckle Reduction)*. [Gigaphoton 官网](https://www.gigaphoton.com)
31. <span id="ref-nikon"></span> Nikon Corporation / Nikon Precision. *NSR-S635E & NSR-S636E ArF Immersion Lithography Scanners (Streamlign Platform, 1.35 NA Catadioptric Optics, Local Fill Nozzle, Enhanced iAS, ≥280 wph, ≤38 nm Resolution)*. [Nikon 官网](https://www.nikon.com) · [Nikon Precision](https://www.nikonprecision.com)
32. <span id="ref-canon-duv"></span> Canon Inc. *FPA-6300ES6a (KrF 248 nm, NA 0.50–0.86, ≤90 nm) & FPA-5550iZ2 (i-line 365 nm, NA 0.45–0.57, ≤350 nm) Semiconductor Lithography Systems*. [Canon Global](https://global.canon)
33. <span id="ref-canon-nil"></span> Canon Inc. *FPA-1200NZ2C Nanoimprint Lithography (NIL) System Official Release & Technical Specifications (1:1 Mechanical Transfer, ≤14–15 nm Linewidth / 5nm-Class, ≤4 nm Overlay, ≥80 wph)*. [Canon Global](https://global.canon)
34. <span id="ref-asml-euv-specs"></span> ASML. *TWINSCAN NXE:3800E (~500 W LPP Sn Source @ 62 kHz, 220 wph @ 30 mJ/cm²) and TWINSCAN EXE:5200B (0.55 NA High-NA, 175 wph @ 50 mJ/cm²) Technical Briefings*, 2024–2026. [ASML 官网](https://www.asml.com)
35. <span id="ref-wong00"></span> Wong, A. K., Ferguson, R. A. 与 Mansfield, S. M. “The mask error factor in optical lithography.” *IEEE Transactions on Semiconductor Manufacturing* 13(2), 235–242, 2000. [DOI](https://doi.org/10.1109/66.843639)
36. <span id="ref-lown-mask"></span> Van Look, L. 等 (imec). “Experimental imaging comparison at 0.55 NA of a low-reflectivity low-n mask to a standard Ta-based EUV mask.” *Proc. SPIE* 13979, 139791I, 2026; 及 Takahata, Y. 等. *JM3* 23(4), 044401, 2024. [DOI](https://doi.org/10.1117/1.JMM.23.4.044401)
