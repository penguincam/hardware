# Building the models

The part sources are Python files that use build123d. Dhall files hold every dimension. A Nix devShell pins the tools.

## Tools

| Tool | Used for |
|---|---|
| Nix with flakes | the devShell: dhall, dhall-json, just, bazelisk, uv, jq and yq |
| Bazel, through bazelisk | building STEP, STL and 3MF, and running the part tests |
| uv and Python 3.12 | the tool tests that need no CAD kernel, and hand runs of a part with `just py` |
| OrcaSlicer, optional | slice checks, once a profile is in `third_party/slicer_profiles/` |

## Steps

```sh
nix develop                       # or: direnv allow
just doctor                       # checks the tools and the git hooks
just ssot-render                  # Dhall to params.json, params.csv, .metadata.yml and ssot/generated/
just ssot-check                   # fails when a generated file is stale
just test-tools                   # tool tests, no CAD kernel
just export-print mods/penguincam/camera_enclosure u1
just test                         # every Bazel test, the geometry tests included
```

`just export-print` builds the part with Bazel, copies the STEP, STL and 3MF into the mod's `CAD/`, `STLs/` and `3MF/`, and checks each mesh against the printer's bed. The STEP, STL and 3MF are committed, so you can print or import them without building.

To measure the part without Bazel, run this from the repository root. It prints the bounding box and the volume and writes no file:

```sh
just py mods/penguincam/camera_enclosure/CAD/camera_enclosure.py --params mods/penguincam/camera_enclosure/params.json --measure
```

## Shared libraries on Linux

Beside the C library, the Python wheels load six shared libraries that they do not carry: `libstdc++.so.6`, `libgcc_s.so.1`, `libz.so.1`, `libexpat.so.1`, `libX11.so.6` and `libGL.so.1`. numpy needs the first two. The CAD kernel needs all six.

- The `just` recipes that run Python through uv get them from the devShell, which lists their folders in `WHEEL_LIBRARY_PATH` (`flake.nix`).
- Bazel runs the CAD kernel with its own Python, which loads them from the system. A desktop has them. A bare server may lack `libGL.so.1` and `libX11.so.6`: install them before `just test`.

## Change a dimension

1. Edit `mods/penguincam/camera_enclosure/params.dhall`. Keep its tag: VERIFIED, UNVERIFIED or DESIGN, with a source.
2. Run `just ssot-render`, then `just export-print mods/penguincam/camera_enclosure u1`.
3. Run `just test`. The geometry test pins the accepted volume. When you change the design on purpose, update `ACCEPTED_VOLUME_MM3` in `test_camera_enclosure.py` and say why in the commit.
4. Print a fit coupon cut from the part (`tools/fab/coupon.py`) before you print the whole body.

## Without Nix

Install dhall 1.42, dhall-json, just, jq, yq, uv, bazelisk and Python 3.12, then run the same `just` recipes. On Linux the six shared libraries above must be on the system.
