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
description: "从 PyPI 安装 layouttk，用 Python 读写 GDSII 与 OASIS。独立 CLI 支持查看 GDS 文件、提取图层、OASIS 转 GDSII 和保层级裁片。"
img: layouttk/openebl-mzi.png
image_alt: "layouttk 从 SiEPIC openEBL 的 OASIS 文件渲染的 MZI 硅光版图"
sitemap:
  lastmod: 2026-12-03
software:
  name: layouttk
  url: /layouttk/
  version: "0.5.1"
  same_as: ["https://pypi.org/project/layouttk/", "https://crates.io/crates/layouttk"]
  repository: https://github.com/nanoOPC/layouttk
  license: https://spdx.org/licenses/MIT.html
  languages: [Python, Rust]
---

从 GDSII 或 OASIS 文件提取指定图层、核对交付版本，或从大文件裁出窗口。Python、Rust 和 CLI 共用整数 DBU 内核，可在无显示环境和 CI 运行。

[中文文档](https://layouttk.readthedocs.io/en/latest/zh-CN/) · [English](/layouttk/en/) · [PyPI 上的 layouttk Python 包](https://pypi.org/project/layouttk/) · [GitHub 源码](https://github.com/nanoOPC/layouttk)

公开版图示例集包含 SKY130、ASAP7、IHP SG13G2、Caravel 和 SiEPIC openEBL 硅光版图。选型对比与迁移指南给出了与 gdspy、gdstk、KLayout 的能力对照、FAQ 和坐标/图层映射。[与 gdspy、gdstk、KLayout 对比与 FAQ](https://layouttk.readthedocs.io/en/latest/zh-CN/alternatives.html) · [公开版图示例集](https://layouttk.readthedocs.io/en/latest/zh-CN/gallery.html) · [gdspy、gdstk 和 KLayout 迁移指南](https://layouttk.readthedocs.io/en/latest/zh-CN/interoperability.html)

真实版图示例提供可运行的 Python 代码和 KLayout 截图，包括单元阵列、波导栅格化、窗口裁剪与 NumPy/PyTorch 坐标编辑。[Python 图解工作流](https://layouttk.readthedocs.io/en/latest/zh-CN/python-visual-workflows.html)

**当前稳定版 0.5.1** · [PyPI wheels 和源码](https://pypi.org/project/layouttk/0.5.1/#files) · [crates.io](https://crates.io/crates/layouttk/0.5.1)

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

离线实例包含抽层、硅光裁片和交付核验。用 `layouttk/assets/batch.jsonl` 跑通批处理，再对照 `layouttk/references/automation.md` 检查保层级和跨边界两种窗口。Python 参考包含可运行的紧凑掩模阵列。 [下载离线实例包](https://raw.githubusercontent.com/nanoOPC/layouttk/main/docs/downloads/layouttk-agent-examples.zip)

内网部署时，解压包中有简体中文和英文指南、Agent Skill 和可执行文件。运行 `layouttk guide --lang zh-CN` 可直接阅读内置中文指南。选定命令后加 `--help`，可查看示例、参数单位和结果说明。内网 Agent 可用 `layouttk describe --json query bounds` 只读取一条命令。

## 安装

```sh
# Python 3.11+
python -m pip install layouttk

# 命令行工具
cargo install layouttk --locked
```

Rust 项目可以运行 `cargo add layouttk` 添加依赖。需要交换 NumPy 或 PyTorch 多边形数组时，可分别安装 `layouttk[numpy]` 或 `layouttk[torch]`。

使用 CPython 3.11 或更高版本时，可直接下载平台对应的 wheel，用 `python -m pip install --no-index --no-deps PATH_TO_WHEEL.whl` 离线安装。核心版图操作无需第三方 Python 包。

macOS arm64 和 Linux x86_64 可以通过 Homebrew 从源码构建 CLI，也可用 `cargo install layouttk --locked` 安装。Linux x86_64、macOS arm64 和 Windows x64 的预编译包可从 [GitHub Release v0.5.1](https://github.com/nanoOPC/layouttk/releases/tag/v0.5.1) 下载。

```sh
brew tap nanoopc/layouttk https://github.com/nanoOPC/layouttk
brew install nanoopc/layouttk/layouttk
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

[命令行参考](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html) · [Python API](https://layouttk.readthedocs.io/en/latest/zh-CN/python-api.html)

## 读取版图元数据

layouttk 0.5.1 提供文件摘要。

```sh
layouttk inventory pad.oas --summary --format json
```

JSON 中的 `report.dbu_nm` 给出每个 DBU 的纳米数，`report.top_cells` 列出顶层单元，`report.layers` 给出图层二元编号及匹配的 OASIS 内嵌名称。安装 `layouttk[mcp]` 可从本地只读工具 `layout_metadata` 取得相同结果。 [博客分享]({% post_url 2026-12-08-layouttk-layout-metadata %}) · [中文命令行与 MCP 指南](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html)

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

[中文实例与 KLayout 核验](https://layouttk.readthedocs.io/en/latest/zh-CN/public-layouts.html) · [公开测试数据与许可](https://github.com/nanoOPC/layouttk/tree/main/tests/fixtures/public_layouts) · [KLayout Python 和 Ruby 接口对照](https://layouttk.readthedocs.io/en/latest/zh-CN/python-api.html)

## 从 NumPy 数组生成 OASIS

用 Pillow 把《蒙娜丽莎》转为灰度图，再用 NumPy 把灰度值 ≥ 128 的像素写入 `mona-lisa.oas`。脚本逐像素读回核对，并导出二值 PNG。右侧是 KLayout 打开 `mona-lisa.oas` 的截图。离线实例包包含原图、脚本和输出。安装 `layouttk[image]` 后即可断网运行。

| 原图 | KLayout 打开的 OASIS 版图 |
| :---: | :---: |
| <img src="https://raw.githubusercontent.com/nanoOPC/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa.jpg" width="220" loading="lazy" alt="达·芬奇的《蒙娜丽莎》"> | <img src="https://raw.githubusercontent.com/nanoOPC/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa-klayout.png" width="360" loading="lazy" alt="KLayout 打开 mona-lisa.oas，显示 TOP 单元的 67/20 层"> |

[查看 GitHub 上的 Python 示例](https://github.com/nanoOPC/layouttk/blob/main/README.zh-CN.md#2-从-numpy-数组生成-oasis) · [下载 OASIS](https://raw.githubusercontent.com/nanoOPC/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa.oas) · [下载离线实例包](https://raw.githubusercontent.com/nanoOPC/layouttk/main/docs/downloads/layouttk-agent-examples.zip) · [原图来源与公有领域说明](https://commons.wikimedia.org/wiki/File:Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg)

## 从 gdspy、gdstk 或 KLayout 开始

| 现有工具 | 接入 layouttk 时先检查什么 |
| --- | --- |
| gdspy | `GdsLibrary`、单元引用和几何操作可按工作流迁移。把用户单位中的坐标换算为整数 DBU，再核对放置后的轮廓。[gdspy 迁移对照](https://github.com/nanoOPC/layouttk/blob/main/docs/gdspy-coverage.md) |
| gdstk | 用 GDSII 或 OASIS 交换数据。gdstk 常用用户单位绘图，layouttk 可用 `dbu_nm` 表示一个 DBU 的物理长度。导出后核对层级、重复和属性。 |
| KLayout | 用 `klayout.db` 读回结果并对递归几何做异或比较。KLayout 的 `dbu` 以 µm 表示，layouttk 的 `dbu_nm` 以 nm 表示。[KLayout 验证示例](https://layouttk.readthedocs.io/en/latest/zh-CN/interoperability.html) |

硅光场景可参考[端口、曲线与仿真交付](https://layouttk.readthedocs.io/en/latest/zh-CN/silicon-photonics.html)，工具选型与常见问题见[与 gdspy、gdstk、KLayout 对比与 FAQ](https://layouttk.readthedocs.io/en/latest/zh-CN/alternatives.html)。

layouttk 0.5.1 采用 [MIT 许可证](https://github.com/nanoOPC/layouttk/blob/main/LICENSE)。[AI 与自动化工具文档索引](/layouttk/llms.txt) · [AI 完整单文件参考 (`llms-full.txt`)](https://layouttk.readthedocs.io/en/latest/llms-full.txt)
