# Reproducing the layout study

## Environment

The recorded runtime is Linux x86-64 with Python 3.11. The project pins Python and uv through [.mise.toml](../.mise.toml), and Python dependencies through [pyproject.toml](../pyproject.toml) and [uv.lock](../uv.lock).

```sh
mise install
uv sync --locked
```

The rendering path uses Mitsuba's CPU LLVM backend. PDF generation and browser checks need Chromium, DejaVu fonts and a Chinese font such as Noto Sans CJK. The original environment supplied these system resources. On a Debian-family system they are available through the distribution's chromium, fonts-dejavu-core and fonts-noto-cjk packages. The Playwright browser installation is also supported when a system Chromium is absent.

```sh
uv run playwright install chromium
```

The native browser and font packages are platform dependencies. Rebuilding on other operating systems has yet to be validated. Static HTML viewing only requires a browser, with WebGL 2 for interactive geometry.

## Verify the checked-in study

Run from the repository root.

```sh
uv run python tools/verify.py
uv run python tools/verify_geometry.py
```

The first command checks [the artifact manifest](../validation/artifacts.sha256), the unmodified input ZIP, dimension arithmetic, PDF page geometry, the 100 mm calibration lines and documentation links.

The second imports all five STEP and GLB assemblies, checks their units and outer bounds, constructs each source assembly again and compares every part bound after applying the same tessellation. It repeats the eligible cross-group CAD and frame-reservation checks and mesh contact checks. For U78 it also checks the recorded budgets, direct PCIe placement, front opening, power endpoints and axial clearance. Its report is written under build/geometry-verification.json. Same-component internals, actual assembly paths and thermal performance remain outside its scope.

## Regenerate the presentation and models

```sh
uv run python tools/rebuild.py
```

This command performs the generation sequence in an isolated build directory.

1. Generate each CAD assembly and GLB in its own Python process.
2. Render exterior, interior and rear views using the corresponding mesh set.
3. Render the three overview images.
4. Recalculate the rectangular envelope study.
5. Build the self-contained HTML from the vendored Three.js code.
6. Generate the six presentation sheets and three A4 gauges.
7. Exercise the generated HTML on desktop, mobile and with WebGL disabled.

The main outputs appear under build/export. Intermediate meshes, renders, screenshots and browser observations appear under build/work. Checked-in artifacts are left unchanged.

The dimension report is a curated design snapshot copied from models/dimensions.json. It is not a parameter file. Geometry coordinates live in the Python generators. When measured hardware changes, update the source, dimension report and design notes together, then repeat the verification.

Render pixels and PDF metadata may differ between environments. The useful reproduction checks are model/part geometry, documented dimensions, readable diagrams, PDF calibration and actual viewer operation.

## Source entry points

| File | Purpose |
| --- | --- |
| [model.py](../tools/model.py) and [shell.py](../tools/shell.py) | D77 hardware and case |
| [flat.py](../tools/flat.py) | F59 planar layout |
| [slim.py](../tools/slim.py) | S56 horizontal sandwich layout |
| [upright.py](../tools/upright.py) | Upward-I/O D77 and intake plinth |
| [flex.py](../tools/flex.py) | U78 direct Flex ATX layout, bezel and support |
| [general.py](../tools/general.py) | Shared CAD and mesh construction |
| [light.py](../tools/light.py) and [tiles.py](../tools/tiles.py) | Detailed views and overview views |
| [content.py](../tools/content.py) and [gallery.html](../tools/gallery.html) | Viewer content and template |
| [sheets.py](../tools/sheets.py) | Presentation diagrams and PDF |
| [gauge.py](../tools/gauge.py) | Actual-size A4 PDF |
| [budgets.py](../tools/budgets.py) | Rectangular packing and projected obstruction study |

The original generators use relative export, work and ref directories. The rebuild command supplies that workspace automatically. Individual generators can be run from build after the preparation performed by the rebuild command.

## Evidence and source material

The [validation directory](../validation) preserves observed results from the design session and its [review closeout](../validation/Review-closeout.md). Older review reports intentionally refer to their fixed review snapshot. Current dimensions and orientation are recorded in [design.md](design.md) and [dimensions.json](../models/dimensions.json).

The [reference directory](../references) retains the supplied input and primary-source citations. Downloaded web caches, virtual environments, intermediate meshes and duplicate distribution ZIPs remain outside version control.
