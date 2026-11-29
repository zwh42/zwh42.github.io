---
title: 工具
layout: menu-page
permalink: /portfolio/
description: "开源工具包括 layouttk 和 KLayout Python 宏。使用 layouttk 提取 GDSII / OASIS 图层、比较版图差异和导出窗口。"
---

## [layouttk](/layouttk/)

layouttk 是面向版图交付和数值分析的开源工具，提供 Python、Rust 和无 GUI 命令行。可以直接从 GDSII / OASIS 文件提取多个图层并保留单元依赖，生成文件清单，分别核对放置几何、层级、文字和属性。只需要局部几何时，可以直接从大文件裁出窗口；在 Python 中还可通过 NumPy 或 PyTorch 处理多边形坐标。

[中文项目页](/layouttk/) · [English project page](/layouttk/en/) · [发布说明](https://github.com/zwh42/layouttk/releases/latest)

## KLayout-PyMacros

围绕 KLayout 的 Python 宏，处理半导体版图工作中的重复操作。

<dl class="project-spec">
  <div><dt>图像转换</dt><dd>图像转 OASIS 文件</dd></div>
  <div><dt>版图操作</dt><dd>版图处理与自动化</dd></div>
  <div><dt>代码复用</dt><dd>常用 KLayout 操作的代码片段</dd></div>
  <div><dt>使用技术</dt><dd>Python、KLayout、GDS / OASIS</dd></div>
</dl>

[在 GitHub 查看源码](https://github.com/zwh42/KLayout-PyMacros)
