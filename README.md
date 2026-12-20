# hardware

Open hardware for a camera that its owner runs on their own network, keeping the video local. This repository holds the printed enclosure body for a Raspberry Pi 5 and a USB camera module, its bill of materials and the tools that build and check it. Status: not built yet. The body has not been printed, fitted or tested outdoors. Every dimension in `params.dhall` is tagged VERIFIED, UNVERIFIED or DESIGN, with its source.

## Start

You need git, the GitHub CLI and Nix with flakes. The Nix shell provides `just` and the other tools.

```sh
gh repo fork penguincam/hardware --fork-name hardware-contrib --clone
cd hardware-contrib
nix develop                  # or: direnv allow
just fork-setup <your-login> && just hooks-install
just ssot-render && just test-tools
```

## Tasks

| Task | Command |
|---|---|
| List recipes | `just` |
| Render the Dhall outputs | `just ssot-render` |
| Check freshness, manifests and order packages | `just check` |
| Test the tools without Bazel or a CAD kernel | `just test-tools` |
| Build and test everything | `just test` |
| Export the enclosure for printing | `just export-print mods/penguincam/camera_enclosure u1` |

## Related

- [docs/BUILDING.md](docs/BUILDING.md): how to build the models. [docs/BOM.md](docs/BOM.md): the parts, with no prices.
- [mods/penguincam/camera_enclosure](mods/penguincam/camera_enclosure/README.md): the enclosure body and its open items.
- [docs/OSHWA.md](docs/OSHWA.md): the open hardware certification checklist. [third_party/SOURCES.md](third_party/SOURCES.md): third-party files left out.

## Contributing

Read [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) and the [organization guide](https://github.com/penguincam/.github/blob/main/CONTRIBUTING.md). Sign off every commit with `git commit -S -s`. Pull requests go from your fork into `dev`.

## License

Designs and documentation are CERN-OHL-W-2.0, in `LICENSE-CERN-OHL-W-2.0.txt`. Tool code is GPL-3.0-or-later, in `LICENSE`. `docs/LICENSING.md` lists which paths are which, and `NOTICE` gives the Source Location to mark on products. Copyright (c) 2026 Jess Sullivan.
