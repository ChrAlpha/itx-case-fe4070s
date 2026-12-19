# Independent QA report — RTX 4070 SUPER FE ITX layout study

## Result

**First-pass P0/P1 findings: none.** The frozen acceptance brief’s qualifying findings criteria were applied. No P0/P1 defect was reproduced in the fixed deliverables. No style-only or speculative malformed-state findings are included.

The read-only artifact snapshot was `.analysis4070/review-v1/`. Its supplied SHA-256 manifest verified successfully. Browser, PDF, CAD, and screenshot observations were written beside the snapshot under `.analysis4070/qa-evidence/`. The snapshot itself was not modified.

## Scope and method

I read `.analysis4070/acceptance.txt` and `.analysis4070/review-v1/Design-notes.md`, then exercised the HTML through its `file://` entry point in `/usr/bin/chromium`. Software WebGL used `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`. I separately opened the same page with WebGL disabled to exercise its fallback. The browser ran at 1440 × 920, 390 × 844, and 1152 × 800. Screenshots and structured observations are in `.analysis4070/qa-evidence/`.

I imported all four STEP assemblies with CadQuery and independently loaded their GLB counterparts with trimesh. I read both PDFs with PyMuPDF, checked their page dimensions and calibration-line vector coordinates, and rendered every PDF page for visual inspection.

## Acceptance checks

### HTML entry point and interaction

- **Observed:** The HTML loaded locally at desktop and mobile sizes. Initial static artwork rendered, then the WebGL view initialized. Across the software-WebGL browser runs, there were no JavaScript page errors, failed requests, or external network requests.
- **Observed:** All four layout states were entered through the layout controls, including the direct layout’s horizontal and upright orientations. The three static views—exterior, interior, and rear—loaded and decoded for each of those states on desktop. The upright state also rendered its inline 3D model. Desktop screenshots are `desktop-D77-*.png`, `desktop-F59-*.png`, `desktop-S56-*.png`, and `desktop-direct-vertical*.png` in the evidence directory.
- **Observed:** On the mobile viewport, all three static views loaded for each of the three primary layouts. The direct-layout control switched to and from upright orientation, with the upright interior image and dimensions updating. The page document stayed 390 px wide with no horizontal overflow. See `mobile-observations.json`, `mobile-layout.png`, and `mobile-direct-vertical.png`.
- **Observed:** The direct 3D canvas responded to an orbit drag. For D77, the captured before/after screenshots differed in 255,483 pixels of 1,759,680. Shell visibility, projected-reservation display, exploded positions, and reset were exercised in all three primary layout states. Every recorded check passed.
- **Observed:** With WebGL disabled at 1152 × 800, the bundled static image remained visible, WebGL-only controls were hidden, and the page identified the static fallback. The page produced no errors or network requests. See `static-fallback.png` and the fallback record in `browser-observations.json`.
- **Observed:** The calculator’s slider endpoints, default value, all three named presets, and intermediate 151.5 mm input produced the displayed values below. The mobile preset also updated without horizontal page overflow.

| Required reach | Displayed structure height | Displayed external volume |
| ---: | ---: | ---: |
| 125.0 mm | 140 mm | 7.35 L |
| 135.5 mm | 148 mm | 7.77 L |
| 151.5 mm | 164 mm | 8.61 L |
| 154.5 mm | 167 mm | 8.77 L |
| 160.0 mm | 173 mm | 9.09 L |

The calculator is a dimension/volume estimate. Its accompanying text says that changing the required reach does not resize the 148 mm model. I observed that fixed model behavior during input testing.

### Labels, assumptions, and design boundaries

