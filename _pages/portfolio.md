---
title: 工具
layout: menu-page
permalink: /portfolio/
description: "开源工具包括 layouttk 和 KLayout Python 宏。使用 layouttk 在内网提取 GDSII / OASIS 图层、做布尔运算和核对版图。"
---

## [layouttk](/layouttk/)

layouttk 可以从 GDSII 或 OASIS 文件读取 DBU、顶层单元、图层编号和内嵌名称，也能提取图层、裁出窗口并核对交付。CLI 可通过 Homebrew 或 Cargo 安装。Python 和 Rust 接口可接入现有工作流，Agent 可以使用 CLI 或本地 MCP 获取结构化清单。

[中文项目页](/layouttk/) · [English project page](/layouttk/en/) · [Python 包](https://pypi.org/project/layouttk/) · [GitHub 源码](https://github.com/nanoOPC/layouttk)

[博客分享：用 layouttk 读取版图清单]({% post_url 2026-12-08-layouttk-layout-metadata %})

## KLayout-PyMacros

围绕 KLayout 的 Python 宏，处理半导体版图工作中的重复操作。

<dl class="project-spec">
  <div><dt>图像转换</dt><dd>图像转 OASIS 文件</dd></div>
  <div><dt>版图操作</dt><dd>版图处理与自动化</dd></div>
  <div><dt>代码复用</dt><dd>常用 KLayout 操作的代码片段</dd></div>
  <div><dt>使用技术</dt><dd>Python、KLayout、GDS / OASIS</dd></div>
</dl>

[在 GitHub 查看源码](https://github.com/zwh42/KLayout-PyMacros)
