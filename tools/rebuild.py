"""Regenerate the layout study in build/, leaving the archive untouched."""
from pathlib import Path
import json
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
BUILD = ROOT / "build"
STAGES = [
    ("model.py", "D", [
        ("hero", 1800, 192),
        ("reveal", 1600, 196),
        ("back", 1300, 100),
    ]),
    ("flat.py", "F", [
        ("flat", 1650, 192),
        ("flat_open", 1520, 160),
        ("flat_back", 1300, 140),
    ]),
    ("slim.py", "S", [
        ("slim", 1280, 176),
        ("slim_open", 1150, 148),
        ("slim_back", 1100, 132),
    ]),
    ("upright.py", "V", [
        ("tower", 1420, 176),
        ("tower_inside", 1170, 148),
        ("vertical_back", 1100, 144),
    ]),
    ("flex.py", "U", [
        ("flex", 1420, 176),
        ("flex_inside", 1300, 148),
        ("flex_back", 1100, 144),
    ]),
]


def run(script, *args):
    subprocess.run(
        [sys.executable, str(TOOLS / script), *map(str, args)],
        cwd=BUILD,
        check=True,
    )


def prepare():
    for name in ("export", "work", "ref"):
        (BUILD / name).mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "models/dimensions.json", BUILD / "export/dimensions.json")
    shutil.copyfile(TOOLS / "gallery.html", BUILD / "gallery.html")
    for name in ("three.module.min.js", "OrbitControls.js"):
        shutil.copyfile(TOOLS / "vendor" / name, BUILD / "ref" / name)
    shutil.copyfile(TOOLS / "vendor/LICENSE", BUILD / "ref/three-license.txt")


def main():
    prepare()
    for generator, suffix, shots in STAGES:
        run(generator)
        shutil.copyfile(
            BUILD / "work/groups.json", BUILD / f"work/groups{suffix}.json"
        )
        shutil.copytree(
            BUILD / "work/mesh", BUILD / f"work/mesh{suffix}", dirs_exist_ok=True
        )
        for name, width, samples in shots:
            run("light.py", name, width, samples)
    for name, suffix in (("hero", "D"), ("flat", "F"), ("slim", "S")):
        run("tiles.py", name, 1024, 164, suffix)
    run("budgets.py")
    run("content.py")
    run("sheets.py")
    run("gauge.py")
    run("browser.py")
    (BUILD / "work/rebuild.json").write_text(json.dumps({
        "generated_models": ["D77", "F59", "S56", "D77-vertical", "U78"],
        "snapshot_dimensions": "models/dimensions.json",
        "viewer": "build/export/FE4070S.html",
        "browser_results": "build/work/browser.json",
        "scope": "Nominal geometry and digital artifacts. Physical fit and cooling remain unverified.",
    }, indent=2) + "\n")
    print(f"Regenerated study at {BUILD / 'export'}")


if __name__ == "__main__":
    main()
