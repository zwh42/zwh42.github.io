---
title: GDSII 与 OASIS 版图工具 · layouttk
lang: zh-CN
alternates:
  zh-CN: /layouttk/
  en: /layouttk/en/
  x-default: /layouttk/
layout: menu-page
permalink: /layouttk/
prose: true
seo_title: "layouttk｜GDSII 与 OASIS 版图文件处理"
description: "用原生 3D 视图检查 GDSII 和 OASIS 版图，剖切图层并分享离线 HTML。通过 Python、CLI 和 MCP 生成、编辑并核对芯片、掩模和光子版图。"
img: layouttk/banner.jpg
image_alt: "layouttk，GDSII 与 OASIS 版图工具"
sitemap:
  lastmod: 2027-01-02
software:
  name: layouttk
  url: /layouttk/
  version: "0.13.0"
  same_as: ["https://pypi.org/project/layouttk/", "https://crates.io/crates/layouttk"]
  repository: https://github.com/zwh42/layouttk
  license: https://spdx.org/licenses/MIT.html
  languages: [Python, Rust, Swift, "C#"]
---

{% include layouttk-brand.html %}

## 查看 3D 版图

[打开 ASAP7 触发器](https://zwh42.github.io/assets/files/layouttk-3d.html)，拖动旋转，点选图形定位图层。按 **X** 开启剖切，选择 **Y**，输入 `540` DBU 查看九层截面。默认层高仅作示意，可[提供以纳米为单位的层叠表](https://layouttk.readthedocs.io/en/stable/zh-CN/viewer-3d.html)。

在桌面应用中，按 **⌘4** 或 **Ctrl+4** 查看当前窗口的原生 3D 快照。macOS、Windows 和 Linux 分别使用 Metal、WPF 3D 和 GTK OpenGL，不依赖 WebView。也可以用 `layouttk view 3d chip.oas chip.html --cell TOP` 生成离线网页。分享局部时请在导出前用 `--layer` 和 `--window` 限定范围。[查看 Metal 性能实测](https://github.com/zwh42/layouttk/blob/v0.13.0/desktop/benchmark.md#native-3d)。

## 框选三层，导出一张 SVG

打开[硅光版图示例](/assets/files/layouttk-review.html)，在浏览器里按 **R** 框选区域。可复制 DBU 坐标，或把选区与图层交给 [MCP](https://layouttk.readthedocs.io/en/latest/zh-CN/agents.html)。HTML 包含已隐藏的图形，只分享局部时请发送裁好的 SVG。

**桌面操作** · [中文手册](https://layouttk.readthedocs.io/en/latest/zh-CN/desktop.html) · [示例和脚本](https://layouttk.readthedocs.io/en/latest/zh-CN/layout-exchange.html) · [工作流调研](https://layouttk.readthedocs.io/en/latest/zh-CN/industry-workflows.html)

在 SiEPIC 干涉仪上只显示 `1/0`、`1/10` 和 `1/99`，按 ⌘3 或 Ctrl+3，拖出矩形并另存为 [SVG](https://github.com/zwh42/layouttk/blob/main/docs/downloads/splitter/splitter.svg)。保留 .lyp 图层表与两个角的坐标，同事就能重现这一小块版图。也可按 ⌘J 或 Ctrl+J，粘贴 `--window=53000,121000,108000,151000` 定位或导出。

打开 SKY130 反相器示例，按 **Q**，将第 3 个点的 X 从 1010 改为 1020 DBU。另存副本并打开 KLayout 差异报告。这个例子只有 65/20 上一个三角形发生变化，面积为 0.005 µm²。[查看核验记录](https://github.com/zwh42/layouttk/blob/main/docs/downloads/vertex/review.json)。按 **P** 添加多边形，空格轮换重叠图形，Delete 删除。修改共享定义会影响所有放置。

两个分光器共用同一个单元时，从顶层点选 `68/0` 的一个多边形，按 Q 并保留[仅此处](https://github.com/zwh42/layouttk/blob/main/docs/images/instance-editor-zh.png)。[逐层核对](https://github.com/zwh42/layouttk/blob/main/docs/downloads/instance/review.json)显示，另一个分光器和全部文字锚点保持原样。

大文件可按 **Cmd+Shift+L** 或 **Ctrl+Shift+L**，根据图形计数只读打开需要的层对，再导出多层 SVG。在 [1 GiB GDSII 测试](https://github.com/zwh42/layouttk/blob/v0.13.0/desktop/benchmark.md)中，从 16,777,216 个矩形中保留 16,384 个。KLayout 核对所选层，几何差异面积为零。

## 桌面安装包 0.13.0
{: #downloads}

[PyPI 上的 layouttk](https://pypi.org/project/layouttk/) · [GitHub 源码](https://github.com/zwh42/layouttk) · [更新说明](https://github.com/zwh42/layouttk/releases/tag/v0.13.0)

| 系统 | 桌面下载 |
| --- | --- |
| macOS 15+ · Apple silicon / Intel | [DMG](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0-macos-universal.dmg) · [PKG](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0-macos-universal.pkg) · [ZIP](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-macos-universal.zip) |
| Windows x64 | [安装程序](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0-windows-x64-setup.exe) · [便携 ZIP](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-windows-x64.zip) |
| Ubuntu 24.04 · GTK 4 | [DEB x86_64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop_0.13.0-1_amd64.deb) · [DEB ARM64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop_0.13.0-1_arm64.deb) · [tar.gz x86_64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-linux-x86_64.tar.gz) · [tar.gz ARM64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-linux-aarch64.tar.gz) |
| Enterprise Linux 8 · GTK 3 | [RPM x86_64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-0.13.0-1.el8.x86_64.rpm) · [tar.gz EL8](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-linux-el8-x86_64.tar.gz) |

[完整离线包](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0-offline.zip) · [SHA256SUMS](https://github.com/zwh42/layouttk/releases/download/v0.13.0/SHA256SUMS) · 安装包没有发行者签名或 Apple 公证。请核对摘要，并按所在组织的安装要求操作。

**正式发布 0.13.0** · [桌面安装包和 CLI 下载](https://github.com/zwh42/layouttk/releases/tag/v0.13.0) · [Python wheel 和源码](https://pypi.org/project/layouttk/0.13.0/) · [Rust 库](https://crates.io/crates/layouttk/0.13.0)

## 从一份硅光版图开始

在 macOS、Windows 或 Linux 的[原生桌面应用](https://layouttk.readthedocs.io/en/latest/zh-CN/desktop.html)里打开 SiEPIC openEBL 干涉仪。单独显示 `1/0` 层查看波导，再打开 `1/10` 层查看端口标记。点选波导即可追溯实例路径。macOS 还可新建设计并导出 GDSII 或 OASIS。桌面版可量测距离、预检格式转换、定位两个版本之间的几何或文字变化。

* 用[空间查询或 KLayout 规则检查版图](https://layouttk.readthedocs.io/en/latest/zh-CN/engineering.html)，通过 `layouttk-flow` 重复执行 JSON 任务。通过 MCP 导出文件需显式指定 `--output-root` 并提供输入文件摘要。
* 用 `layouttk.photonics` [按端口连接光子器件](https://layouttk.readthedocs.io/en/latest/zh-CN/photonics-design.html)，生成耦合间隙为 150、200、250 nm 的微环，从两种文件格式读回 PinRec 标记。
* 用 `layouttk.patterns` [生成线宽与间距测试图形](https://layouttk.readthedocs.io/en/latest/zh-CN/test-patterns.html)，将原件分别与两份副本比较，定位改名的标签和面积不变的 1 nm 位移。
* 用 `layouttk.handoff` [核对交付清单](https://layouttk.readthedocs.io/en/latest/zh-CN/handoff.html)，按所选工艺和外部检查记录核对文件摘要、顶层、网格与层表。流片签核仍需单独完成。

## 处理 GDSII 和 OASIS 文件

GDSII 版图通常使用 `.gds` 或 `.gdsii` 扩展名，OASIS 版图使用 `.oas` 或 `.oasis`。处理文件前，可用 `layouttk inventory` 查看顶层单元、图层和数据库单位。

| 任务 | 入口 |
| --- | --- |
| 查看 GDS 或 OASIS 文件 | `layouttk inventory` |
| 查看 GDSII 单元记录偏移与单位 | `layouttk gds index`、`layouttk gds units` |
| 从 GDSII 或 OASIS 提取图层 | `layouttk extract --layer …` |
| OASIS 转 GDSII | 用 `layouttk check --to gds --json` 预检，再用 `layouttk convert`。[转换与读回示例](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html#oasis-gdsii) |
| 核对层级、文字和放置几何 | `layouttk verify` |
| 裁出窗口并按需保留层级 | `layouttk clip --keep-hierarchy`、`Layout.clip_file(..., keep_hierarchy=True)` |
| 生成器件阵列、对准标记与晶圆网格 | Python `layouttk.shapes`、`layouttk.templates` |
| 合并、相交或相减两层 | `layouttk boolean` |
| 查询或批量修改单元与图层 | `layouttk query`、`layouttk edit` |
| 写出 PNG、SVG 或离线 HTML | `layouttk raster`、`layouttk view` |

手上已有版图时，可先从文件提取一层并用 KLayout 打开结果。入门说明列出要替换的文件名、顶层和图层号。[按步骤抽层](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html)

离线实例包含抽层、硅光裁片和交付核验。用 `layouttk/assets/batch.jsonl` 跑通批处理，再对照 `layouttk/references/automation.md` 检查保层级和跨边界两种窗口。Python 参考包含可运行的紧凑掩模阵列。 [下载离线实例包](/assets/files/layouttk-agent-examples.zip)

内网部署时，解压包中有简体中文和英文指南、Agent Skill 和可执行文件。运行 `layouttk guide --lang zh-CN` 可直接阅读内置中文指南。选定命令后加 `--help`，可查看示例、参数单位和结果说明。内网 Agent 可用 `layouttk describe --json query bounds` 只读取一条命令。

## 从一句话或图片生成 OASIS 阵列

用 [0.13.0 独立 CLI](https://github.com/zwh42/layouttk/releases/tag/v0.13.0) 预演 7/0 层的 6 个矩形。核对总范围为 480 × 160 nm 后，写入一个新文件。第三条命令可用自己的 PNG 试跑。

```sh
layouttk generate --prompt "在 7/0 层生成 3 列 2 行矩形阵列，尺寸 80×40 nm，周期 200×120 nm"
layouttk generate --prompt "在 7/0 层生成 3 列 2 行矩形阵列，尺寸 80×40 nm，周期 200×120 nm" -o pads.oas
layouttk generate --image logo.png --prompt "在 67/20 层生成图片，每像素 10 nm，灰度值 ≥ 128"
```

常用中英文短句可在本地解析。复杂图形可交给 Agent，在一个单元中定义多层图形，再用紧凑阵列引用它。读入 PNG 或 JPEG 时请指定图层、像素尺寸、通道、阈值和前景方向，图片第 0 行朝上。[完整示例和独立核验](https://github.com/zwh42/layouttk/blob/v0.13.0/.agents/skills/layouttk/references/generation.zh-CN.md)

独立 CLI 可离线运行，无需另装 Python、Node.js、KLayout 或图片转换器。Linux 使用静态 musl，Windows 静态链接 C 运行库，macOS 仅需系统库。只读 MCPB 内含同版 layouttk wheel，仍需 uv 和 MCP SDK 依赖。用 `layout_generate` 预演。通过 MCP 保存时，在 Python 服务显式设置 `--output-root`，再把核对过的输入摘要和新文件名交给 `layout_generate_export`。

## 连接 Agent

客户端支持 uv 和 MCPB 0.4 时，可直接安装[只读扩展](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0.mcpb)，选择仅放置获准文件的目录。也可以在新建的虚拟环境中执行以下命令。最后一条为已有的 `review` 目录生成客户端配置。

```sh
python -m pip install "layouttk[mcp]==0.13.0"
layouttk-skill install .agents/skills
layouttk-skill check .agents/skills
layouttk-mcp --root review --print-config
```

需要用 `layout_drc` 检查几何规则时，在服务所在环境运行 `python -m pip install "layouttk[mcp,drc]==0.13.0"`，再重启 Python 服务。[MCPB 0.13.0 扩展](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0.mcpb)使用基础 MCP 依赖，预演裁图与读取 KLayout 标记均可直接使用。

先读 `layouttk://session` 查看权限，让 Agent 统计图层，再用 `layout_svg` 预演裁图。[接入指南](https://layouttk.readthedocs.io/en/latest/zh-CN/agents.html)提供完整参数、导出权限和示例。[离线 Skill](/assets/files/layouttk-agent-examples.zip)包含七组中英文练习。

## 安装
{: #install}

```sh
# Python 3.11+
python -m pip install "layouttk==0.13.0"

# 命令行工具
cargo install layouttk --version 0.13.0 --locked
```

Rust 项目可以运行 `cargo add layouttk@0.13.0` 添加依赖。需要交换 NumPy 或 PyTorch 多边形数组时，可分别安装 `layouttk[numpy]` 或 `layouttk[torch]`。

使用 CPython 3.11 或更高版本时，可直接下载平台对应的 wheel，用 `python -m pip install --no-index --no-deps PATH_TO_WHEEL.whl` 离线安装。核心版图操作无需第三方 Python 包。

Node.js 18 及以上版本可下载 [CLI 压缩包](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0.tgz)，然后运行 `npm install -g ./layouttk-0.13.0.tgz`。

在 macOS 和 Linux 上可使用 Homebrew，也可用 `cargo install layouttk --version 0.13.0 --locked` 安装。[独立 CLI 下载](https://github.com/zwh42/layouttk#installation)提供 Apple 芯片、Intel Mac、Linux x86_64 与 ARM64 和 Windows x64 版本。

```sh
brew tap zwh42/layouttk https://github.com/zwh42/layouttk
brew install zwh42/layouttk/layouttk
```

## 读写 GDSII 和 OASIS

运行下面的 Python 代码会生成 `pad.gds` 和 `pad.oas`。两份文件的矩形尺寸均为 1 × 0.5 µm，左下角位于 (2, 3) µm，可以在 KLayout 中打开核对。

```python
from layouttk import Layer, Layout, Region

layout = Layout("MASK", dbu_nm=1)
metal = Layer(7, 0)
pad = layout.add_cell("PAD")
pad.add_region(Region.box((0, 0), (1000, 500)), layer=metal)
layout.add_cell("TOP").add_reference(pad, (2000, 3000))

for filename in ("pad.gds", "pad.oas"):
    layout.write(filename)
    restored = Layout.read(filename)
    expected = Region.box((2000, 3000), (3000, 3500))
    assert not (restored.cell("TOP").region(metal) ^ expected)
```

## 筛层、核验与裁片

```sh
layouttk inventory pad.oas
layouttk extract pad.oas metal.oas --top TOP --layer 7/0
layouttk check metal.oas --to gds --json
layouttk convert metal.oas metal.gds
layouttk verify pad.gds metal.gds
layouttk clip pad.oas roi.oas --top TOP --layer 7/0 --window 2100,3100,2600,3400
```

`7/0` 表示图层 7、datatype 0。`extract` 保留 `TOP` 引用的单元。`check` 输出目标格式能否编码该版图及具体诊断。转换 OASIS 到 GDSII 时，命名属性、原生圆或不规则重复可能需要先显式调整表示方式。

默认裁片生成平坦几何。需要保留完全落在窗口内部的子单元和紧凑规则子阵列时，加上 `--keep-hierarchy`。在上述示例中，把窗口扩大到 `1900,2900,3100,3600` 并加上该选项，`WIN_1` 会保留对 `PAD` 的引用。

反复裁同一个文件时，在上面的命令中加入 `--index pad.lti`。下次更换窗口和输出文件名，沿用同一索引即可。Python 可用 `ClipIndex`，MCP 可用 `layout_clip` 预演。索引会保存几何数据，请存入可信的本地目录。详见[索引裁片与导出](https://layouttk.readthedocs.io/en/latest/zh-CN/engineering.html)。

[命令行参考](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html) · [Python API](https://layouttk.readthedocs.io/en/latest/zh-CN/python-api.html)

## 通过 CLI 或 MCP 检查文件

先查看上面生成的文件摘要。

```sh
layouttk inventory pad.oas --summary --format json
```

JSON 中的 `report.dbu_nm` 给出每个 DBU 的纳米数，`report.top_cells` 列出顶层单元，`report.layers` 给出图层二元编号及匹配的 OASIS 内嵌名称。[元数据示例]({% post_url 2026-12-08-layouttk-layout-metadata %})

执行 `python -m pip install "layouttk[mcp]==0.13.0"`，按[中文命令行与 MCP 指南](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html)配置本地文件根目录。默认只读的工具支持读取摘要（`layout_metadata`）、预检格式（`layout_check`）和比较版图（`layout_verify`）。转换前查看 `report.can_write`，核验后分别查看 `geometry_equal` 和 `stored_equal`。

macOS、Windows 和 Linux 桌面版均可检查所有单元的存储记录，预演修复和优化，保留原文件。自动化任务可用 `layout_doctor` 预演。启用 `--output-root` 后，向 `layout_export` 提供输入文件的 SHA-256 即可[导出新文件](https://layouttk.readthedocs.io/en/latest/zh-CN/engineering.html)。`layout_query` 默认展开上限现为 10 万。

## 用 Python 组装掩模

`layouttk.shapes` 生成圆盘、环等区域。`layouttk.templates` 可放置紧凑的器件阵列、对准标记和游标。示例会重新读入 GDSII 和 OASIS 文件，核对单元依赖、范围和面积。[层级掩模示例](https://layouttk.readthedocs.io/en/latest/zh-CN/python-workflows.html)

## 用 JSONL 批量核对交付

用上面生成的 `pad.oas` 试跑。将下面三行保存为 `job.jsonl`，在同一目录执行批处理。

```json
{"id":"scan","args":["inventory","pad.oas"]}
{"id":"extract","args":["extract","pad.oas","batch-metal.oas","--top","TOP","--layer","7/0"]}
{"id":"verify","args":["verify","pad.oas","batch-metal.oas"]}
```

```sh
layouttk batch job.jsonl > results.jsonl
```

`results.jsonl` 的三行应分别为 `ok`、`ok` 和 `equal`，每行带请求 ID 和来源行号。核验发现差异时返回 `different`，批处理退出码为 1。用 `--keep-going` 继续后续请求。只跑一条命令时，可加 `--format json` 获取统一报告。 [中文批处理指南](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html)

Python 可用 `Layer(7, 0) + Layer(8, 0)` 组合成 `LayerSet`，直接传给 `Layout.read(..., layers=...)`。用 `cell.region(layer)` 取得放置后的填充几何，再以 `+` 计算几何并集。 [中文 Python API](https://layouttk.readthedocs.io/en/latest/zh-CN/python-api.html)

## 用公开版图生成 OASIS 和运行 Agent

用 ASU/Arm ASAP7 7 nm 预测工艺库的反相器生成四实例 OASIS 阵列。在 SiEPIC 的硅光流片样本上，用 Pi 导出 1210 × 820 的 PNG，或用 OpenCode 把 `1/0` 层的 108 个放置图形逐一写成 `900/0` 层的包围盒。案例给出源文件、命令和读回结果。

[中文实例与 KLayout 核验](https://layouttk.readthedocs.io/en/latest/zh-CN/public-layouts.html) · [公开测试数据与许可](https://github.com/zwh42/layouttk/tree/main/tests/fixtures/public_layouts) · [KLayout Python 和 Ruby 接口对照](https://layouttk.readthedocs.io/en/latest/zh-CN/python-api.html)

## 从 NumPy 数组生成 OASIS

用 Pillow 把《蒙娜丽莎》转为灰度图，再用 NumPy 把灰度值 ≥ 128 的像素写入 `mona-lisa.oas`。脚本逐像素读回核对，并导出二值 PNG。右侧是 KLayout 打开 `mona-lisa.oas` 的截图。离线实例包包含原图、脚本和输出。安装 `layouttk[image]` 后即可断网运行。

| 原图 | KLayout 打开的 OASIS 版图 |
| :---: | :---: |
| <img src="https://raw.githubusercontent.com/zwh42/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa.jpg" width="220" loading="lazy" alt="达·芬奇的《蒙娜丽莎》"> | <img src="https://raw.githubusercontent.com/zwh42/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa-klayout.png" width="360" loading="lazy" alt="KLayout 打开 mona-lisa.oas，显示 TOP 单元的 67/20 层"> |

[查看 Python 示例](https://layouttk.readthedocs.io/en/latest/zh-CN/raster-images.html#oasis) · [下载 OASIS](https://raw.githubusercontent.com/zwh42/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa.oas) · [下载离线实例包](/assets/files/layouttk-agent-examples.zip) · [原图来源与公有领域说明](https://commons.wikimedia.org/wiki/File:Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg)

## 从 gdspy、gdstk 或 KLayout 开始

[公开版图示例集](https://layouttk.readthedocs.io/en/latest/zh-CN/gallery.html)包含 SKY130、ASAP7、IHP SG13G2、Caravel 和 SiEPIC 硅光版图。[Python 图解工作流](https://layouttk.readthedocs.io/en/latest/zh-CN/python-visual-workflows.html)涵盖单元阵列、栅格化及 NumPy 和 PyTorch 坐标编辑。[迁移指南](https://layouttk.readthedocs.io/en/latest/zh-CN/interoperability.html)介绍单位与图层映射。

| 现有工具 | 接入 layouttk 时先检查什么 |
| --- | --- |
| gdspy | `GdsLibrary`、单元引用和几何操作可按工作流迁移。把用户单位中的坐标换算为整数 DBU，再核对放置后的轮廓。[gdspy 迁移对照](https://github.com/zwh42/layouttk/blob/main/docs/gdspy-coverage.md) |
| gdstk | 用 GDSII 或 OASIS 交换数据。gdstk 常用用户单位绘图，layouttk 可用 `dbu_nm` 表示一个 DBU 的物理长度。导出后核对层级、重复和属性。 |
| KLayout | 用 `klayout.db` 读回结果并对递归几何做异或比较。KLayout 的 `dbu` 以 µm 表示，layouttk 的 `dbu_nm` 以 nm 表示。[KLayout 验证示例](https://layouttk.readthedocs.io/en/latest/zh-CN/interoperability.html) |

硅光场景可参考[端口、曲线与仿真交付](https://layouttk.readthedocs.io/en/latest/zh-CN/silicon-photonics.html)，工具选型与常见问题见[与 gdspy、gdstk、KLayout 对比与 FAQ](https://layouttk.readthedocs.io/en/latest/zh-CN/alternatives.html)。

layouttk 0.13.0 采用 [MIT 许可证](https://github.com/zwh42/layouttk/blob/main/LICENSE)。[AI 与自动化工具文档索引](/layouttk/llms.txt) · [AI 完整单文件参考 (`llms-full.txt`)](https://layouttk.readthedocs.io/en/latest/llms-full.txt)
