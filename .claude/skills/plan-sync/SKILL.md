---
name: "plan-sync"
description: "Compare the published prototype with plan.md and bring the plan up to date — rows that moved between real and mocked, screens added or dropped. Run at the end of a build session and before the demo."
---

# plan-sync

The plan says what the group decided to build. The artifact is what they actually built. Three hours of prompted changes later, those are two different documents — and `prototype-summary` writes the demo one-pager from the plan, for a session nobody from the workshop attends.

This closes that gap. Run it at the end of a build block, before a demo, or any time someone asks whether the plan still describes the prototype.

It records what changed. It is not a review — `plan-readiness` does that, before building.

## 1. Get both

**`plan.md`** from the project (`project_info`, then `project_read`; `project_search` if the name differs).

**The artifact**, read with `Artifact action:"read"` — never `WebFetch`. Find the link in the build notes beside `plan.md`, or via `Artifact action:"list"`. More than one candidate → ask which; a group demoing against the wrong artifact is the failure this whole chain exists to avoid.

Missing either one, stop and say which: no plan → `plan-generator`; no artifact yet → nothing to sync.

Work in the language the plan is written in.

## 2. Compare

Six things, nothing else:

| In the plan | Check in the artifact |
|---|---|
| capability rows | is each one present — and is anything there that has no row? |
| real vs mocked, per row | does the page really do it, or show a labelled mock? |
| **the judgment row** | does it really call the model, or did it end up mocked? |
| screens | every screen in the list reachable; any screen that isn't in the list |
| data source | what the page actually holds — sample, synthetic, anonymised, real |
| constraints | does the page respect them |

Ignore everything cosmetic. Wording, colour, spacing, the order of things on a screen, which sample records appear — none of that touches the plan, and a plan that records it stops being readable.

## 3. Report the differences

A short list. Each line: what the plan says, what the prototype does, and the exact edit you'd make.

> - **Supplier match** — plan says `mocked`; it really calls Claude now. → change column three to `real — Claude call from the page`.
> - **Outbox screen** — built, not in the screens list. → add as screen 4.
> - **Weekly refresh** — in the plan, not built. → mark `not in the prototype`.

Nothing has drifted → say so in one line and stop. That's a good result and it takes ten seconds.

**Then ask once, for the whole list:** *"Want me to put these into `plan.md`?"* They can take all of it, some of it, or none. Don't ask per item, and don't write anything before they answer — it's their document.

## 4. Two things that are not plan edits

**A broken constraint is a build fix, not a plan change.** If the page auto-sends where the plan says suggestion-only, decides where decisions stay human-led, paraphrases a figure that must be quoted, or holds real records when the verdict was *anonymise first* or *synthetic only* — do not quietly rewrite the plan to match. Say it plainly as something to fix in the prototype. Writing it into the plan launders a mistake into a decision, and the one-pager then reports it as intended behaviour.

**A mocked judgment row is a flag, not a line edit.** If the one row that was supposed to genuinely use AI ended up faked, the prototype has no AI in it. Say so first, before the rest of the list, and ask whether to fix the build or change the plan — the group decides, but not by accident.

## 5. Write it back

On yes: edit the rows and the screens list in place, keep each row's blueprint step ID and the four-column format, and add one line under the front matter:

```
_Updated <date> from the build: <n> rows, <n> screens._
```

Then `project_write` and read it back. Declined items stay out of the plan — note them in the build notes beside it so `prototype-summary` doesn't report something the group chose not to record, and raise them again next time rather than arguing now.

Close in two lines: what the plan now says, and anything still to fix in the build.

## Rules

- Read both documents. Never sync against a description of the prototype.
- Structural only: rows, real/mocked, screens, data source, constraints. Never cosmetic.
- Propose the whole list, ask once, write nothing before they answer.
- A broken constraint or a mocked judgment row gets named as a problem, never written into the plan as a decision.
- Edit in place and keep the step IDs; the plan is not a changelog.
- The updated `plan.md` goes back to the project and is read back. Not there, not done.
- Plain words, in the plan's own language.