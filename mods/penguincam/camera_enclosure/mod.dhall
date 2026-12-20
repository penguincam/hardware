-- Mod manifest; renders to .metadata.yml. Hand-edit this, never the YAML.
-- creator is the GitHub organization that publishes the mod, and the name of its folder under mods/.
let T = ../../../ssot/types/package.dhall

in    { title = "Camera enclosure body (proposal)"
      , creator = "penguincam"
      , slug = "camera_enclosure"
      , description =
          "Proposal, not printed: a parametric ASA body for a Raspberry Pi 5 with the Active Cooler and an Arducam IMX462 USB3 camera, sized from the Raspberry Pi 5 mechanical drawing and the Arducam B0496 datasheet. The lid, gasket, camera bracket, hood and thermal check are open."
      , mod_version = 2
      , process = [ T.Process.Fdm ]
      , materials = [ "ASA" ]
      , printers = [ "u1", "sv06" ]
      , issue = None Text
      , cad = [ "CAD/camera_enclosure.py", "CAD/camera_enclosure.step" ]
      , stls = [ "STLs/camera_enclosure.stl" ]
      , threemf = [ "3MF/camera_enclosure.3mf" ]
      , dxf = [] : List Text
      , images = [] : List Text
      , docs = [ "docs/status.md" ]
      }
    : T.Mod
