# Independent mechanical review — fixed snapshot v1

## Conclusion

The study provides a useful set of concept envelopes and clearly labels the STEP/GLB models as nominal packaging work rather than build-ready CAD. Recalculated volumes agree with the displayed dimensions: v01 5.778 L, D77 7.773 L, F59 5.928 L, S56 5.585 L, and D77 upright 8.490 L. The CAD and mesh outer bounds read back in the stated units and match the reported boxes. The three-box enumeration is correctly described as a limited axis-aligned screen, not a global minimum. The fan-disk checks are geometric obstruction projections and are not temperature, noise, or airflow-performance evidence.

One P1 finding affects the upright direct variant and the smallest sandwich candidate. No P0 findings.

## Findings

### P1 — Two concepts turn the GPU I/O bracket downward

**Location:** `FE4070S.html:82-83`, `Design-notes.md:45,59,63`, and `dimensions.json:1110`.

**Trigger:** A reader selects upright D77, whose displays face downward toward the desk, or S56, whose GPU outputs are explicitly placed downward. NVIDIA’s installation guide says the card should not be installed with its I/O brackets facing downward. The layout notes discuss connector fit and turns but do not surface the guide’s orientation restriction. [NVIDIA RTX 4070 SUPER guide, hardware installation section](https://www.nvidia.com/content/geforce-gtx/GEFORCE_RTX_4070_SUPER_User_Guide_Rev1.pdf)

**Consequence:** Both the 8.49 L upright option and the 5.59 L smallest candidate conflict with the stock card’s stated installation guidance. In particular, S56 cannot be treated as an ordinary stock-card candidate at the reported envelope while retaining the shown downward bracket orientation.

**Why the current limitation does not cover it:** The cited caveats identify cable turns, plug clearance, support, ventilation, and stability as unverified, but do not identify the orientation limitation. Those generic fit and test caveats leave readers with the impression that the concern is only physical connector clearance.

**Minimal fix:** State the OEM restriction alongside both concepts and mark their current orientation conditional on NVIDIA confirmation. Alternatively, reorient the GPU and recalculate the corresponding envelopes while keeping its I/O bracket from facing downward.

## Design and evidence audit

The smallest sound study from the brief is a direct-slot baseline using the exposed, stock FE card, a sealed SFX reference envelope, and the reported B650I board, followed by distinct riser alternatives whose connector orientation and complete cable route remain explicit unknowns. The snapshot follows that useful comparison structure. F59 is the smallest candidate with a depicted continuous riser path, but still requires endpoint orientation, bend, and link testing. S56 is smaller on paper, while its ribbon route is absent and its opposite-facing endpoints are only reserved. Neither the 4.797 L nor the 4.835 L three-box screen establishes a buildable minimum.

The main dimensional sources checked support the cited nominal envelopes. NVIDIA’s guide gives 244 × 112 × 41 mm for the card and lists a native 300 W or greater 16-pin Gen 5 cable as a supported power option. The MODDIY source identifies its pictured cable as Corsair Type-5, lists 600 W, and limits compatibility to specific Type-5 PSU families. Because the actual PSU is unknown, cable compatibility remains an unresolved fit assumption as the study already says. Corsair lists 100 × 125 × 63.5 mm for the 2024 SF series, and MSI identifies the B650I board’s PCIe 4.0 x16 slot and connector set. The cited cooler specifications support the study’s 110 mm NH-D9L, 125 mm NH-U9S, and 47 mm / 36 mm AXP90 envelopes. [NVIDIA guide](https://www.nvidia.com/content/geforce-gtx/GEFORCE_RTX_4070_SUPER_User_Guide_Rev1.pdf), [MODDIY Type-5 cable listing](https://www.moddiy.com/products/6132/Angled-12VHPWR-600W-PCIe-5.0-Dual-8-Pin-to-16-Pin-Power-Cable-for-Corsair-SHIFT.html), [Corsair SF 2024 dimensions](https://www.corsair.com/us/en/explorer/diy-builder/power-supply-units/sf750sf850sf1000-platinum-atx-31-everything-you-need-to-know/), [MSI MPG B650I EDGE WIFI manual](https://download.msi.com/archive/mnu_exe/mb/MPGB650IEDGEWIFI.pdf), [NH-D9L](https://www.noctua.at/en/products/nh-d9l-chromax-black/specifications), [NH-U9S](https://www.noctua.at/en/products/nh-u9s-chromax-black/specifications), [AXP90-X47 FULL](https://www.thermalright.com/product/axp90-x47-full/), [AXP90-X36](https://www.thermalright.com/product/axp90-x36/)

Independent readback of all four STEP files gives the stated millimetre bounds. GLB bounds are approximately 0.260 × 0.202 × 0.148 m for D77, 0.300 × 0.065 × 0.304 m for F59, 0.174 × 0.107 × 0.300 m for S56, and 0.148 × 0.202 × 0.284 m for upright D77. These checks verify export scale and extents, not the accuracy of assumed hardware surfaces, mounting features, tolerances, or assembly paths.

The airflow descriptions remain appropriately limited to projected geometry. `budgets.py` explicitly excludes the fan hub, wire bundles, case ventilation resistance, and performance effects. The notes disclose the assumed 92 mm fan disk and the absence of pressure, turbulence, thermal, and noise calculations. No physical airflow or thermal result is claimed.

The saved browser evidence reports offline operation, 390 px and 1440 px runs, static-image fallback, and exercise of layout switching, rotation, shell visibility, airflow zones, explode, reset, and calculator scenarios. Saved screenshots exist at the reported viewport sizes. The A4 gauge PDF has three pages at 841.89 × 595.28 pt, matching landscape A4, and includes the 100 mm calibration line. These are artifact/evidence checks, not independent physical-browser or printer-scale tests.
