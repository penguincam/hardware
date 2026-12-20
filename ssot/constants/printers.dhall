-- Printers a repo prints on. Units: mm. Build volume is the printable volume.
-- The two example rows show the shape and drive the tool tests. The u1 and sv06 rows are the
-- printers the camera enclosure is sized for: its bed fit test reads them.
-- Laser and sheet cutting is not here: see ./laser_vendors.dhall.
let Printer =
      { slug : Text
      , model : Text
      , x : Double
      , y : Double
      , z : Double
      , toolheads : Natural
      , nozzle : Double
      , profiles : Text
      , source : Text
      }

in  { schema = "Printer"
    , example_large =
          { slug = "example_large"
          , model = "Example large-bed printer, 4 toolheads"
          , x = 270.0
          , y = 270.0
          , z = 270.0
          , toolheads = 4
          , nozzle = 0.4
          , profiles = "third_party/slicer_profiles/example_large"
          , source = "EXAMPLE values: replace with your printer's printable volume"
          }
        : Printer
    , example_small =
          { slug = "example_small"
          , model = "Example small-bed printer, 1 toolhead"
          , x = 220.0
          , y = 220.0
          , z = 250.0
          , toolheads = 1
          , nozzle = 0.4
          , profiles = "third_party/slicer_profiles/example_small"
          , source = "EXAMPLE values: replace with your printer's printable volume"
          }
        : Printer
    , u1 =
          { slug = "u1"
          , model = "Snapmaker U1, 4-toolhead toolchanger, CoreXY"
          , x = 270.0
          , y = 270.0
          , z = 270.0
          , toolheads = 4
          , nozzle = 0.4
          , profiles = "third_party/slicer_profiles/u1"
          , source = "270 x 270 x 270 per https://3dpros.com/printers/snapmaker-u1 and https://www.3djake.com/snapmaker/u1"
          }
        : Printer
    , sv06 =
          { slug = "sv06"
          , model = "Sovol SV06, Klipper firmware"
          , x = 220.0
          , y = 220.0
          , z = 250.0
          , toolheads = 1
          , nozzle = 0.4
          , profiles = "third_party/slicer_profiles/sv06"
          , source = "220 x 220 x 250 per https://simplyprint.io/compatibility/sovol-sv06 and https://www.tomshardware.com/reviews/sovol-sv06-review"
          }
        : Printer
    }
