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
description: "Inspect GDSII and OASIS layouts in native 3D, cut cross sections and share offline HTML. Create and verify chip, mask and photonic layouts with Python, CLI and MCP."
img: layouttk/banner.jpg
image_alt: "layouttk, a GDSII and OASIS layout toolkit"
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

## Inspect a layout in 3D

[Open the ASAP7 flip-flop](https://zwh42.github.io/assets/files/layouttk-3d.html). Drag to rotate and click a shape to identify its layer. Press **X**, select **Y** and enter `540` DBU for a cross section through the nine layers. The default heights are illustrative. You can [supply dimensions in nanometres](https://layouttk.readthedocs.io/en/stable/viewer-3d.html).

In the desktop app, press **⌘4** or **Ctrl+4** to inspect the current viewport natively with Metal, WPF 3D or GTK OpenGL. Run `layouttk view 3d chip.oas chip.html --cell TOP` to export an offline page. Limit the export with `--layer` and `--window` before sharing a subset. [See the Metal measurements](https://github.com/zwh42/layouttk/blob/v0.13.0/desktop/benchmark.md#native-3d).

## Export a three-layer SVG

Open the [interferometer](/assets/files/layouttk-review.html) in your browser. Press **R** and drag across the layout to copy the DBU bounds or [MCP arguments](https://layouttk.readthedocs.io/en/latest/agents.html). Share the clipped SVG for a detail view. The HTML contains hidden geometry.

**Desktop steps** · [Manual](https://layouttk.readthedocs.io/en/latest/desktop.html) · [Examples and scripts](https://layouttk.readthedocs.io/en/latest/layout-exchange.html) · [Industry study](https://layouttk.readthedocs.io/en/latest/industry-workflows.html)

Show only `1/0`, `1/10` and `1/99` in the SiEPIC example. Press Cmd+3 or Ctrl+3 and drag a box to create [one SVG](https://github.com/zwh42/layouttk/blob/main/docs/downloads/splitter/splitter.svg). Keep the layer view and DBU window to reproduce the picture. Press Cmd+J or Ctrl+J and paste `--window=53000,121000,108000,151000` to zoom or export.

Open the SKY130 inverter example and press **Q**. Change X at point 3 from 1010 to 1020 DBU, save a copy and load the KLayout report. Only one triangle on 65/20 changes, with area 0.005 µm². [See the readbacks](https://github.com/zwh42/layouttk/blob/main/docs/downloads/vertex/review.json). Press **P** to draw, Space to cycle overlapping shapes and Delete to remove one. An edit to a definition affects all placements.

Pick a `68/0` polygon from the top cell in the two-splitter example. Press Q and keep [Only Here](https://github.com/zwh42/layouttk/blob/main/docs/images/instance-editor.png) selected. [Layer-by-layer readback](https://github.com/zwh42/layouttk/blob/main/docs/downloads/instance/review.json) verifies that the other splitter and every label anchor stayed in place.

For a large file press **Cmd+Shift+L** or **Ctrl+Shift+L**. Review layer counts and open just the pairs you need. The result is read-only and can export a layered SVG. The [1 GiB GDSII test](https://github.com/zwh42/layouttk/blob/v0.13.0/desktop/benchmark.md) kept 16,384 rectangles from 16,777,216. KLayout found no geometric difference on the selected layer.

## Desktop downloads 0.13.0
{: #downloads}

[layouttk on PyPI](https://pypi.org/project/layouttk/) · [Source on GitHub](https://github.com/zwh42/layouttk) · [Release notes](https://github.com/zwh42/layouttk/releases/tag/v0.13.0)

| System | Desktop downloads |
| --- | --- |
| macOS 15+ · Apple silicon / Intel | [DMG](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0-macos-universal.dmg) · [PKG](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0-macos-universal.pkg) · [ZIP](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-macos-universal.zip) |
| Windows x64 | [Installer](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0-windows-x64-setup.exe) · [Portable ZIP](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-windows-x64.zip) |
| Ubuntu 24.04 · GTK 4 | [DEB x86_64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop_0.13.0-1_amd64.deb) · [DEB ARM64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop_0.13.0-1_arm64.deb) · [tar.gz x86_64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-linux-x86_64.tar.gz) · [tar.gz ARM64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-linux-aarch64.tar.gz) |
| Enterprise Linux 8 · GTK 3 | [RPM x86_64](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-0.13.0-1.el8.x86_64.rpm) · [tar.gz EL8](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-desktop-linux-el8-x86_64.tar.gz) |

[Offline kit](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0-offline.zip) · [SHA256SUMS](https://github.com/zwh42/layouttk/releases/download/v0.13.0/SHA256SUMS) · Installers lack publisher signatures and Apple notarization. Check the hashes and follow your organization's installation policy.

**Release 0.13.0** · [Desktop and CLI downloads](https://github.com/zwh42/layouttk/releases/tag/v0.13.0) · [Python wheels and source](https://pypi.org/project/layouttk/0.13.0/) · [Rust crate](https://crates.io/crates/layouttk/0.13.0)

## Inspect a photonic circuit

Open the SiEPIC openEBL interferometer in the [native desktop app](https://layouttk.readthedocs.io/en/latest/desktop.html) for macOS, Windows or Linux. Isolate layer `1/0` to inspect the waveguides, then show `1/10` to locate the pins. Pick a waveguide to trace its instance path. On macOS you can also create a design and export GDSII or OASIS. The desktop app can measure distances, check conversion limits and jump to geometry or label changes between files.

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

The offline bundle includes layer extraction, photonics clipping, and delivery verification. Run `layouttk/assets/batch.jsonl`, then follow `layouttk/references/automation.md` to check which window retains a child reference. The Python reference includes a runnable compact mask array. [Download the offline examples](/assets/files/layouttk-agent-examples.zip)

Standalone archives include English and Simplified Chinese guides and an Agent Skill. Run `layouttk guide --lang en` for the built-in guide. Add `--help` after a command to see its example, units and output. Agents using internal models can request one command with `layouttk describe --json query bounds`.

## Create an OASIS pattern array

Use [the standalone 0.13.0 CLI](https://github.com/zwh42/layouttk/releases/tag/v0.13.0) to preview six rectangles on layer 7/0. Check the 480 × 160 nm bounds, then write the array to a new file. For the third command, supply a PNG of your own.

```sh
layouttk generate --prompt "3x2 rectangles on layer 7/0, size 80x40 nm, pitch 200x120 nm"
layouttk generate --prompt "3x2 rectangles on layer 7/0, size 80x40 nm, pitch 200x120 nm" -o pads.oas
layouttk generate --image logo.png --prompt "image on layer 67/20, pixel 10 nm, luma threshold 128, dark"
```

Complete English and Chinese requests run locally. For a custom motif, ask your agent to define the layers once in a cell and place it with a reference array. For a PNG or JPEG, specify the layer, pixel size, channel, threshold and foreground. The top row stays at the top. [Examples and independent readback](https://github.com/zwh42/layouttk/blob/v0.13.0/.agents/skills/layouttk/references/generation.en.md)

The CLI runs offline without Python, Node.js, KLayout or external image tools. It uses static musl on Linux, the static C runtime on Windows and system libraries on macOS. The read-only MCPB includes the matching layouttk wheels. It needs uv and access to the MCP SDK dependencies. Preview with `layout_generate`. To save from MCP, enable `--output-root` on the Python service and pass the reviewed digest and a new filename to `layout_generate_export`.

## Connect an agent

For a client supporting uv and MCPB 0.4, install the [read-only extension](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0.mcpb) and select a dedicated folder of approved inputs. From a terminal, run these commands in a fresh virtual environment. The last command prints a client configuration for an existing `review` directory.

```sh
python -m pip install "layouttk[mcp]==0.13.0"
layouttk-skill install .agents/skills
layouttk-skill check .agents/skills
layouttk-mcp --root review --print-config
```

For `layout_drc`, run `python -m pip install "layouttk[mcp,drc]==0.13.0"` in the server environment and restart the Python server. The [MCPB 0.13.0 extension](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0.mcpb) uses the base MCP dependencies. It can preview clips and read KLayout markers without the optional rule engine.

Read `layouttk://session` and ask the agent to scan the layers before previewing a clip with `layout_svg`. See [permissions and examples](https://layouttk.readthedocs.io/en/latest/agents.html). The [offline Skill](/assets/files/layouttk-agent-examples.zip) includes seven exercises in English and Chinese.

## Install
{: #install}

```sh
python -m pip install "layouttk==0.13.0"
cargo install layouttk --version 0.13.0 --locked
```

For offline installation, download the wheel for your platform and run `python -m pip install --no-index --no-deps PATH_TO_WHEEL.whl` with CPython 3.11 or newer. Core layout operations require no third-party Python packages.

With Node.js 18+, download the [CLI tarball](https://github.com/zwh42/layouttk/releases/download/v0.13.0/layouttk-0.13.0.tgz) and run `npm install -g ./layouttk-0.13.0.tgz`.

Use Homebrew on macOS and Linux or run `cargo install layouttk --version 0.13.0 --locked`. [Prebuilt CLI archives](https://github.com/zwh42/layouttk#installation) cover Apple silicon, Intel Mac, Linux x86_64 and ARM64, and Windows x64.

```sh
brew tap zwh42/layouttk https://github.com/zwh42/layouttk
brew install zwh42/layouttk/layouttk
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

Install `python -m pip install "layouttk[mcp]==0.13.0"` and [configure a local file root](https://layouttk.readthedocs.io/en/latest/command-line.html#read-the-same-metadata-over-mcp). Read-only tools include `layout_metadata` for the same summary, `layout_check` for format preflight and `layout_verify` for comparisons. Check `report.can_write` before converting and read both `geometry_equal` and `stored_equal` after comparison.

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

[English examples and KLayout checks](https://layouttk.readthedocs.io/en/latest/public-layouts.html) · [Public test fixtures and licenses](https://github.com/zwh42/layouttk/tree/main/tests/fixtures/public_layouts) · [KLayout Python and Ruby API mapping](https://layouttk.readthedocs.io/en/latest/python-api.html)

## Write OASIS from a NumPy array

Convert the Mona Lisa JPEG to grayscale with Pillow and use NumPy to select pixels at 128 or higher. The script writes them to `mona-lisa.oas`, verifies the OASIS file pixel by pixel, and exports a binary PNG. The screenshot shows `mona-lisa.oas` open in KLayout. The offline download includes the source image, script and outputs. Install `layouttk[image]` before running it offline.

| Source image | OASIS open in KLayout |
| :---: | :---: |
| <img src="https://raw.githubusercontent.com/zwh42/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa.jpg" width="220" loading="lazy" alt="Mona Lisa by Leonardo da Vinci"> | <img src="https://raw.githubusercontent.com/zwh42/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa-klayout.png" width="360" loading="lazy" alt="KLayout with mona-lisa.oas open, displaying layer 67/20 in cell TOP"> |

[See the Python example](https://layouttk.readthedocs.io/en/latest/raster-images.html#turn-the-mona-lisa-into-an-oasis-layout) · [Download the OASIS file](https://raw.githubusercontent.com/zwh42/layouttk/main/.agents/skills/layouttk/assets/mona-lisa/mona-lisa.oas) · [Download the offline examples](/assets/files/layouttk-agent-examples.zip) · [Public-domain image source](https://commons.wikimedia.org/wiki/File:Mona_Lisa,_by_Leonardo_da_Vinci,_from_C2RMF_retouched.jpg)

layouttk 0.13.0 uses the [MIT License](https://github.com/zwh42/layouttk/blob/main/LICENSE).
