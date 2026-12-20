# Camera enclosure body (proposal)

The printed body for the Pi build in `docs/BOM.md`: a Raspberry Pi 5 and a USB camera module. It is a proposal: it has not been printed, fitted or tested outdoors.

- Process: FDM
- Material: ASA, for outdoor UV. Glass-filled ASA warps less on an open-frame printer and needs a hardened nozzle.
- Printers it is checked against: Snapmaker U1 (`u1`) and Sovol SV06 (`sv06`), from `ssot/constants/printers.dhall`

## What it holds

| Part | Source of its size | Status |
|---|---|---|
| Raspberry Pi 5 board, 85 x 56 mm, holes on a 58 x 49 mm pattern 3.5 mm in, hole 2.7 mm, ports 3 mm past the edge | Raspberry Pi 5 mechanical drawing, https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-mechanical-drawing.pdf | read from the drawing, which calls itself approximate |
| Pi 5 heights: PCB 1.5 mm, 16.5 mm above it, 2.0 mm of leads below | the same drawing's side view, scaled at its stated 1:1 | UNVERIFIED: caliper the board |
| Active Cooler, 13.70 mm tall | https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-product-brief.pdf page 5 | read; datum not stated |
| Arducam IMX462 USB3 camera (B0496), 34 x 34 mm board, holes on 28 x 28 mm, 33.9 mm deep (43.1 mm overall) | https://cdn.arducam.com/downloads/datasheet/B0496_IMX462_USB3.0_Camera_Module_Datasheet.pdf section 4 | board read; depth and lens with the stock 3.9 mm lens, UNVERIFIED for the 12 mm lens |
| USB-A and USB-C plug space | no drawing read | UNVERIFIED: measure the chosen cables |

`params.dhall` tags every field VERIFIED, UNVERIFIED or DESIGN, with its source.

## Layout

The camera looks along -Y. From front to back, the body holds:

1. the front wall with a 24 mm camera window, printed as a tip-up teardrop;
2. the camera bay;
3. the USB-A plug space;
4. the Pi 5 on four M2.5 heat-set insert bosses, with its USB and Ethernet end facing the camera;
5. the rear wall, with a PG9 gland hole over the USB-C plug space on the +X side.

The IR window and the sun hood are off in this version (`ir_window_flag`, `hood_flag`). The B0496 has an integral IR-cut filter. On the body, the hood roof would be an 84 mm bridge, which is over the 40 mm bridge limit in `params.dhall`, so the hood becomes its own part. That limit is a rule of this design, with no bridge test behind it.

Measured by `cad_part` and `just export-print` on 2026-11-10, before this repository was published: a valid single solid, bounding box 90.0 x 180.1 x 41.0 mm, volume 106910.253 mm3, solid mass 114.394 g in ASA (100 percent infill upper bound). A ray measurement gave a minimum wall of 1.6 mm, at the boss round the 4.0 mm insert bore, which is the boss rule. Shell walls are 3.0 mm and the corner wall is 2.59 mm. `mesh_check.py` passes for STL and 3MF on the U1 and the SV06.

## Files

| Dir | Contents |
|---|---|
| `CAD/` | `camera_enclosure.py` (build123d source) and `camera_enclosure.step` |
| `STLs/` | `camera_enclosure.stl`, binary, print orientation (floor on the bed) |
| `3MF/` | `camera_enclosure.3mf` |
| `docs/` | `status.md`: status and open items |

## Print settings (proposal, not sliced)

Use the Voron default unless noted: 4 walls, 5 top and bottom layers, 40 percent infill, no supports (https://docs.vorondesign.com/sourcing.html). Print floor down. The bosses and inserts run along Z. The window and gland holes are teardrops. Slice it and check the grams and hours before you print.

## Load cases and Z check

This is a light-duty body: the board and camera weigh tens of grams, and the bosses take the insert install heat and the screw preload. No load crosses the layers except a pull on the cable at the gland. The strain relief is an open item, so no Z check has been run yet.

## Verification

- `bazel test //mods/penguincam/camera_enclosure:all` (through `just test`) runs the STL drift, bed fit, metadata and geometry tests. The geometry test checks validity, the bbox, walls and bosses by ray, the windows, bed fit and the accepted volume. It also breaks each of the 15 rules in `check()` in turn, with the two boss rules that `check()` takes from `tools/fab/features.py` for a plain bore.
- Print fit coupons before the full part: the Pi boss pattern, the camera bracket holes and the PG9 hole, cut from the part with `tools/fab/coupon.py`. None has been printed yet.
