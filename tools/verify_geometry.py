"""Check archived geometry and regenerate nominal CAD intersection evidence."""
from itertools import combinations
from pathlib import Path
import contextlib
import io
import json
import os

import cadquery as cq
import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "build"
WORK.mkdir(exist_ok=True)
(WORK / "work").mkdir(exist_ok=True)
# The original generators deliberately use a shared relative workspace.
os.chdir(WORK)

from general import parts, prism
from model import make_fe, make_board, make_psu
from shell import make_shell
from flat import make_flat, flat_case
from slim import make_slim, slim_case, orient_slim
from upright import upright

with contextlib.redirect_stdout(io.StringIO()):
    import budgets


def bounds(shape):
    b = shape.BoundingBox()
    return np.array([
        [b.xmin, b.ymin, b.zmin],
        [b.xmax, b.ymax, b.zmax],
    ])


def overlap(a, b):
    return np.all(np.minimum(a[1], b[1]) - np.maximum(a[0], b[0]) > 1e-5)


def construct(code):
    parts.clear()
    if code == "D77":
        make_fe()
        make_board()
        make_psu()
        make_shell()
    elif code == "F59":
        make_flat()
        flat_case()
    elif code == "S56":
        make_slim()
        slim_case()
        orient_slim()
    else:
        upright()


def intersections(reservations):
    solids = [p for p in parts if "shape" in p]
    boxes = {p["name"]: bounds(p["shape"]) for p in solids}
    tested = exact = 0
    for a, b in combinations(solids, 2):
        if a["group"] == b["group"] and a["group"] not in ("case", "lid", "airtrim"):
            continue
        tested += 1
        if not overlap(boxes[a["name"]], boxes[b["name"]]):
            continue
        exact += 1
        volume = a["shape"].intersect(b["shape"]).Volume()
        assert volume < 1e-5, (a["name"], b["name"], volume)
    reservation_tests = 0
    for p in solids:
        if p["group"] not in ("case", "lid", "airtrim"):
            continue
        for name, box in reservations.items():
            if not overlap(boxes[p["name"]], np.array(box)):
                continue
            reservation_tests += 1
            shape = prism(*box, 11, "Y") if name == "FE_body" else prism(*box)
            volume = p["shape"].intersect(shape).Volume()
            assert volume < 1e-5, (p["name"], name, volume)
    return {
        "pairs_considered": tested,
        "broad_phase_overlaps": exact,
        "frame_reservation_tests": reservation_tests,
        "positive_volume_hits": [],
    }


def verify(directory):
    recorded = json.loads((directory / "dimensions.json").read_text())
    report = {}
    for code, key, reservations in (
        ("D77", "direct", budgets.direct),
        ("F59", "flat", budgets.planar),
        ("S56", "sandwich", budgets.sideways_boxes(budgets.sandwich)),
        ("D77-vertical", "portrait", {}),
    ):
        construct(code)
        step = cq.importers.importStep(str(directory / f"{code}.step")).val()
        glb = trimesh.load(directory / f"{code}.glb", force="scene")
        target = np.array([[0, 0, 0], recorded[key]["dims_mm"]])
        assert step.isValid(), code
        np.testing.assert_allclose(bounds(step), target, atol=1e-3, rtol=0)
        np.testing.assert_allclose(glb.bounds * 1000, target, atol=1e-3, rtol=0)
        assert set(glb.geometry) == {p["name"] for p in parts}, code
        for p in parts:
            if "shape" in p:
                vertices, _ = p["shape"].tessellate(.12, .18)
                coordinates = np.array([v.toTuple() for v in vertices])
                generated = np.array([coordinates.min(axis=0), coordinates.max(axis=0)])
            else:
                generated = p["mesh"].bounds
            np.testing.assert_allclose(
                generated, glb.geometry[p["name"]].bounds * 1000,
                atol=1e-3, rtol=0, err_msg=f'{code}/{p["name"]}',
            )
        checks = intersections(reservations)
        contacts = []
        for p in parts:
            if "mesh" not in p:
                continue
            manager = trimesh.collision.CollisionManager()
            manager.add_object(p["name"], glb.geometry[p["name"]])
            for q in parts:
                if q["group"] == p["group"]:
                    continue
                if manager.in_collision_single(glb.geometry[q["name"]]):
                    contacts.append([p["name"], q["name"]])
        assert all(q in ("ATX24", "Type5_plug_bodies") for p, q in contacts), contacts
        report[code] = {
            "step_valid": True,
            "step_solids": len(step.Solids()),
            "glb_groups": len(glb.geometry),
            "dimensions_mm": recorded[key]["dims_mm"],
            "generated_part_bounds_match": True,
            "contacts_including_power_endpoints": contacts,
            **checks,
        }
        print(code, report[code], flush=True)
    return report


if __name__ == "__main__":
    result = verify(ROOT / "models")
    (WORK / "geometry-verification.json").write_text(json.dumps({
        "scope": "Nominal CAD and mesh geometry, excluding same-component internals and physical assembly validation.",
        "models": result,
    }, indent=2) + "\n")
