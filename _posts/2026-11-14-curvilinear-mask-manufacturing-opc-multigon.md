---
layout: post
read_time: true
show_date: true
title: "曲线掩模走到哪了，OPC 又该怎么变"
date: 2026-11-14 21:00:00 +0800
last_modified_at: 2026-11-14
author: 端点星日志
description: "从 VSB 与 multi-beam 写入、MULTIGON 与 OASIS，一路讨论 curvilinear OPC、ILT、mask-wafer co-optimization，以及优化结果怎样经过制造与验证。"
categories: [掩模工艺]
tags: [曲线掩模, OPC, ILT, MULTIGON, 计算光刻]
toc: true
mathjax: true
---

芯片版图里有很多直角，真实掩模上的拐角却总有些圆。电子束写入、显影和刻蚀都有各自的分辨能力，画在文件里的尖角，做出来很难原样保留。晶圆曝光还会再改变一次轮廓。光刻工程师早就习惯了这种差别，也为此做了大量补偿。

现在，行业开始认真考虑，让掩模文件本身就带着曲线。

Curvilinear mask 和 freeform mask 讨论了很多年。最近两年再看这个话题，变化已经落到了设备和工艺上。我把 SPIE 论文、掩模厂披露和设备商资料放在一起读，觉得最值得追下去的是一个很具体的问题。过去，算法想得到的形状，制造未必愿意接；如今写入能力放宽了，OPC 能从中拿到多少好处，又会给掩模厂增加哪些工作？

先交代一下范围。下面讨论的是截至 2026 年 11 月中旬的公开进展。各厂真正用了多少曲线掩模，具体覆盖哪些量产层，公开资料还拼不完整。不过，商用设备、实物掩模和配套软件的证据，已经足够让我们把这件事讲得比“曲线能改善工艺窗口”更具体一些。

## VSB 和 multi-beam，写入时间为什么不同

过去限制曲线的一笔账，是 write time。要看清这笔账，得先看看 VSB 和 multi-beam 怎样把电子送到 resist 上。

