---
name: "prototype-phase-readiness"
description: "Check that the project holds the four documents a plan needs — the problem statement, the service blueprint as HTML (from service-blueprint-2, MVP framed), data-brief.md, data readiness report — and help add any that are missing. Use before plan-generator."
---

# prototype-phase-readiness

A two-minute check: does this project hold the four documents `plan-generator` needs, and can they actually be read? If something is missing, get it in — don't just report it.

Run it at the start of a session, or whenever someone isn't sure their project is set up.

## 1. Look

`project_info` lists the project's documents and files. `project_search` finds them when they're named something else. Check for all four:

| Document | Recognise it by | Produced by |
|---|---|---|
| **problem statement** | a file in the project's knowledge with "problem" in its name — any format (a CSV exported from Miro, markdown, PDF, doc); says who is affected and what the problem is | the Lab's problem-statement exercise; the group uploads the final version |
| **service blueprint** — an HTML file | an `.html` file among the project's files, usually with "blueprint" in its name; numbered step columns, a Backstage lane, the three lines; after Phase 2 also a **Who does it** row, RACI rows and an MVP frame | `service-blueprint-2` |
| **`data-brief.md`** | ten numbered sections, field dictionary at §5 | `data-brief-builder` |
| **data readiness report** | a rating per dimension and a verdict — use directly / anonymise first / synthetic only | `data-readiness-interview` |

**The blueprint is the HTML page `service-blueprint-2` draws, saved in the project's files.** Look in `project_info` for `.html` files and open them whole. The layout varies (a grid of cells, cards, or a drawing whose text sits in a script's data object), so recognise it by content, not by name. Several versions → check the newest (highest *Version* in the header, then the latest date) and say which. The same version drawn twice (a table and a flow drawing) is one blueprint: report the table.

**The problem statement counts only as a file in the project's knowledge.** File names vary from team to team (`problem statement .csv`, `Problem_statement_<org>.pdf`), so check `project_info` for any file with "problem" in its name, then `project_search` for "problem statement". Any format counts as long as it states the problem. **Take it from nowhere else**: not from Miro, a screenshot, something pasted or attached in this chat, or the project instructions, and never reconstruct it from the application doc or the elevator pitch. Not in the project's files → missing. If the project instructions also carry a version, the file is still required; if the two disagree, say so in one line.

Open each one you find. Present but unreadable counts as missing, and the common cases are worth naming rather than waving through:

- a blueprint with **no MVP frame** (no column with the class `mvp`, no box, label or note saying MVP; a header line like *"MVP framed: columns 2–4"* counts) → not a blocker, but say it first: the MVP hasn't been scoped. Best fixed now in the `service-blueprint-2` conversation ("Scope the MVP", about 10 minutes), then the HTML saved again; otherwise `plan-generator` will ask the group to name the steps
- a blueprint with **no Who does it row** (it may be a *Who:* line under each step heading), or `[to confirm]` in most MVP columns → not a blocker, but say so: `plan-generator` will guess who does those steps
- a blueprint with no Backstage lane, or an unfilled template (`[Phase]`, empty lanes) → there's nothing to turn into capabilities
- a screenshot, PDF, CSV, Miro export, or a blueprint only described in chat → not the blueprint; the group adds the HTML
- a data brief that stops at the summary, or has no field dictionary
- a readiness report with no verdict line
- a problem statement file that is an empty template, only headings, or only a title

## 2. Report

Four lines, plain, no preamble:

> **Problem statement** — ✓ `problem statement .csv`, read
> **Service blueprint** — ✓ `service_blueprint.html`, version 3, 5 steps, MVP framed on steps 2–3, Who does it on both (1 AI + human check, 1 Human), RACI present
> **Data brief** — ✓ `data-brief.md`, all ten sections
> **Readiness report** — ✗ not in the project
> **Synthetic data** (optional) — ✓ `synthetic_data.csv`, 215 rows, data dictionary and README present

Then one sentence: ready to plan, or what's needed first.

**`synthetic_data.csv` is optional** — the output of `synthetic-data-generator`. Look for it among the project's files and report it on a fifth line, marked optional, with its row count and whether its data dictionary and README are there. It never blocks. One case is worth a sentence: verdict *synthetic only* (a readiness report may say *generated data only* — the same thing) and no synthetic data → say the build will run on records invented from the brief, and offer `synthetic-data-generator` now — about 20 minutes — rather than in the build session.

## 3. Fix what's missing

Two cases, and they get different help.

**It exists, but not in the project** — attached to this chat, pasted into the conversation, on disk, or living in an artifact. Save it into the project now with `project_write` and confirm by reading it back:

- the blueprint's HTML **verbatim** as `service_blueprint.html`, exactly as `service-blueprint-2` made it; never redraw, tidy or regenerate it. If it lives in an artifact or another chat and you can't see its source, ask the group to download it as HTML and add it to the project's files themselves
- the brief as `data-brief.md`
- the readiness report as `data-readiness-report.md`
- the synthetic data as `synthetic_data.csv`, with its data dictionary as `data_dictionary.md` and its README as `synthetic-data-README.md` if they came with it

Ask where it is if you can't see it: *"if you've got the blueprint somewhere — attached here, in another chat, a file on your machine — paste or attach it and I'll put it in the project."*

**The problem statement is the exception — never save it yourself.** If it isn't among the project's files, report it as missing like any other document, even if it's on Miro, in this chat or in the instructions. Ask the group to add the final version to the project's files themselves; if they don't have a final version, it comes from the Lab's problem-statement exercise, so send them to a facilitator. Don't copy, transcribe or reconstruct it.

**It doesn't exist yet.** Name the skill that makes it and offer to start it right now: `service-blueprint-2` (the blueprint, its Who does it row and the MVP frame), `data-brief-builder`, `data-readiness-interview`. Each is its own exercise and takes its own time — say roughly how long (scoping the MVP on an existing blueprint about 10 minutes, the readiness interview 20–30, the brief about 15, a blueprint from scratch about 30 plus iteration) so nobody starts one five minutes before a session ends.

**Never fill a gap yourself.** Don't draft a blueprint from what someone told you, don't summarise a missing brief from the conversation, and don't infer a readiness verdict. A plan built on a document nobody wrote is worse than no plan, and it stays wrong for three sessions.

**Never ask to see the data.** These groups hold beneficiary, patient and household records. The brief and the readiness report describe the data precisely so nobody has to paste it. If someone pastes records anyway, don't read them — say the documents are enough.

## 4. Close

All four present and readable → say so in one line and point at the next step: `plan-generator` writes `plan.md` from them.

Something still missing → say exactly what, and what to run to get it. Don't offer to carry on without it.

If someone asks what comes after, the chain is:

> problem statement + service blueprint (HTML) + data brief + readiness report → `plan-generator` → `plan.md` → `plan-readiness` → `prototype-generate` → `prototype-summary`

Each step reads the document the one before it wrote, which is why they all live in the project rather than in a conversation. If `plan.md` already exists, this check has done its job — point them at `plan-readiness` or `prototype-generate` instead of re-running it.