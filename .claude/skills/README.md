# .claude/skills/

The TTTR skills live here, one folder each, so Claude Code can run them as slash commands:

- `site-to-design-md/` · Design phase
- `prototype-phase-readiness/` · Design phase
- `plan-generator/` · Plan phase
- `plan-readiness/` · Plan phase
- `plan-sync/` · Build and review phases
- `prototype-summary/` · Review phase

Superpowers is not here: it is a plugin, switched on in `.claude/settings.json`.

They are copied as they are from the TTTR skills on claude.ai. They were written for claude.ai projects, so `CLAUDE.md` tells Claude Code how to apply them in this repo ("Using the TTTR skills in this repo"). To update one, replace its `SKILL.md` with the newer copy; don't edit it here.

If your claude.ai organisation also has these skills switched on for you, Claude Code lists both: the kit's copy as `/plan-generator` and the organisation's as `anthropic-skills:plan-generator`. Use the plain slash name, so the kit's copy runs.
