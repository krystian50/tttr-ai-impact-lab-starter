# docs/

Empty in the kit. Everything here is your team's own.

| File | What it is | Comes from | When |
|---|---|---|---|
| Problem statement (any file with "problem" in its name) | The problem, and for whom | Your Claude project | Copy in · Design phase |
| `service_blueprint.html` | How the service runs, MVP framed | service-blueprint-2, in your Claude project | Copy in · Design phase |
| `data-brief.md` | Your data, described | Your Claude project | Copy in · Design phase |
| `data-readiness-report.md` | The verdict on your data | Your Claude project | Copy in · Design phase |
| `plan.md` | The plan: the blueprint's lanes turned into rows | `/plan-generator`, from the four above | Made · Plan phase |
| Design doc | Prototype architecture: how it works | Superpowers brainstorming | Made · Plan phase |
| `prototype-summary.md` | The one-pager | `/prototype-summary` | Made · Review phase |

`DESIGN.md` (the visual design) is not in here: `/site-to-design-md` saves it at the top of the repo and links it from `CLAUDE.md`, so Claude Code loads it every session.

If your readiness verdict says synthetic data, `synthetic_data.csv` (with its data dictionary) can go here or in `seed/`.

`plan.md` is not the blueprint. It is made from it, in the plan phase.

Download the four input files from your Claude project and copy them in here once, in the design phase.

**Getting the blueprint out cleanly:** open the blueprint artifact in claude.ai and use its own download as HTML. Don't use the browser's "Save page as": that saves the claude.ai page around the blueprint, with the real blueprint hidden in a `_files` folder. The exact file names don't matter; Claude finds the documents by their content. Then run `/prototype-phase-readiness` to check nothing is missing.
