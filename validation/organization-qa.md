# Independent QA report

Reviewed commit `14eb49e2dac37471833e3db73391ddab15184cdb` in `/workspaces/github/itx-case-fe4070s-organize` against the organization request and `.analysis-brief`. Scope was delivery integrity, documented validation entry points, and direct desktop/mobile/browser-fallback use. Hardware design was outside the review scope.

## Findings

No P0 or P1 findings.

## Observed verification

- `uv run --locked python tools/verify.py` passed. This validated the checked-in artifact manifest, original ZIP hash and archive integrity, dimension arithmetic, both PDFs and their calibration geometry, self-contained viewer resources, and README/design/reproduction links.
- `uv run --locked python tools/verify_geometry.py` passed using the repository's unchanged script and locked environment in `build/independent-qa/geometry`. The staging directory kept this run's generated verification files outside the supervisor's `build` workspace. It read the checked-in models through a symlink. All four STEP assemblies were valid, and STEP/GLB bounds, GLB part names and per-part bounds matched regenerated geometry. The eligible nominal intersection and frame-reservation checks had no positive-volume hits. The reported power-endpoint mesh contacts are the script's explicitly allowed contacts.
- SHA-256 identity matched for all 21 files across the original v01 ZIP, four STEP models, four GLB models, seven final renders, two PDFs and the standalone viewer. The source ZIP digest is `3292012e0ff3114217675a8112a4df68cebccbe23a0c3a53b30473ef80496602`.
- Sixty-two relative links across the README and project documentation resolved to existing local paths.
- `git diff --check` passed. No tracked files were modified during this review.
- The checked-in `viewer/index.html` was opened directly through `file://` in Chromium 156 with SwiftShader at 1440 × 920 and 390 × 844, plus with WebGL disabled at both viewport sizes. All four layouts and twelve static layout/view combinations loaded. WebGL reported the expected group counts. Shell visibility, airflow zones, exploded view, reset, pointer/touch entry into 3D, dimensions, volume, calculator presets and custom values, source links, and horizontal overflow were checked. All four sessions completed without page exceptions or external network requests. Screenshots and structured observations are in `build/independent-qa`.
- The completed rebuild outputs under `build/export` and browser results under `build/work/browser.json` were read after the supervisor's build completed. The recorded rebuild browser runs cover desktop, 390 px mobile and WebGL-disabled fallback, with no page exceptions or external requests. The full renderer was not run again during independent QA.

## Evidence and limits

Directly observed results are the passing commands, byte hashes, link checks, browser interactions, screenshots, and the supervisor-generated build outputs noted above. The geometry result verifies nominal digital geometry using the same source generators as the archived files. Physical component fit, electrical compatibility, PCIe training, structural strength, cooling, temperature, noise and production suitability remain outside this QA.

Supporting evidence is stored in `build/independent-qa/verify.log`, `verify_geometry.log`, `byte-identity.json`, `links.json`, `viewer-results.json`, `viewer.log`, and the viewport screenshots.
