---
title: layouttk · GDSII 与 OASIS 版图工具
layout: menu-page
permalink: /layouttk/
prose: true
description: "layouttk 是开源的 GDSII 和 OASIS 版图工具。用 Python、Rust 或命令行生成、提取和转换层级版图，并在 KLayout 中验证。"
software:
  name: layouttk
  repository: https://github.com/zwh42/layouttk
  license: https://spdx.org/licenses/BSL-1.0.html
  languages: [Python, Rust]
---

layouttk 是开源的 GDSII 和 OASIS 版图库。它按整数数据库单位（DBU）保存坐标，支持在读取时筛选图层，并在提取顶层单元时保留其依赖。Python、Rust 与命令行使用同一个 Rust 内核，可在服务器和 CI 中运行。

<p lang="en">layouttk is an open-source Python and Rust toolkit for hierarchical GDSII and OASIS layouts. It supports layer and cell extraction, format preflight and conversion, and per-layer geometry comparison.</p>

[中文文档](https://layouttk.readthedocs.io/en/latest/zh-CN/) · [English docs](https://layouttk.readthedocs.io/) · [GitHub 源码](https://github.com/zwh42/layouttk) · [PyPI](https://pypi.org/project/layouttk/) · [crates.io](https://crates.io/crates/layouttk)

## 安装

```sh
# Python 3.11+
python -m pip install layouttk

# 命令行工具
cargo install layouttk --locked
```

Rust 项目可以运行 `cargo add layouttk` 添加依赖。需要交换 NumPy 或 PyTorch 多边形数组时，可分别安装 `layouttk[numpy]` 或 `layouttk[torch]`。

## 读写 GDSII 和 OASIS

运行下面的 Python 代码会生成 `pad.gds` 和 `pad.oas`。两份文件的矩形尺寸均为 1 × 0.5 µm，左下角位于 (2, 3) µm，可以在 KLayout 中打开核对。

```python
from layouttk import Layer, Layout, Region

layout = Layout("MASK", dbu_meters=1e-9)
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

## 提取图层与转换格式

```sh
layouttk inspect pad.oas
layouttk extract pad.oas metal.oas --top TOP --layer 7/0
layouttk check metal.oas --to gds --json
layouttk convert metal.oas metal.gds
```

`7/0` 表示图层 7、datatype 0。`extract` 保留 `TOP` 引用的单元。`check` 输出目标格式能否编码该版图及具体诊断。转换 OASIS 到 GDSII 时，命名属性、原生圆或不规则重复可能需要先显式调整表示方式。

[命令行参考](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html) · [Python API](https://layouttk.readthedocs.io/en/latest/zh-CN/python-api.html)

## 从 gdspy、gdstk 或 KLayout 开始

| 现有工具 | 接入 layouttk 时先检查什么 |
| --- | --- |
| gdspy | `GdsLibrary`、单元引用和几何操作可按工作流迁移。把用户单位中的坐标换算为整数 DBU，再核对放置后的轮廓。[gdspy 迁移对照](https://github.com/zwh42/layouttk/blob/main/docs/gdspy-coverage.md) |
| gdstk | 用 GDSII 或 OASIS 交换数据。gdstk 常用用户单位绘图，layouttk 以 `dbu_meters` 表示一个 DBU 的物理长度。导出后核对层级、重复和属性。 |
| KLayout | 用 `klayout.db` 读回结果并对递归几何做异或比较。KLayout 的 `dbu` 以 µm 表示，layouttk 的 `dbu_meters` 以 m 表示。[KLayout 验证示例](https://layouttk.readthedocs.io/en/latest/zh-CN/interoperability.html) |

项目采用 [Boost Software License 1.0](https://spdx.org/licenses/BSL-1.0.html)。[AI 与自动化工具文档索引](/layouttk/llms.txt)
