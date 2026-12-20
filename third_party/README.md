# third_party

Files from outside this repository. This repository ships none. `SOURCES.md` lists the drawings and datasheets the design was sized from and the slicer profiles the slice checks need, and where to get them.

A repository adds a file here only when its licence allows redistribution, with a README row that records where it came from, a sha256 and that licence. A file whose terms are unknown, such as a vendor's CAD download with no stated licence, stays out: keep a fetch step with its URL and sha256 instead.

| Path | What | Licence |
|---|---|---|
| `slicer_profiles/` | OrcaSlicer printer, process and filament profiles for the slice checks | supplied by each repository, see its README |
| `SOURCES.md` | Third-party drawings and datasheets the design cites, with download addresses and sha256 | not redistributed here |
