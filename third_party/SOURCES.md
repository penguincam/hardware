# Sources of files not in this repository

This repository holds only files its copyright holder can license. Files from other makers were left out. This table lists them and where to get them.

| File | Where to get it | Why it is not here |
|---|---|---|
| OrcaSlicer printer, process and filament profiles for the Snapmaker U1 and the Sovol SV06 | Export them from OrcaSlicer, whose release ships the vendor presets | They derive from OrcaSlicer's vendor presets, which carry OrcaSlicer's licence. See `slicer_profiles/README.md` |
| Raspberry Pi 5 mechanical drawing | <https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-mechanical-drawing.pdf>, sha256 `5dd680d6c1f5e7aa9c7b020695e315d04aac862df82ff01d4e9041cd0668d7f2` as read on 2026-11-10 | Third-party document. `params.dhall` cites it |
| Raspberry Pi Active Cooler product brief | <https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-product-brief.pdf>, sha256 `8cfa494afdfba991a338ae2710a1438405a0752d61c5d0930b02a8f88dd2eed3` | Third-party document |
| Arducam B0496 camera datasheet | <https://cdn.arducam.com/downloads/datasheet/B0496_IMX462_USB3.0_Camera_Module_Datasheet.pdf>, sha256 `9c7c6948a4a348491e735061e1fd96821d6280a23fb87a78d9536304dbae9841` | Third-party document |

Check a download against its sha256 with `sha256sum FILE`. A maker may replace a file at the same address, so a different hash means the drawing may have changed: compare the dimensions in `params.dhall` before you print.

Raspberry Pi is a trademark of Raspberry Pi Ltd. Arducam is a trademark of its owner. Their use here names the parts and implies no endorsement.
