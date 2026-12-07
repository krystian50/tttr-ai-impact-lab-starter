# data/

`data/real/` is for real data that must never enter the build. Git ignores it, and the kit's safety hook stops Claude Code from reading or writing it.

Build with the synthetic or anonymised data in `seed/`.
