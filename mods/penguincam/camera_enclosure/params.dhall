-- Parameters for camera_enclosure (PROPOSAL: not printed, not ordered).
-- Units are in the name: _mm for millimetres and _flag for 0 or 1. tools/ssot/lib.sh lists the other suffixes.
-- Rendered: dhall-to-json --file params.dhall > params.json (build123d, OpenSCAD -D)
--           ssot_params_csv in tools/ssot/lib.sh, run by just ssot-render: params.json > params.csv (Fusion userParameters)
-- Sized for the Pi build in docs/BOM.md: a Raspberry Pi 5
-- with the Active Cooler, lying on four floor bosses, and the Arducam IMX462 USB3 camera (B0496)
-- with a 12 mm M12 lens behind the front window, joined by a USB3 cable. Layout along Y (camera
-- looks along -Y): front wall, camera bay, USB-A plug space, the Pi with its USB and Ethernet end
-- facing the camera, rear wall with the PG9 gland. The Pi's USB-C power plug sits on the +X side.
--
-- Sources read 2026-11-10 (sha256 of the files as read):
--   [PI5]  Raspberry Pi 5 mechanical drawing, 1 page, "all dimensions approximate":
--          https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-mechanical-drawing.pdf
--          sha256 5dd680d6c1f5e7aa9c7b020695e315d04aac862df82ff01d4e9041cd0668d7f2
--   [AC]   Raspberry Pi Active Cooler product brief, page 5 (physical specification):
--          https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-product-brief.pdf
--          sha256 8cfa494afdfba991a338ae2710a1438405a0752d61c5d0930b02a8f88dd2eed3
--   [B0496] Arducam B0496 IMX462 USB3.0 camera datasheet V1.0, section 4 dimension diagrams:
--          https://cdn.arducam.com/downloads/datasheet/B0496_IMX462_USB3.0_Camera_Module_Datasheet.pdf
--          sha256 9c7c6948a4a348491e735061e1fd96821d6280a23fb87a78d9536304dbae9841
--
-- VERIFIED: Pi 5 board outline 85 x 56 mm, read from the dimensions on [PI5]; caliper your board to confirm the approximate drawing.
{ sbc_l_mm = 85.0
, sbc_w_mm = 56.0
-- VERIFIED: Pi 5 mounting holes on a 58 x 49 mm pattern, 3.5 mm in from the edges, hole 2.7 mm, read from [PI5]; confirm with a fit coupon of the bosses.
, sbc_hole_pitch_l_mm = 58.0
, sbc_hole_pitch_w_mm = 49.0
, sbc_hole_inset_mm = 3.5
, sbc_hole_d_mm = 2.7
-- VERIFIED: USB and Ethernet housings overhang the board end by 3 mm, read from [PI5]; confirm with calipers.
, sbc_port_overhang_mm = 3.0
-- UNVERIFIED: PCB 1.5 mm thick, tallest housing 16.5 mm above the PCB (USB stack and latch tab),
-- through-hole leads 2.0 mm below it. [PI5] states no heights: these are scaled from its side
-- view at the stated 1:1 A4 scale (rendered at 400 dpi; the 85 mm plus 3 mm overhang checked at
-- 87.9 mm). Caliper the board to confirm.
, sbc_pcb_t_mm = 1.5
, sbc_top_h_mm = 16.5
, sbc_under_h_mm = 2.0
-- VERIFIED: Active Cooler height 13.70 mm, read from [AC] page 5; the page does not say whether it counts from the PCB top, so confirm with calipers.
, cooler_h_mm = 13.7
-- DESIGN: air gap over the cooler fan intake (proposal; a thermal check is still open).
, cooler_air_mm = 10.0
-- VERIFIED: camera board 34 x 34 mm with corner holes on a 28 x 28 mm pattern, read from [B0496]; confirm with a coupon of the camera bracket.
, cam_board_mm = 34.0
, cam_hole_pitch_mm = 28.0
-- UNVERIFIED: depth 33.90 mm from the lens front to the rear board and 43.10 mm overall, read from
-- [B0496] side view with the stock 3.9 mm lens; the 12 mm M12 lens (Arducam LN065) length is not
-- published, so caliper the camera with the 12 mm lens fitted.
, cam_depth_mm = 33.9
, cam_depth_overall_mm = 43.1
-- UNVERIFIED: lens barrel 14 mm across, read from the [B0496] front view callout (its leader also crosses a corner hole, so the callout is ambiguous); caliper the 12 mm lens.
, lens_d_mm = 14.0
-- DESIGN: front window (lens barrel plus a 5 mm margin each side for the field-of-view cone and a pane seat), checked against lens_d_mm in check().
, window_d_mm = 24.0
-- DESIGN: IR window off in this version (the B0496 has an integral IR-cut filter, so docs/BOM.md lists no separate 850 nm illuminator); 1 adds it at window_pitch_mm.
, ir_window_flag = 0.0
, ir_window_d_mm = 25.0
, window_pitch_mm = 45.0
-- UNVERIFIED: plug space (USB-A 3.0 plug and bend between the camera and the Pi, USB-C power plug beside the Pi; right-angle plugs assumed). No plug drawing read; measure the chosen cables.
, usba_plug_clear_mm = 35.0
, usbc_plug_clear_mm = 20.0
-- DESIGN: shell. 3.0 mm walls are 6 lines of a 0.5 mm line or 7 of 0.42. check() asks for walls and a floor of at least 2.0 mm (MIN_WALL_MM, a rule of this design); thermal check open.
, wall_mm = 3.0
, floor_mm = 3.0
, corner_r_mm = 4.0
-- DESIGN: internal margin per side (the ASA fit clearance is 0.2 to 0.3 mm per side for fits; this is a free-space margin, not a fit).
, clearance_mm = 4.0
-- DESIGN: sun hood off the body (0). On the body its roof would bridge the full outer width, about 84 mm, over bridge_max_mm. That 40 mm limit is a rule of this design, with no bridge test behind it. The hood becomes its own printed part (open item). check() refuses hood_flag = 1 while the bridge exceeds bridge_max_mm.
, hood_flag = 0.0
, hood_l_mm = 40.0
, bridge_max_mm = 40.0
-- DESIGN: SBC floor bosses for M2.5 heat-set inserts: boss height (the Pi's 2.0 mm underside leads clear it), and the insert hole, depth and boss OD from ssot/constants/inserts.dhall m2_5 (CNC Kitchen standard: hole 4.0, depth 5.0, boss 7.2; coupon before the part).
, standoff_h_mm = 6.0
, insert_hole_d_mm = 4.0
, insert_depth_mm = 5.0
, boss_od_mm = 7.2
-- UNVERIFIED: PG9 panel hole 16.0 mm, which is 0.5 mm over the 15.5 mm catalogue hole in
-- ssot/constants/pg_glands.dhall (pg9). No fit record is in this repository. Print a PG9 coupon
-- and fit your gland before you print the part.
, gland_d_mm = 16.0
}
