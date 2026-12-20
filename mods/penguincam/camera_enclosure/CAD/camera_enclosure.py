#!/usr/bin/env python3
"""Camera enclosure body: PARAMETRIC PROPOSAL (not printed, not ordered).

Pi build (docs/BOM.md): an open-top ASA body for a Raspberry Pi 5 with the Active
Cooler and an Arducam IMX462 USB3 camera (B0496) with a 12 mm M12 lens. Every dimension comes
from params.dhall (sources and provenance tags there). Layout (camera looks along -Y, front at
-Y, render-part convention; print orientation floor on the bed, min Z = 0):

    -Y  front wall: camera window (and an optional IR window), optional sun hood
        camera bay: cam_depth_overall_mm
        USB-A plug space: usba_plug_clear_mm
        Pi 5 on four M2.5 heat-set insert bosses at the drawing's 58 x 49 hole pattern, its USB
        and Ethernet end facing the camera; USB-C power plug space on the +X side
    +Y  rear wall: PG9 gland hole

Horizontal holes (windows, gland) are tip-up teardrops so the standing walls print without
support. The lid, gasket, window panes, camera bracket, mount and thermal path are open items
(README.md, docs/status.md).

Run it by hand from the repository root (docs/BUILDING.md):

    just py mods/penguincam/camera_enclosure/CAD/camera_enclosure.py \
        --params mods/penguincam/camera_enclosure/params.json --measure
"""

import argparse
import json
import math
import os
import sys
from pathlib import Path

for _root in Path(__file__).absolute().parents:  # hand runs: put the repo root on sys.path
    if (_root / "tools" / "fab" / "__init__.py").is_file():
        if str(_root) not in sys.path:
            sys.path.append(str(_root))
        break

from build123d import Axis, Box, Mesher, Pos, export_step, export_stl, fillet  # noqa: E402

from tools.fab.checks import Checks  # noqa: E402
from tools.fab.features import Feature, apply, pilot_boss, pilot_boss_errors, teardrop_cutter  # noqa: E402

KEYS = (
    "sbc_l_mm", "sbc_w_mm", "sbc_hole_pitch_l_mm", "sbc_hole_pitch_w_mm", "sbc_hole_inset_mm",
    "sbc_hole_d_mm", "sbc_port_overhang_mm", "sbc_pcb_t_mm", "sbc_top_h_mm", "sbc_under_h_mm",
    "cooler_h_mm", "cooler_air_mm", "cam_board_mm", "cam_hole_pitch_mm", "cam_depth_mm",
    "cam_depth_overall_mm", "lens_d_mm", "window_d_mm", "ir_window_flag", "ir_window_d_mm",
    "window_pitch_mm", "usba_plug_clear_mm", "usbc_plug_clear_mm", "wall_mm", "floor_mm",
    "corner_r_mm", "clearance_mm", "hood_flag", "hood_l_mm", "bridge_max_mm", "standoff_h_mm",
    "insert_hole_d_mm", "insert_depth_mm", "boss_od_mm", "gland_d_mm",
)
MIN_WALL_MM = 2.0  # a rule of this design: walls and floor of at least 2.0 mm, in whole extrusion lines
BOSS_MIN_WALL_MM = 1.6  # pilot_boss_errors default: 4 lines of 0.4 round the bore
LENS_MARGIN_MM = 2.0  # least window margin round the lens barrel per side


