---
layout: post
read_time: true
show_date: true
title: "从第一性原理拆解光刻公式 CD = k₁λ/NA：DUV 与 EUV 的物理和工程极限"
date: 2026-12-03 23:55:00 +0800
last_modified_at: 2026-12-04
author: 端点星日志
description: "从阿贝衍射成像与空间低通滤波出发推导经典光刻公式 CD = k₁λ/NA 及精确高 NA 焦深，结合 ASML、Nikon、Canon、Carl Zeiss、Cymer、Gigaphoton 设备资料与 imec、Intel、TSMC、Samsung、SK hynix、Micron 工艺路线，定量推导出 DUV 与 EUV 的终极物理与工程极限。"
categories: [光学成像]
tags: [光学, 计算光刻, DUV, EUV, High-NA EUV, 工艺窗口]
toc: true
mathjax: true
---

半导体光刻分辨率由经典的瑞利第一公式刻画：

$$
CD = k_1 \frac{\lambda}{\mathrm{NA}}.
\tag{1}
$$

其中 $CD$ 为最小可分辨特征尺寸（在等线宽/线距图形中定义为半节距 Half-Pitch，$CD = P/2$），$\lambda$ 为曝光波长，$\mathrm{NA}$ 为投影物镜数值孔径，$k_1$ 为表征照明、掩模、偏振与光刻胶工艺综合能力的无量纲因子。

但在真实晶圆厂里，单看式（1）会误以为“只要拼命把 $\mathrm{NA}$ 做大就能无限微缩”。任何分辨率决策都受制于它的孪生方程——**瑞利第二公式（焦深 Depth of Focus, DOF）**：

$$
\mathrm{DOF} = \frac{k_2 \lambda}{2\left(n - \sqrt{n^2 - \mathrm{NA}^2}\right)} \xrightarrow{\mathrm{NA}\ll n} k_2 \frac{n\lambda}{\mathrm{NA}^2}.
\tag{2}
$$

过去半个世纪，从经典教材、光学物理论文，到 **ASML、Nikon、Canon、Carl Zeiss SMT、Cymer、Gigaphoton** 的机台工程演进，再到 **imec、Intel、TSMC、Samsung、SK hynix、Micron** 的量产路线博弈，本质上都是围绕 $\lambda$、$\mathrm{NA}$、$k_1$ 与 $\mathrm{DOF}$ 四个物理量之间展开的极限压榨。下文从第一性原理出发，逐一推演它们的物理来源、工程枷锁，以及 DUV 与 EUV 的终极边界。

---

## 一、第一性原理推导：光刻是“空间频谱的低通滤波”

### 1.1 阿贝二次傅里叶成像与衍射截断

