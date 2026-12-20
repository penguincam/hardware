{
  description = "hardware: open hardware for a camera enclosure";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs =
    { nixpkgs, flake-utils, ... }:
    flake-utils.lib.eachDefaultSystem (
      system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        linuxOnly = pkgs.lib.optionals pkgs.stdenv.hostPlatform.isLinux;
        # Shared libraries that Python wheels load on Linux. The Nix Python does not
        # search the system library folders, so the just recipes pass this list to
        # uv as LD_LIBRARY_PATH (uv_py in the justfile). numpy needs libstdc++ and
        # libgcc_s, which the compiler's lib output carries. The CAD kernel also
        # needs zlib, expat, libX11 and libGL.
        wheelLibs = pkgs.lib.makeLibraryPath (
          linuxOnly (
            with pkgs;
            [
              stdenv.cc.cc.lib
              zlib
              expat
              libx11
              libGL
            ]
          )
        );
        default = pkgs.mkShell {
          packages =
            with pkgs;
            [
              # entrypoints + SSOT
              just
              bazelisk
              buildifier
              dhall
              dhall-json
              jq
              yq-go
              # python CAD lane (build123d via uv)
              uv
              python312
              # repo hygiene
              git
              gh
              git-cliff
              gitleaks
              shellcheck
            ]
            ++ linuxOnly [ orca-slicer ];
          WHEEL_LIBRARY_PATH = wheelLibs;
          shellHook = ''
            if [[ $- == *i* ]]; then echo "hardware dev shell: run: just doctor" >&2; fi
          '';
        };
      in
      {
        devShells = {
          inherit default;
        };
      }
    );
}
