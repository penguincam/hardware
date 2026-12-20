# Licensing

This repository carries two licences. Each path falls under exactly one, apart from the two licence texts, which keep their own terms. A file under `mods/` is a design file, even when it is a build file or a test.

| Licence | Text | Covers |
|---|---|---|
| CERN-OHL-W-2.0 | `LICENSE-CERN-OHL-W-2.0.txt` | Designs and documentation: everything under `mods/` (each mod's `BUILD.bazel` and test included), `ssot/constants/`, `ssot/materials/`, `docs/` and `third_party/`, `README.md`, `NOTICE`, and the files rendered from them (`ssot/generated/`, each mod's `.metadata.yml`, `params.json` and `params.csv`, and its STEP, STL, 3MF and DXF exports) |
| GPL-3.0-or-later | `LICENSE` | Tool code: everything else, including `tools/`, `ssot/types/`, `ssot/render/`, `.githooks/`, `.github/`, `tests/`, `just/`, `justfile`, the Bazel files outside `mods/` and `flake.nix` |

Copyright (c) 2026 Jess Sullivan.

The tool code comes from the penguincam hardware template, which licenses it under GPL-3.0-or-later. It keeps that licence. The designs and documentation are offered under CERN-OHL-W-2.0 by the copyright holder named above.

## What CERN-OHL-W-2.0 asks of you

CERN-OHL-W-2.0 is a weakly reciprocal hardware licence. In short, and the licence text governs:

- You may use, study, modify, make and distribute the design and products made from it.
- If you distribute a modified design, or a product made from it, you make the source of the covered parts available under the same licence.
- Material that is combined with the design only through a documented interface described in the design, and is not derived from it, is External Material (section 1.8). It may stay under its own terms.
- Keep the notices in `NOTICE`, and mark the date and nature of your changes in the files you change (section 3.3).
- Mark each product with the Source Location, as `NOTICE` asks (section 4.1).

Source Location for this repository: <https://github.com/penguincam/hardware>

## Third-party files

This repository ships no third-party design files. `third_party/SOURCES.md` lists the drawings and datasheets the design was sized from, with their download addresses and sha256, and the slicer profiles the slice checks need. A third-party file is added only when its licence allows redistribution, with a row in `third_party/README.md`.

Third-party products named in `docs/BOM.md`, such as the board, camera module, lens and power supply, are not open hardware. Their designs and firmware are not covered by these licences.
