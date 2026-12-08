---
layout: post
read_time: true
show_date: true
title: "用 layouttk 读取 GDSII 和 OASIS 的版图清单"
date: 2026-12-08 00:08:00 +0800
author: 端点星日志
description: "用 layouttk 0.5.1 的 CLI 和本地 MCP 读取版图的 DBU、顶层单元、图层编号和 OASIS 内嵌名称。"
categories: [工具]
tags: [layouttk, GDSII, OASIS, 版图, MCP]
---

裁片或核对版图交付前，可以先查三个信息。一个 DBU 有多少纳米，文件里有哪些顶层单元，以及要处理的图形落在哪组层号和用途号上。layouttk 0.5.1 可以把这份清单直接输出为 JSON。 [layouttk 项目页](/layouttk/) · [PyPI 0.5.1](https://pypi.org/project/layouttk/0.5.1/)

## 在终端读取清单

```sh
cargo install layouttk --version 0.5.1 --locked
layouttk inventory chip.oas --summary --format json
```

预编译的 CLI 可直接下载。运行时，把 `chip.oas` 换成手里的 GDSII 或 OASIS 文件。下面摘录示例报告中 `report` 的三个字段。 [GitHub Release v0.5.1](https://github.com/nanoOPC/layouttk/releases/tag/v0.5.1)

```json
{
  "dbu_nm": 1.0,
  "top_cells": ["TOP"],
  "layers": [
    {
      "number": 67,
      "datatype": 20,
      "has_shapes": true,
      "has_text": false,
      "shape_names": ["WG"],
      "text_names": []
    }
  ]
}
```

在这份示例中，整数坐标每加 1 就移动 1 nm。图形在 `67/20`，内嵌名称是 `WG`。有多个顶层单元时，`top_cells` 会列出全部名称。图形和文字分别匹配命名声明，文字记录的第二个编号是 texttype。GDSII 和未命名图层的名称数组为空。OASIS 中按范围声明或尚未使用的名称可在 `report.layer_names` 中查看。 [中文命令行手册](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html)

需要子单元依赖和重复计数时，运行完整的 `layouttk inventory chip.oas`。要在脚本里处理多份文件，可把每条命令作为一行 JSONL 请求交给 `layouttk batch`。

## 从 Agent 读取同一份清单

Agent Skill 会使用 CLI 摘要。已经配置 MCP 的 Agent 也可以调用本地只读工具 `layout_metadata`。例如，在 Codex 中注册 MCP 服务时，指定安装脚本所在的 Python 环境和允许读取的目录。

```sh
python -m pip install "layouttk[mcp]==0.5.1"
codex mcp add layouttk -- /path/to/venv/bin/layouttk-mcp --root /path/to/layouts
```

用 `{"path":"chip.oas"}` 调用工具，`structuredContent` 会返回与 CLI 相同的字段。脚本可以直接读取 `report.dbu_nm`，而需要选层的 Agent 可以从 `report.layers` 取出实际的二元编号。 [Agent Skill](https://github.com/nanoOPC/layouttk/blob/main/.agents/skills/layouttk/SKILL.md) · [MCP 配置说明](https://layouttk.readthedocs.io/en/latest/zh-CN/command-line.html)
