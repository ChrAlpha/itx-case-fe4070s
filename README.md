# RTX 4070 SUPER FE case study

A personal small-form-factor case study for an exposed RTX 4070 SUPER Founders Edition, Ryzen 7 7700 and standard SFX power supply. The visual reference is the Xikii FF04.

![Three layout concepts](renders/overview.png)

## Start here

- Download [viewer/index.html](viewer/index.html) and open it locally for the self-contained interactive viewer. GitHub's file view shows its source.
- Read the [five presentation sheets](docs/FE4070S-layouts.pdf) and [design notes](docs/design.md).
- Print the [A4 measurement gauges](docs/FE4070S-A4.pdf) at 100% and verify the 100 mm calibration line.
- Follow the [reproduction guide](docs/reproduction.md) to validate or regenerate the study.

## Layouts

| Model | Arrangement | External dimensions | Volume |
| --- | --- | --- | --- |
| [D77](models/D77.step) | Direct PCIe, upright SFX | 260 × 202 × 148 mm | 7.773 L |
| [D77 upright](models/D77-vertical.step) | Same direct layout with upward I/O and intake plinth | 148 × 202 × 284 mm | 8.490 L |
| [F59](models/F59.step) | Planar, riser-connected | 300 × 65 × 304 mm | 5.928 L |
| [S56](models/S56.step) | Horizontal sandwich, riser endpoints reserved | 300 × 107 × 174 mm | 5.585 L |

The owner has yet to select a layout. These are nominal packaging concepts. Actual fit, structure, electrical compatibility, PCIe training, temperature and noise remain unverified.

The dimensions include modeled fixed projections and internal cable reservations. D77 upright includes its 24 mm intake plinth. External detachable plugs, operating clearance and extra supports are excluded. D77 assumes a 20 mm integrated right-angle GPU cable budget. Its conventional 36 mm cable scenario is approximately 8.61 L.

The board reference is MSI MPG B650I EDGE WIFI. The exact PSU is unknown, so the study uses the 2024 SF750 housing as a reference. All current GPU I/O brackets face horizontally or upward, following the NVIDIA installation guidance.

## Repository

| Directory | Contents |
| --- | --- |
| [docs](docs) | Design rationale, presentation sheets and printable gauges |
| [models](models) | STEP, GLB and the dimension/verification report |
| [renders](renders) | Final rendered concepts and overview |
| [viewer](viewer) | Standalone offline viewer |
| [tools](tools) | CAD, rendering, viewer, PDF and verification source |
| [references](references) | Unmodified v01 input and cited mechanical research |
| [validation](validation) | Checksums, historical review, closeout and observed evidence |

STEP uses millimetres. GLB uses metres. Both use Z-up. The source generators retain their original internal part names. Fan blades and some cable geometry appear only in the meshes.

The original [v01 archive](references/4070-FE-concept-v01.zip) is retained as input. Its downward I/O orientation and same-edge connector assumptions were revised in the current study.

## Validation

```sh
mise install
uv sync --locked
uv run python tools/verify.py
uv run python tools/verify_geometry.py
```

The checks cover archive integrity, PDF geometry, nominal CAD intersections, export bounds and per-part agreement with source. Browser evidence covers desktop, a 390 px mobile viewport and static fallback. The [review closeout](validation/Review-closeout.md) distinguishes the historical snapshot from the final orientation correction.

Project materials use the [Apache-2.0 license](LICENSE). The vendored Three.js code retains its [MIT license](tools/vendor/LICENSE). External hardware documents and product designs retain their respective owners' rights.
