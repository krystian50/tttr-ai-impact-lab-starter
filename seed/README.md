# seed/

Synthetic or anonymised data for your prototype, only if your readiness verdict says you need it.

**Where synthetic data comes from:**
- **Before the design phase**, in your Claude project: `synthetic-data-generator` (about 20 minutes). Download `synthetic_data.csv`, its data dictionary and README, and put them here.
- **Or in the build phase**, in Claude Code: ask *"Create synthetic data in seed/ as described in docs/data-brief.md section 8, with the known quality issues from section 6."* It follows the brief, so nothing real is needed.

`/prototype-phase-readiness` may offer `synthetic-data-generator`: that's the claude.ai skill, not part of this kit.

- Put your dataset here, with edge cases: empty values, very long entries, other languages.
- Add a schema check: a test that fails if the data's shape changes.
- Never put real personal data here. Real data stays outside the repo (`data/real/` is blocked by a hook and ignored by git).
