# seed/

Synthetic or anonymised data for your prototype, only if your readiness verdict says you need it.

- Put your dataset here, with edge cases: empty values, very long entries, other languages.
- Add a schema check: a test that fails if the data's shape changes.
- Never put real personal data here. Real data stays outside the repo (`data/real/` is blocked by a hook and ignored by git).