当掩模版（Reticle/Mask）上的图形尺寸缩小至接近甚至小于光波长 $\lambda$ 时，电磁波绕过图形边缘发生剧烈衍射，几何光学的“影子投影”模型失效。投影光刻成像严格遵循 1873 年恩斯特·阿贝（Ernst Abbe）建立的衍射成像理论与现代傅里叶光学。[[1]](#ref-abbe) [[2]](#ref-born-wolf) [[3]](#ref-goodman)

考虑周期为 $P$ 的一维 1:1 密集光栅掩模（$CD = P/2$）。当单色平面波以角度 $\theta_{\mathrm{in}}$ 入射掩模时，整个投影成像过程等价于**两次空间傅里叶变换**：[[3]](#ref-goodman) [[4]](#ref-mack)

1. **掩模面 $\to$ 投影物镜光瞳面（正傅里叶变换）**：周期光栅将入射波分裂为离散衍射级次（$m = 0, \pm 1, \pm 2, \dots$），出射角 $\theta_m$ 满足光栅方程：
   $$
   n \sin\theta_m - n \sin\theta_{\mathrm{in}} = m \frac{\lambda}{P}.
   \tag{3}
   $$
   在光瞳面上，第 $m$ 级衍射光对应空间频率 $f_m = m/P$。其中 $0$ 级光仅携带直流平均光强（不含任何明暗条纹调制信息），$\pm 1$ 级光携带基频轮廓，高阶（$\lvert m\rvert \ge 2$）衍射光负责把正弦波形修饰成陡峭方波。

2. **光瞳面 $\to$ 晶圆像面（低通滤波与逆傅里叶变换）**：投影物镜有限孔径由数值孔径 $\mathrm{NA} = n\sin\theta_{\max}$ 表征。在频域上，物镜是一个**截止空间频率为 $f_c = \mathrm{NA}/\lambda$ 的圆形低通滤波器**——只有满足 $\lvert n\sin\theta_m\rvert \le \mathrm{NA}$ 的衍射级次能进入物镜并在晶圆表面相干叠加形成空中像（Aerial Image），其余高频衍射光全部被物理截断。[[3]](#ref-goodman) [[5]](#ref-levinson)

### 1.2 从干涉重建导出 $CD = k_1\lambda/\mathrm{NA}$

要在晶圆上还原周期为 $P$ 的明暗图形，**光瞳中至少必须同时收集到两个相邻衍射级次并发生相干干涉**（仅剩 $0$ 级光时，像面为一片均匀亮斑）：[[4]](#ref-mack)

* **正入射相干照明（$\theta_{\mathrm{in}} = 0$）**：$0$ 级光居中，$\pm 1$ 级光对称分布两侧，临界条件为：
  $$
  n\sin\theta_{\pm 1} = \frac{\lambda}{P} \le \mathrm{NA}
  \implies P_{\min} = \frac{\lambda}{\mathrm{NA}}
  \implies CD_{\min} = \frac{P_{\min}}{2} = 0.50\,\frac{\lambda}{\mathrm{NA}}.
  \tag{4}
  $$
* **极限离轴斜入射（Extreme OAI）**：令入射光倾斜至光瞳边缘（$n\sin\theta_{\mathrm{in}} = \mathrm{NA}$），使 $0$ 级光擦着光瞳一侧边缘进入、$-1$ 级光恰好擦着对侧边缘进入，形成双光束干涉：
  $$
  n\sin\theta_0 - n\sin\theta_{-1} = 2\mathrm{NA} = \frac{\lambda}{P}
  \implies P_{\min} = \frac{\lambda}{2\mathrm{NA}}
  \implies CD_{\min} = \frac{P_{\min}}{2} = 0.25\,\frac{\lambda}{\mathrm{NA}}.
  \tag{5}
  $$

1879 年瑞利勋爵（Lord Rayleigh）针对非相干双点光源推导了艾里斑判据 $r = 0.61\lambda/\mathrm{NA}$。[[6]](#ref-rayleigh) 光刻工程界沿用这一形式，把除 $\lambda$ 与 $\mathrm{NA}$ 之外的所有光学与化学工艺因素（部分相干度 $\sigma$、光源形态、偏振态、掩模相位与三维形貌、光刻胶非线性显影阈值）统一归入无量纲系数 $k_1$，即得式（1）。

<figure class="technical-figure" id="fig-abbe-rayleigh">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig1_abbe_rayleigh_first_principles.png" target="_blank" rel="noopener" aria-label="查看图 1：阿贝光瞳滤波与空间像数值仿真大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig1_abbe_rayleigh_first_principles.png" alt="左图展示正入射与极限离轴照明下的物镜光瞳滤波几何，右图展示一维傅里叶光学仿真中 k1 从 0.80 降至 0.26 时空中像对比度的演化" width="3715" height="1495" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 1．阿贝光瞳空间频谱滤波与一维傅里叶光学仿真。(a) 正入射三光束干涉最大频移为 $\mathrm{NA}/\lambda$（$k_{1,\min}=0.50$），极限离轴双光束干涉跨满光瞳直径 $2\mathrm{NA}/\lambda$（$k_{1,\min}=0.25$）；(b) 基于阿贝源点积分对 1:1 二元光栅的数值仿真：传统圆盘照明（$\sigma=0.6$）在 $k_1$ 从 $0.80$ 降至 $0.40$ 时对比度由 $0.96$ 跌至 $0.52$，引入偶极离轴照明后 $k_1=0.30$ 对比度回升至 $0.91$，但在 $k_1=0.26$ 逼近 $0.25$ 物理墙时对比度骤降至 $0.37$。自绘仿真图（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

### 1.3 精确高 $\mathrm{NA}$ 焦深推导

当晶圆偏离最佳焦面 $\Delta z$ 时，倾角为 $\theta$ 的边缘光线相对轴向光线的光程差（OPD）为：[[4]](#ref-mack) [[7]](#ref-lin04)

$$
\mathrm{OPD} = n\Delta z (1 - \cos\theta) = \Delta z\left(n - \sqrt{n^2 - \mathrm{NA}^2}\right).
\tag{6}
$$

取单侧允许最大光程差 $|\mathrm{OPD}| \le k_2\lambda/4$（量产严苛工艺通常取 $k_2 \approx 0.5$，对应 $\pm\lambda/8$ 容限），全焦深 $\mathrm{DOF} = 2|\Delta z_{\max}|$ 即导出式（2）。它直接说明：**提高 $\mathrm{NA}$ 只换来分辨率的一阶线性改善，焦深却按超二次方速率崩塌**；而引入高折射率浸没介质 $n$ 在相同 $\mathrm{NA}$ 下可使焦深近似放大 $n$ 倍以上。[[7]](#ref-lin04)

---

## 二、为什么 DUV 波长锁定于 248/193 nm？为何不能是别的波长？

光刻波长并非连续可调，而是被自然界锁死在极少数离散量子窗口上：

| 光刻世代 | 光源类型与主流供应商 | 精确波长 $\lambda$ | 单光子能量 $E_\gamma$ | 光学体系与核心材料 | 工业归宿 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| UV 紫外 | 高压汞灯原子谱线 | g-line **435.8 nm** / i-line **365.4 nm** | 2.84 / 3.39 eV | 传统光学玻璃透射 | 成熟服役（封装/功率/面板） |
| DUV 深紫外 | **KrF** 准分子激光（Cymer / Gigaphoton） | **248.35 nm** | 4.99 eV | 合成熔融石英（$\mathrm{SiO}_2$）透射 | 非关键层与 3D NAND 主力 |
| DUV 深紫外 | **ArF** 准分子激光（Cymer / Gigaphoton） | **193.368 nm** | 6.41 eV | $\mathrm{SiO}_2$ + $\mathrm{CaF}_2$ 折反式物镜 | **透射光学终极终点**（水浸没等效 134.6 nm） |
| VUV 真空紫外 | **$\mathrm{F}_2$** 分子激光 | **157.63 nm** | 7.87 eV | 全单晶 $\mathrm{CaF}_2$ + 充氮吹扫 | **2003–2004 年全行业放弃** |
| EUV 极紫外 | 锡（Sn）激光等离子体（ASML Cymer） | **13.50 nm** | 91.84 eV | 高真空 + Mo/Si 多层布拉格反射镜 | 先进逻辑与前沿 DRAM 主力 |
| BEUV 超极紫外 | 钆/铽（Gd/Tb）等离子体 | **~6.70 nm** | 185.05 eV | 高真空 + $\mathrm{La/B}_4\mathrm{C}$ 多层反射镜 | 反射率与散粒噪声双瓶颈，长期停滞 |

### 2.1 第一道锁：高功率窄线宽光源的量子能级与双腔激光工程

量产光刻机要求光源同时满足三个极端条件：**高平均功率**（支撑每小时 200–300 片晶圆的产能 WPH）、**亚皮米级极窄线宽**（抑制透射透镜色差 Chromatic Aberration）、以及**低空间相干性**（消除散斑 Speckle）。[[4]](#ref-mack) [[5]](#ref-levinson)

自然界中同时具备高效率与高平均功率的深紫外受激辐射跃迁，几乎只能来自稀有气体卤化物**准分子激光器（Excimer Laser）**（激发态形成束缚分子，基态排斥解离，天然实现粒子数反转），其谱线离散锁定于 308 nm（XeCl，相对 365 nm 缩幅太小被跳过）、248 nm（KrF）、193 nm（ArF）和 157 nm（$\mathrm{F}_2$）。

即便在 193 nm 处，为了满足 1.35 NA 超高孔径物镜对色差的变态要求，全球两大 DUV 光源寡头 **Cymer（ASML 子公司）**与 **Gigaphoton（小松旗下）**不得不放弃单腔激光器，全部转向**双腔主振荡-功率放大（MOPA / 注入锁定）架构**：[[29]](#ref-cymer) [[30]](#ref-gigaphoton)
* **Cymer XLR 860ix** 采用主振荡器 + 功率环形放大器（MO/PRA）双腔结构，将线宽压缩（在低功率 MO 腔完成）与高功率放大（在 PRA 腔完成）物理彻底解耦，实现 **60–120 W 级平均功率**，同时将 $E_{95}$ 光谱线宽死死锁在 **$\sim 0.3\text{ pm}$（$300\text{ fm}$）**；[[29]](#ref-cymer)
* **Gigaphoton GT65A / GT66A**（GigaTwin 注入锁定双腔平台）在 6,000 Hz 重频下输出 **60–90 W**，晶圆平均 $E_{95}$ 线宽稳定在 **$300 \pm 1.5\text{ fm}$**，并通过散斑抑制模块将散斑对比度再降约 30%，以压缩先进节点的 LER/LWR 与边缘放置误差（EPE）。[[30]](#ref-gigaphoton)

### 2.2 第二道锁：透射材料吸收悬崖与 157 nm 的历史惨败

光子能量 $E_\gamma = hc/\lambda$ 随波长缩短急剧攀升，很快撞上固体电子带隙吸收边：
* 普通光学玻璃在 365 nm 以下不再透明；高纯合成**熔融石英（$\mathrm{SiO}_2$）**的吸收边在 ~160 nm 附近，在 248 nm 与 **193 nm**（6.41 eV）仍保持高透过率（但 193 nm 高通量激光会引发石英致密化 Compaction，需在关键镜片混用 $\mathrm{CaF}_2$）；[[5]](#ref-levinson)
* 波长一旦低于 **~190 nm**，进入真空紫外（VUV），空气中 $\mathrm{O}_2$（Schumann-Runge 吸收带）与 $\mathrm{H}_2\mathrm{O}$ 剧烈吸光，整套光路必须全密封高纯氮气吹扫。

2000 年前后，全行业投入巨资冲刺 **157 nm（$\mathrm{F}_2$）**，最终被三座大山彻底压垮：
1. **$\mathrm{CaF}_2$ 本征双折射黑天鹅（NIST, 2001）**：157 nm 下熔融石英完全不透明，全镜头被迫改用单晶 $\mathrm{CaF}_2$。行业原本假设立方晶系的 $\mathrm{CaF}_2$ 光学各向同性，但 NIST 的 Burnett 等人在 2001 年实测并从第一性原理证实，空间色散导致 $\mathrm{CaF}_2$ 在 157 nm 沿 $\langle 110\rangle$ 晶向存在高达 **$\sim 11\text{ nm/cm}$ 的本征双折射（Intrinsic Birefringence）**，超出镜片容限十倍以上，晶向补偿成本失控；[[8]](#ref-burnett01)
2. **防尘膜（Pellicle）彻底失效**：传统含氟聚合物防尘膜在 7.87 eV 高能光子轰击下仅约 $5\text{--}10\text{ mJ/cm}^2$ 就光解发黑（距量产所需的 $>1\text{ kJ/cm}^2$ 差五个数量级），而无机硬质石英防尘膜的光学畸变与良率无解；[[7]](#ref-lin04)
3. **193 nm 水浸没式的降维终结（Burn J. Lin, TSMC 2004）**：台积电林本坚大力推动在 193 nm 末片镜与晶圆间引入超纯水（$193.37\text{ nm}$ 下折射率 $n = 1.4366$），将水中等效波长直接压缩为：
   $$
   \lambda_{\mathrm{eff}} = \frac{193.368\text{ nm}}{1.4366} \approx \mathbf{134.6\text{ nm}}.
   $$
   它比 157 nm 波长更短、焦深更宽，还完整复用了成熟的 193 nm 激光器、石英镜头、有机防尘膜和光刻胶生态，直接终结了 157 nm 路线。[[7]](#ref-lin04)

### 2.3 第三道锁：150–15 nm “光学荒漠”与 13.5 nm 唯一窗口

在 150 nm 至 15 nm 之间，光子能量覆盖绝大多数元素的价电子与浅芯电子强吸收区，**既找不到可透射材料，也找不到高反射率反射镜**。直到 **13.5 nm**，才恰好避开硅（Si）的 L 吸收边（12.4 nm），借助约 40 对周期厚度 $d \approx 6.9\text{ nm}$ 的 **Mo/Si 交替纳米多层布拉格反射镜**获得约 **~70%** 的近法向峰值反射率；同时锡（Sn）激光等离子体恰好在此波段（2% 带宽内）具备最高辐射转换效率。[[9]](#ref-bakshi)

**为何 6.7 nm 超极紫外（BEUV）难以接替 13.5 nm？**
一套全反射 EUV 光学系统包含约 $N = 10\text{--}11$ 片反射镜，总光学透过率按 $R^N$ 指数衰减：[[9]](#ref-bakshi) [[10]](#ref-beuv)
* 13.5 nm Mo/Si（$R \approx 0.70$）：$0.70^{11} \approx \mathbf{1.98\%}$；
* 6.7 nm $\mathrm{La/B}_4\mathrm{C}$（周期仅 ~3.4 nm，单层厚 ~1.7 nm，受原子级界面互扩散与化学反应限制，实验峰值反射率长期卡在 $R \approx 45\%\text{--}60\%$）：取 $R = 0.55$，则 $0.55^{11} \approx \mathbf{0.14\%}$——**总光通量相对 Mo/Si 暴跌约 14 倍**，再叠加单光子能量翻倍（185 eV）导致的 $2\times$ 光子散粒噪声恶化，迫使 ASML 与 Carl Zeiss 放弃 6.7 nm 而转向 13.5 nm High-NA / Hyper-NA 路线。[[10]](#ref-beuv) [[11]](#ref-hyperna)

<figure class="technical-figure" id="fig-wavelength-cliffs">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig2_wavelength_material_cliffs.png" target="_blank" rel="noopener" aria-label="查看图 2：光刻波长演进与材料吸收悬崖大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig2_wavelength_material_cliffs.png" alt="对数坐标展示从 436 nm 到 6.7 nm 的光刻波长演进、单光子能量、熔融石英与氟化钙透射崖、150至15纳米光学吸收荒漠以及 13.5 nm Mo/Si 与 6.7 nm La/B4C 反射窗口" width="3570" height="1589" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 2．光刻波长演进的物理枷锁：光源离散能级、固体/气体吸收悬崖（$\mathrm{O}_2$ 190 nm、$\mathrm{SiO}_2$ 160 nm）、193i 水浸没等效波长跃迁（193 nm $\to$ 134.6 nm 绕开并终结 157 nm）、150–15 nm 全物质吸收荒漠，以及 13.5 nm Mo/Si 与 6.7 nm $\mathrm{La/B}_4\mathrm{C}$ 布拉格反射窗口。数据依据 NIST 光学常数、Burnett (2001) [[8]](#ref-burnett01)、Lin (2004) [[7]](#ref-lin04) 与 Bakshi (2018) [[9]](#ref-bakshi) 综合绘制（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

---

## 三、为什么 $\mathrm{NA}$ 锁定在当前数值？光刻机巨头的架构答卷与物理上限

### 3.1 干式 0.93 与浸没式 1.35：几何极限与斯涅尔木桶效应

1. **干式 DUV 为何止步 0.93？**
   空气中 $n \approx 1.0$，$\mathrm{NA} = \sin\theta_{\max} < 1$ 是刚性上限。ASML 旗舰干式 KrF（XT:1060K）与干式 ArF（XT:1460 / NXT:1470）均锁定在 **$\mathrm{NA} = 0.93$**（Canon FPA-6300ES6a KrF 锁定在 0.86，FPA-5550iZ2 i-line 锁定在 0.57）。[[12]](#ref-asml-products) [[32]](#ref-canon-duv) 当 $\mathrm{NA} = 0.93$ 时，$\theta_{\max} = \arcsin(0.93) = \mathbf{68.4^\circ}$：再向 0.95–0.98 推进，镜径随 $\tan\theta$ 发散、镜片到晶圆工作距离趋近于零、边缘菲涅尔反射损耗与像差成本失控。

2. **浸没式 DUV 为何永远停在 1.35？**
   光线依次通过**末片透镜 $\to$ 浸没液 $\to$ 光刻胶**时，斯涅尔不变量守恒：[[4]](#ref-mack) [[7]](#ref-lin04)
   $$
   n_{\mathrm{lens}}\sin\theta_{\mathrm{lens}} = n_{\mathrm{fluid}}\sin\theta_{\mathrm{fluid}} = n_{\mathrm{resist}}\sin\theta_{\mathrm{resist}} = \mathrm{NA}
   \implies \mathrm{NA}_{\max} < \min(n_{\mathrm{lens}},\, n_{\mathrm{fluid}},\, n_{\mathrm{resist}}).
   \tag{7}
   $$
   在 193.368 nm 处，超纯水 $n_{\mathrm{H_2O}} \approx \mathbf{1.4366}$（**木桶短板**），$\mathrm{CaF}_2 \approx 1.5014$，熔融石英 $\mathrm{SiO}_2 \approx 1.5608$，ArF 光刻胶 $\approx 1.70$。在 **ASML TWINSCAN NXT:2100i** 与 **Nikon NSR-S635E / S636E** 上，**$\mathrm{NA} = 1.35$** 对应水中最大倾角 $\arcsin(1.35/1.4366) \approx \mathbf{70.0^\circ}$——再次精准撞上几何角度极限。[[12]](#ref-asml-products) [[31]](#ref-nikon)

3. **高折射率浸没（$\mathrm{NA} = 1.55\text{--}1.65$）为何全线流产？**
   2005–2008 年间，ASML、Carl Zeiss、DuPont、JSR 联合攻关 Gen-2 环烷烃高折射率液体（$n \approx 1.64$）与 Gen-3 高折射率末片透镜晶体（如 LuAG 镥铝石榴石，$n \approx 2.14$），最终因四重材料死结放弃：[[13]](#ref-burnett05) [[14]](#ref-french07)
   * **热光系数（$\mathrm{d}n/\mathrm{d}T$）灾难**：环烷烃有机液体的折射率温漂是水的 **8–15 倍**，高速扫描下要求液温稳控至 **$< 1\text{ mK}$**；
   * **强光光解污染**：193 nm 强光迅速分解有机液体，使其变暗吸光、产生气泡并溶解光刻胶；
   * **晶体生长与双折射死结**：LuAG 存在严重本征双折射、高内吸收且难以生长大尺寸无缺陷单晶；
   * **经济性被截胡**：1.35 NA 水浸没叠加多重曝光（SADP/SAQP）直接衔接 EUV，彻底消除了高折射率浸没的商业窗口。

### 3.2 光刻机厂商的工程答卷：ASML、Nikon、Canon 旗舰架构横向对比

在 1.35 NA 物理天花板下，**ASML（+ Carl Zeiss SMT）**与 **Nikon** 不约而同地从干式全折射物镜转向**折反式（Catadioptric）投影物镜**（将折射透镜与凹面反射镜复合，大幅压缩高纯石英/$\mathrm{CaF}_2$ 玻璃用量并抑制双折射与色差），但走出了截然不同的系统工程路线；而 **Canon** 则退出 ArF 浸没竞赛，另辟蹊径以**纳米压印（NIL）**试图直接绕开瑞利光学公式：[[12]](#ref-asml-products) [[31]](#ref-nikon) [[32]](#ref-canon-duv) [[33]](#ref-canon-nil)

| 厂商与旗舰机型 | 技术路线与波长 | $\mathrm{NA}$ / 缩小倍率 | 单曝分辨率 / 产能 / 套刻 | 核心光学与平台工程特色 |
| :--- | :--- | :--- | :--- | :--- |
| **ASML TWINSCAN NXT:2100i** [[12]](#ref-asml-products) | ArF 水浸没 DUV（193 nm） | **1.35** / 4× | $\le 38\text{ nm}$ / **~295 wph** / 超高精度匹配 EUV | ZEISS 折反式 Starlith 物镜、双工件台（Dual-Stage）、FlexRay 自由形态光源、外接 Cymer/Gigaphoton 90–120 W 窄线宽激光 |
| **Nikon NSR-S636E / S635E** [[31]](#ref-nikon) | ArF 水浸没 DUV（193 nm） | **1.35** / 4× | $\le 38\text{ nm}$ / **$\ge 280\text{ wph}$** / MMO $\le 2.1\text{ nm}$ | **Streamlign 平台**、同轴折反式物镜、局部充水喷嘴（Local Fill Nozzle）、Bird's Eye 混合编码器干涉仪、增强型在线对准站 **iAS**（专攻 3D NAND/3D-IC 晶圆翘曲补偿） |
| **Canon FPA-6300ES6a / 5550iZ2** [[32]](#ref-canon-duv) | KrF 248 nm / i-line 365 nm | **0.86** / **0.57**（4×） | $\le 90\text{ nm}$ / $\le 350\text{ nm}$ | 高性价比成熟制程与封装市场主力，退出高风险 ArF-i 竞赛 |
| **Canon FPA-1200NZ2C (NIL)** [[33]](#ref-canon-nil) | **纳米压印**（机械接触 + UV 固化） | **不适用瑞利公式** / **1:1** | **$\le 14\text{--}15\text{ nm}$**（5nm 级，目标 10 nm / 2nm 级）/ $\ge 80\text{ wph}$ / $\le 4\text{ nm}$ 套刻 | 完全绕开光学衍射与高耗电 EUV 光源（能耗仅为 EUV 约 1/10）；将光学极限转化为 **1:1 电子束母版制造与接触式颗粒缺陷控制**挑战 |
| **ASML TWINSCAN NXE:3800E** [[12]](#ref-asml-products) [[34]](#ref-asml-euv-specs) | Low-NA EUV（13.5 nm） | **0.33** / 4× | **~13.5 nm** / **~220 wph**（@30 mJ/cm²） | 约 **500 W** Sn 液滴 LPP 光源（62 kHz $\mathrm{CO}_2$ 驱动）、全反射 Mo/Si ZEISS 物镜，当前先进逻辑与 DRAM 绝对主力 |
| **ASML TWINSCAN EXE:5000 / 5200B** [[17]](#ref-vanschoot24) [[34]](#ref-asml-euv-specs) | High-NA EUV（13.5 nm） | **0.55** / **4×/8× 变形** | **~8.0 nm** / **175 wph**（EXE:5200B @50 mJ/cm²） | 首次采用 ZEISS **变形光学（Anamorphic Optics）**抑制掩模 3D 阴影，代价为半视场（$26\times 16.5\text{ mm}$），需支持视场拼接 |

### 3.3 高 $\mathrm{NA}$ 的两大电磁反噬：矢量偏振反转与焦深雪崩

1. **矢量偏振效应（TM 对比度消失与反转）**：在折射率为 $n_r$ 的光刻胶内，对称双光束以倾角 $\theta_{\mathrm{resist}} = \arcsin(\mathrm{NA}/n_r)$ 干涉。TE 偏振（电场垂直入射面）两束光电场始终平行，干涉因子恒为 $1$；而 TM 偏振（电场在入射面内）两束光电场夹角为 $2\theta_{\mathrm{resist}}$，干涉因子衰减为：[[4]](#ref-mack) [[15]](#ref-flagello04)
   $$
   V_{\mathrm{TM}} = \vec{E}_1 \cdot \vec{E}_2 = \cos(2\theta_{\mathrm{resist}}) = 1 - 2\left(\frac{\mathrm{NA}}{n_r}\right)^2.
   \tag{8}
   $$
   由图 3(a) 可见：对于 193i 光刻胶（$n_r \approx 1.70$），在 $\mathrm{NA} = 1.20$ 时 $\theta_{\mathrm{resist}}=45^\circ$，$V_{\mathrm{TM}}=0$（TM 条纹彻底消失）；到 **$\mathrm{NA}=1.35$** 时 $V_{\mathrm{TM}} = -0.26$，发生**对比度反转**！对于 EUV（光刻胶折射率 $n_r \approx 0.97$），到 **Hyper-NA 0.75** 时 $V_{\mathrm{TM}} = -0.20$，同样落入对比度反转区。所有超数值孔径光刻机都必须配置昂贵的 TE 偏振控制系统。[[15]](#ref-flagello04)

2. **焦深二次方雪崩**：由精确式（2）（取 $k_2 = 0.5$）计算（图 3b）：ArF Dry 0.93 焦深约 **76.4 nm**，ArF-i 1.35 约 **51.1 nm**，EUV Low-NA 0.33 约 **60.2 nm**；而 **EUV High-NA 0.55** 骤降至 **20.5 nm**（暴跌 $2.94\times$），**Hyper-NA 0.75** 更是压缩至仅 **10.0 nm**（暴跌 $6.02\times$）！

3. **EUV 专属限制——掩模三维阴影与变形光学**：EUV 只能反射成像，斜入射光在 60–70 nm 厚吸收层上产生严重的**掩模三维阴影（Mask 3D Shadowing）**。[[16]](#ref-migura15) [[17]](#ref-vanschoot24) 推高至 High-NA 0.55 时，若保持 4× 等比缩小，掩模端入射角和孔径角过大，甚至会导致入射光束与反射光束在空间打架。因此 ZEISS 与 ASML 将扫描方向缩小倍率翻倍至 **8×**（非扫描方向维持 4×），才把掩模端主光线角压回 ~5.3°；[[16]](#ref-migura15) 而在远期 **Hyper-NA 0.75** 方案中，还必须面对中心遮挡光瞳（Central Obscuration）、米级超高精度反射镜制造以及 Mo/Si 膜层本身的大角度偏振选择性等极限挑战。[[11]](#ref-hyperna) [[18]](#ref-imec-roadmap)

<figure class="technical-figure" id="fig-na-polarization-dof">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig3_na_vector_polarization_dof.png" target="_blank" rel="noopener" aria-label="查看图 3：高 NA 矢量偏振退化与焦深二次方雪崩大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig3_na_vector_polarization_dof.png" alt="左图展示 TE 与 TM 偏振矢量干涉因子随 NA 变化曲线，标出 ArF-i 1.35 与 EUV Hyper-NA 0.75 落入对比度反转区；右图展示精确非近轴焦深随 NA 呈超二次方衰减" width="3655" height="1465" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 3．高数值孔径 $\mathrm{NA}$ 的两大电磁反噬。(a) 矢量偏振干涉因子 $\cos(2\theta_{\mathrm{resist}})$ 随 $\mathrm{NA}$ 演化曲线，定量展示 ArF-i 1.35（$V_{\mathrm{TM}}=-0.26$）与 EUV Hyper-NA 0.75（$V_{\mathrm{TM}}=-0.20$）的对比度反转；(b) 基于精确非近轴公式（2）（取 $k_2=0.5$）计算的实用焦深随 $\mathrm{NA}$ 的衰减曲线，标示出 High-NA 0.55（~20 nm）与 Hyper-NA 0.75（~10 nm）触发超薄光刻胶—散粒噪声正反馈的临界区域。自绘仿真图（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

---

## 四、工艺系数 $k_1$：演化范围、全链条优化矩阵与 0.25 绝对下限证明

由式（1）有 $k_1 = \frac{P/2}{\lambda/\mathrm{NA}}$，它表征目标图形距离光学低通滤波截止墙的余量。1980s–1990s 处于 $k_1 \approx 0.70\text{--}0.85$ 的“所画即所得”宽松期；2000 年前后跌破 $0.50$ 进入亚波长强衍射畸变区，MEEF 飙升至 $2\text{--}4+$；当今先进制程单次曝光量产已压至 **$k_1 \approx 0.275\text{--}0.30$**（193i 1.35 NA 单曝 39 nm HP 对应 $k_1=0.272$；EUV 0.33 NA 单曝 13.5 nm HP 对应 $k_1=0.330$）。[[4]](#ref-mack) [[5]](#ref-levinson)

### 4.1 学术界与工业界压榨 $k_1$ 的五大核心支柱

1. **离轴照明（OAI）与偏振整形**：以环形、四极、偶极乃至自由形态微镜阵列（ASML FlexRay）替代传统圆盘照明，使 $0$ 级与 $-1$ 级光对称入瞳——既将 $k_1$ 从 $0.50$ 压向 $0.25$，又因两束光离焦相位差互消而大幅延展焦深；配合 TE 偏振消除 TM 对比度损耗。[[19]](#ref-wong01)
2. **相移掩模（PSM，Levenson et al. 1982）**：交替型（Alt-PSM）利用 $\pi$ 相位差完全抵消 $0$ 级直流光、使空间频率翻倍；衰减型（Att-PSM，如 6% MoSi）压低背景光强、锐化暗边缘对比度，成为 DUV 绝对标配。[[20]](#ref-levenson82)
3. **光学邻近修正（OPC）与亚分辨辅助图形（SRAF）**：用衬线、锤头逆向补偿拐角圆化与线端回缩；在孤立线旁插入自身不曝光的亚分辨辅助条（SRAF），把孤立线的连续频谱强行塑形成密集线频谱，从而共享 OAI 焦深红利。[[4]](#ref-mack) [[5]](#ref-levinson)
4. **计算光刻巅峰（SMO 与 ILT）**：光源-掩模联合优化（SMO）同步求解数千像素光源与掩模图形；逆向光刻（ILT）彻底抛弃曼哈顿直角图形，借助 GPU 加速平台（如 TSMC、ASML、Synopsys 与 NVIDIA 合作的 **cuLitho**）直接反演全芯片**曲线掩模（Curvilinear Mask）**（配合多电子束写绘机制造），最大化工艺窗口与 NILS。[[19]](#ref-wong01) [[21]](#ref-culitho)
5. **高对比度光刻胶与多重曝光（Multiple Patterning）**：在材料端利用化学放大（CAR）、负显影（NTD）与金属氧化物胶（MOR）在低对比度正弦光强下硬切垂直侧壁；[[22]](#ref-gallatin05) [[23]](#ref-imec-stochastics) 在架构端利用 **LELE / SADP / SAQP** 空间频分复用，将 193i 等效 $k_{1,\mathrm{eff}}$ 压低至 **$0.07\text{--}0.125$**。

### 4.2 严格证明：$k_{1,\min} = 0.25$ 及其四重可突破前提

**定理**：在经典远场线性单次曝光系统中，无论照明与掩模复透过率如何设计，周期性等线宽/线距图形严格满足 $k_1 \ge 0.25$。[[3]](#ref-goodman) [[4]](#ref-mack)

**证明**：设自由空间波数 $k_0 = 2\pi/\lambda$。任意能穿过数值孔径为 $\mathrm{NA}$ 的投影物镜形成远场传播波的平面波分量，其横向波矢满足通带约束：

$$
\lvert k_x \rvert \le k_0 \mathrm{NA} = \frac{2\pi\mathrm{NA}}{\lambda}.
\tag{9}
$$

任意两束入瞳平面波 $E_1 e^{ik_{x,1}x}$ 与 $E_2 e^{ik_{x,2}x}$ 干涉形成的光强分布为 $I(x) = \lvert E_1\rvert^2 + \lvert E_2\rvert^2 + 2\lvert E_1\rvert\lvert E_2\rvert\cos\!\big((k_{x,1}-k_{x,2})x+\Delta\phi\big)$，其所能产生的**最高空间角频率**受限于光瞳直径两端的最大波矢差：

$$
K_{\max} = \max\lvert k_{x,1} - k_{x,2}\rvert = 2 k_0\mathrm{NA} = \frac{4\pi\mathrm{NA}}{\lambda}.
\tag{10}
$$

对应的最小光强空间周期为 $P_{\min} = 2\pi/K_{\max} = \lambda/(2\mathrm{NA})$，故半节距绝对下限为：

$$
CD_{\min} = \frac{P_{\min}}{2} = \frac{\lambda}{4\mathrm{NA}} \implies \mathbf{k_{1,\min} = 0.25}. \qquad \square
\tag{11}
$$

在精确等于 $0.25$ 处，光瞳有效重叠面积与调制传递函数（MTF）同时归零，量产单次曝光只能无限逼近（约 $0.27\text{--}0.28$）。上述证明隐含了四个前提——打破任意一个均可突破等效 $0.25$：
* **打破“单次曝光”**：多重曝光（LELE / SADP / SAQP，等效 $0.25/N$）——**目前唯一大规模芯片量产路径**；
* **打破“光学投影”**：机械接触压印（如 **Canon FPA-1200NZ2C NIL**）——绕开衍射公式，转向母版与颗粒缺陷控制；[[33]](#ref-canon-nil)
* **打破“线性单光子吸收”**：双光子/多光子光刻、STED 超分辨双光束光刻、光致变色吸收调制（AMOL）——受限于极低扫描吞吐量，难以芯片量产；
* **打破“远场传播光”或“经典光场”**：表面等离激元近场倏逝波光刻（工作距离仅数纳米，无法高速防碰撞扫描）、$N$ 光子纠缠 NOON 态量子光刻（光源功率极低，尚处基础物理阶段）。

---

## 五、第一性原理定量推导：DUV 与 EUV 的终极物理与工程极限

### 5.1 DUV（193i）的终极极限：从 39 nm 光学墙到 10 nm EPE/成本墙

1. **单次曝光极限**：$\lambda = 193.368\text{ nm}$ 与 $\mathrm{NA}=1.35$ 锁定单曝理论下限 $CD(0.25) = \mathbf{35.8\text{ nm}}$（Pitch 71.6 nm），ASML NXT:2100i / Nikon NSR-S636E 量产单曝极限为 **$CD_{\mathrm{HVM}} \approx 38\text{--}40\text{ nm}$**（Pitch 76–80 nm）。[[12]](#ref-asml-products) [[31]](#ref-nikon)
2. **多重曝光极限（SAQP）与为何止步于此**：
   * SADP（节距 ÷2）$\to$ 半节距 ~19.5–20 nm（Pitch ~39–40 nm）；
   * SAQP（节距 ÷4）$\to$ 半节距 **~10.0–10.5 nm**（Pitch ~20–21 nm，等效 $k_{1,\mathrm{eff}} \approx 0.07$）。

   为什么 DUV 不能靠 SAOP（八重曝光）无限微缩下去？决定晶圆良率的刚性判据是**边缘放置误差（Edge Placement Error, EPE）**：[[18]](#ref-imec-roadmap) [[23]](#ref-imec-stochastics)
   $$
   \mathrm{EPE} = \sqrt{\left(\frac{3\sigma_{\mathrm{CD}}}{2}\right)^2 + (3\sigma_{\mathrm{OVL}})^2 + (3\sigma_{\mathrm{LER/LWR}})^2} + \mathrm{Systematic\ Bias}.
   \tag{12}
   $$
   实现复杂二维逻辑或 DRAM 图形的 SAQP 单层往往需要 **4 至 6 张掩模**（心轴曝光 + 两次 ALD 侧墙沉积刻蚀 + 多张 Cut/Block 切断掩模）。即便旗舰 193i 机台将套刻误差 $3\sigma_{\mathrm{OVL}}$ 压至 $1.1\text{--}2.1\text{ nm}$，[[12]](#ref-asml-products) [[31]](#ref-nikon) 经多轮掩模对准、刻蚀偏置与侧墙步进误差（Pitch Walking）累积后，总 EPE 逼近 $4\text{--}5\text{ nm}$——当半节距跌破 ~10–12 nm，EPE 吞噬超 40% 线宽余量导致良率崩盘，同时单层制造成本暴涨 3–5 倍。

   * **产业实证（Micron 1β $\to$ 1γ DRAM）**：美光（Micron）将纯 193i DUV + SAQP 压榨到极致完成了 **1β（1-beta）DRAM**（HBM3E/LPDDR5X 主力）量产，但在下一代 **1γ（1-gamma）DRAM** 正式触及 DUV 多曝极限，全面导入 13.5 nm EUV 实现 ~30% 位密度跃升；[[24]](#ref-micron) TSMC（N7+ $\to$ N5）与 Samsung / SK hynix（1z / 1α DRAM）亦在同一物理红线切换至 EUV。[[25]](#ref-tsmc-samsung-duv-euv)

### 5.2 EUV（13.5 nm）的终极极限：四重微观耦合物理壁垒

纯光学尺度上，EUV 演进清晰：Low-NA 0.33（单曝 HVM **13.5 nm**，DP 可至 ~8.5 nm）$\to$ High-NA 0.55（单曝 HVM **8.0 nm**，理论底线 6.1 nm）$\to$ Hyper-NA 0.75（单曝 HVM **~6.0 nm**，理论底线 4.5 nm）。[[11]](#ref-hyperna) [[17]](#ref-vanschoot24)

然而从第一性原理出发，**EUV 的终极墙不再是经典衍射，而是四重微观量子/化学/力学壁垒的强耦合**：

#### ① 量子光子散粒噪声墙（Photon Shot Noise）定量推导
单颗 13.5 nm EUV 光子能量高达 **$E_\gamma = 91.84\text{ eV}$**，是 193.37 nm ArF 光子（$6.41\text{ eV}$）的 **$14.32$ 倍**。在典型剂量 $D = 30\text{ mJ/cm}^2 = 3.0\times 10^{-16}\text{ J/nm}^2$ 下，入射光子面密度为：

$$
\Phi_{\mathrm{EUV}} = \frac{D}{E_\gamma} = \frac{3.0\times 10^{-16}}{1.4714\times 10^{-17}} = \mathbf{20.39\text{ photons/nm}^2}
\qquad \big(\text{对比 ArF：}\mathbf{292.03\text{ photons/nm}^2}\big).
\tag{13}
$$

叠加 High-NA 0.55（$\mathrm{DOF}\approx 20\text{ nm}$）与 Hyper-NA 0.75（$\mathrm{DOF}\approx 10\text{ nm}$）焦深崩塌及显影毛细力倒塌限制（宽高比 $AR \le 2.0\text{--}2.5$），光刻胶膜厚被迫减薄至 **$h \approx 15\text{ nm}$**。[[23]](#ref-imec-stochastics) 依据比尔-朗伯定律，实际吸收比例 $A_{\mathrm{abs}} = 1 - e^{-\alpha h}$：
* **传统化学放大胶 CAR**（$\alpha \approx 4.5\ \mu\mathrm{m}^{-1}$）：15 nm 膜厚仅吸收 **$6.5\%$** 入射光子；
* **金属氧化物胶 MOR**（含锡等高吸收原子，$\alpha \approx 18\ \mu\mathrm{m}^{-1}$）：15 nm 膜厚吸收 **$23.7\%$** 入射光子。

一个面积为 $CD^2$ 的最小分辨率像素内实际吸收的 EUV 光子数 $N_{\mathrm{abs}} = \Phi_{\mathrm{EUV}}\cdot CD^2 \cdot A_{\mathrm{abs}}$ 服从泊松分布，其相对统计涨落为 $1/\sqrt{N_{\mathrm{abs}}}$：

| 特征半节距 $CD$（代表节点） | $15\text{ nm}$ CAR（$30\text{ mJ/cm}^2$）吸收光子数 / $1\sigma$ 涨落 | $15\text{ nm}$ MOR（$30\text{ mJ/cm}^2$）吸收光子数 / $1\sigma$ 涨落 | 统计良率物理判定 |
| :--- | :--- | :--- | :--- |
| **13.0 nm**（0.33 NA SE） | $N_{\mathrm{abs}} = 224.9$ / **$6.7\%$** | $N_{\mathrm{abs}} = 815.3$ / **$3.5\%$** | CAR 处于可控边缘，MOR 裕度充足 |
| **8.0 nm**（High-NA 0.55 SE） | $N_{\mathrm{abs}} = 85.2$ / **$10.8\%$** | $N_{\mathrm{abs}} = 308.8$ / **$5.7\%$** | CAR 跨越 $10\%$ 高危墙（亿级接触孔 $6\sigma$ 漏孔/微桥连爆发），迫使转向高剂量或 MOR |
| **6.0 nm**（Hyper-NA 0.75 SE） | $N_{\mathrm{abs}} = 47.9$ / **$14.4\%$** | $N_{\mathrm{abs}} = 173.7$ / **$7.6\%$** | 即使 MOR 亦需将剂量拉升至 $60\text{--}100\text{ mJ/cm}^2$，直接撞上光源功率与产能极限 |

这正是 Gallatin（2005）与 imec 确立的 **RLS 铁三角定律（Resolution–LER–Sensitivity Trade-off）**：[[22]](#ref-gallatin05) [[23]](#ref-imec-stochastics)

$$
D \cdot B^3 \cdot \mathrm{LER}^2 \approx \mathrm{Constant}.
\tag{14}
$$

为了在百亿晶体管芯片上维持 $<10^{-9}$ 随机缺陷率，剂量必须按 $D \propto 1/CD^2$ 甚至更陡峭上升，迫使 EUV 光源功率从当前 NXE:3800E 的 ~500 W 冲刺至 600–1000 W 以上，直面锡碎屑污染、收集镜寿命与整机兆瓦级功耗散热壁垒。[[34]](#ref-asml-euv-specs)

#### ② 光化学二级电子模糊下限（Secondary Electron Blur）
91.84 eV 的 EUV 光子远超物质电离能（~10 eV），吸收后激发出约 ~80 eV 初级光电子并在光刻胶中级联散射产生低能二次电子，其空间热化模糊半径达 **$\sim 1.5\text{--}3.0\text{ nm}$**（imec 通过 **AttoLab** 阿秒-皮秒实验平台研究该微观过程）。[[23]](#ref-imec-stochastics) 即使光学系统拥有无限大 $\mathrm{NA}$，二次电子模糊也锁死了化学显影的固有分辨率底线。

#### ③ 焦深—超薄胶—刻蚀转移死循环与 ④ 硅原子晶格墙
10–20 nm 焦深迫使光刻胶减薄至 $<15\text{ nm}$，不仅加剧散粒噪声，也令后续干法刻蚀抗性捉襟见肘（催生直接金属刻蚀 DME 与干法沉积光刻胶 Dry Resist）。[[23]](#ref-imec-stochastics) 同时单晶硅晶格常数 $a_0 = 0.543\text{ nm}$，6 nm 线宽仅剩 ~11 个晶胞。**综合四重耦合壁垒，13.5 nm EUV 单次曝光的终极工程量产边界收敛于 ~5.5–6.0 nm 半节距（11–12 nm 节距，即 Hyper-NA 0.75 附近）**。

<figure class="technical-figure" id="fig-duv-euv-limits">
  <div class="figure-image"><a href="/assets/images/rayleigh-duv-euv-limits/fig4_duv_euv_physical_limits.png" target="_blank" rel="noopener" aria-label="查看图 4：DUV 与 EUV 终极极限全景与 EUV 光子散粒噪声墙大图"><img src="/assets/images/rayleigh-duv-euv-limits/fig4_duv_euv_physical_limits.png" alt="左图对比 DUV 193i 与 EUV 0.33/0.55/0.75 NA 的光学理论底线与晶圆厂量产极限，右图展示 15 nm CAR 与 MOR 光刻胶在不同曝光剂量下吸收 EUV 光子泊松涨落随 CD 缩小的曲线" width="3774" height="1555" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 4．DUV 与 EUV 终极物理和工程极限全景。(a) DUV 193 nm（止步于 SAQP ~10.5 nm HP 的 EPE/成本墙）与 EUV 13.5 nm（0.33 SE/DP $\to$ High-NA 0.55 SE $\to$ Hyper-NA 0.75 SE）的纯光学理论底线与晶圆厂量产路线对比；(b) 基于式（13）泊松统计计算的 15 nm 光刻胶（CAR vs MOR）单像素吸收 EUV 光子散粒噪声曲线，标注随机缺陷高危墙（$>10\%$）与二次电子模糊/原子尺度下限。自绘仿真图（[simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）。</figcaption>
</figure>

### 5.3 头部晶圆厂与研发机构在极限前沿的战略分歧

在单台售价 3.5–4.0 亿美元的 High-NA EUV（EXE:5200）与极致成熟的 0.33 NA EUV 双重曝光之间，全球头部晶圆厂基于各自成本结构与技术禀赋做出了截然不同的抉择：[[18]](#ref-imec-roadmap) [[23]](#ref-imec-stochastics) [[24]](#ref-micron) [[26]](#ref-intel-highna) [[27]](#ref-skhynix-highna) [[28]](#ref-tsmc-samsung-highna)

| 晶圆厂 / 研发机构 | 关键节点与目标产品 | 光刻战略选择 | 底层物理与工程经济逻辑 |
| :--- | :--- | :--- | :--- |
| **Intel Foundry** [[26]](#ref-intel-highna) | Intel 18A $\to$ **14A**（RibbonFET + PowerDirect） | **最激进导入 High-NA 0.55**（率先装机 EXE:5000 与 EXE:5200） | 以单次曝光（8 nm HP / 16 nm Pitch）一步消除 0.33 NA EUV 多曝的套刻误差与随机缺陷累积，力求在 14A 实现工艺代际超车 |
| **SK hynix** [[27]](#ref-skhynix-highna) | 1c / 1d DRAM $\to$ **HBM4/5、DDR6** | **存储界首家装机生产级 EXE:5200B**（利川 M16 工厂） | DRAM 阵列极度规整但密度压迫剧烈，High-NA 单曝可提供约 1.7× 特征微缩与最高 2.9× 单元密度潜力，为 2028 年后次世代 HBM 提前锁死工艺窗口 |
| **TSMC** [[28]](#ref-tsmc-samsung-highna) | N2 / A16 $\to$ **A14** 初期 | **初期坚持 0.33 NA EUV 多重曝光 + ILT/cuLitho**，延后 High-NA 大规模导入 | 坐拥全球最庞大的已折旧 0.33 NA 机群与极致成熟的套刻良率；在 MOR 光刻胶、12 英寸掩模与半视场拼接生态完全降本前，0.33 NA DP 具有最优晶圆单位 ROI |
| **Samsung Foundry / Memory** [[28]](#ref-tsmc-samsung-highna) | 逻辑 SF2 / SF1.4；DRAM 1c | 逻辑 2nm/1.4nm 延续 **0.33 NA EUV 多曝**，计划 **~2030 年 1nm（A10）**商用 High-NA；DRAM 端积极筹备 | 平衡巨额资本开支与良率爬坡风险，等待 High-NA 掩模与防尘膜供应链成熟 |
| **Micron** [[24]](#ref-micron) | 1α / **1β** $\to$ **1γ DRAM** | 1β 为止**榨干纯 193i DUV SAQP**；**1γ 正式导入 0.33 NA EUV** | 用量产实践精准标定了 193i SAQP 在 ~10–12 nm HP 级别的经济与物理天花板 |
| **imec** [[18]](#ref-imec-roadmap) [[23]](#ref-imec-stochastics) | A14 / A10 / A7（CFET） | 300 mm 洁净室已装机 **ASML EXE:5200**，联合 ASML/ZEISS 推进 **Hyper-NA 0.75** 与 **AttoLab** | 主攻 High/Hyper-NA 时代的三大核心材料与集成瓶颈：MOR/干法光刻胶、直接金属刻蚀（DME）与 AI 随机热点预测 |

---

## 六、复算说明与读图口径

本文全部 4 张图表及正文物理数值均由开源脚本 [simulate.py](/assets/images/rayleigh-duv-euv-limits/simulate.py) 基于第一性原理直接数值计算生成，下载后运行 `python3 simulate.py` 即可完整复现：

| 图表 | 物理模型与关键参数口径 |
| :--- | :--- |
| [图 1：阿贝光瞳与空间像仿真](/assets/images/rayleigh-duv-euv-limits/fig1_abbe_rayleigh_first_principles.png) | 一维标量薄掩模 1:1 周期光栅（$m \in [-15, 15]$），阿贝相干源点离散求和；圆盘照明 $\sigma=0.6$（2D 圆盘弦长权重），偶极照明 $\sigma \in [0.84, 0.96]$。 |
| [图 2：波长演进与材料吸收崖](/assets/images/rayleigh-duv-euv-limits/fig2_wavelength_material_cliffs.png) | 单光子能量精确取 $hc/e = 1239.842\text{ eV}\cdot\text{nm}$；材料透射/反射包络对应 $\mathrm{SiO}_2$（~160 nm）、$\mathrm{CaF}_2$（~130 nm）、Mo/Si（13.5 nm 峰值 ~70%，Si L-edge 12.4 nm）与 $\mathrm{La/B}_4\mathrm{C}$（6.7 nm 峰值 ~55%）。 |
| [图 3：矢量偏振与精确高 NA 焦深](/assets/images/rayleigh-duv-euv-limits/fig3_na_vector_polarization_dof.png) | 左图按 $V_{\mathrm{TM}} = 1 - 2(\mathrm{NA}/n_r)^2$ 计算（ArF 胶 $n_r=1.70$，EUV 胶 $n_r=0.97$）；右图按精确非近轴焦深 $\mathrm{DOF} = k_2\lambda/[2(n-\sqrt{n^2-\mathrm{NA}^2})]$ 取 $k_2=0.5$（水 $n=1.4366$，空气/真空 $n=1.0$）。 |
| [图 4：DUV/EUV 极限与散粒噪声墙](/assets/images/rayleigh-duv-euv-limits/fig4_duv_euv_physical_limits.png) | 左图纯光学底线取 $k_1=0.25/N$；右图取 $h=15\text{ nm}$，CAR $\alpha=4.5\ \mu\mathrm{m}^{-1}$（吸收率 6.5%），MOR $\alpha=18\ \mu\mathrm{m}^{-1}$（吸收率 23.7%），按 $1/\sqrt{\Phi_{\mathrm{EUV}}\cdot CD^2 \cdot (1-e^{-\alpha h})}$ 计算相对泊松涨落。 |

---

## 参考文献与产业技术资料

资料按证据来源分为四类：**经典光学与光刻教材**、**里程碑学术论文（PRB/IEEE/SPIE/JM3）**、**光刻机与光源设备厂商官方技术文档（ASML/ZEISS/Nikon/Canon/Cymer/Gigaphoton）**，以及**晶圆厂与研发机构公开路线图（imec/Intel/TSMC/Samsung/SK hynix/Micron）**。

### A. 经典教材与专著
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
10. <span id="ref-beuv"></span> Kuznetsov, D. S., Yakshin, A. E., Sturm, J. M. 等. “High-reflectance La/B-based multilayer mirror for 6.x nm wavelength.” *Optics Letters* 40(16), 3778–3781, 2015（及 Beyond-EUV 6.7 nm 多层膜反射率与界面扩散研究）.
11. <span id="ref-hyperna"></span> ASML & Carl Zeiss SMT. *Hyper-NA (0.75 NA) EUV Lithography Feasibility and Optics Roadmap*. SPIE Advanced Lithography + Patterning, 2024–2026.
12. <span id="ref-asml-products"></span> ASML. *Official Product Specifications: TWINSCAN XT:1060K (KrF 0.93 NA), NXT:1470 (ArF Dry 0.93 NA), NXT:2100i (ArF Immersion 1.35 NA), NXE:3800E (0.33 NA EUV), EXE:5000 / EXE:5200 (0.55 NA High-NA EUV)*. [ASML 官网](https://www.asml.com/en/products)
13. <span id="ref-burnett05"></span> Burnett, J. H., Kaplan, S. G., Shirley, E. L. 等. “High-index optical materials for 193-nm immersion lithography.” *Proc. SPIE* 5754, 611–621, 2005（LuAG $n\approx 2.14$ 与本征双折射评估）.
14. <span id="ref-french07"></span> French, R. H. 等. “High-index immersion lithography with second-generation immersion fluids to enable numerical apertures of 1.55 for cost-effective 32-nm half-pitches.” *JM3* 6(3), 031002, 2007.
15. <span id="ref-flagello04"></span> Flagello, D. G., Arnold, B., Hansen, S. 等. “Optical lithography in the sub-50nm regime.” *Proc. SPIE* 5377, 2004（Hyper-NA 矢量偏振成像与 TE/TM 对比度分析）.
16. <span id="ref-migura15"></span> Migura, S., Kneer, B., Neumann, J. T., Kaiser, W. (Carl Zeiss SMT) 与 van Schoot, J. (ASML). “Anamorphic high-NA EUV lithography optics.” *Proc. SPIE* 9661, 96610T, 2015.
17. <span id="ref-vanschoot24"></span> van Schoot, J., van Ballegoij, R., Butler, H. 等 (ASML & Carl Zeiss SMT). “Next step in Moore's law: high NA EUV system overview and first imaging and overlay performance.” *JM3* 24(1), 011009, 2024. [DOI](https://doi.org/10.1117/1.JMM.24.1.011009)
18. <span id="ref-imec-roadmap"></span> imec. *Patterning Roadmap: Extending EUV Lithography with High-NA (0.55) and Hyper-NA (0.75) into the Ångström Era*. [imec 官网](https://www.imec-int.com)
19. <span id="ref-wong01"></span> Wong, A. K. *Resolution Enhancement Techniques in Optical Lithography*. Bellingham: SPIE Press, 2001. [DOI](https://doi.org/10.1117/3.401208)
20. <span id="ref-levenson82"></span> Levenson, M. D., Viswanathan, N. S. 与 Simpson, R. A. “Improving resolution in photolithography with a phase-shifting mask.” *IEEE Transactions on Electron Devices* 29(12), 1828–1836, 1982. [DOI](https://doi.org/10.1109/T-ED.1982.21037)
21. <span id="ref-culitho"></span> TSMC, ASML, Synopsys & NVIDIA. *GPU-Accelerated Computational Lithography (cuLitho) and Curvilinear Inverse Lithography Technology (ILT) Technical Disclosures*. SPIE Advanced Lithography / TSMC Technology Symposium, 2023–2025.
22. <span id="ref-gallatin05"></span> Gallatin, G. M. “Resist blur and line edge roughness.” *Proc. SPIE* 5754, 38–52, 2005（奠定光刻 RLS 三角权衡理论）.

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