def dims(p):
    """Derived dimensions (mm) shared by build(), check(), the tests and a later thermal check."""
    c, w = p["clearance_mm"], p["wall_mm"]
    ir = p["ir_window_flag"] >= 0.5
    win_span = p["window_pitch_mm"] + max(p["window_d_mm"], p["ir_window_d_mm"]) if ir else p["window_d_mm"]
    inner_x = max(p["sbc_w_mm"] + p["usbc_plug_clear_mm"], p["cam_board_mm"], win_span) + 2 * c
    bay_y = p["cam_depth_overall_mm"] + p["usba_plug_clear_mm"] + p["sbc_port_overhang_mm"]
    inner_y = c + bay_y + p["sbc_l_mm"] + c
    over_pcb = max(p["sbc_top_h_mm"], p["cooler_h_mm"] + p["cooler_air_mm"])
    stack_h = p["standoff_h_mm"] + p["sbc_pcb_t_mm"] + over_pcb
    inner_z = max(stack_h, p["cam_board_mm"], p["window_d_mm"]) + c
    ox, oy, oz = inner_x + 2 * w, inner_y + 2 * w, inner_z + p["floor_mm"]
    # Pi 5 placement: board against the -X margin, port end toward the camera.
    sbc_x0 = -inner_x / 2 + c
    sbc_port_y = -inner_y / 2 + c + bay_y  # board edge at the port end (housings overhang toward -Y)
    sbc_rear_y = sbc_port_y + p["sbc_l_mm"]
    i = p["sbc_hole_inset_mm"]
    holes = [(sbc_x0 + x, sbc_rear_y - y)
             for x in (i, i + p["sbc_hole_pitch_w_mm"])
             for y in (i, i + p["sbc_hole_pitch_l_mm"])]
    cam_x = -p["window_pitch_mm"] / 2 if ir else 0.0
    return {
        "inner": (inner_x, inner_y, inner_z),
        "outer": (ox, oy, oz),
        "stack_h": stack_h,
        "window_z": p["floor_mm"] + inner_z / 2,
        "cam_x": cam_x,
        "ir_x": p["window_pitch_mm"] / 2 if ir else None,
        "sbc_x0": sbc_x0,
        "sbc_port_y": sbc_port_y,
        "sbc_rear_y": sbc_rear_y,
        "holes": holes,
        "boss_top_z": p["floor_mm"] + p["standoff_h_mm"],
        "pcb_bottom_z": p["floor_mm"] + p["standoff_h_mm"],
        "gland_x": sbc_x0 + p["sbc_w_mm"] + p["usbc_plug_clear_mm"] / 2,  # over the USB-C plug space
        "gland_z": p["floor_mm"] + p["gland_d_mm"],
        "hood_bridge": ox - 2 * w,
        "corner_wall": p["corner_r_mm"] - math.sqrt(2) * (p["corner_r_mm"] - w) if p["corner_r_mm"] > w else w,
    }


def check(p):
    """Raise one ValueError listing every broken rule (tools/fab/checks.py convention)."""
    c = Checks()
    if not c.need(p, *KEYS):
        c.raise_if_any()
    d = dims(p)
    w = p["wall_mm"]
    c.require(w >= MIN_WALL_MM, "wall_mm %.2f under the %.1f mm enclosure wall (MIN_WALL_MM)", w, MIN_WALL_MM)
    c.require(p["floor_mm"] >= MIN_WALL_MM, "floor_mm %.2f under %.1f mm (MIN_WALL_MM)", p["floor_mm"], MIN_WALL_MM)
    c.require(d["corner_wall"] >= MIN_WALL_MM, "corner wall %.2f under %.1f mm: corner_r_mm too large for wall_mm",
              d["corner_wall"], MIN_WALL_MM)
    c.require(p["sbc_under_h_mm"] < p["standoff_h_mm"], "standoff_h_mm %.1f does not clear the Pi underside leads %.1f",
              p["standoff_h_mm"], p["sbc_under_h_mm"])
    c.require(p["boss_od_mm"] / 2 <= p["sbc_hole_inset_mm"] + p["clearance_mm"],
              "boss_od_mm %.1f reaches past the side margin", p["boss_od_mm"])
    c.extend(pilot_boss_errors(p["boss_od_mm"], p["standoff_h_mm"], p["insert_hole_d_mm"], p["insert_depth_mm"],
                               min_wall=BOSS_MIN_WALL_MM), prefix="sbc boss: ")
    c.require(p["window_d_mm"] >= p["lens_d_mm"] + 2 * LENS_MARGIN_MM,
              "window_d_mm %.1f leaves under %.1f mm round the %.1f mm lens", p["window_d_mm"], LENS_MARGIN_MM,
              p["lens_d_mm"])
    c.require(p["ir_window_flag"] in (0.0, 1.0), "ir_window_flag must be 0 or 1")
    c.require(p["hood_flag"] in (0.0, 1.0), "hood_flag must be 0 or 1")
    inner_top = p["floor_mm"] + d["inner"][2]
    for name, r, x in (("camera window", p["window_d_mm"] / 2, d["cam_x"]),) + (
            (("IR window", p["ir_window_d_mm"] / 2, d["ir_x"]),) if d["ir_x"] is not None else ()):
        c.require(d["window_z"] + r * math.sqrt(2) <= inner_top, "%s teardrop tip above the inner top", name)
        c.require(d["window_z"] - r >= p["floor_mm"], "%s below the floor", name)
        c.require(abs(x) + r <= d["inner"][0] / 2, "%s past the side wall", name)
    if d["ir_x"] is not None:
        c.require(p["window_pitch_mm"] >= (p["window_d_mm"] + p["ir_window_d_mm"]) / 2 + w,
                  "window_pitch_mm %.1f leaves under one wall between the windows", p["window_pitch_mm"])
    g = p["gland_d_mm"] / 2
    c.require(d["gland_z"] + g * math.sqrt(2) <= d["outer"][2] - w, "gland teardrop tip within one wall of the rim")
    c.require(abs(d["gland_x"]) + g <= d["inner"][0] / 2, "gland hole past the side wall")
    if p["hood_flag"] >= 0.5:
        c.require(d["hood_bridge"] <= p["bridge_max_mm"],
                  "hood roof is a %.1f mm bridge over bridge_max_mm %.1f: print the hood as its own part",
                  d["hood_bridge"], p["bridge_max_mm"])
    c.raise_if_any()