- **Observed:** Each layout’s displayed dimensions and rounded liters matched the corresponding independently read CAD extents. The v01 comparison and calculator text distinguish nominal estimates from measured hardware. The page and design notes say that the exact PSU is unknown and use the 2024 SF750 housing as a reference, with connectors shown schematically.
- **Observed:** Assumed card-body radius/width, seated GPU reach, bracket datums, RAM, connector positions, cable reservations, and airflow projections are called out as estimates or items to measure. The upright concept’s 24 mm stand is included in its dimensions and volume. The reports state that detachable plugs, operating ventilation clearances, additional supports, assembly paths, and fabrication tolerances are excluded or unresolved.
- **Observed:** The airflow discussion is framed around projected disk/block obstruction and clearance. The design notes explicitly say it contains no pressure, turbulence, heat, mass-flow, or temperature model. Physical circulation and temperature checks remain open. The material does not claim measured temperature, noise, PCIe stability, or finished-build fit.
- **Observed:** The enumerated theoretical packing result is scoped to its three idealized axis-aligned blocks and limited separation assignments. The notes disclose omitted cables, structure, socket constraints, and working airflow, and do not call it a proven global minimum.
- **Observed:** The reference links and on-page labels identify the governing dimensions and their status. Independent spot checks matched the official source values: the NVIDIA card and installation references give the 244 × 112 × 41 mm card envelope and 36 mm general power-cable allowance; NVIDIA’s SFF guide states its separate 154.5 mm clearance convention. MSI lists this board as 170 × 170 mm. Corsair lists the 2024 SF750 dimensions as 100 × 125 × 63.5 mm. Noctua lists the NH-D9L at 110 mm and NH-U9S at 125 mm. Thermalright lists the named down-draft cooler envelopes. MODDIY describes the cited angled cable example as needing 20 mm. These external specifications corroborate nominal source values, not fit in the modeled layout or compatibility with the owner’s unknown PSU.
  - [NVIDIA RTX 4070 family specifications and installation guidance](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4070-family/), [NVIDIA SFF-Ready guidance](https://www.nvidia.com/en-us/geforce/news/small-form-factor-sff-ready/), [NVIDIA RTX 4070 SUPER manual](https://www.nvidia.com/content/geforce-gtx/GEFORCE_RTX_4070_SUPER_User_Guide_Rev1.pdf)
  - [MSI MPG B650I EDGE WIFI specifications](https://www.msi.com/Motherboard/MPG-B650I-EDGE-WIFI/Specification), [Corsair 2024 SF specifications](https://www.corsair.com/eu/en/explorer/diy-builder/power-supply-units/corsair-sf-series/), [Noctua NH-D9L specifications](https://www.noctua.at/en/products/nh-d9l-chromax-black/specifications), [Noctua NH-U9S specifications](https://www.noctua.at/en/products/nh-u9s-chromax-black/specifications)
  - [Thermalright AXP90-X47 FULL](https://www.thermalright.com/product/axp90-x47-full/), [Thermalright AXP90-X36](https://www.thermalright.com/tw/product/axp90-x36/), [MODDIY angled cable example](https://www.moddiy.com/products/6132/Angled-12VHPWR-600W-PCIe-5.0-Dual-8-Pin-to-16-Pin-Power-Cable-for-Corsair-SHIFT.html)

These statements were checked for consistency and bounds. They do not constitute a physical fit, airflow, electrical, or buildability sign-off.

### CAD bounds and geometry scope

**Observed:** CadQuery imported every STEP as a valid shape. Independent trimesh scene bounds from each GLB agreed with the STEP bounds within float export precision. STEP coordinates are in millimetres. GLB scene bounds are in metres and convert to the same millimetre dimensions. These checks support the external bounding boxes and units. They do not establish physical component accuracy, mounting, clearances, a collision-free assembly, or manufacturing tolerances.

| Model | STEP solid count | Independently measured STEP bounds | GLB geometry count | GLB dimensions after metres-to-millimetres conversion |
| --- | ---: | --- | ---: | --- |
| D77 | 610 | 260 × 202 × 148 mm | 98 | 260.000 × 202.000 × 148.000 mm |
| D77 upright | 615 | 148 × 202 × 284 mm | 103 | 148.000 × 202.000 × 284.000 mm |
| F59 | 514 | 300 × 65 × 304 mm | 90 | 300.000 × 65.000 × 304.000 mm |
| S56 | 435 | 174 × 107 × 300 mm | 77 | 174.000 × 107.000 × 300.000 mm |

Full machine-readable bounds are in `qa-evidence/cad-observations.json`.

### PDFs and output scale

- **Observed:** `FE4070S-A4.pdf` has three pages, each exactly 297 × 210 mm in its PDF page coordinates. On every page, the 100 mm calibration line measures 283.465 PDF points, exactly 100 mm at 72 points per inch. End ticks and the instruction to verify the line are present. A rendered page is `FE4070S-A4-page-1.png`.
- **Observed:** `FE4070S-layouts.pdf` has five pages. Each page is 1200 × 824.88 PDF points, or approximately 423.333 × 291.000 mm. All pages rasterized successfully and were visually checked. Page labels, dimensions, caveats, comparison graphics, and the final fit-check sheet were present.
- **Unverified:** No physical printer/output device was available, so actual-size printing and measurement with a ruler were not observed. The supplied calibration line and print-at-100% instruction provide the check for a physical print. The PDF vector line length confirms the file’s scale metadata, not a printer’s output scaling.

## First-pass findings

### P0

None.

### P1

None.

## Evidence files

- `qa-evidence/browser-observations.json` records desktop interactions, calculator cases, the static fallback, page errors, network activity, and screenshot observations. The final desktop run passed all 51 recorded checks.
- `qa-evidence/mobile-observations.json` records static views and calculator/orientation checks at 390 px. All 11 recorded checks passed.
- `qa-evidence/cad-observations.json` records independently measured STEP and GLB bounds.
- `qa-evidence/` contains desktop, mobile, WebGL-fallback, and rasterized PDF screenshots.
