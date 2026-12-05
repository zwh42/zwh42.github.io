---
title: 工具
layout: menu-page
permalink: /portfolio/
description: "开源工具包括 layouttk 和 KLayout Python 宏。使用 layouttk 在内网提取 GDSII / OASIS 图层、做布尔运算和核对版图。"
---

## [layouttk](/layouttk/)

layouttk 可以从 GDSII 或 OASIS 文件提取图层、合并或相减图形、从大文件裁出窗口，再核对几何、单元和属性。CLI 可通过 Homebrew 或 Cargo 安装。已有独立发行包的读者仍可在内网使用。Python 和 Rust 接口适合将这些步骤接入现有工作流。

[中文项目页](/layouttk/) · [English project page](/layouttk/en/) · [Python 包](https://pypi.org/project/layouttk/) · [GitHub 源码](https://github.com/nanoOPC/layouttk)

## KLayout-PyMacros

围绕 KLayout 的 Python 宏，处理半导体版图工作中的重复操作。

<dl class="project-spec">
  <div><dt>图像转换</dt><dd>图像转 OASIS 文件</dd></div>
  <div><dt>版图操作</dt><dd>版图处理与自动化</dd></div>
  <div><dt>代码复用</dt><dd>常用 KLayout 操作的代码片段</dd></div>
  <div><dt>使用技术</dt><dd>Python、KLayout、GDS / OASIS</dd></div>
</dl>

[在 GitHub 查看源码](https://github.com/zwh42/KLayout-PyMacros)
