---
title: GDSII and OASIS Layout Toolkit · layouttk
lang: en
alternates:
  zh-CN: /layouttk/
  en: /layouttk/en/
  x-default: /layouttk/
layout: menu-page
permalink: /layouttk/en/
prose: true
seo_title: "layouttk | GDSII and OASIS File Processing"
description: "Create and verify GDSII and OASIS layouts with Python, Rust, the CLI or MCP. Inspect photonic circuits and compare files in the native desktop viewer."
img: layouttk/banner.jpg
image_alt: "layouttk, a GDSII and OASIS layout toolkit"
sitemap:
  lastmod: 2026-12-13
software:
  name: layouttk
  url: /layouttk/
  version: "0.9.0"
  same_as: ["https://pypi.org/project/layouttk/", "https://crates.io/crates/layouttk"]
  repository: https://github.com/nanoOPC/layouttk
  license: https://spdx.org/licenses/MIT.html
  languages: [Python, Rust, Swift, "C#"]
---

{% include layouttk-brand.html %}

Create a test mask in Python, inspect a photonic circuit on the desktop, or compare GDSII and OASIS files in a build pipeline. The Python library, Rust crate, CLI and local MCP server share the viewer’s Rust core and work without a display.

[English manual](https://layouttk.readthedocs.io/en/latest/) · [简体中文](/layouttk/) · [layouttk on PyPI](https://pypi.org/project/layouttk/) · [Source on GitHub](https://github.com/nanoOPC/layouttk)

**Release 0.9.0** · [Desktop preview and CLI downloads](https://github.com/nanoOPC/layouttk/releases/tag/v0.9.0) · [Python wheels and source](https://pypi.org/project/layouttk/0.9.0/#files) · [Rust crate](https://crates.io/crates/layouttk/0.9.0)

## Inspect a photonic circuit

Open the SiEPIC openEBL interferometer in the [native desktop viewer](https://layouttk.readthedocs.io/en/latest/desktop.html) for macOS, Windows or Linux. Isolate layer `1/0` to inspect the waveguides, then show `1/10` to locate the pins. Pick a waveguide to trace its instance path. On macOS you can also create a design and export GDSII or OASIS. The desktop preview can measure distances, check conversion limits and jump to geometry or label changes between files.

* [Check a design](https://layouttk.readthedocs.io/en/latest/engineering.html) with spatial queries or optional KLayout rules. Run a repeatable JSON job with `layouttk-flow`. MCP export requires an explicit `--output-root` and input digest.
* [Connect photonic components](https://layouttk.readthedocs.io/en/latest/photonics-design.html) with `layouttk.photonics`. Generate rings with 150, 200 and 250 nm coupling gaps and read the PinRec markers back from both formats.
* [Generate line and space patterns](https://layouttk.readthedocs.io/en/latest/test-patterns.html) with `layouttk.patterns`. Compare the original against two variants to find a changed label and a 1 nm shift that leaves the area unchanged.
* [Check a delivery manifest](https://layouttk.readthedocs.io/en/latest/handoff.html) with `layouttk.handoff`. Match the file digest, top cell, grid and layer list to the declared process and external reports. Foundry signoff remains a separate step.

## GDSII and OASIS file processing

GDSII files commonly use `.gds` or `.gdsii`. OASIS files use `.oas` or `.oasis`. Run `layouttk inventory` to find the top cell, layer pairs, and database units before processing a file.

| Task | Entry point |
| --- | --- |
| Inspect a GDS or OASIS file | `layouttk inventory` |
| Inspect GDSII record offsets and units | `layouttk gds index`, `layouttk gds units` |
| Extract layers from GDSII or OASIS | `layouttk extract --layer …` |
| Convert OASIS to GDSII | Preflight with `layouttk check --to gds --json`, then use `layouttk convert`. [Conversion and verification example](https://layouttk.readthedocs.io/en/latest/command-line.html#convert-oasis-to-gdsii) |
| Compare stored records and placed geometry | `layouttk verify` |
| Clip windows and optionally retain hierarchy | `layouttk clip --keep-hierarchy`, `Layout.clip_file(..., keep_hierarchy=True)` |
| Build die arrays, alignment marks and wafer grids | Python `layouttk.shapes`, `layouttk.templates` |
| Combine or subtract placed layers | `layouttk boolean` |
| Find or edit cells and layers | `layouttk query`, `layouttk edit` |
| Write PNG, SVG or offline HTML | `layouttk raster`, `layouttk view` |

Already have a layout? Start by extracting a layer and opening the result in KLayout. The guide shows which filename, top cell, and layer to replace. [Follow the extraction steps](https://layouttk.readthedocs.io/en/latest/command-line.html)

The offline bundle includes layer extraction, photonics clipping, and delivery verification. Run `layouttk/assets/batch.jsonl`, then follow `layouttk/references/automation.md` to check which window retains a child reference. The Python reference includes a runnable compact mask array. [Download the offline examples](https://raw.githubusercontent.com/nanoOPC/layouttk/main/docs/downloads/layouttk-agent-examples.zip)

Standalone archives include English and Simplified Chinese guides and an Agent Skill. Run `layouttk guide --lang en` for the built-in guide. Add `--help` after a command to see its example, units and output. Agents using internal models can request one command with `layouttk describe --json query bounds`.

## Install

```sh
python -m pip install layouttk
cargo install layouttk --locked
```

For offline installation, download the wheel for your platform and run `python -m pip install --no-index --no-deps PATH_TO_WHEEL.whl` with CPython 3.11 or newer. Core layout operations require no third-party Python packages.

After npm approval, use Node.js 18 or later to run `npx layouttk@0.9.0 --version` to try the [CLI on npm](https://www.npmjs.com/package/layouttk).

Use Homebrew to install the CLI on Apple Silicon macOS or Linux x86_64, or run `cargo install layouttk --locked`. Download prebuilt packages for Linux x86_64, macOS arm64, and Windows x64 from [GitHub Release v0.9.0](https://github.com/nanoOPC/layouttk/releases/tag/v0.9.0).

```sh
brew tap nanoopc/layouttk https://github.com/nanoOPC/layouttk
brew install nanoopc/layouttk/layouttk
```

## Create both formats on a 1 nm grid

The rectangle measures 1 by 0.5 micrometres and starts at (2, 3) micrometres. Open either output in KLayout to check the dimensions.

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

## Extract, verify and clip

```sh
layouttk inventory pad.oas
layouttk extract pad.oas metal.oas --top TOP --layer 7/0
layouttk check metal.oas --to gds --json
layouttk convert metal.oas metal.gds
layouttk verify pad.gds metal.gds
layouttk clip pad.oas roi.oas --top TOP --layer 7/0 --window 2100,3100,2600,3400
```

Clipping produces flat geometry by default. Add `--keep-hierarchy` to preserve subcells and compact regular sub-arrays strictly inside the window. In the example above, enlarge the window to `1900,2900,3100,3600` and add the flag to retain the reference to `PAD` in `WIN_1`.

To clip the same file repeatedly, add `--index pad.lti` to the command above. Reuse the index with a different window and output filename. In Python, use `ClipIndex`. In MCP, preview windows with `layout_clip`. Keep indexes on trusted local storage because they contain layout geometry. See [indexed clipping and export](https://layouttk.readthedocs.io/en/latest/engineering.html).

[CLI reference](https://layouttk.readthedocs.io/en/latest/command-line.html) · [Python API](https://layouttk.readthedocs.io/en/latest/python-api.html) · [vs gdspy / gdstk / KLayout](https://layouttk.readthedocs.io/en/latest/alternatives.html) · [Silicon photonics](https://layouttk.readthedocs.io/en/latest/silicon-photonics.html) · [AI documentation index](/layouttk/llms.txt) · [Full AI context (`llms-full.txt`)](https://layouttk.readthedocs.io/en/latest/llms-full.txt)

## Inspect files with the CLI or MCP

Start with a summary of the file created above.

```sh
layouttk inventory pad.oas --summary --format json
```

Read the grid in nanometres from `report.dbu_nm`, root names from `report.top_cells`, and layer pairs and embedded OASIS names from `report.layers`.

Install `python -m pip install "layouttk[mcp]"` and [configure a local file root](https://layouttk.readthedocs.io/en/latest/command-line.html#read-the-same-metadata-over-mcp). Read-only tools include `layout_metadata` for the same summary, `layout_check` for format preflight and `layout_verify` for comparisons. Check `report.can_write` before converting and read both `geometry_equal` and `stored_equal` after comparison.

On macOS, Windows and Linux, scan all cells with Doctor and preview repair or optimization without modifying the file. For automation, preview the same operations with `layout_doctor`. To [export a new file](https://layouttk.readthedocs.io/en/latest/engineering.html), enable `--output-root` and supply the input SHA-256 to `layout_export`. The default `layout_query` limit is now 100,000.

## Assemble a mask in Python

Use `layouttk.shapes` to construct regions such as disks and rings, and `layouttk.templates` to place compact die arrays, alignment marks and verniers. The worked example reads back both GDSII and OASIS and checks cell dependencies, bounds and area. [Hierarchical mask workflow](https://layouttk.readthedocs.io/en/latest/python-workflows.html#build-a-hierarchical-mask-with-alignment-marks)

## Check a delivery with a JSONL batch

Use the `pad.oas` file from the quick start. Save these three lines as `job.jsonl` and run the batch in the same directory.

```json
{"id":"scan","args":["inventory","pad.oas"]}
{"id":"extract","args":["extract","pad.oas","batch-metal.oas","--top","TOP","--layer","7/0"]}
{"id":"verify","args":["verify","pad.oas","batch-metal.oas"]}
```

```sh
layouttk batch job.jsonl > results.jsonl
```

Expect `ok`, `ok`, and `equal` in `results.jsonl`, with a request ID and source line on each row. A verification difference produces `different` and a batch exit code of 1. Use `--keep-going` to continue with later requests. For a single command, add `--format json` to get a versioned report. [CLI batch guide](https://layouttk.readthedocs.io/en/latest/command-line.html#run-a-sequence-of-commands)

In Python, `Layer(7, 0) + Layer(8, 0)` creates a `LayerSet` for `Layout.read(..., layers=...)`. Use `cell.region(layer)` to get placed filled geometry and `+` to take the geometric union of regions. [Python API](https://layouttk.readthedocs.io/en/latest/python-api.html)

## Generate OASIS and run agents on public layouts

Explore SKY130, ASAP7, IHP SG13G2, Caravel and SiEPIC in the [layout gallery](https://layouttk.readthedocs.io/en/latest/gallery.html). The [illustrated Python workflows](https://layouttk.readthedocs.io/en/latest/python-visual-workflows.html) cover cell arrays, rasterization, and NumPy and PyTorch coordinate edits. The [migration guide](https://layouttk.readthedocs.io/en/latest/interoperability.html) maps units and layers for gdspy, gdstk and KLayout.

Build a four-instance OASIS array from an inverter in the ASU/Arm ASAP7 predictive 7 nm library. On a SiEPIC silicon-photonics submission, use Pi to render a 1210 × 820 PNG or OpenCode to write one bounding rectangle per placed shape, from 108 shapes on layer `1/0` to the new layer `900/0`. The examples include source files, commands, and expected results.

[English examples and KLayout checks](https://layouttk.readthedocs.io/en/latest/public-layouts.html) · [Public test fixtures and licenses](https://github.com/nanoOPC/layouttk/tree/main/tests/fixtures/public_layouts) · [KLayout Python and Ruby API mapping](https://layouttk.readthedocs.io/en/latest/python-api.html)

## Write OASIS from a NumPy array

Convert the Mona Lisa JPEG to grayscale with Pillow and use NumPy to select pixels at 128 or higher. The script writes them to `mona-lisa.oas`, verifies the OASIS file pixel by pixel, and exports a binary PNG. The screenshot shows `mona-lisa.oas` open in KLayout. The offline download includes the source image, script and outputs. Install `layouttk[image]` before running it offline.

| Source image | OASIS open in KLayout |
| :---: | :---: |
| <img src="https://raw.githubusercontent.com/nanoOPC/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa.jpg" width="220" loading="lazy" alt="Mona Lisa by Leonardo da Vinci"> | <img src="https://raw.githubusercontent.com/nanoOPC/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa-klayout.png" width="360" loading="lazy" alt="KLayout with mona-lisa.oas open, displaying layer 67/20 in cell TOP"> |

[See the Python example on GitHub](https://github.com/nanoOPC/layouttk/blob/main/README.md#3-from-a-numpy-array-to-oasis) · [Download the OASIS file](https://raw.githubusercontent.com/nanoOPC/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa.oas) · [Download the offline examples](https://raw.githubusercontent.com/nanoOPC/layouttk/main/docs/downloads/layouttk-agent-examples.zip) · [Public-domain image source](https://commons.wikimedia.org/wiki/File:Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg)

layouttk 0.9.0 uses the [MIT License](https://github.com/nanoOPC/layouttk/blob/main/LICENSE).