VSB 的全称是 variable-shaped beam。一束电子经过 shaping apertures，形成大小可变的矩形或特定三角形，再通过 deflection 把一个个 shot 放到相应位置。一个大矩形用很少的 shot 就能写完，换成曲线边界，fracture 就可能产生很多很小的 shot。每个 shot 都有 exposure time，也有与 beam blanking、shaping 和 positioning 有关的时间开销。图形面积没有增加，shot count 仍可能涨得很快。[[1]](https://api.pageplace.de/preview/DT0400.9781420028782_A25112843/preview-9781420028782_A25112843.pdf)

<figure class="technical-figure" id="fig-1">
  <div class="figure-image"><a href="/assets/images/references/curvilinear-2026/nuflare-vsb-multi-beam.png" target="_blank" rel="noopener" aria-label="NuFlare 的 Single VSB 与 Multi-beam 原理比较，在新标签页查看原图"><img src="/assets/images/references/curvilinear-2026/nuflare-vsb-multi-beam.png" alt="NuFlare 的 Single VSB 与 Multi-beam 原理比较" width="2000" height="1125" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 1　VSB 用 shaped shots 组织曝光，multi-beam 将图形转换成 rasterized exposure data。原图来自 NuFlare 的 Curvilinear MPC in Zero Time，2022 年 BACUS/eBeam Initiative 演示，第 2 页。图中的 262K beams 对应该演示所述代际。© NuFlare。[[2]](https://www.ebeam.org/docs/curvilinear-mpc-in-zero-time.pdf) [原版权声明](https://www.ebeam.org/docs/curvilinear-mpc-in-zero-time.pdf)。</figcaption>
</figure>

Multi-beam 用 aperture array 把电子束分成大量 beamlets，每一束可以单独 blank 或调节 exposure time。以 IMS 早期量产架构为例，阵列有 512 × 512，也就是 262,144 束；配合 beam deflection 和 stage scanning，在写入区域内累积需要的 dose。它并不沿着每条曲线逐点描边，曲线边界最终由空间采样、grayscale dose 和工艺响应共同实现。[[3]](https://www.ims.co.at/wp-content/uploads/2019/01/2013-09-30_BACUS_SPIE-Vol-8880-50_invited.pdf)

两种架构对同一张 mask 的成本判断，会很不一样。

VSB 遇到大块、简单、shot count 低的图形，可以很高效。Multi-beam 要按设定的扫描与曝光策略处理区域，图形简单时未必有同样大的节省。因此，不能只凭 beam 数量就推断谁一定更快。

下面这张历史曲线把取舍画得很清楚。同一组 EBM-9500 与 MBM-1000 的比较中，VSB 的 write time 随 shot count 上升，multi-beam 曲线接近水平；把 dose 从 50 μC/cm² 提到 75 μC/cm²，两类设备的时间都会增加。低 shot count 区间，VSB 可以更快。图里的具体交点属于当时的设备和条件，不能当作今天选择 writer 的固定阈值。[[4]](https://design2silicon.com/wp-content/uploads/2020/08/113270K-2020.pdf)

<figure class="technical-figure" id="fig-2">
  <div class="figure-image"><a href="/assets/images/references/curvilinear-2026/vsb-mbm-throughput.png" target="_blank" rel="noopener" aria-label="NuFlare 历史 VSB 与 MBM-1000 write-time 曲线，在新标签页查看原图"><img src="/assets/images/references/curvilinear-2026/vsb-mbm-throughput.png" alt="NuFlare 历史 VSB 与 MBM-1000 write-time 曲线" width="640" height="415" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 2　NuFlare 2016 年的 write-time estimation，比较 EBM-9500 与 MBM-1000，以及 50/75 μC/cm² 两组条件。此处从 D2S 的 SPIE 2020 论文 Fig. 10 提取原图，只裁去周围论文正文，保留坐标、legend 和图内日期。© 原图 NuFlare；转载出处为 SPIE 113270K，正文第 7 页、PDF 第 8 页。[[4]](https://design2silicon.com/wp-content/uploads/2020/08/113270K-2020.pdf) [原版权声明](https://design2silicon.com/wp-content/uploads/2020/08/113270K-2020.pdf)。</figcaption>
</figure>

把时间拆开看，会更容易理解那两条曲线。下面这个式子只用于解释 VSB 的时间组成，不代表某台设备的 scheduler。

$$
\begin{aligned}
T_{\mathrm{VSB}}
&\approx \sum_p\sum_k
\left(t_{\mathrm{ovh},p,k}+\frac{D_{p,k}}{J_{p,k}}\right) \\
&\quad +T_{\mathrm{stage/cal}}.
\end{aligned}
$$

$$p$$ 表示 pass，$$k$$ 表示该 pass 内的 shot；$$t_{\mathrm{ovh},p,k}$$ 是每个 shot 的 overhead，$$T_{\mathrm{stage/cal}}$$ 表示另计的 stage 与 calibration 时间。$$D_{p,k}$$ 是该 shot 在该 pass 内的 dose，$$J_{p,k}$$ 是对应 current density。若分别用 $$\mathrm{C/m^2}$$ 和 $$\mathrm{A/m^2}$$，则 $$D_{p,k}/J_{p,k}$$ 的单位为秒，对应 exposure time，式中其他时间也用秒。在近似相同的 $$J$$ 下，小 shot 的曝光时间并不会仅仅因为面积小，就按面积同比缩短；shot count 和 overhead 依然要付。Overlap shots、不同 dose assignment 和实际调度会改变细节，不能拿这个简式做设备报价。

Multi-beam 的扫描位置和数据输出节奏，更多由 writing area、pixel/beam grid、dose 与 scan strategy 决定。固定这些条件，增加一段曲线通常不会像 VSB 那样增加一串独立 shot 操作。这就是所谓 write time 对 pattern complexity 不敏感的适用范围。Dose 提高到超过现有扫描节奏能够交付的范围，仍需要更长曝光时间或不同扫描设置。

Dose 也牵涉精度。VSB 可以逐 shot 调 dose；若要在一个图形内部更细地调整，往往要把 shot 拆小，或重新优化 overlap。Multi-beam 可以在 beam/pixel 对应的尺度上做更细的 dose modulation，给 pixel-level MPC 留出空间。NuFlare 的 2022 年资料还讨论了 current density、resist heating 和 pass count 的取舍。这是具体架构带来的工程余地，不能推导成所有 multi-beam mask 都天然更准。[[2]](https://www.ebeam.org/docs/curvilinear-mpc-in-zero-time.pdf)

这里的 pass 也值得多说半句。Multi-pass 常把总 dose 分配到多次曝光，配合不同写入位置或 stripe 安排，改善部分 stitching 和位置相关误差。总 dose 保持不变时，pass 数翻倍不等于电子曝光量翻倍；新增的扫描与定位开销却仍可能增加时间。实际收益要看误差来源，不能指望多写几次就消掉所有系统误差。JEOL 在 2026 年资料中专门介绍保持 throughput、改善 CD 的 Shift Passes Stripe Scheduling，说明这类调度到今天仍是设备研发内容。[[5]](https://www.jeol.com/assets/pdf/ir/financial_results/financial_results_briefing_2026_dab6Ky.pdf)

Multi-beam 自己也有校准负担。大量 beamlets 的位置、dose response、array distortion 和 stage motion 都得处理。IMS 的 local registration 研究就专门比较了 calibration 前后的结果。另一方面，IMS、HOYA 和 FUJIFILM 的 EUV mask-stack 实验指出，stack composition 的细小变化也可能要求重新匹配模型。电子散射、resist 和 etch 的影响，不会随着 beam 数量增加而消失。[[6]](https://www.ims.co.at/wp-content/uploads/2019/01/2015-04-04_PMJ_SPIE-Vol-9658_36.pdf)、[[7]](https://www.ims.co.at/wp-content/uploads/2022/04/Hudek_JM3-204_041402_online_2021.pdf)

| 比较项目 | VSB | Multi-beam |
|---|---|---|
| Exposure 的组织方式 | 依次放置 shaped shots | 大量 beamlets 并行，配合 rasterized dose data |
| 容易推高 write time 的因素 | Shot count、shot overhead、dose、pass 与 stage 调度 | Writing area、dose、scan/pass strategy、data path 供给 |
| 简单、大块图形 | 少量 shot 可以很有效率 | 扫描本身有时间成本，未必更快 |
| 密集 curvilinear 图形 | 细碎 fracture 可能带来大量 shot | 固定扫描条件下，对边界复杂度较不敏感 |
| 局部 dose control | 按 shot 控制，细化可能增加 shot | 按 beam/pixel 的尺度控制，仍受硬件量化和工艺限制 |
| 精度问题 | Shot placement、stitching、heating、工艺误差 | Beam-array calibration、scan/stitching、dose 与工艺误差 |
| 对 OPC 的成本含义 | Shot count 和实际 fracture 策略很重要 | 不能只优化 shot count，还要看 dose margin、数据与制造稳定性 |

这也意味着，曲线没有把 VSB 直接排除出去。D2S 的 193i 研究用 mask-wafer co-optimization 寻找 overlapping VSB shots，让较少的 shots 在工艺后形成需要的轮廓。适合与否仍取决于目标图形、resist 和 write-time 预算，不能只看输入文件是否有曲线。[[4]](https://design2silicon.com/wp-content/uploads/2020/08/113270K-2020.pdf)

新设备还在继续放宽边界。NuFlare 在 2025 年 9 月发布面向 A14 的 MBM-4000，公布超过 50 万束 beamlets，以及更小 beam size 和更高 current density。其标称 placement accuracy 为 1.1 nm，CD accuracy 为 0.5 nm，均为 3σ。Beam size、address grid 和最终 resolution 是不同指标，设备规格也不能直接替代实际 mask contour 的测量。[[8]](https://www.nuflare.co.jp/wp-content/uploads/news/news_20250930.pdf)

## 制造端走到了哪一步

那曲线本身究竟好在哪里？

一部分收益来自形状自由度。传统 OPC 常把直线边界切成小段，逐段移动；curvilinear OPC 可以调整曲线控制点，ILT 则从晶圆目标和成像模型反求掩模。它们并不对应唯一的算法，最终都要受制造条件约束。Freeform 也没有“想怎么画就怎么画”的意思，最小间距、局部宽度、曲率和小图形规则照样存在。

另一部分收益发生在掩模制造本身。尖角附近的 dose margin 可能比较差，设计里费力保留的直角，实际加工时又会被圆化。直接优化一个工艺能稳定实现的轮廓，有机会减少这种偏差。

这方面已经有实物比较。Micron 和 D2S 在 2024 年的 SPIE 期刊论文中，用 NuFlare MBM 2000 PLUS 在同一片掩模上制作两类接触孔阵列，再从 SEM 图像提取轮廓。所测曲线阵列的制造变化较小。这个结果让我更愿意认真看待曲线掩模，因为它比较了做出来的东西。至于曲率太大、颈部太窄的结构，仍然可能很难制造，不能从一个阵列推到所有图形。[[9]](https://design2silicon.com/wp-content/uploads/2024/06/Curvilinear-mask-metrology-what-is-the-equivalent-critical-dimension.pdf)

制造商的披露也能看出工作重心在变化。TSMC 的 2025 年报把 EUV blank、多束写入分辨率、掩模工艺条件放在一起讨论，提到曲线图形的尺寸均匀性、保真度，以及电子束检测和修补的进展。对一家先进制造商来说，曲线显然已经是需要在工艺里处理的对象。[[10]](https://investor.tsmc.com/sites/ir/annual-report/2025/2025%20TSMC%20Annual%20Report.E.pdf)

外部掩模厂也在做。Tekscend 和 Winbond 的联合工作出现在 2025 年官方会议程序里，讨论 multigon 曲线掩模的制造性；Intel 在同年 SPIE Photomask 会议上的邀请报告，已经把题目写到从 OPC 输出一路做到 finished plate。会议题目本身不能证明生产良率，却能说明大家正在解决的问题已经具体到哪一步。[[11]](https://annex.jsap.or.jp/group/ngl/docs/NGL2025_Program%20%282%29.pdf)、[[12]](https://www.spiecareercenter.org/documents/ConferencesExhibitions/Programs/2025/PUV25-Final-ExGuide.pdf)

有些工厂可以处理部分曲线层，有些在扩大覆盖，有些还在评价新格式和新设备。2026 年 eBeam 行业调查里，87% 的受访者认为，大多数领先掩模厂现在或三年内会制造至少一个以曲线为主的层。这个数字表达的是信心和预期，不能拿来当实际出货比例。同一份调查里，曲线制造的首要担忧仍然是检测。[[13]](https://www.ebeam.org/docs/2026-ebeam-luminaries-survey-final-web.pdf)

## MULTIGON 怎样扩展 OASIS

Writer 能接曲线以后，文件里怎样保存它，就变成了实际生产问题。MULTIGON 经常在这里出现，也很容易被讲成一种取代 OASIS 的新格式。

先把名字放回各自的位置。OASIS 是 Open Artwork System Interchange Standard，基础规范是 SEMI P39。MULTIGON 是 P49 这项 curvilinear extension 引入的几何 record，用来在 OASIS 中描述 spline-based figures。SEMI 将这项扩展定义为 P39 的 superset。比较时应当说“基础 P39/OASIS 的几何表示”与“带 P49/MULTIGON 扩展的 OASIS”，两者属于同一格式体系的不同能力范围。[[14]](https://store-us.semi.org/products/p04900-semi-p49-specification-for-experimental-curvilinear-multigon-extension-to-semi-p39)

基础 OASIS 本来就很会压缩。Cell hierarchy 可以复用结构，repetition 可以紧凑地描述重复图形，modal variables 减少重复字段，CBLOCK 则提供压缩数据块。KLayout 的文档和实现还把 shape-array compaction 与 CBLOCK 分开处理，说明这里包含不同层面的压缩手段。[[15]](https://klayout.org/downloads/master/doc-qt5/code/class_SaveLayoutOptions.html)、[[16]](https://github.com/KLayout/klayout/blob/master/src/plugins/streamers/oasis/db_plugin/dbOASISFormat.h)

它也支持 arbitrary-angle POLYGON，并非只能写 Manhattan 图形。基础 OASIS 已经有 CIRCLE record。圆可以由专用 primitive 表达，但一般的自由曲线边界，仍缺少像 spline 那样通用的原生表示。Nippon Control System 的格式文档同时列出了基础 OASIS 的 CIRCLE，以及 OASIS.CL 中新增的 MULTIGON。[[17]](https://harbor.nippon-control-system.co.jp/ebv/en/docs/appendix/format_restriction/)

这正是原有压缩方式碰到的限制。一个复杂轮廓即便存进 CBLOCK，解压后还是很多 polygon vertices，MPC、Boolean 和 MRC 仍要处理它们。若版图中又有大量相互不同的 ILT 形状，repetition 也不可能把所有差异都省掉。MULTIGON 通过曲线参数描述边界，可以从表示层面减少所需的点；实际省多少，还要由图形、误差要求和实现决定。

<figure class="technical-figure" id="fig-3">
  <div class="figure-image"><a href="/assets/images/references/curvilinear-2026/siemens-pwl-multigon.jpg" target="_blank" rel="noopener" aria-label="Siemens 官方的 PWL 与 MULTIGON 对比，在新标签页查看原图"><img src="/assets/images/references/curvilinear-2026/siemens-pwl-multigon.jpg" alt="Siemens 官方的 PWL 与 MULTIGON 对比" width="640" height="360" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 3　左侧用密集 PWL vertices 表达轮廓，右侧用较少参数表达 native curve。原图来自 Siemens 官方 Calibre Curvilinear MDP 页面，未重绘、未修改。© Siemens。图中点数仅为示意，不代表固定压缩率。[[18]](https://www.siemens.com/en-us/products/ic/calibre-manufacturing/curvilinear-data-preparation/clmdp/) [原版权声明](https://www.siemens.com/en-us/products/ic/calibre-manufacturing/curvilinear-data-preparation/clmdp/)。</figcaption>
</figure>

拿 cubic Bézier 来看，事情就直观了。一段曲线由 $$\mathbf P_0$$、$$\mathbf P_1$$、$$\mathbf P_2$$、$$\mathbf P_3$$ 四个 control points 决定，$$\mathbf P_0$$、$$\mathbf P_3$$ 是端点，中间两个点控制切向和弯曲形状。它们不必落在曲线上。[[19]](https://semiengineering.com/bringing-curvilinear-data-to-mask-data-prep/)

$$
\begin{aligned}
\mathbf B(t)
&=(1-t)^3\mathbf P_0+3(1-t)^2t\mathbf P_1 \\
&\quad+3(1-t)t^2\mathbf P_2+t^3\mathbf P_3, \\
&\qquad 0\le t\le1.
\end{aligned}
$$

这里 $$t$$ 是无量纲参数，$$\mathbf B(t)$$ 和四个 control points 使用相同的 mask 平面坐标与长度单位。

<figure class="technical-figure" id="fig-4">
  <div class="figure-image"><a href="/assets/images/references/curvilinear-2026/synopsys-cubic-bezier.webp" target="_blank" rel="noopener" aria-label="Synopsys 官方技术文章中的 cubic Bézier 原图，在新标签页查看原图"><img src="/assets/images/references/curvilinear-2026/synopsys-cubic-bezier.webp" alt="Synopsys 官方技术文章中的 cubic Bézier 原图" width="405" height="214" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 4　Cubic Bézier 的端点与 control points。原图来自 Synopsys 的 Al Blais 发表于 Semiconductor Engineering 的技术文章，2024 年 8 月 15 日，原 Fig. 3。© Synopsys。这里沿用原图标记，不另行生成或重绘。[[19]](https://semiengineering.com/bringing-curvilinear-data-to-mask-data-prep/) [原版权声明](https://semiengineering.com/bringing-curvilinear-data-to-mask-data-prep/)。</figcaption>
</figure>

PWL 则把轮廓写成一串 vertices，彼此用直线连接。它能逼近得很细，但每次降低 approximation tolerance，都可能增加点数。用一小段圆弧估算，在 $$\kappa\ell\ll1$$ 的近似下，最大弦高误差满足 $$e\approx\kappa\ell^2/8$$。这里 $$\kappa$$ 是局部曲率的大小，$$\ell$$ 是弦长；$$e$$ 与 $$\ell$$ 使用同一长度单位，$$\kappa$$ 使用对应的倒长度单位。曲率相近、总轮廓长度不变时，误差要求收紧十倍，线段数大致要增加到原来的 $$\sqrt{10}$$ 倍。这个简单几何估算说明了增长方向，不能当成完整 mask 的文件压缩率。

MULTIGON 也不只是一根独立 spline。Nippon Control System 的公开 EBV Text 文档展示了一个 outer contour、多个 holes，以及由多个 sections 组成边界的表示；section 可以是 linear、Bézier 或 B-spline，文档还区分 degree 和部分编码选项。这里引用的是厂商对曲线对象的文本表示，不能把这套可读语法误当成 P49 二进制文件的实际字节格式。[[20]](https://harbor.nippon-control-system.co.jp/ebv/en/docs/syntax/ebv_text/)

Explicit 与 implicit Bézier 又是进一步的取舍。Explicit 表示直接保存需要的 control-point 信息；implicit 表示按约定重建一部分控制信息，可能减少存储，但 encoder 和 decoder 必须对规则有相同理解。NCS 的实现文档以 ratio 参数说明了其中一种 implicit Bézier 处理方式。生产流程需要核对具体 representation，不能只确认双方都声称支持 MULTIGON 就结束。

| 对比项目 | 基础 P39/OASIS | 带 P49/MULTIGON 扩展的 OASIS |
|---|---|---|
| 格式关系 | 原有 interchange format | P39 的 curvilinear superset，增加几何 record |
| 一般自由曲线 | 通常以 PWL polygon 近似；CIRCLE 是已有专用 primitive | 可以用 spline-based figures 描述曲线边界 |
| 已有压缩 | Hierarchy、repetition、modal、CBLOCK 等 | 保留格式体系中的能力，并减少曲线表示所需参数 |
| 存储的几何信息 | Polygon vertices 等 | 曲线端点、control information、section/type 等 |
| 对已有 reader 的要求 | 支持对应 P39 版本及其实现范围 | 需要明确支持扩展与实际使用的表示，不能假定旧 reader 兼容 |
| 精度问题 | Approximation tolerance、坐标量化及后续处理 | Curve fitting、control-point 量化、数值计算及后续处理 |
| 到 writer 的最后一步 | 转换到 writer format，并 rasterize | 仍需转换和 rasterize；native curve 不会取消 pixel 与工艺限制 |

SEMI 对兼容性的说明很直接，采用该扩展的文件与现有 P39 reader 不兼容。因此，文件能保存、查看器能打开、MRC 能检查，以及 writer 能按预期写出，是需要分别验证的能力。退回 PWL 可以解决部分接口问题，但这会重新引入 discretization 和数据膨胀。[[14]](https://store-us.semi.org/products/p04900-semi-p49-specification-for-experimental-curvilinear-multigon-extension-to-semi-p39)

“原生曲线”也有精度边界。原始 ILT 轮廓拟合成 spline 时可能有 fitting error，control points 要存成有限精度坐标，Boolean、offset 和 fracture 还会产生新 sections。最后 rasterize 到 dose map，再经过 beam blur、resist 和 etch，都会影响实际轮廓。中途减少一次 PWL conversion 有价值，却不能把整段过程描述为没有误差。Synopsys 2026 年的技术说明特别提到 native curve Boolean、fracture，以及按 writer 约束拆分 monotonic sections 等实际工作。[[21]](https://semiengineering.com/a-new-fracture-engine-for-curvilinear-masks-and-multigon-mask-data/)

文件小也未必等于每一步都快。曲线求交、最近距离、局部曲率和 offset 都需要相应的 geometry algorithms。Reader 只实现显示，工具内部始终转回 polygon，或者修改一次就生成过多 control points，都可能影响结果。该怎么评价 MULTIGON，最后还是要看同等 fidelity 下的 file size、memory、runtime 和 wafer error。[[19]](https://semiengineering.com/bringing-curvilinear-data-to-mask-data-prep/)

2026 年 Tsai 等的 SPIE 工作已经把比较推进到这一层。他们研究 Bézier、B-spline 与不同 maximum allowable error，把 design、真实 mask contour 和 wafer simulation 联系起来。在所研究条件下，wafer error 低于真实 mask error，说明某些几何误差会被成像过程削弱，也给数据压缩留下余量。这里取得的是 imec 官方摘要，不能由此报出全文未核实的压缩倍数。[[22]](https://imec-publications.be/entities/publication/c951310f-6ef3-45a1-b00f-2f9295997166/full)

这让我更倾向于按 wafer sensitivity 分配 tolerance。平缓而不敏感的区域，可以少存一些信息；line end 或关键 SRAF 则应保留足够精度。统一把全版 PWL 切得极细，可能付出很大的数据成本，却没有换来相称的 wafer 收益。具体阈值还需要用本层实测和模拟来定。

生产端也已有采用披露。Photomask Japan 2026 的官方 tutorial 页面中，Synopsys 的 Kokoro Kato 已明确表示 P49/MULTIGON 正在用于 production。NCS 在 2026 年 8 月的软件 release notes 里也记录了 MULTIGON display 修正。前者支持“已有生产采用”，后者提醒我们仍要核对工具版本和实现细节，二者都不能用来推算全行业采用比例。[[23]](https://smartconf.jp/content/pmj2026/t_Kokoro_Kato)、[[24]](https://harbor.nippon-control-system.co.jp/ebv/en/blog/2026/08/28/02.07.00-released/)

P49 的正式版本状态仍需单独核实。SEMI 商店页面目前显示 P49-0823 Preliminary，同时保留旧到期提示；生产采用披露不能自动解决这个标准程序问题。交接数据时应确认实际版本和支持范围。[[14]](https://store-us.semi.org/products/p04900-semi-p49-specification-for-experimental-curvilinear-multigon-extension-to-semi-p39)

工厂还要把 interchange format 与 writer format 分开。SEMI P44/OASIS.MASK 针对 mask tools，不能与 P49 的曲线扩展混为一谈；IMS 的 MBW、NuFlare 的 MBF 又是具体写入数据路径中的格式。Calibre 当前资料列出 MBW 3.0 与 MBF 2.1 的 multigon 支持，表示曲线可以保留到更靠近 writer 的位置，随后仍要生成实际曝光数据。[[25]](https://www.semi.org/sites/semi.org/files/2024-07/CompilationTerms0624.pdf)、[[18]](https://www.siemens.com/en-us/products/ic/calibre-manufacturing/curvilinear-data-preparation/clmdp/)

<figure class="technical-figure" id="fig-5">
  <div class="figure-image"><a href="/assets/images/references/curvilinear-2026/siemens-curv-flow.jpg" target="_blank" rel="noopener" aria-label="Siemens 官方的 curvilinear flow，在新标签页查看原图"><img src="/assets/images/references/curvilinear-2026/siemens-curv-flow.jpg" alt="Siemens 官方的 curvilinear flow" width="640" height="128" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 5　Siemens 官方页面中的 Calibre curvilinear flow。OPC、MPC 与 MDP 各自处理不同任务，曲线表示要在这些步骤间传递。© Siemens，原图未修改。这是该厂商的产品流程示意，不能当作所有 mask shops 的统一流程。[[18]](https://www.siemens.com/en-us/products/ic/calibre-manufacturing/curvilinear-data-preparation/clmdp/) [原版权声明](https://www.siemens.com/en-us/products/ic/calibre-manufacturing/curvilinear-data-preparation/clmdp/)。</figcaption>
</figure>

## Curvilinear OPC 和 ILT，区别在哪里

数据能传过去，接着就要问，OPC 到底在优化什么。

“Curvilinear OPC”和“ILT”很容易被混用。两者都可能交出光滑的主图形，也都可能带着弯曲的 SRAF。只看最终 mask 的截图，通常分不出来。更有用的办法，是看优化器可以改哪些变量、能不能改变图形的连接关系，以及制造限制在哪一步介入。Model-based OPC 本来就在根据期望的 wafer 图形反求 mask，从数学问题看，它与 ILT 也没有一条绝对分界。

传统 edge-based OPC 把边界分成 fragments，移动边段，让模拟 wafer contour 靠近 target。Curvilinear OPC 可以延续这套迭代方式，把变量换成描述平滑边界的点或 spline 参数。移动一个控制点，会改变一段曲线，随后再做 lithography simulation、评价 EPE、继续修改。DAC 2025 的 CardOPC 就给了一个具体实现，用 cardinal spline 连接控制点，同时处理 width、space、area 和 curvature 的 MRC。[[26]](https://www.cse.cuhk.edu.hk/~byu/papers/C268-DAC2025-AnyAngleOPC.pdf)

这类方法通常从已有主图形和已插入的 SRAF 开始，保留较多几何结构。参数数目容易控制，制造规则也较容易在修改边界时介入。代价是，若流程没有另设增删图形的机制，单靠移动一圈边界，很难凭空找到另一种 SRAF 布局。这里说的是常见实现的搜索范围，不能据此断言所有 curvilinear OPC 都固定 topology。

常见 ILT 则把 mask 写成像素场，或者用 level set 的零等值线描述边界。后者通过一个标量场的演化来更新轮廓，在算法允许时可以发生图形合并、分裂。DevelSet 的研究就采用了 level set，并加入 curvature 项控制图形复杂度。更大的搜索范围给了它发现不同图形结构的机会，也增加了收敛、制造限制和计算的负担。[[27]](https://www.cse.cuhk.edu.hk/~byu/papers/J96-TCAD2023-DevelSet.pdf)

但 ILT 也可以直接优化曲线。Yi 和 Chen 在 2026 年发表的方法，用 periodic B-spline 表示边界，建立控制点与区域积分之间的关系，再计算目标函数对控制点坐标的梯度。它明确属于 ILT。把 ILT 定义成“逐像素修改”，会把这类方法漏掉。[[28]](https://www.global-sci.com/csiam-am/article/view/24050)

因此，“OPC 是局部优化、ILT 是全局最优”也说得太满。两个名字都不能保证找到全局最优解。初始化、允许的 topology 变化、制造约束和停止条件，都会影响结果。对工具选型来说，我更想看到同一套 model、同一套 MRC 和 process corners 下，谁交出的结果更好、谁能在预算内完成。

Siemens 的白皮书有一个很适合说明这种分工的例子。它先用 fast ILT 放置 curvilinear SRAF，再用修改过的 non-ILT OPC engine 优化主图形，承担 EPE convergence、MRC 和 SRAF print avoidance。一个 flow 里同时有 ILT 和 curvilinear OPC，各自处理适合的任务。[[29]](https://static.sw.cdn.siemens.com/siemens-disw-assets/prod/collateral_html/15Lso9o2H0pUfrxYdJlTUY/en-US/Curves%20ahead%21%20IC%20manufacturing%20prepares%20for%20curvilinear%20masks.pdf)

<figure class="technical-figure" id="fig-6">
  <div class="figure-image"><a href="/assets/images/references/curvilinear-2026/siemens-hybrid-ilt-opc.png" target="_blank" rel="noopener" aria-label="Siemens 原始 hybrid ILT 与 curvilinear OPC 流程图，在新标签页查看原图"><img src="/assets/images/references/curvilinear-2026/siemens-hybrid-ilt-opc.png" alt="Siemens 原始 hybrid ILT 与 curvilinear OPC 流程图" width="1077" height="625" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 6　Siemens 白皮书原 Fig. 6，PDF 第 9 页。Fast ILT 负责 CL SRAF insertion，后续 CL OPC 收敛主图形并检查成像。© Siemens，裁自原页，未重绘。这是厂商公开的一种实现。[[29]](https://static.sw.cdn.siemens.com/siemens-disw-assets/prod/collateral_html/15Lso9o2H0pUfrxYdJlTUY/en-US/Curves%20ahead%21%20IC%20manufacturing%20prepares%20for%20curvilinear%20masks.pdf) [原版权声明](https://static.sw.cdn.siemens.com/siemens-disw-assets/prod/collateral_html/15Lso9o2H0pUfrxYdJlTUY/en-US/Curves%20ahead%21%20IC%20manufacturing%20prepares%20for%20curvilinear%20masks.pdf)。</figcaption>
</figure>

还有一项选择，与叫 OPC 还是 ILT 没有直接关系。优化器究竟追名义条件下的 EPE，还是同时考虑 focus、dose 变化后的轮廓和 SRAF printing？只追一个最佳曝光点，可能得到很漂亮的 nominal contour，却在偏离焦点时很快恶化。Process variation band、共同 process window 和最差位置的 EPE，应该跟名义误差一起看。扩大搜索范围，并不会自动替 recipe 选好这些权重。

## 从理想 mask 到 mask-wafer co-optimization

接下来，理想 mask 还要经过制造。

常规分工中，OPC 或 ILT 交出目标 mask contour，mask shop 通过 MPC、MDP 和写入工艺尽量实现它。电子束、resist、显影和刻蚀各自引入变化，最终轮廓才会参与 wafer 曝光。MPC 补偿 mask manufacturing 的偏差，OPC 补偿 wafer imaging 的偏差；两者的目标和 model 需要接得上。[[30]](https://resources.sw.siemens.com/no-NO/technical-paper-curvilinear-mask-process-correction-status-quo-and-outlook/)

Mask-wafer co-optimization 把这一段关系放进优化。D2S 的 VSB MWCO 是一个很具体的版本，把 mask simulation 与 wafer simulation 串起来，用预测 wafer EPE 指导 shot reduction 和 shot edge 的调整。它还改变了交接内容，从 mask shapes 前移到已经考虑写入的 mask shots。Pang 的 2021 年综述把这一步讲得很清楚。[[31]](https://design2silicon.com/wp-content/uploads/2021/09/JM3-21008V_ILT-Review.pdf)

可以把它读成一条计算链。VSB shot 的位置和尺寸决定预测的 manufactured mask contour，后者再决定预测的 wafer contour，最后才算 wafer error。优化器沿着这条链判断 shot 该怎么改。若某种 mask 偏差会被成像系统明显削弱，就可能放宽对应的轮廓拟合要求；关键 line end 或 SRAF 上的微小变化，也可能需要更严格处理。这里的取舍需要 mask 与 wafer 两个 model 共同支持，不能拿某一处“不太影响 wafer”的结果当作任意放松 mask 规格的理由。

<figure class="technical-figure" id="fig-7">
  <div class="figure-image"><a href="/assets/images/references/curvilinear-2026/mwco-wafer-epe.png" target="_blank" rel="noopener" aria-label="D2S 与 Micron 的 MWCO 原图，VSB shots 按 wafer EPE 调整，在新标签页查看原图"><img src="/assets/images/references/curvilinear-2026/mwco-wafer-epe.png" alt="D2S 与 Micron 的 MWCO 原图，VSB shots 按 wafer EPE 调整" width="775" height="385" loading="lazy" decoding="async"></a></div>
  <figcaption markdown="span">图 7　D2S 与 Micron 的 JM3 2024 论文原 Fig. 9，PDF 第 7 页。蓝色矩形表示 VSB shots，红、绿轮廓分别为 simulated wafer 与 wafer target。图中 0 nm EPE 是所示位置的模拟结果，不能读成实测全版零误差。© 2024 SPIE，裁自原论文，未重绘。[[32]](https://design2silicon.com/wp-content/uploads/2024/02/JM3-23056SS_online.pdf) [原版权声明](https://design2silicon.com/wp-content/uploads/2024/02/JM3-23056SS_online.pdf)。</figcaption>
</figure>

这篇 2024 年论文也做了 wafer 实验。作者选取 61 种图形，在同一张 mask 上比较传统 OPC、overlapping shots 的 curvilinear ILT，以及加入 MWCO 的版本，使用 NuFlare EBM-9500 PLUS 写入，再测 7 个 focus、9 个 dose，共 63 种条件。两种 curvilinear ILT 方案相对传统 OPC 都获得超过两倍的 process window，采用的判据是 10% CD variation。MWCO 相对未加 MWCO 的 overlapping-shot 方案，process window 略好，同时只用约一半 shots。前一个比较体现 curvilinear ILT 流程的收益，后一个比较才显示该实验中 MWCO 的额外价值。把两个数字合成一句“MWCO 让 process window 翻倍”，会掩盖对照组的区别。[[32]](https://design2silicon.com/wp-content/uploads/2024/02/JM3-23056SS_online.pdf)

这个例子也接回了 VSB 与 multi-beam 的比较。VSB 可以把 shot count 直接纳入优化取舍；对 multi-beam，写入成本结构不同，降低几何复杂度未必按同样比例缩短 write time。D2S 也公开介绍过与 NuFlare 多束设备结合的 pixel-level dose correction。它属于另一条制造补偿路径，不能把 VSB MWCO 的 shot reduction 数字直接搬过去。[[33]](https://www.design2silicon.com/technologies/curvilinear/)

如今 MWCO 这个词也用于更广的工艺协同。Micron 在 2026 年 EUVL and Source Workshop 的 High-NA DRAM keynote 摘要里，把 mask data type、write process correction、blank selection 和 tonality 都纳入讨论。这里处理的是 mask 选择和制造怎样影响 wafer variability，范围大于某一个 VSB shot 优化算法。摘要明确说 High-NA 在 advanced DRAM 中仍处于 active evaluation，不能把它写成该方案已经量产的证明。[[34]](https://www.euvlitho.com/2026/2026%20EUVL%20and%20Source%20Workshop%20Abstract%20Book.pdf)

照明、mask 和 wavefront 也可以一起优化。ASML 在 2025 年年度披露中列出了 High-NA 的相关协同优化和 curvilinear OPC 性能改进。讨论这些工作时，最好写清变量。修改 source、修改 mask contour、修改 writer shots，以及更换 blank，是不同的动作，model 和约束也各不相同。[[35]](https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm)

## MULTIGON 会怎样改变优化与验证

那 MULTIGON 放进来以后，优化器会发生什么变化？

第一件事，是交付表示有机会与优化变量接近。若优化器本来就在修改 spline，结束后再展开成密集 PWL、随后重新拟合曲线，会增加中间转换和误差来源。保留曲线可以减少这种往返。但文件采用 MULTIGON，不代表 lithography simulator 从此不用 rasterization。模拟器仍可把曲线转成网格计算，也可以采用边界积分或区域积分。前面 B-spline ILT 论文给出了一种区域积分与控制点梯度的连接方式，格式本身没有替算法决定计算路线。[[28]](https://www.global-sci.com/csiam-am/article/view/24050)

第二件事，是要把“控制形状的变量”和“检查误差的位置”分开。Siemens 2026 年介绍的 site 与 anchor 解耦，就让几何修改位置与 EPE sampling 独立调整。边界平缓的地方，可以用较少几何参数；即使参数很少，敏感区域仍可以密集评价 wafer EPE。反过来，某处采样点多，也不意味着必须为每个点增加一个控制变量。[[36]](https://blogs.sw.siemens.com/calibre/2026/08/24/why-curvilinear-opc-demands-a-new-optimization-approach/)

用一个简单的导数就能说明这里的关系。把第 $$j$$ 个几何参数记作 $$q_j$$，第 $$i$$ 个 wafer sampling site 的误差记作 $$\mathrm{EPE}_i$$，可以定义局部敏感度

$$
S_{ij}=\frac{\partial\mathrm{EPE}_i}{\partial q_j}.
$$

$$S_{ij}$$ 表示这个参数对该处误差的影响。$$\mathrm{EPE}_i$$ 使用 wafer 侧长度单位，$$q_j$$ 使用所选几何参数的单位，$$S_{ij}$$ 的单位是二者之比；mask 与 wafer 坐标换算应包含在计算模型中。一项参数可能影响多个位置，一个位置也受多个参数影响。增加控制点以后，变量之间可能更难区分，更新也可能互相抵消。因此需要关注敏感度、平滑限制和参数数目，不能只靠加密点来追求收敛。

平滑项也要看它如何定义。若只惩罚相邻控制点的距离，同一条曲线换一种分段方式，惩罚值就可能改变。按弧长定义的曲率惩罚，更直接地对应边界形状。这是曲线参数化带来的算法取舍，仍需要权衡计算成本。MULTIGON 保存了曲线，并不会自动让优化目标摆脱参数化的影响。

第三件事，是曲线拟合要进入优化和验收的范围。Pixel 或 level-set ILT 输出轮廓后，转成符合交付要求的 MULTIGON，可能发生拟合、简化、分段和坐标量化。哪怕视觉上差别很小，也应当重新检查敏感位置的 wafer error。反过来，优化器内部直接使用 spline，也不能保证它的曲线类型、闭合方式和精度约定恰好符合接收端。CardOPC 就包含拟合 ILT 结果、再修复 MRC violation 的步骤，这已经是在处理优化结果如何成为可制造曲线的问题。[[26]](https://www.cse.cuhk.edu.hk/~byu/papers/C268-DAC2025-AnyAngleOPC.pdf)

MULTIGON 对验证的影响，往往比“文件能打开”更具体。下面这几项，我会分别保留结果。

| 验证环节 | 要回答的问题 | 曲线数据带来的检查要求 |
|---|---|---|
| 数据转换和几何比较 | 写出、读回、boolean 或格式转换后，边界与 topology 是否符合约定 | 比较实际曲线及容差内的偏差，检查小图形、孔洞和连接关系，不能只比 control-point 列表 |
| Curvilinear MRC | Width、space、area、曲率等是否满足制造规则 | 检查曲线段内部的最小距离与极值，兼顾 Multigon 与 PWL 混合数据 |
| Lithography verification | 最终交付的 mask 在 process corners 下会印成什么 | 对交付数据重新模拟，评价 EPE、process window 和 SRAF printing，把格式与拟合误差计算在内 |
| 实测 mask 与 wafer 反馈 | 制造出的轮廓是否支持前面使用的 model 和误差预算 | 用 contour metrology 评估系统偏差与分布，再验证其 wafer 影响 |

这张表是根据数据流作的归纳，四项检查不能互相代替。两组不同的控制点，可能描述同一条曲线。比如等价的 Bézier subdivision 可以改变分段和控制点，同时保持边界不变；有损拟合、简化或量化才会引入需要评价的几何偏差。比较时还得核对 curve type、单位和精度约定，逐点比较参数容易误判。若流程允许近似，则需要明确几何 tolerance，并为关键位置增加 wafer sensitivity 的判断。

MRC 也有类似问题。两条曲线的最近处可能落在控制点之间，只检查控制点间距会漏掉它。实际实现可以采用原生曲线算法，或带误差界的自适应近似，关键是检查结果要覆盖曲线段内部。Raj 等人的 SPIE 2024 论文已经研究 native Multigon MRC，包含 Multigon-to-Multigon、Multigon-to-PWL，以及与 PWL 检查的 runtime 比较。[[37]](https://nanolithography.spiedigitallibrary.org/conference-proceedings-of-spie/13216/132161O/Multigon-based-curvilinear-mask-rule-checks-for-advanced-mask-data/10.1117/12.3034684.full)

Lithography verification 则要盯住最终交付的那份数据。优化过程中使用的轮廓，通过了采样点上的 EPE 检查，并不能保证拟合和导出后的轮廓同样通过。若 signoff 仍复用完全相同的近似 model 和 sampling，它也可能重复优化时的盲点。对关键图形，我会用更密的采样、额外 process corners，必要时用精度更高的 model 作交叉检查。交叉检查的成本要按本层风险来定。

最后还得回到 SEM。Micron 与 D2S 的曲线计量论文讨论了如何从统计 EPE 建立等效 CD，让二维轮廓误差能进入 mask shop 与 wafer fab 熟悉的验收讨论。平均值有用，局部最大误差、分布尾部和位置相关的系统偏差也要留着。同样的平均误差，集中在线端与分散在较不敏感的弧段上，wafer 后果可能差很多。这类计量方法仍需结合各厂的具体验收约定。[[9]](https://design2silicon.com/wp-content/uploads/2024/06/Curvilinear-mask-metrology-what-is-the-equivalent-critical-dimension.pdf)

## EUV 与 High-NA，模型和制造还要补什么

到了 EUV，模型本身还会变得更难。

掩模是三维结构，EUV 又采用反射和倾斜入射。吸收体厚度、振幅、相位和图形方向都会影响结果。优化器一旦可以探索各种曲率和角度，原来只在有限几类图形上校准的模型，就更需要检验覆盖范围。2026 年关于曲线厚掩模的研究，已经在专门处理任意曲线边界和物理一致性的问题。[[38]](https://www.light-am.com/article/doi/10.37188/lam.2026.100)

这也解释了为什么 GPU 会频繁出现在相关论文里。形状自由度、照明条件和三维效应一起增加，计算量很快就上来。快速近似、物理模型和机器学习都在用，只是读性能数字时，得看看作者到底跑了什么。

这次查资料，有一处我特意回头看了正文。2026 年一篇题为 Full-chip EUV curvilinear mask optimization 的论文，在摘要中给出 1,000 GPU、31.7 小时优化 1 mm² 的结果。读到这里，很容易以为作者已经这样实跑过一次。

正文给出的较大算例其实是晶圆侧 31.4 μm²，耗时约 59.7 分钟。作者假设面积和计算资源可以线性扩展，再算出前面的 31.7 小时。主文算例还没有有意加入 SRAF。[[39]](https://www.light-am.com/en/article/doi/10.37188/lam.2026.049)

这个研究仍然有价值，它在解决高精度 EUV 优化的计算困难。但面积外推和完整生产版图的运行，之间还有并行效率、数据搬运、版图差异和验证要求。拿它判断研究方向可以，拿它估算本厂下个月的算力预算，就得再往前做一步。

High-NA 对辅助图形的制造和建模提出了更高要求。

SRAF 的任务，是帮助主图形获得更好的成像，同时自己不形成不希望的晶圆图形。它既要能在掩模上做出来，又要在需要的 exposure conditions 里保持合适的成像行为。这两件事之间的余量，在先进节点上很宝贵。

imec 的 Hwang 等人在 2025 年 SPIE 论文中，给出了一个很具体的方向差异。在研究的水平方向图形里，SRAF 可制造尺寸下探到晶圆等效 2.8 nm，约 4.2 nm 开始打印；垂直方向则在当时的掩模规则下更难插入。作者还报告了主图形和 SRAF 约 5 nm 的掩模侧 EPE，其晶圆影响不能忽略。这里的 2.8 nm、4.2 nm 是晶圆等效尺度，5 nm 是掩模侧误差，读的时候要分开。[[40]](https://biomedicaloptics.spiedigitallibrary.org/conference-proceedings-of-spie/13425/0000/Enhancement-of-DOF-through-RET-and-mask-manufacturability-in-high/10.1117/12.3055034.full)

这类结果比一个笼统的“工艺窗口提升百分之多少”更能说明问题。OPC 不能只问辅助图形加上去有没有收益，还得知道它朝哪个方向、掩模上能做多小、误差有多大，以及偏离最佳焦点后会发生什么。

检测和修补也得跟上。2026 年 Lasertec 的官方业务说明提到 ACTIS A200HiT，厂商称检测速度达到上一代 ACTIS A150 的三倍。EUV 检测设备在提高吞吐量，但这项数字本身还不能回答所有曲线图形的检测问题。曲线专属的缺陷检出、误报、修补成功率，以及修补后的晶圆结果，公开的可比数据仍然不多。[[41]](https://www.lasertec.co.jp/en/ir/plan/message.html)

DUV 也没有被排除在外。D2S 的技术资料里，就有结合 VSB、193i 接触孔和掩模晶圆协同优化的研究。是否值得用曲线，要看某一层能多拿到多少工艺裕量，以及为此增加多少制造和计算成本。不能只按 EUV 与非 EUV 分界，也很难靠一项曲线技术普遍省掉多重图形化。[[33]](https://www.design2silicon.com/technologies/curvilinear/)

还有一种收益，讨论时最好单独放。imec 研究过直接在电路设计中采用曲线路径，尝试减少过孔、缩短连线，甚至省去部分金属和过孔层。那已经改变了晶圆上的电路目标。曲线掩模用来更好地印出既定目标，曲线电路设计则进一步改变目标本身，成本与电学收益要分别计算。[[42]](https://www.imec-int.com/en/articles/curvilinear-technology-game-changer-logic-technology-roadmap)

如果现在让我给一个 OPC 团队选起点，我会先挑一个工艺窗口吃紧、又有明确对照的层。尽量保持 blank、写入和刻蚀条件一致，把曲线方案与现有方案放在同一套条件下比较。先看实测轮廓，再看 through-focus、through-dose 下的晶圆结果，同时记录计算、数据准备、写入、检测和修补各花了多久。

名义 EPE 降了多少当然要看。某一段边界是否更容易偏、检测多报了多少缺陷、修补后能否按原来的条件放行，也都得有人回答。比较完成后，团队才知道收益发生在哪里，下一轮该改算法，还是该改制造条件。

*资料截止 2026 年 11 月 14 日。本文使用 AI 辅助检索与整理；只取得摘要或会议程序的资料，按可核实范围引用。配图均取自原始论文、厂商技术演示或官方产品页面，图注标明原图位置与权利归属。*

## 参考资料

1. [Mask Writers An Overview，CRC Press 公开预览章节](https://api.pageplace.de/preview/DT0400.9781420028782_A25112843/preview-9781420028782_A25112843.pdf)
2. [NuFlare，Curvilinear MPC in Zero Time，BACUS/eBeam Initiative，2022-09-27](https://www.ebeam.org/docs/curvilinear-mpc-in-zero-time.pdf)
3. [Klein 等，Performance of the Proof-of-Concept Multi-Beam Mask Writer，Proc. SPIE 8880，2013](https://www.ims.co.at/wp-content/uploads/2019/01/2013-09-30_BACUS_SPIE-Vol-8880-50_invited.pdf)
4. [Pang 等，TrueMask ILT MWCO，Proc. SPIE 11327, 113270K，2020，DOI 10.1117/12.2554867](https://design2silicon.com/wp-content/uploads/2020/08/113270K-2020.pdf)
5. [JEOL 2026 年设备说明](https://www.jeol.com/assets/pdf/ir/financial_results/financial_results_briefing_2026_dab6Ky.pdf)
6. [IMS registration 研究](https://www.ims.co.at/wp-content/uploads/2019/01/2015-04-04_PMJ_SPIE-Vol-9658_36.pdf)
7. [Hudek 等，Multi-beam mask writer exposure optimization for EUV mask stacks，JM3 20(4), 041402，2021，DOI 10.1117/1.JMM.20.4.041402](https://www.ims.co.at/wp-content/uploads/2022/04/Hudek_JM3-204_041402_online_2021.pdf)
8. [NuFlare MBM-4000 公告](https://www.nuflare.co.jp/wp-content/uploads/news/news_20250930.pdf)
9. [Micron 与 D2S，Curvilinear mask metrology，what is the equivalent critical dimension?，JM3 23(2), 021304，2024，公开论文全文](https://design2silicon.com/wp-content/uploads/2024/06/Curvilinear-mask-metrology-what-is-the-equivalent-critical-dimension.pdf)
10. [TSMC 2025 年报](https://investor.tsmc.com/sites/ir/annual-report/2025/2025%20TSMC%20Annual%20Report.E.pdf)
11. [JSAP 官方程序](https://annex.jsap.or.jp/group/ngl/docs/NGL2025_Program%20%282%29.pdf)
12. [SPIE 官方程序](https://www.spiecareercenter.org/documents/ConferencesExhibitions/Programs/2025/PUV25-Final-ExGuide.pdf)
13. [2026 年 eBeam 调查](https://www.ebeam.org/docs/2026-ebeam-luminaries-survey-final-web.pdf)
14. [SEMI P49 官方说明](https://store-us.semi.org/products/p04900-semi-p49-specification-for-experimental-curvilinear-multigon-extension-to-semi-p39)
15. [KLayout 官方文档](https://klayout.org/downloads/master/doc-qt5/code/class_SaveLayoutOptions.html)
16. [KLayout OASIS 实现](https://github.com/KLayout/klayout/blob/master/src/plugins/streamers/oasis/db_plugin/dbOASISFormat.h)
17. [neoEBV 官方格式说明](https://harbor.nippon-control-system.co.jp/ebv/en/docs/appendix/format_restriction/)
18. [Siemens，Calibre curvilinear mask data preparation，官方产品说明与原图来源](https://www.siemens.com/en-us/products/ic/calibre-manufacturing/curvilinear-data-preparation/clmdp/)
19. [Al Blais / Synopsys，Bringing Curvilinear Data To Mask Data Prep，2024-08-15，厂商署名技术文章](https://semiengineering.com/bringing-curvilinear-data-to-mask-data-prep/)
20. [EBV Text 的 Multigon 说明](https://harbor.nippon-control-system.co.jp/ebv/en/docs/syntax/ebv_text/)
21. [Travis Brist / Synopsys，A New Fracture Engine For Curvilinear Masks And MULTIGON Mask Data，2026-06-18，厂商署名技术文章](https://semiengineering.com/a-new-fracture-engine-for-curvilinear-masks-and-multigon-mask-data/)
22. [Tsai 等，Curvilinear Data Formats and the Impact on Mask-to-Wafer Fidelity，SPIE 1398015，2026，DOI 10.1117/12.3091283](https://imec-publications.be/entities/publication/c951310f-6ef3-45a1-b00f-2f9295997166/full)
23. [PMJ 2026 官方介绍](https://smartconf.jp/content/pmj2026/t_Kokoro_Kato)
24. [NCS 2026 年 release notes](https://harbor.nippon-control-system.co.jp/ebv/en/blog/2026/08/28/02.07.00-released/)
25. [SEMI 官方术语表](https://www.semi.org/sites/semi.org/files/2024-07/CompilationTerms0624.pdf)
26. [Zheng 等，Curvilinear Optical Proximity Correction via Cardinal Spline，DAC 2025，DOI 10.1109/DAC63849.2025.11133367，作者公开全文](https://www.cse.cuhk.edu.hk/~byu/papers/C268-DAC2025-AnyAngleOPC.pdf)
27. [Chen 等，DevelSet，Deep Neural Level Set for Instant Mask Optimization，IEEE TCAD 42(12)，2023，DOI 10.1109/TCAD.2023.3286262，作者公开全文](https://www.cse.cuhk.edu.hk/~byu/papers/J96-TCAD2023-DevelSet.pdf)
28. [Yi 与 Chen，Curvilinear Mask Optimization for Inverse Lithography Based on B-Splines and Constrained Delaunay Triangulation，CSIAM Transactions on Applied Mathematics 7(5)，2026，DOI 10.4208/csiam-am.SO-2025-0032，出版社摘要](https://www.global-sci.com/csiam-am/article/view/24050)
29. [John Sturtevant / Siemens，Curves ahead! IC manufacturing prepares for curvilinear masks，官方白皮书，第 9、10 页与 Fig. 6](https://static.sw.cdn.siemens.com/siemens-disw-assets/prod/collateral_html/15Lso9o2H0pUfrxYdJlTUY/en-US/Curves%20ahead%21%20IC%20manufacturing%20prepares%20for%20curvilinear%20masks.pdf)
30. [Siemens 曲线 MPC 技术说明](https://resources.sw.siemens.com/no-NO/technical-paper-curvilinear-mask-process-correction-status-quo-and-outlook/)
31. [Pang，Inverse lithography technology，30 years from concept to practical, full-chip reality，JM3 20(3), 030901，2021，DOI 10.1117/1.JMM.20.3.030901，§6.6](https://design2silicon.com/wp-content/uploads/2021/09/JM3-21008V_ILT-Review.pdf)
32. [Pang 等 / D2S 与 Micron，Make the impossible possible，use variable-shaped beam mask writers and curvilinear full-chip inverse lithography technology for 193i contacts/vias with mask-wafer co-optimization，JM3 23(1), 011207，2024，DOI 10.1117/1.JMM.23.1.011207，§2.6、§3.4、Fig. 9](https://design2silicon.com/wp-content/uploads/2024/02/JM3-23056SS_online.pdf)
33. [D2S 技术资料](https://www.design2silicon.com/technologies/curvilinear/)
34. [Vineet Vijayakrishnan Nair / Micron，Mask-Wafer Co-Optimization for High-NA EUV Readiness in Advanced DRAM，2026 EUVL and Source Workshop，P2 keynote，第 5 页摘要](https://www.euvlitho.com/2026/2026%20EUVL%20and%20Source%20Workshop%20Abstract%20Book.pdf)
35. [ASML 年度报告](https://www.sec.gov/Archives/edgar/data/937966/000162828026011378/asml-20251231.htm)
36. [Siemens 对曲线 OPC 的说明](https://blogs.sw.siemens.com/calibre/2026/08/24/why-curvilinear-opc-demands-a-new-optimization-approach/)
37. [Raj 等，Multigon-based curvilinear mask rule checks for advanced mask data preparation applications，Proc. SPIE 13216, 132161O，2024，DOI 10.1117/12.3034684，官方摘要](https://nanolithography.spiedigitallibrary.org/conference-proceedings-of-spie/13216/132161O/Multigon-based-curvilinear-mask-rule-checks-for-advanced-mask-data/10.1117/12.3034684.full)
38. [Chen 等的厚掩模模型论文](https://www.light-am.com/article/doi/10.37188/lam.2026.100)
39. [He 等的原始论文](https://www.light-am.com/en/article/doi/10.37188/lam.2026.049)
40. [SPIE High-NA 实验论文摘要](https://biomedicaloptics.spiedigitallibrary.org/conference-proceedings-of-spie/13425/0000/Enhancement-of-DOF-through-RET-and-mask-manufacturability-in-high/10.1117/12.3055034.full)
41. [Lasertec 官方说明](https://www.lasertec.co.jp/en/ir/plan/message.html)
42. [imec 的曲线技术文章](https://www.imec-int.com/en/articles/curvilinear-technology-game-changer-logic-technology-roadmap)
