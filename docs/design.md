# RTX 4070 SUPER FE layout study

## Findings

The 1U Flex ATX variant [U78](#upright-1u-flex-atx) stands upright with an exposed, directly slotted GPU at **148.5 × 204 × 259 mm, 7.846 L**. A conventional power cable allowance raises the estimate to 8.692 L.

The riserless arrangement with an upright SFX housing has a modelled external envelope of **260 × 202 × 148 mm, 7.773 L**. It assumes a 20 mm integrated right-angle GPU cable envelope and retains the stock bracket.

The planar layout screens at **300 × 65 × 304 mm, 5.928 L**, with a clear projected flow-through fan outlet. The sandwich layout screens at **300 × 107 × 174 mm, 5.585 L**, with a narrow motherboard-back exhaust gap and unconnected riser endpoints.

These are packaging studies. Actual fit, link stability, temperature, noise, support design and fabrication tolerances remain to be established. The owner has selected a volume-minimisation objective and has yet to select one of these layouts.

## Files

- Open [the offline viewer](../viewer/index.html) locally for four layouts, two orientations of the SFX direct layout, static renders, rotation, shell visibility, projected airflow reservations and exploded views.
- [The presentation PDF](FE4070S-layouts.pdf) contains six presentation sheets.
- [The A4 gauge PDF](FE4070S-A4.pdf) contains three A4 landscape gauges. Print at actual size and verify the 100 mm calibration with a ruler before comparing hardware.
- [U78, D77, F59 and S56 STEP and GLB files](../models) correspond to Flex ATX direct, SFX direct, planar and sandwich layouts. D77-vertical adds the 24 mm stand.
- STEP coordinates are millimetres. GLB coordinates are metres. Both use Z-up. Blades and cable geometry can be mesh-only.
- [dimensions.json](../models/dimensions.json) records nominal boxes, calculations and export checks. It is a report.
- [tools](../tools) contains CAD, rendering, viewer and PDF generators. Hardware surfaces are illustrative.

## Inputs

The owner requested an exposed RTX 4070 SUPER FE, Ryzen 7 7700 and SFX power supply, with the smallest volume for this one computer and Xikii FF04 as the visual reference. This numerical study preserves the original FE cooler and shroud to retain the requested design language. The upright U78 study extends the PSU choice to an intact 1U Flex ATX unit. The earlier designs use intact standard SFX housings. These are engineering assumptions of the evaluated layouts.

The supplied [4070-FE-concept-v01.zip](../references/4070-FE-concept-v01.zip) reports 176 × 108 × 304 mm, 5.778432 L. Its geometry supplies the old layout's coordinates. The computer reported MSI MPG B650I EDGE WIFI. The exact PSU was unavailable. The SFX study uses the 2024 SF750 housing as a dimensional example. Connector positions, RAM height, fan centres, GPU shroud and socket datums remain assumptions.

The old script places GPU fingers and power on the same long edge. Photos show opposite edges. The revised layouts assign room to both edges. The old model also pointed its I/O downward. NVIDIA’s guide explicitly warns against that orientation. All current models use horizontal or upward I/O.

## Direct SFX layout

Board length plus the upright PSU's 63.5 mm dimension is 233.5 mm, 10.5 mm shorter than the nominal card. Actual model placements leave a 7 mm board-to-PSU gap.

Across the board the budget is 37.5 mm from GPU PCB centre to the fan-side exterior, 162.26 mm from the slot to the far board edge, and 2.24 mm for clearance and wall, totalling 202 mm.

The height stack is 11.5 mm to the motherboard component face, an assumed 115.5 mm seated GPU reach, 20 mm including the elbow and fitting clearance, and a 1 mm local cover. The modeled 18.85 mm connector leaves approximately 1.15 mm under the cover. Confirm actual latch, strain relief and full engagement before fixing the height.

A generic CEM cross-section yields an optimistic 255.43 × 197.85 × 147 mm calculation, 7.429 L. The 255.43 includes an 11.43 bracket lip. With this model's 199.76 mm crosswise hardware budget it becomes 7.501 L. Both remove frame margins and depend on assumed seated height and cable. They are arithmetic references within this arrangement. A global minimum has yet to be established.

The model shows the 110 mm NH-D9L chromax.black. Its nominal top is at 129.5 mm. CPU clearance to the cover underside is about 126.5 mm. A 125 mm NH-U9S chromax.black is a same-volume candidate with about 1.5 mm overhead. Noctua lists the CPU and board as compatible. Physical installed height and airflow need checking.

NVIDIA’s guide p.3 and FE preparation page explicitly permit a rated 300 W or greater native PCIe Gen5 16-pin cable. Its warning about using the included adapter is applied to the separate adapter route, not interpreted as a ban on the explicitly supported native-cable option. Exact third-party Type-5 cable, latch, PSU and GPU compatibility remain unresolved.

A 36 mm conventional cable budget increases the case to about 164 mm high, 8.613 L. The viewer calculator accepts required reach including fitting margin. Displayed geometry stays fixed.

At the flow-through fan centre there is 58 mm to the PSU housing. A 24 mm modular-end budget reduces it to 34 mm. A small projected RAM corner is closer. Wire bundles may obstruct more. Intended outlets are above the GPU and beside the PSU. Physical circulation and temperature tests are required.

Standing the body with its I/O upward and adding the illustrated 24 mm intake plinth produces **148 × 202 × 284 mm, 8.490 L**. Footprint changes from about 525 to 299 cm². The GPU output face is about 12 mm below the top plane. The SFX intake faces downward into the plinth and the CPU exhaust faces up. Actual connector access, PSU intake resistance, recirculation and stability need testing. AC faces the rear.

## Upright 1U Flex ATX

[U78 STEP](../models/U78.step) · [GLB](../models/U78.glb) · [Front](../renders/flex.png) · [Inside](../renders/flex-inside.png) · [Rear](../renders/flex-back.png) · [Sheet 5](FE4070S-layouts.pdf#page=5)

**148.5 × 204 × 259 mm, 7.846 L** including feet. The 150 mm length of the [Athena Power AP-MFATX80P868](https://www.athenapower.com/product/power-supply/flex-atx/ap-mfatx80p868) runs vertically. Its 40.5 mm thickness fits in the 52 mm between the back of the card and the NH-D9L, leaving 9.5 mm on the card side and 2 mm on the tower side. Its 81.5 mm width sits above the motherboard components, with 1.5 mm clearance to the estimated DIMM envelope. Other 1U housings can differ substantially. The AC inlet, GPU bracket and motherboard I/O face up. The PSU exhausts up, eliminating D77's bottom intake plinth.

The upright D77 model is 25 mm taller and 0.644 L larger. The footprint actually grows from 298.96 to 302.94 cm². Compared with the separate SFX sheet-metal study with the same overlapping bezel (150 × 204.5 × 284 mm, 8.712 L), U78 saves 0.866 L. That comparison includes changes to the casing and base.

| Axis | Fixed stack in mm | Total |
| --- | --- | --- |
| Width | 11.5 to board face + 115.5 seated card + 20 power + 1.5 side panel | 148.5 |
| Depth | 1.5 front + 1 gap + 37.5 to slot + 162.26 to board edge + 0.54 gap + 1.2 rear | 204 |
| Height | 12.5 I/O end + 243.5 shroud + 1 tip support + 1.2 base + 0.8 feet | 259 |

These three spans set the minimum box **with these exact allowances**. The board and card are fixed to each other by the slot. Even with no PSU or frame, keeping the seated dimensions, 20 mm cable allowance and original flange gives the D77 arithmetic reference of 147 × 199.76 × 255.43 mm, 7.501 L. Dropping the power allowance as well leaves 127 × 199.76 × 255.43 mm, 6.480 L, with no usable GPU power path. Neither calculation establishes a global optimum. The assumed shroud is 243.5 × 104 mm with R11 corners. The fingers, mounting bracket and power are separate. Confirm the actual 244 × 112 × 41 mm card against those datums.

**Exposed face.** The 101 × 240.5 mm R9.5 opening overlaps the FE outline by 1.5 mm per side in projection. The panel stands 1 mm clear of the card. The intake ring has 3.6 mm lateral margin. Low-contrast satin lines extend the FE cross. The top and bottom bezel margins are 14 and 3.7 mm. Matching the 14 mm top margin at both ends would add 10.3 mm, giving 269.3 mm overall and 8.158 L with the same feet. This is a sizing alternative only.

**Power.** The 800 W housing meets the [guide's 650 W rating threshold](https://www.nvidia.com/content/geforce-gtx/GEFORCE_RTX_4070_SUPER_User_Guide_Rev1.pdf#page=3). The manufacturer's connector list mentions a converter. The [20 mm angled lead example](https://www.moddiy.com/products/6178/Angled-ATX-3.0-12VHPWR-600W-PCIe-5.0-16-to-16-Pin-Native-Power-Cable.html) only informs the GPU-end space allowance. Compatibility with this PSU and FE remains unconfirmed. In particular, the space between PSU and side panel is 6.5 mm. Only the thin section of a lead can cross there. Require full engagement, latch clearance and an uncompressed cable path. The 24 mm DC exit zone and illustrative GPU, ATX and EPS paths omit spare leads, any adapter block and excess cable length. The [36 mm ordinary cable allowance](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4070-family/) would increase width to 164.5 mm and volume to 8.692 L, about 52.84 mL per added millimetre. The viewer calculates this alternative with fixed geometry.

**Cooling.** The assumed Ø92 mm flow-through fan faces a Ø98 mm rear grille. The centreline extends 159.3 mm to the rear inner plane. In the block projection, the DC exit, DIMMs and ATX connector intercept 5.565%, 0.784% and 2.916% of the disk respectively. The remaining 90.735% excludes wire sweeps, support details, grille and hub. This fraction describes projection only. Check the 9.5 mm space supplying the PSU intake, hot air recirculation, CPU inlet temperature, fan noise, top plug access, retention and tipping under cable loads on a prototype.

## Planar layout

The board occupies the upper-left broad face. The PSU's 125 × 100 face sits above the GPU. Shifting the card right places its power connection beneath the PSU. CPU cooling uses a 47 mm AXP90-X47 FULL envelope.

A rear routing layer carries the riser behind the solid half of the GPU. The illustrative cable sweeps about 52.5 mm sideways with a centre path about 155 mm long. Connector orientation, flex limits, strain relief, ordering length and PCIe training remain unverified.

The approximate 92 mm flow-through disk faces a 98 mm clear opening without board, PSU or illustrated ribbon in its projection. This checks obstruction geometry. Available mass flow and temperature remain unknown.

The 65 mm thickness leaves 1.5 mm total beyond the SFX housing. Adjacent skins are nominally 0.6 mm. Structure or tolerance requirements may increase thickness. Each added millimetre costs about 91 mL. Vertical use needs stability verification and may need a stand.

## Sandwich layout

The sandwich case is horizontal with GPU outputs toward the right and motherboard I/O toward the left. Power runs below the card with a 36 mm reservation. The upper edge receives the riser saddle. SFX AC faces up. The PSU clears the OEM bracket lip. Its external bounds are 300 × 107 × 174 mm, with a 321 cm² footprint.

GPU-to-backplate distance is about 15.9 mm, with 18.9 mm to the board. CPU cooling is a 36 mm AXP90-X36. Approximately 44 mm is available for installed RAM and its tolerance. If installed RAM reaches 46 mm, moving the board inward by 2 mm reduces the backplate gap to about 13.9 mm.

The two riser endpoints face in opposite directions. Only the endpoints are reserved. The connecting ribbon is unresolved, an important condition on the 5.585 L figure. GPU-to-SFX clearance is around 1 mm. The 24-pin connection, video-plug access and all flexes need dry fitting.

## Scope of calculations

Volumes use external rectangular bounds including modeled fixed metal. Detachable external plugs and operating ventilation clearance are excluded. D77 upright includes its intake plinth and U78 includes its feet.

The SFX screening enumeration uses blocks of 170 × 170 × 49, 244 × 112 × 41 and 125 × 100 × 63.5. There are 36 orientation combinations and 216 separating-axis assignments per combination. The best parallel class is 4.797 L and the flat class is 4.835 L. These figures omit cables, structure, socket constraints and working airflow.

The airflow projection records the first solid swept by an assumed 92 mm disk. Original geometry obstructs at 12–15 mm. The revised sandwich obstructs at 15.9–18.9 mm. D77 centre clearance is 34 mm after the connector budget. Planar has clear projection. These calculations contain no pressure, turbulence or heat model.

A radiator, pump, hoses or custom heatpipes could alter packaging. This study has no evidence for their numerical volume advantage. CPU cooling already fits below the GPU-height limit in the direct case. Prototypes retain the stock FE cooler and sealed PSU.

## Verification evidence

Direct, planar and sandwich CAD checks consider 3,739, 2,978 and 2,182 eligible pairs respectively. Broad-phase overlap leaves 31, 16 and 7 CAD intersections to calculate. Modeled cross-group solids and frame-to-hardware reservations have no positive-volume intersection with the assumed R11 GPU. A square-corner counterexample overlaps the D77 bezel. Measure the actual card radius.

U78 adds 3,041 eligible CAD pairs with 21 exact intersections evaluated and three frame reservation checks. No positive overlap was found. The model also checks the fingers against the socket, the bezel gap and fan ring, and an axial probe to the rear opening.

Mesh collision checks find contact only at the illustrated power connection destinations. Riser endpoints and same-group internal details are outside that contact check.

All five STEP assemblies read back valid and match stated bounds. GLB independently matches bounds and object counts of 98 (D77), 90 (F59), 77 (S56), 103 (D77 upright) and 90 (U78). This confirms geometry and units. Actual component dimensions, mounting holes, loaded supports, PCB keepouts, AC/DC harnesses, assembly and electrical safety need design work.

Chromium tests covered 1440 × 920 and 390 × 844 with software WebGL 2. Five model configurations, fifteen static views, orbit, shell visibility, reservations, exploded views, reset and calculator inputs were exercised. A 1152 × 800 run with WebGL disabled checked static fallback. No page exceptions or external network requests occurred. Reference links open when selected. Physical mobile browsers remain untested.

All five models were also regenerated from the delivered source in an isolated directory. Group names, assembly bounds and each part bound match the delivered GLB files. The original source-rebuild report covers the SFX models. The current verification script also checks U78.

PDF coordinates confirm A4 page size and a 100 mm calibration line. Actual printer scaling needs checking. Presentation pages were rasterised and inspected. The evidence directory retains historical results. The current rebuild writes its observations under build/work.

The planar layout is a useful physical experiment for a sub-6 L target with an open flow-through outlet. Direct is appropriate when riser elimination and taller cooling take priority. The 5.59 L sandwich remains a tighter packaging experiment subject to riser, RAM and exhaust verification.

## Reusing the CAD

The [reproduction guide](reproduction.md) documents the locked Python environment, artifact checks and complete rebuild command. Rebuilt outputs stay under build.

Coordinates live in Python. Measured hardware updates require corresponding changes to the shape and budget definitions.

## Sources

- [NVIDIA SUPER FE guide, pp.2–3 and 10](https://www.nvidia.com/content/geforce-gtx/GEFORCE_RTX_4070_SUPER_User_Guide_Rev1.pdf#page=2) gives 244 × 112 × 41 mm, supports a native rated 16-pin cable and warns against downward-facing I/O. The [preparation page](https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4070-family/) gives 36 mm extra for power. [SFF guidance](https://www.nvidia.com/en-us/geforce/news/small-form-factor-sff-ready/) supplies a 154.5 mm board-to-panel reference that already includes power.
- [PCI-SIG CEM 3.0 copy, figures 9-13, 9-20 and 9-26](https://cdck-file-uploads-global.s3.dualstack.us-west-2.amazonaws.com/nvidia/original/3X/2/0/20a75bdbb6bc42db8b2cb0b7c77f3e492a274508.pdf#page=143) provides reference bracket, slot and seated-card datums. Verify them on the hardware.
- [MSI layout, printed pp.24–25](https://download.msi.com/archive/mnu_exe/mb/MPGB650IEDGEWIFI.pdf#page=26) and [specifications](https://www.msi.com/Motherboard/MPG-B650I-EDGE-WIFI/Specification) supply board information.
- [Corsair SF 2024](https://www.corsair.com/us/en/explorer/diy-builder/power-supply-units/sf750sf850sf1000-platinum-atx-31-everything-you-need-to-know/) supplies PSU dimensions. [MODDIY Type-5 cable](https://www.moddiy.com/products/6132/Angled-12VHPWR-600W-PCIe-5.0-Dual-8-Pin-to-16-Pin-Power-Cable-for-Corsair-SHIFT.html) states 20 mm clearance. Cable, FE and PSU compatibility needs confirmation.
- [NH-D9L](https://www.noctua.at/en/products/nh-d9l-chromax-black/specifications), [NH-U9S](https://www.noctua.at/en/products/nh-u9s-chromax-black/specifications), [board compatibility](https://www.noctua.at/en/compatibility/by-components/motherboards/msi-mpg-b650i-edge-wifi) and [CPU compatibility](https://www.noctua.at/en/compatibility/by-components/cpus/amd-ryzen-7-7700) support cooler candidates.
- [AXP90-X47 FULL](https://www.thermalright.com/product/axp90-x47-full/) and [AXP90-X36](https://www.thermalright.com/product/axp90-x36/) give down-draft envelopes. [AMD Ryzen 7700](https://www.amd.com/en/products/processors/desktops/ryzen/7000-series/amd-ryzen-7-7700.html) specifies 65 W TDP. Tests should record actual package power.
- [Xikii original FF04](https://xikii.com/products/xikii-industry-ff04) and its [accessories photo](https://cdn.shopify.com/s/files/1/0879/5606/2513/files/11.jpg?v=1726549503) show the exposed treatment and a PCIe extension.
- [Gigazine's photographs](https://gigazine.net/gsc_news/en/20240122-nvidia-geforce-rtx-4070-super-founders-edition-unboxing/) and [LanOC's inspection](https://lanoc.org/review/video-cards/nvidia-rtx-4070-super-founders-edition?showall=1) supplement shape and fan-direction evidence.
