"""camera_enclosure geometry proof (numbers, not pictures). //mods/penguincam/camera_enclosure:geometry_test.

Builds the part from the committed params.json and asserts validity, the bbox against dims(),
wall, floor and boss heights by ray, open windows and gland, the Pi hole pattern from the
Raspberry Pi 5 drawing, bed fit on the U1 and SV06 with the 5 mm margin, the accepted volume,
and that each of the 15 rules in check() fires, with the two boss rules it takes from
tools/fab/features.py for a plain bore.
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).absolute().parent
ROOT = next(r for r in HERE.parents if (r / "tools" / "fab" / "__init__.py").is_file())
sys.path.insert(0, str(ROOT))
from tools.fab import rays  # noqa: E402

_spec = importlib.util.spec_from_file_location("camera_enclosure", HERE / "CAD" / "camera_enclosure.py")
ce = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ce)

P = json.loads((HERE / "params.json").read_text())
PRINTERS = json.loads((ROOT / "ssot" / "generated" / "constants.json").read_text())["printers"]
# Accepted 2026-11-10 (Pi 5 drawing and B0496 datasheet sizing); change it on purpose,
# with the reason in the commit, when the design changes.
ACCEPTED_VOLUME_MM3 = 106910.3
TOL = 0.02


@pytest.fixture(scope="module")
def part():
    return ce.build(P)


@pytest.fixture(scope="module")
def d():
    return ce.dims(P)


def test_valid_single_solid(part):
    assert part.is_valid
    assert len(part.solids()) == 1


def test_bbox_matches_dims(part, d):
    bb = part.bounding_box()
    ox, oy, oz = d["outer"]
    assert (bb.size.X, bb.size.Y, bb.size.Z) == pytest.approx((ox, oy, oz), abs=TOL)
    assert bb.min.Z == pytest.approx(0.0, abs=1e-6)


def test_inner_sized_from_cited_parts(d):
    ix, iy, iz = d["inner"]
    c = P["clearance_mm"]
    assert ix >= P["sbc_w_mm"] + P["usbc_plug_clear_mm"] + 2 * c - 1e-9
    assert iy == pytest.approx(P["sbc_l_mm"] + P["sbc_port_overhang_mm"] + P["cam_depth_overall_mm"]
                               + P["usba_plug_clear_mm"] + 2 * c)
    assert iz >= P["cam_board_mm"] + c - 1e-9
    assert iz >= d["stack_h"] + c - 1e-9


def test_walls_and_floor_by_ray(part, d):
    ox, oy, oz = d["outer"]
    z = d["window_z"] + 12.0 if d["window_z"] + 12.0 < oz - 1 else oz - 2.0
    assert rays.thickness(part, (-ox, 0, z), (1, 0, 0)) == pytest.approx(P["wall_mm"], abs=TOL)
    assert rays.thickness(part, (ox, 0, z), (-1, 0, 0)) == pytest.approx(P["wall_mm"], abs=TOL)
    assert rays.thickness(part, (d["cam_x"] + P["window_d_mm"] / 2 + 5.0, -oy, oz - 1.0), (0, 1, 0)) == pytest.approx(
        P["wall_mm"], abs=TOL)
    assert rays.thickness(part, (0, oy, oz - 1.0), (0, -1, 0)) == pytest.approx(P["wall_mm"], abs=TOL)
    assert rays.first_hit_z(part, 0.0, 0.0) == pytest.approx(P["floor_mm"], abs=TOL)


def test_corner_wall_at_least_min(d):
    assert d["corner_wall"] >= ce.MIN_WALL_MM


def test_pi_hole_pattern_from_drawing(d):
    xs = sorted({round(x, 6) for x, _ in d["holes"]})
    ys = sorted({round(y, 6) for _, y in d["holes"]})
    assert xs[1] - xs[0] == pytest.approx(P["sbc_hole_pitch_w_mm"])
    assert ys[1] - ys[0] == pytest.approx(P["sbc_hole_pitch_l_mm"])
    assert d["sbc_rear_y"] - ys[1] == pytest.approx(P["sbc_hole_inset_mm"])
    assert xs[0] - d["sbc_x0"] == pytest.approx(P["sbc_hole_inset_mm"])


def test_bosses_and_insert_bores(part, d):
    ring = (P["insert_hole_d_mm"] / 2 + P["boss_od_mm"] / 2) / 2
    for x, y in d["holes"]:
        assert rays.first_hit_z(part, x + ring, y) == pytest.approx(d["boss_top_z"], abs=TOL)
        assert rays.first_hit_z(part, x, y) == pytest.approx(d["boss_top_z"] - P["insert_depth_mm"], abs=TOL)
    assert d["pcb_bottom_z"] - P["floor_mm"] > P["sbc_under_h_mm"]


def test_windows_and_gland_open(part, d):
    ox, oy, oz = d["outer"]
    w = P["wall_mm"]
    # Through the camera window the first surface is the far (rear) wall, not the front wall.
    assert rays.hits(part, (d["cam_x"], -oy, d["window_z"]), (0, 1, 0))[0] > oy / 2 + w
    r = P["window_d_mm"] / 2
    assert rays.thickness(part, (d["cam_x"], -oy, d["window_z"] - r - 1.0), (0, 1, 0)) == pytest.approx(w, abs=TOL)
    assert rays.hits(part, (d["gland_x"], oy, d["gland_z"]), (0, -1, 0))[0] > oy / 2 + w
    if d["ir_x"] is None:  # no IR window in this version, so the wall is whole where it would be
        assert rays.thickness(part, (P["window_pitch_mm"] / 2, -oy, d["window_z"]), (0, 1, 0)) == pytest.approx(
            w, abs=TOL)


def test_teardrop_tip_below_inner_top(d):
    tip = d["window_z"] + P["window_d_mm"] / 2 * math.sqrt(2)
    assert tip <= P["floor_mm"] + d["inner"][2] + 1e-9


@pytest.mark.parametrize("printer", ["u1", "sv06"])
def test_bed_fit(part, printer):
    bed = PRINTERS[printer]
    bb = part.bounding_box()
    margin = 5.0
    assert bb.size.X + 2 * margin <= bed["x"] and bb.size.Y + 2 * margin <= bed["y"]
    assert bb.size.Z + margin <= bed["z"]


def test_volume_accepted(part):
    assert part.volume == pytest.approx(ACCEPTED_VOLUME_MM3, rel=0.005)


@pytest.mark.parametrize("change, message", [
    ({"wall_mm": 1.6}, "wall_mm 1.60 under"),
    ({"floor_mm": 1.5}, "floor_mm 1.50 under"),
    ({"corner_r_mm": 12.0}, "corner wall"),
    ({"standoff_h_mm": 1.8, "insert_depth_mm": 1.0}, "underside leads"),
    ({"boss_od_mm": 18.0}, "side margin"),
    ({"boss_od_mm": 5.0}, "sbc boss: boss wall"),
    ({"insert_depth_mm": 7.0}, "sbc boss: bores reach"),
    ({"window_d_mm": 16.0}, "round the"),
    ({"ir_window_flag": 0.5}, "ir_window_flag"),
    ({"hood_flag": 2.0}, "hood_flag"),
    ({"window_d_mm": 40.0}, "camera window teardrop tip"),
    ({"ir_window_flag": 1.0, "ir_window_d_mm": 60.0}, "IR window below the floor"),
    ({"ir_window_flag": 1.0, "window_pitch_mm": 120.0, "clearance_mm": -1.0}, "camera window past the side wall"),
    ({"ir_window_flag": 1.0, "window_pitch_mm": 20.0}, "between the windows"),
    ({"gland_d_mm": 30.0}, "gland teardrop tip"),
    ({"usbc_plug_clear_mm": 4.0, "gland_d_mm": 18.0}, "gland hole past the side wall"),
    ({"hood_flag": 1.0}, "hood roof"),
])
def test_check_rules_fire(change, message):
    with pytest.raises(ValueError, match=message):
        ce.check({**P, **change})


def test_check_missing_key():
    q = dict(P)
    q.pop("lens_d_mm")
    with pytest.raises(ValueError, match="params missing"):
        ce.check(q)