def build(p):
    check(p)
    d = dims(p)
    ox, oy, oz = d["outer"]
    ix, iy, iz = d["inner"]
    w, fl = p["wall_mm"], p["floor_mm"]
    shell = Pos(0, 0, oz / 2) * Box(ox, oy, oz)
    shell = fillet(shell.edges().filter_by(Axis.Z), radius=p["corner_r_mm"])
    part = shell - Pos(0, 0, fl + iz / 2 + 1.0) * Box(ix, iy, iz + 2.0)
    if p["hood_flag"] >= 0.5:  # three-sided sun hood: roof and two sides, standing on the bed
        hl = p["hood_l_mm"]
        part += Pos(0, -oy / 2 - hl / 2 + 0.01, oz - w / 2) * Box(ox, hl, w)
        for sx in (-1, 1):
            part += Pos(sx * (ox / 2 - w / 2), -oy / 2 - hl / 2 + 0.01, oz / 2) * Box(w, hl, oz)
    boss = pilot_boss(p["boss_od_mm"], p["standoff_h_mm"], p["insert_hole_d_mm"], p["insert_depth_mm"], base_z=fl)
    part = apply(part, *[Feature(Pos(x, y, 0) * boss.add, Pos(x, y, 0) * boss.cut) for x, y in d["holes"]])
    zc = d["window_z"]
    front = -oy / 2 - 1.0
    part -= Pos(d["cam_x"], 0, 0) * teardrop_cutter(p["window_d_mm"] / 2, w + 2.0, y0=front, z=zc)
    if d["ir_x"] is not None:
        part -= Pos(d["ir_x"], 0, 0) * teardrop_cutter(p["ir_window_d_mm"] / 2, w + 2.0, y0=front, z=zc)
    part -= Pos(d["gland_x"], 0, 0) * teardrop_cutter(p["gland_d_mm"] / 2, w + 2.0, y0=oy / 2 - w - 1.0, z=d["gland_z"])
    return Pos(0, 0, -part.bounding_box().min.Z) * part


def export(part, out_dir, slug):
    paths = {
        "step": os.path.join(out_dir, "CAD", slug + ".step"),
        "stl": os.path.join(out_dir, "STLs", slug + ".stl"),
        "3mf": os.path.join(out_dir, "3MF", slug + ".3mf"),
    }
    for path in paths.values():
        os.makedirs(os.path.dirname(path), exist_ok=True)
    export_step(part, paths["step"])
    export_stl(part, paths["stl"], tolerance=0.01, angular_tolerance=0.1)
    mesher = Mesher()
    mesher.add_shape(part, linear_deflection=0.01, angular_deflection=0.1)
    mesher.write(paths["3mf"])
    return paths


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--params", required=True, help="params.json rendered from params.dhall")
    ap.add_argument("--out", default=".")
    ap.add_argument("--slug", default="camera_enclosure")
    ap.add_argument("--measure", action="store_true", help="print bbox and volume, export nothing")
    a = ap.parse_args()
    with open(a.params, encoding="utf-8") as fh:
        p = json.load(fh)
    part = build(p)
    if a.measure:
        bb = part.bounding_box()
        print(json.dumps({"valid": part.is_valid, "solids": len(part.solids()),
                          "bbox_mm": [round(bb.size.X, 2), round(bb.size.Y, 2), round(bb.size.Z, 2)],
                          "volume_mm3": round(part.volume, 1), "dims": dims(p)}, indent=1))
        return
    print(json.dumps(export(part, a.out, a.slug), indent=1))


if __name__ == "__main__":
    main()
