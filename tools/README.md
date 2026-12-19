# Study generators

Run commands from the repository root using the locked uv environment.

- Run python tools/verify.py to inspect the archived digital artifacts.
- Run python tools/verify_geometry.py to reconstruct and check the nominal geometry.
- Run python tools/rebuild.py to rebuild all four concepts, renders, HTML and PDFs under build.

The [reproduction guide](../docs/reproduction.md) records native dependencies, command coverage and the limits of these checks. The generator source uses the design session's original part names and millimetre coordinates.
