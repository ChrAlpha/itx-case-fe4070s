# Independent organization review

## Result

0 P0 findings and 0 P1 findings.

Reviewed commit `14eb49e2dac37471833e3db73391ddab15184cdb` in `/workspaces/github/itx-case-fe4070s-organize` against the original organization request, `.analysis-brief`, the delivered `4070-FE-layout-study` directory and the original input ZIP. This is the complete first-pass report for the requested scope.

## Minimal design considered before inspecting the implementation

A reproducible archive needs one navigable entry point, stable locations for final documents, models, renders and the offline viewer, preserved input and licenses, authored generation sources, a locked execution environment, and explicit verification commands. Generated workspace data belongs under one ignored build directory. Historical evidence needs provenance and clear interpretation alongside the current artifacts. Organization should preserve the delivered design and numerical assumptions while adapting documentation paths and source packaging.

The reviewed directory structure and wrappers satisfy this design within the documented Linux runtime.

## Archive and source completeness

A complete file-by-file comparison mapped every original delivered file to its organized destination. All eight STEP/GLB files, eight rendered PNGs, both PDFs, the offline HTML, dimensions JSON, original license, and historical evidence files are byte-identical to the supplied delivery. The old checksum manifest is replaced by the organized artifact manifest.

The design notes contain documentation-path and reproduction-entry updates. The captured requirements are preserved as `validation/original-requirements.txt`. Original Python generators match byte-for-byte except the packaging change in `tools/model.py` that imports its now-required shell source unconditionally. The repository supplies that source. Additional viewer, presentation and overview generation sources complete the reconstruction path.

The original v01 ZIP matches the parent repository input byte-for-byte, passes ZIP integrity checking, and retains all 17 entries. Its SHA-256 is `3292012e0ff3114217675a8112a4df68cebccbe23a0c3a53b30473ef80496602`.

Both vendored JavaScript modules match the modules embedded in the delivered offline viewer. The Three.js MIT license is preserved both beside the source and in the historical evidence. The project Apache-2.0 license matches the original delivery.

Tracked-path inspection found the intended archive and source files. Build products, virtual environments and analysis files are excluded. Lockfile registry and artifact URLs use public PyPI hosts and contain zero credential-bearing URLs. Review of the authored wrappers and documentation found no accidental temporary or sensitive material within the reviewed scope.

## Observed verification

- `uv sync --locked` passed with the committed dependency graph.
- `uv run python tools/verify.py` passed artifact hashes, original ZIP identity and integrity, dimension arithmetic, PDF page geometry and calibration, offline HTML checks, and local documentation links.
- `uv run python tools/verify_geometry.py` passed all four archived assemblies, source reconstruction, GLB part sets and per-part bounds, STEP/GLB envelope and unit checks, eligible CAD intersections, and the documented mesh-contact checks. GLB group counts were 98, 90, 77 and 103.
- Every Python source parsed successfully.
- `git diff --check HEAD^ HEAD` passed.
- In a disposable directory under `build`, the committed `content.py`, `sheets.py`, `gauge.py` and `browser.py` ran successfully. Inputs comprised archived model/dimension files, committed template/vendor files, and existing local rendered PNGs. The generated presentation had five text-bearing pages. The gauges had three landscape A4 pages. Browser checks passed desktop 1440 × 920, mobile 390 × 844 and WebGL-disabled 1152 × 800, including all four layouts, twelve static views, model controls and calculator cases. Page-exception and startup-network-request lists were empty.
- Final repository inspection showed the reviewed commit at HEAD and a clean tracked working tree.

## Coverage boundary

The full `tools/rebuild.py` sequence received a static dependency, stage-order and output-path audit. Runtime checks independently exercised geometry reconstruction and the presentation/browser stages. The complete rendering sequence through the rebuild entry point remains outside this review's observed execution evidence. The isolated presentation check reused local renders, so it establishes generator and browser operation with those inputs. Cross-platform rebuilding, physical hardware fit, printer output, thermal behavior and electrical operation retain the documented validation boundaries.

The fixed design, historical review conclusions and external hardware research were treated as supplied inputs. A targeted Nowledge MCP memory search for `4070 FE layout study archive organization` supplied background context. File comparisons and executed checks support this review's conclusions.
