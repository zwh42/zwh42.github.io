## FP．从 Maxwell 方程开始，先确定求解对象

OPC 的输入是几何，物理系统直接响应的却是电磁场。对时间因子采用 $e^{-i\omega t}$、线性介质且无外加体电流的区域，频域电场满足

$$
\nabla\times\!\left(\boldsymbol\mu^{-1}\nabla\times\mathbf E\right)
-\omega^2\boldsymbol\varepsilon\mathbf E=0.
\tag{FP1}
$$

这里的 $\boldsymbol\varepsilon$、$\boldsymbol\mu$ 分别是介电率和磁导率，掩模厚度、侧壁、吸收层及膜堆都进入这些系数和几何边界。还必须指定入射场、材料界面条件，以及散射场向外辐射的条件。没有表面电流时，界面两侧切向 $\mathbf E$ 与 $\mathbf H$ 连续。MIT 的电磁学讲义可用于核对场与能流的基础关系；Schädle 等的光刻掩模散射论文则直接列出了这一频域方程、辐射条件与界面匹配。[[11]](#ref-11)[[17]](#ref-17)

式（FP1）是局部微分方程，但“方程局部”不意味着“解只依赖有限距离内的几何”。边界条件与传播会把其他区域的信息带入解中。忽略外围几何，相当于改变了所求的边值问题；Maxwell 方程本身没有给出一个通用于所有结构的硬截断半径。

胶最终响应的是吸收与化学过程。对线性、各向同性、非磁性吸收介质，若损耗已计入复介电率，单位体积的时间平均吸收功率为

$$
q_{\rm abs}(\mathbf r)=\frac{\omega}{2}
\operatorname{Im}\varepsilon(\mathbf r)\,|\mathbf E(\mathbf r)|^2.
\tag{FP2}
$$

式中 $\varepsilon$ 是绝对介电率；若使用相对介电率，还需乘 $\varepsilon_0$。这个表达式由谐波场的功率耗散直接得到。膜内反射、驻波、偏振和高度都会改变场，随后还要经过产酸、后烘、显影等过程。因此必须先确定验收对象是空气中的图像、胶内某一高度的图像，还是三维胶形貌。Liu 等的全芯片三维光刻框架将掩模、胶和晶圆形貌分开讨论，也说明单个二维胶轮廓会漏掉某些三维问题。[[18]](#ref-18)

为了让整层 OPC 可计算，通常逐层引入近似。下表中每一步都有自己的验证责任。

| 从什么模型走向什么模型 | 引入的条件或近似 | 扩大邻域能否单独解决其误差 |
|---|---|---|
| 三维电磁散射 → 薄掩模透过率 $m(\mathbf r)$ | 用局部复透过率代替厚度方向及边缘散射 | 不能恢复模型中缺失的掩模三维响应 |
| 矢量传播 → 标量传播 | 忽略或简化偏振、纵向场和矢量耦合 | 不能恢复被舍去的场分量 |
| 一般成像 → 局部平移不变算子 | 在所讨论区域内使用同一组响应核 | 不能替代场依赖、膜堆或像差模型 |
| 连续成像 → 有限核数、有限窗口和网格 | 通道压缩、空间截断与离散化 | 扩大窗口只改善其中的空间部分 |
| 胶内吸收与化学 → 阈值轮廓 | 用紧凑模型代替过程演化 | 需要另行校准并验证胶模型 |

Kirchauer 的博士论文按标量衍射、矢量扩展、光源积分与严格电磁模型组织了这些层次。[[12]](#ref-12) 以下推导将明确停留在薄掩模、标量、局部平移不变的成像模型上；它给出可分析的邻域误差，但不把这些近似等同于完整物理。

还有一个容易混用的“分块”。严格电磁求解器可以把空间分区，用透明边界、PML 和界面迭代交换场；Schädle 等正是这种做法。[[17]](#ref-17) OPC 的 halo 则通常是给紧凑成像算子提供版图上下文。前者要正确耦合边值问题，后者要控制模型输入的截断。两者都需要处理边界，参数的物理含义和收敛标准却不同。

## FP．部分相干成像真正对哪些距离敏感

在上述标量模型下，先不要引入任何经验半径。单次照明实现产生的像面场为

$$
U(\mathbf x)=\int h(\mathbf x-\mathbf r)
m(\mathbf r)E_{\rm inc}(\mathbf r)\,d\mathbf r.
\tag{FP3}
$$

把光强写成时间或统计平均 $I=\langle UU^*\rangle$，定义入射场的互强度

$$
J_{\rm inc}(\mathbf r_1,\mathbf r_2)
=\langle E_{\rm inc}(\mathbf r_1)E_{\rm inc}^*(\mathbf r_2)\rangle,
$$

直接展开乘积，就得到空间域的双重积分

$$
\begin{aligned}
I(\mathbf x)=\iint &h(\mathbf x-\mathbf r_1)h^*(\mathbf x-\mathbf r_2)
m(\mathbf r_1)m^*(\mathbf r_2)\\
&\times J_{\rm inc}(\mathbf r_1,\mathbf r_2)
\,d\mathbf r_1d\mathbf r_2.
\end{aligned}
\tag{FP4}
$$

这里同时存在两种距离。传播核关心 $\mathbf x-\mathbf r_1$ 和 $\mathbf x-\mathbf r_2$；相干性关心两处掩模位置之间的 $\mathbf r_1-\mathbf r_2$。这一区别正是不能把相干长度直接当作观察点邻域半径的原因。

若照明由互不相干的平面波源点组成，令 $S(\mathbf s)$ 为其归一化权重，有

$$
I(\mathbf x)=\int S(\mathbf s)
\left|\int h(\mathbf x-\mathbf r)m(\mathbf r)
e^{i2\pi\mathbf s\cdot\mathbf r}\,d\mathbf r\right|^2d\mathbf s.
\tag{FP5}
$$

这就是逐源点传播后作非相干强度叠加的 Abbe 表示。把积分顺序交换，能够得到 Hopkins 的 TCC 表示；其经典出处为 Hopkins 1953 年论文，具体实现推导可在 Kirchauer §§4.3.1–4.3.2 核对。[[12]](#ref-12)[[13]](#ref-13) 式（FP4）与式（FP5）在所列条件下描述同一个成像过程；它们没有额外假设一个有限邻域。

围绕观察点把掩模分成近区 $N$ 和远区 $F$，双重积分也分成

$$
I=I_{NN}+2\operatorname{Re}I_{NF}+I_{FF}.
\tag{FP6}
$$

近远区之间的相关性减弱，会压低部分 $I_{NF}$，但不强制 $I_{FF}$ 消失。远处相邻的两点仍可能彼此相关，远区自身的强度贡献也仍然存在。充分非相干的极限尤其清楚，交叉干涉消失以后，剩下的是各处强度经强度点扩散函数叠加。MIT 的相干成像讲义分别推导了这两种极限。[[14]](#ref-14)

因此，**相干长度控制的是哪些成对贡献还能有效干涉；邻域半径控制的是对某个输出点省略了哪些输入位置。** 两者相关，却没有可以直接互换的定义。有效邻域还必须考虑光瞳尾部、远区面积、实际透过率、相位，以及边缘对光强的敏感程度。

<!-- AIRY_SECTION -->
## FP．二维圆形光瞳，怎样把尾部累积成误差预算

前面的狭缝光瞳给出一维振幅尾部。现在换成一个可以解析积分的二维例子，专门检查“远处每一点都很弱，所以总和也很弱”这个判断。

取无像差、无渐晕的理想圆形光瞳，截止频率 $f_c=\mathrm{NA}/\lambda$，$\lambda$ 为真空波长，坐标已折算到晶圆侧。对圆盘频域积分，得到径向相干响应

$$
h(r)=2\pi\int_0^{f_c}fJ_0(2\pi fr)\,df
=\frac{f_cJ_1(2\pi f_cr)}{r}.
\tag{FP7}
$$

$J_\nu$ 是第一类 Bessel 函数。为比较累计能量，将模平方归一化为积分等于 1 的强度 PSF

$$
p(r)=\frac{|h(r)|^2}{\pi f_c^2}
=\pi f_c^2\left[\frac{2J_1(v)}{v}\right]^2,
\qquad v=2\pi f_cr.
\tag{FP8}
$$

半径 $R$ 之外的能量比例为

$$
T(R)=\int_R^\infty2\pi r p(r)\,dr
=\int_{v_R}^\infty\frac{2J_1(v)^2}{v}\,dv
=J_0(v_R)^2+J_1(v_R)^2,
\quad v_R=2\pi f_cR.
\tag{FP9}
$$

这个尾部积分可以直接核对。由 $J_0'=-J_1$ 和 $J_1'=J_0-J_1/v$，有

$$
\frac{d}{dv}(J_0^2+J_1^2)=-\frac{2J_1^2}{v}.
$$

再使用无限远处趋于零，就得到式（FP9）。递推、导数与大参数渐近式均可在 NIST DLMF §§10.6、10.17 核对。[[15]](#ref-15) 单点强度的远场包络按 $r^{-3}$ 衰减；但一圈的面积元还有 $2\pi r\,dr$，积分后留下

$$
T(R)\sim\frac{2}{\pi v_R}
=\frac{1}{\pi^2f_cR},\qquad f_cR\longrightarrow\infty.
\tag{FP10}
$$

也就是说，局部强度下降很快，累计尾部仍只有 $1/R$ 的渐近衰减。用随文程序实际计算得到

| 圆形半径 $R/(\lambda/\mathrm{NA})$ | 半径以外的总能量比例 $T(R)$ |
|---|---|
| 0.609835，第一暗环 | 约 16.2215% |
| 5 | 约 1.99444% |
| 10 | 约 1.00518% |
| 20 | 约 0.504594% |

这些比例属于理想 PSF 的积分，尚未说明某个实际版图会产生相同的光强误差。为了把它变成一个清楚的界，再加上**完全空间非相干、输入强度透过率 $0\leq a(\mathbf r)\leq1$** 的条件，此时归一化图像满足 $I=p*a$。如果把圆形邻域外的输入置零，

$$
0\leq I(\mathbf x)-I_R(\mathbf x)
=\int_{|\mathbf x-\mathbf r|>R}p(\mathbf x-\mathbf r)a(\mathbf r)\,d\mathbf r
\leq T(R).
\tag{FP11}
$$

外围全亮的无限区域达到这个上界，足够大的亮环可以逼近它。有限版图、遮光面积或单独计算的远场背景通常会收紧这个界。这个不等式也不适用于直接估计部分相干场的干涉交叉项。

沿用前文式（8）的教学预算，$w=40\,\mathrm{nm}$、NILS 为 2、阈值 0.25，允许边缘误差为 0.2 nm，对应小扰动光强预算 0.0025。在本节的保守强度界下，解 $T(R)=0.0025$，得到

$$
R\approx40.4592\,\frac{\lambda}{\mathrm{NA}}.
\tag{FP12}
$$

这个数是为满足所选最坏情况光强界而算出的圆形半径，**不是某个工艺所需半径的预测，也没有证明该 PSF 下必然存在达到这些局部边缘条件的生产版图**。它的作用是显示预算、维数和外围面积都会进入答案，因此不能从第一暗环或一个固定倍数推导出普适的截断上限。后文 Mack 的历史估算仍可用来安排扫描，但不能替代这里的条件检查。

<figure class="technical-figure" id="fig-airy">
<div class="figure-image"><a href="/assets/images/opc-neighborhood/airy-tail-budget.png"><img src="/assets/images/opc-neighborhood/airy-tail-budget.png" alt="理想圆形光瞳的局部强度旁瓣与半径外累计能量，后者渐近按半径倒数衰减，教学光强预算对应约40.46个归一化半径" loading="lazy" decoding="async"></a></div>
<figcaption markdown="span">图 AIRY．左图比较局部强度，右图比较半径外的能量积分。圆形、无像差、标量 PSF 的解析计算；非相干光强界及教学预算见式（FP11）。来源为[本文第一性原理计算程序](/assets/images/opc-neighborhood/first_principles.py)与[计算数据](/assets/images/opc-neighborhood/first-principles-results.json)，图表按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。</figcaption>
</figure>

数值核查没有直接把振荡积分截到任意远处并宣称剩余为零。程序分别对从零到各测试半径的径向能量积分，再加式（FP9）的解析剩余；7 个测试位置的归一化残差最大约为 $6.7\times10^{-16}$。这是解析关系与双精度数值积分的一致性检查，不是实际镜头或胶模型的精度证明。

对相干和部分相干模型，应回到场或互强度。有限版图上还可用 Cauchy–Schwarz 不等式写出 $\vert\delta u_k\vert\leq\Vert h_{k,F}\Vert_2\Vert m_F\Vert_2$，再代回式（4）。其中第二项会随外围透光面积增长。只控制核的 $L^2$ 尾能量，仍不足以脱离输入版图直接给出统一的场误差。

<!-- INVERSE_SECTION -->
## FP．局部响应，为什么不能保证局部最优校正

OPC 不仅在算图像，也在求让边缘回到目标位置的掩模修改。设第 $j$ 个掩模边段位移为 $p_j$，第 $e$ 个输出轮廓的法向位置为 $n_e$。在固定阈值、正常可微轮廓下，对 $I(n_e;\mathbf p)=I_{\rm th}$ 隐式求导，得到

$$
\frac{\partial n_e}{\partial p_j}
=-\frac{\partial I_e/\partial p_j}{\partial I_e/\partial n},
\qquad
\frac{\partial I_e}{\partial p_j}
=2\operatorname{Re}\sum_kw_k u_k^*(\mathbf x_e)
\left[h_k*\frac{\partial m}{\partial p_j}\right](\mathbf x_e).
\tag{FP13}
$$

这里的控制点在当前线性化时刻取定，$\partial m/\partial p_j$ 表示边段移动带来的掩模变化，可以用边界形状导数或一致的栅格近似实现。低图像斜率会放大边段到轮廓的灵敏度。若阈值本身依赖图像，则应对完整隐式轮廓函数求导，不能沿用只含 $I$ 的分母。

Lin 等 2011 年的稀疏矩阵 MB-OPC 论文直接使用控制点强度对边段位移的 Jacobian，并通过 sensitive area 筛选需要计算的矩阵项。[[19]](#ref-19) 本文式（FP13）进一步把强度灵敏度写成边缘位置灵敏度，二者不应混用。

即使前向 Jacobian $J$ 只连接附近边段，求解 $J\Delta\mathbf p=-\mathbf e$ 或带正则项的正规方程时，其逆一般也不是有限带宽。一个完全独立于光刻配方的数学例子是

$$
J_{ij}=\delta_{ij}-\alpha(\delta_{i,j-1}+\delta_{i,j+1}),
\qquad0<\alpha<\tfrac12.
\tag{FP14}
$$

$J$ 只耦合相邻三个位置，但 $J^{-1}=\sum_{k\geq0}(\alpha A)^k$，其中 $A$ 是链的邻接矩阵。有限链中 $\Vert\alpha A\Vert_2<1$，级数收敛；经过越来越长路径的项使逆矩阵跨越多个邻接距离。误差传播可以衰减，却不在固定两层之后严格归零。

<figure class="technical-figure" id="fig-inverse">
<div class="figure-image"><a href="/assets/images/opc-neighborhood/inverse-coupling.png"><img src="/assets/images/opc-neighborhood/inverse-coupling.png" alt="三对角局部Jacobian的非零位置只在相邻点，逆矩阵对中央目标扰动的响应却延伸到多个位置，耦合越强衰减越慢" loading="lazy" decoding="async"></a></div>
<figcaption markdown="span">图 INVERSE．81 个变量的无量纲线性代数算例。曲线为解 $J\Delta\mathbf p=\mathbf e_0$ 后按中心值归一化的响应，不是光刻测量或实际边段移动量。来源为[本文第一性原理计算程序](/assets/images/opc-neighborhood/first_principles.py)与[计算数据](/assets/images/opc-neighborhood/first-principles-results.json)，图表按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。</figcaption>
</figure>

这一推导说明，前向的空间截断、一次更新所需的灵敏度范围，以及最终逆问题的协调范围，是不同的问题。后文的 $2R$ 是特定局部损失下一次独立完整梯度的依赖，并不是最终校正解的通用作用半径。多轮交换信息可以逐步传播影响；带全局约束、密度项或共同正则项的优化，还必须直接追踪那些额外依赖。
