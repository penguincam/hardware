# Contributing

This repository follows the organization
[contributing guide](https://github.com/penguincam/.github/blob/main/CONTRIBUTING.md).
Fork it as `<repo>-contrib`, run `just fork-setup <your-login>` and
`just hooks-install`, and send pull requests into `dev`.

## Sign-off

Every commit is signed and signed off. One command does both:
`git commit -S -s`.

The `Signed-off-by` line certifies the Developer Certificate of Origin 1.1
(<https://developercertificate.org/>): you wrote the change, or you have the
right to submit it, under the licence that covers the path you changed. The
licences are in `docs/LICENSING.md`. A change to a design or its documentation
is offered under CERN-OHL-W-2.0. A change to tool code is offered under
GPL-3.0-or-later.

## Design changes

- Change dimensions in `params.dhall`, never in the exported STEP or STL.
- Give every new number a source, or tag it UNVERIFIED or DESIGN.
- Run `just ssot-check` and `just test` before you open a pull request, and
  paste the result.
- Do not add a vendor's CAD, datasheet or firmware. List it in
  `third_party/SOURCES.md` with its address and sha256.
- Say in the pull request what you printed or measured, and on which printer.
  Say so plainly when nothing was printed.
