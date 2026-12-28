"""Verify the organized archive using its real digital artifact formats."""
from pathlib import Path
import hashlib
import json
import math
import re
from zipfile import ZipFile

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
ORIGINAL_SHA256 = "3292012e0ff3114217675a8112a4df68cebccbe23a0c3a53b30473ef80496602"


def verify():
    for line in (ROOT / "validation/artifacts.sha256").read_text().splitlines():
        digest, name = line.split("  ", 1)
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    original = ROOT / "references/4070-FE-concept-v01.zip"
    assert hashlib.sha256(original.read_bytes()).hexdigest() == ORIGINAL_SHA256
    with ZipFile(original) as archive:
        assert archive.testzip() is None
        assert len(archive.infolist()) == 17
    data = json.loads((ROOT / "models/dimensions.json").read_text())
    for name in ("v01", "direct", "flat", "sandwich", "portrait", "flex"):
        d = data[name]
        assert math.isclose(math.prod(d["dims_mm"]) / 1e6, d["liters"], abs_tol=1e-7)
    for name, count in (("FE4070S-layouts.pdf", 6), ("FE4070S-A4.pdf", 3)):
        with pymupdf.open(ROOT / "docs" / name) as document:
            assert len(document) == count, name
            for page in document:
                assert page.get_text().strip(), (name, page.number)
                if name.endswith("layouts.pdf") and page.number == 4:
                    assert "U78" in page.get_text() and "7.85" in page.get_text()
                if name.endswith("A4.pdf"):
                    assert abs(page.rect.width * 25.4 / 72 - 297) < 1e-3
                    assert abs(page.rect.height * 25.4 / 72 - 210) < 1e-3
                    assert any(
                        abs(d["rect"].width * 25.4 / 72 - 100) < 1e-3
                        and abs(d["rect"].height) < 1e-3
                        for d in page.get_drawings()
                    ), page.number
    html = (ROOT / "viewer/index.html").read_text()
    assert all(x in html for x in ("顶部出线", "显卡向右出线", "WebGL 2", 'data-id="U78"'))
    assert not re.search(r'<(?:script|img|link)[^>]+(?:src|href)=["\']https?://', html)
    for document in (ROOT / "README.md", ROOT / "docs/design.md", ROOT / "docs/reproduction.md"):
        for link in re.findall(r'\]\(([^)]+)\)', document.read_text()):
            if "://" not in link and not link.startswith("#"):
                assert (document.parent / link.split("#", 1)[0]).exists(), (document, link)
    print("Verified archive checksums, original ZIP, dimension arithmetic, PDFs and local links.")


if __name__ == "__main__":
    verify()
