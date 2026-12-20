# Bill of materials

One camera unit of the Pi build, for the enclosure body in `mods/penguincam/camera_enclosure`. This list carries no prices. Buy from any seller you trust. Nothing on it has been assembled into a working unit yet.

| Item | Part | Qty | Reference | Note |
|---|---|---|---|---|
| Single-board computer | Raspberry Pi 5, 4 GB | 1 | <https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-mechanical-drawing.pdf> | The body is sized from this drawing |
| Power supply | Raspberry Pi 27 W USB-C power supply | 1 | maker's product page | Indoor mains supply |
| Power lead | Outdoor USB-C lead, right-angle, 3 m | 1 | none read | Runs through the PG9 gland, whose seal takes a 4 to 8 mm cable (`ssot/constants/pg_glands.dhall`). A moulded USB-C plug may be too wide to pass through the gland: check the plug before you buy the lead (UNVERIFIED). A long USB-C run drops voltage: measure it at the board (UNVERIFIED) |
| Cooling | Raspberry Pi Active Cooler | 1 | <https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-product-brief.pdf> | 13.70 mm tall, page 5 |
| Storage | High-endurance microSD card, 64 GB | 1 | none | Rated for continuous writes |
| Camera | Arducam IMX462 USB3 camera module, manual focus (B0496) | 1 | <https://cdn.arducam.com/downloads/datasheet/B0496_IMX462_USB3.0_Camera_Module_Datasheet.pdf> | The body is sized from section 4 |
| Lens | 12 mm M12 lens, F2.0, 1/2.5 in format (Arducam LN065) | 1 | maker's product page | Length not published: caliper it |
| Cable | USB 3.0 cable, right-angle USB-A to USB-C, 0.3 m | 1 | none read | Camera to board inside the body. Plug space is `usba_plug_clear_mm` in `params.dhall` |
| Inserts and screws | M2.5 heat-set inserts, standard length, and M2.5 x 6 screws | 4 each | `ssot/constants/inserts.dhall`, `m2_5` | Board floor bosses |
| Cable gland | PG9 cable gland, nylon, IP68 | 1 | `ssot/constants/pg_glands.dhall` | 16.0 mm panel hole |
| Window | 30 mm polycarbonate or acrylic disc, with sealant | 1 | none | The seat is not modelled yet |
| Seal | Lid gasket, printed in TPU, and a silica gel desiccant pack | 1 | none | The gasket is printed once the lid exists |
| Mount | Wall or pole bracket with a 1/4-20 thread, and two stainless hose clamps | 1 | none | The mount is not chosen yet |
| Printed body | `camera_enclosure` in ASA | 1 | `mods/penguincam/camera_enclosure` | About 114 g solid by the model (ASA density UNVERIFIED), plus about 50 g for a lid not yet drawn. Slice it for the real figure |

Left out: the server that records the video, network gear, the mounting pole, tax and shipping.

Parts marked "none read" were chosen by function. No datasheet was checked for them.

The camera module, lens, board, cooler and supply are third-party products. Their designs and firmware are not open hardware and are not covered by this repository's licences.
