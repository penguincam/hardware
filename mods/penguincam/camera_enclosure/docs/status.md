# camera_enclosure: status (proposal)

The body is sized from cited parts for the Pi build in `docs/BOM.md`: a Raspberry Pi 5 with the Active Cooler and an Arducam IMX462 USB3 camera (2026-11-10). It replaced an earlier placeholder of 2026-10-30, which was sized from memory. Nothing is printed. No print is planned until a thermal check passes and a fit coupon confirms the unverified interfaces.

## Done

- Pi 5 outline, hole pattern, hole size and port overhang from the mechanical drawing.
- Pi 5 heights scaled from the drawing's side view. They are UNVERIFIED.
- Active Cooler height from its product brief.
- Camera board and hole pattern from the Arducam B0496 datasheet.
- M2.5 heat-set insert bosses sized from `ssot/constants/inserts.dhall` `m2_5`.
- Teardrop windows and a teardrop gland hole.
- A `check()` with 15 rules of its own, each made to fire in `test_camera_enclosure.py`, with the two boss rules it takes from `tools/fab/features.py` for a plain bore.
- STEP, STL and 3MF exported and mesh-checked.

## Open items

| Item | Why open | Next step |
|---|---|---|
| Lid and gasket | not modelled | `gasket_groove` and `gasket_bead` from `tools/fab/features.py` |
| Camera bracket on the 28 x 28 mm holes | bosses in the front wall would run along Y, and this design keeps bosses and inserts along Z | separate bracket printed flat, plus a coupon |
| Window pane and its retention | not modelled | choose the pane material and seat |
| Sun hood | roof is an 84 mm bridge on the body | separate printed part |
| USB plug space | no cable chosen | measure right-angle USB-A 3.0 and USB-C cables |
| 12 mm lens length | not published for Arducam LN065 | caliper it |
| Mount (pole, wall or gate post) | not chosen | mount part and hardware |
| Thermal path and venting | no thermal model yet | model the heat path and test a printed body |
| Strain relief at the gland | not modelled | `strain_saddle` |
| Power lead through the gland | a moulded USB-C plug may be too wide for a PG9 gland | check the plug against the gland, or choose another cable entry |
