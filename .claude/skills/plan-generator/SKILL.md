---
name: "plan-generator"
description: "Generate plan.md for an AI Impact Lab group from their MVP service blueprint (mvp_service_blueprint.csv), data brief and readiness report — the capability / technology / prototype / real table that prototype-generate builds from."
---

# plan-generator

## Start here — show this first

The moment this skill is invoked, before asking anything else, display the card below exactly as written, then begin at **Step 0**.

> ### Exercise · Generate your plan
> **About 50 minutes, in your own room.**
>
> **The plan is a guess you commit to, then correct. The review corrects it — you don't have to get it right first time.**
>
> 1. Three documents have to be in your project: your **MVP service blueprint** (`mvp_service_blueprint.csv`), your **`data-brief.md`**, and your **data readiness report**. If one is missing I'll send you back to make it — the plan is only as good as they are.
> 2. I'll read all three first, and only ask what they don't already tell me.
> 3. I'll turn your blueprint into a table of capabilities — one row per backstage step, four columns. Where you marked a cell *Done by AI* or *Done by human*, I follow your call; everywhere else I take a first guess at the technology myself.
> 4. I save the result as `plan.md` in your project.
>
> **Done when:** `plan.md` is in your project and every row has something in all four columns.
>

Do not summarise the card, shorten it, or replace it with your own wording. After showing it, wait for the user's answer before continuing.

This produces `plan.md` — the document the rest of the workshop runs on. A group runs it once, in session 2, after they've framed their MVP and captured it with `blueprint-mvp-capture`. `plan-readiness` challenges it, `prototype-generate` builds from it, and `prototype-summary` writes the session-4 one-pager out of it.

The people running it are non-technical, in groups of 1–3, with roughly one mentor per three groups. Nothing in the conversation should need a technical mentor to unblock it.

**Write `plan.md` in the language the data brief is written in.** Groups work in Spanish, French and English; a plan in a language half the team reads slowly is a plan nobody revisits.

## Step 0 — all three documents, in the project

This skill has three required inputs, each the output of an earlier exercise. Check the project before anything else: `project_info` lists its documents and files, `project_search` finds them when the names differ.

| Required | Recognise it by | Produced by |
|---|---|---|
| the **MVP service blueprint** — always `mvp_service_blueprint.csv` | that exact file name (it may sit under `claude/`); a `Lane` column, step columns, `--- Line of … ---` separators; cells may end with `Done by AI` / `Done by human` | `service-blueprint`, then `blueprint-mvp-capture` |
| **`data-brief.md`** | ten numbered sections, field dictionary at §5 | `data-brief-builder` |
| the **Data Readiness Report** | a rating per dimension, and a verdict: use directly / anonymise first / synthetic only | `data-readiness-interview` |

**The blueprint is always `mvp_service_blueprint.csv`.** Look for that file name first. A full blueprint from `service-blueprint` is not a substitute — if it's the only one there, the MVP blueprint counts as missing. If both are in the project, rows, screens and step IDs come **only** from `mvp_service_blueprint.csv`; you may read the full blueprint's trailing sections (design principles, constraints) for context, and say so in one line.

**If any of the three is missing, stop there.** Name what's missing, name the skill that makes it, and send them back:

> I need three documents in your project before I can write a plan, and <what's missing> isn't there yet:
> — **`mvp_service_blueprint.csv`** → run `blueprint-mvp-capture` with a screenshot of the part of your blueprint you framed for the MVP (no blueprint at all yet → `service-blueprint` first)
> — **`data-brief.md`** → run `data-brief-builder`
> — **data readiness report** → run `data-readiness-interview`
>
> Save it into your project, then come back to me.

Do not offer to carry on with two out of three, do not reconstruct a missing document from the conversation, and do not accept a spoken summary in place of one. The plan is what three sessions and the final handover run on; built on a blueprint nobody wrote, it is worse than no plan. While they're missing, the one useful thing you can do is explain what each of those skills will ask them for.

**Found, but not in the project** — attached to this chat, pasted into the conversation, sitting on disk, or living in an artifact → **save it into the project first**, then carry on. Use `project_write`: the MVP blueprint as `mvp_service_blueprint.csv` (only a genuine `blueprint-mvp-capture` output — never rename a full blueprint), the brief as `data-brief.md`, the readiness report as `data-readiness-report.md`. Say in one line what you saved. A document that exists only in a conversation is gone by session 3, which is the entire reason this step exists.

**Never ask to see the data itself.** These groups hold beneficiary, patient and household records. The brief exists so nobody has to paste them. If someone pastes real records anyway, don't use them — say the brief is enough and carry on.

### Reading a service blueprint

A service blueprint is a standard artefact: a `Lane` column, one column per step of the journey, and lanes separated by the three lines.

| Lane | In this plan |
|---|---|
| Customer Actions *(above the line of interaction)* | **screens** — what the user sees and does |
| Frontstage Actions *(above the line of visibility)* | **screens** — what the interface shows back |
| Backstage Actions *(above the line of internal interaction)* | **capability rows** |
| Support Processes | the systems behind a row — Technology and **For real** |

Match lanes by their role in that structure, not by exact spelling: files carry extra lanes (Physical Evidence, Time, Emotions), renamed lanes, and anywhere from four to a dozen step columns.

**The step columns are labelled, and the labels matter.** Real blueprints use `0. Source settings`, `A1. Add opportunity + first enrichment`, `D1. Org-specific match (after A1/A2 and on filter change)` — an ID, a name, and sometimes a trigger condition in brackets. **Carry the step ID into every capability row** (`A1 · Classify the input as a funder or a specific call`) so the plan and the blueprint stay traceable to each other all the way to the handover. The bracketed conditions say when a step runs — keep them; they decide what the prototype has to trigger.

**Backstage cells are dense.** One cell routinely holds six or eight actions separated by semicolons: *"Classifies input; finds missing sources; subscribes to newsletter if enabled; scrapes site/social/newsletter; splits into one row per opportunity; fills objective fields only; flags all as AI-generated."* Split on semicolons first, then on commas and "and then". Skip `n/a` cells.

**Then check the count.** A mechanical split of a ten-step blueprint can produce thirty rows, which no group can build in two sessions and nobody will read. **Keep the table to about a dozen rows.** Over that, collapse to one row per blueprint step, with the sub-actions summarised in the Capability cell, and say in one line that you did. Losing granularity is fine; losing the shape of the service is not.

**Read every trailing section, whatever it's called.** Files carry *Moments of truth*, *Redundancies*, *Opportunities*, *Design principles*, and others:

- **Moments of truth** — where the prototype has to feel good. Note it and mark the row.
- **Design principles / rules** — these are **constraints, and they are load-bearing**. *"Facts are reviewed before being trusted; judgments are labelled as AI opinion and not reviewed"* is the human-check answer, already written. *"Stays suggestion-only, never auto-contact"* and *"out of scope (Prototype 2)"* are the out-of-scope answer. Read this section before asking the group anything.
- **Opportunities / Redundancies** — ideas and observations, never rows on their own. Park what the group wants under *Added after the blueprint*.

**`Done by AI` / `Done by human` — the group's own call.** `blueprint-mvp-capture` appends one of these to the end of a cell when the group marked it with a robot or a person. Before splitting or quoting a cell, strip the label off the end — it isn't part of the action's wording — and keep it as that cell's marker.

- **Backstage cell `Done by AI`** → the group has decided a model does this. The Technology column starts from an AI option (a Claude call, retrieval, a connector, an agent loop — pick the fitting one) and says `group: AI`. If the step is plainly a rule (arithmetic, a date comparison, a sort, a lookup), keep the group's call but name the simpler option beside it — `Claude call (group: AI) — a lookup would do this`. `plan-readiness` argues it next.
- **Backstage cell `Done by human`** → a person does this in the MVP. The row stays, with Technology `person — no AI (group: human)`, and In the prototype says where they do it on the page (a review, approve or edit screen). These rows are the first answer to *where does a person check* — confirm it rather than asking.
- **Both labels** → the model drafts or proposes, a person confirms. Say which part is which in the Capability cell.
- **No label** → your guess, exactly as below.
- **Labels in other lanes** (Time, Physical Evidence, Customer, Frontstage, trailing rows) say what the group intends for that step as a whole. Use them as a hint for that step's backstage row, and on screens: a Frontstage cell `Done by AI` means the screen shows AI-generated content; `Done by human` means a person fills or decides it there.

Never silently overrule a label. Where you'd disagree, keep the group's call in the table and put your reason next to it.

**Support Processes often already names the technology** — *"classification + extraction LLM (EU-hosted)"*, *"matching/reasoning LLM"*, *"scrape infra"*, *"Sheets API"*. Where it does, the Technology column starts there rather than from a guess, and any hosting or sovereignty requirement it names goes into **Constraints**.

### Reading `data-brief.md`

Ten numbered sections. The headings may be in Spanish, French or English — match by position and content, not by the English words.

| Section | Used for |
|---|---|
| 1 Summary, 2 Purpose | the "what we're building" paragraph and the one thing it must do |
| 2 *what a bad output looks like*, and what the system must **not** decide | the human-check answer and half the out-of-scope line |
| 3 Sources — *what happens today when it is wrong* | the human check that already exists; usually keep it |
| 4 Volume and growth | whether a step fits in a prompt or needs retrieval |
| 5 Field dictionary | what data appears on screen, and **For real**. Cite it; never copy it in |
| 6 Known quality issues | **For real**, and often the honest failure mode |
| 7 Sensitivity, legal, access | whether a row may touch real records — and **Constraints** |
| 8 Prototype versus production | seeds columns three and four — start there |
| 9 Open questions | copied forward |

Three things to take seriously in a real brief:

- **§2 often states what the system must not do.** *"The system informs but does not decide whether the shelter is a good fit; on structural safety it only quotes the knowledge base and refers to the technical advisor."* That is simultaneously the out-of-scope line, the human check, and a constraint on the Technology column.
- **§5 is not always a table of records.** It can describe a knowledge base — FAQ entries, manual chunks, video clips, with fields like `key_info` and `media_ref`. Read "records" throughout this skill as "records or documents".
- **§8 often names the exact prototype dataset** — *"215-row synthetic dataset (seed 42)"*, *"one pilot manual, 7 pages"*. Use it verbatim in **In the prototype**; it's what the group will actually load.

### Reading the Data Readiness Report

Take the verdict — **use directly** / **anonymise first** / **synthetic only** — which sets the data source on every row touching records or documents.

Ratings are per dimension and often hedged: `Ready`, `Needs work`, `Blocker — unknown, worth establishing`, `Needs work / Blocker`. **Treat any mention of Blocker as a blocker** and name it in the plan's open questions.

The *fix before you prototype* list matters more than it looks. Some items are genuinely before: *"deduplicate the 70 FAQs — near-duplicates already confuse retrieval today"*, *"pick one canonical copy before building the pipeline"*. Building retrieval on data known to break retrieval repeats the failure with more steps. Put those in open questions **and** on the affected row's **For real** cell, and say in one line which one would bite first.

## Part 1 — what the documents can't tell you

Five things decide the plan. Most are already answered in the three documents. **Work them out first, then ask only for what's genuinely missing** — usually one short round, sometimes none. Never more than three questions at a time, and re-asking something they already wrote down is how a fifty-minute block becomes ninety.

1. **Who uses this, how often, on what device.**
2. **What happens when it gets something wrong, and where a person checks** before anything reaches someone outside the organisation.
3. **One success metric** — "we'll know it works because…"
4. **What's explicitly out of scope.**
5. **Who maintains it afterwards** — may be `deferred to S4`; never let it block the document.

Where a document answers one, carry it over out loud rather than asking: *"your data brief says a coordinator checks these by hand on Fridays — is that still the plan here?"* One line, easy to correct.

Number 2 is the one never to assume silently. The blueprint's design principles and brief §2–§3 usually answer it; confirm in a sentence. If they don't, ask it on its own, against a real step from their blueprint — *"if the matching picks the wrong supplier, who notices?"* For NGO work it's the most important design question on the page, and the answer becomes a row in the table.

Plain words throughout: "where does a person need to check the answer before it goes out?" not "define your human-in-the-loop checkpoints."

If a group stalls, write your own answer in marked `[assumed — confirm]` and keep moving. A flagged assumption beats a blank.

### Constraints — collect them, they bind the build

Briefs and blueprints carry hard requirements that decide what may be built at all: *EU-hosted infrastructure only*; *partnership decisions stay human-led*; *quote figures from source, never paraphrase*; *suggestion only, never auto-contact*; *no opinion on structural safety — cite and refer*. Collect them from brief §7, blueprint design principles and §2's "must not" statements, and put them in the plan under **Constraints**. They are not background: `plan-readiness` checks the plan against them, and a prototype that breaks one is worse than no prototype.

## Part 2 — the four-column table

| Capability | Technology | In the prototype | For real |
|---|---|---|---|

**Rows come from the Backstage lane**, split and capped as described above, each carrying its blueprint step ID. **Invent nothing:** not in the backstage lane, not a row. Anything the group adds goes under **Added after the blueprint**, so the difference between what was designed and what was wished for stays visible.

### Capability

The action as a plain capability, with its step ID: *A1 · Classify the input as a funder or a specific call.* No tool names.

### Technology — your guess, clearly labelled as one

**Fill this column yourself.** Don't hand it back to the group empty and don't write `?`. They are not the ones who know, and a blank column gives the review nothing to challenge. The table carries this line above it, every time:

> **Provisional.** Claude's first guess. `plan-readiness` challenges it next — that is what it is for.

Two short parts per row. First, what kind of step it is — the question the whole workshop turns on:

- **no judgment** → a rule or a fixed workflow
- **judgment, but something must be looked up** → retrieval over their documents or records
- **judgment, and it chooses its own next steps** → an agent loop

Second, how that lands inside claude.ai: a Claude call from the page, retrieval over uploaded files, a connector or MCP server, stored data, or plain page logic. Where the group labelled the cell `Done by AI` or `Done by human`, start from their call (see *Reading a service blueprint*). Where Support Processes already named an LLM or a service, start from that rather than inventing an alternative.

Ask a clarifying question only where the answer would change the guess — *"is the decision the same set of rules every time, or does it depend on the case?"* One or two of these, not a round per row.

#### When it's close, lean AI

(Applies to cells the group left unlabelled. Labelled cells follow the group's call.)

This is an AI implementation workshop. Where a step could plausibly go either way — rules would *probably* cover it, a model would handle the messy cases — **guess the AI version and say what the simpler option was**: `Claude call — a keyword rule might be enough`. The group then builds something they couldn't have built before, and the review has a real question to argue with. Nobody learns anything new from a row that turned out to be an `if` statement.

The tie-break applies to genuinely close calls, not to everything. Arithmetic, date comparisons, sorting, sending on a schedule, looking up a value in a table — these are rules, and dressing them as AI teaches the wrong lesson and makes the prototype slower and less reliable in front of a board. The honest test: *would a sentence of instructions handle every case, or only the tidy ones?* Only the tidy ones → lean AI.

When the review comes back and says a row doesn't need AI, that is still a good result, not a failure — the strongest version is the simple thing plus the one feature that genuinely needs judgment.

#### Before you move on — where is the judgment?

Check the finished column: **at least one row should be doing something only a model can do** (start with the rows the group labelled `Done by AI`) — reading messy text, drafting, classifying, summarising, searching documents by meaning, deciding between options that aren't in a lookup table.

If none is, don't invent one. Say so plainly, name the step in their blueprint where judgment is actually hiding — usually somewhere a person currently reads something and decides — and offer it as a candidate row for the group to accept or decline. The blueprint's **Opportunities** section is the first place to look. A group that leaves with no AI anywhere in their plan has built a useful tool and missed the workshop; a group that put a model on a date comparison has done worse.

### In the prototype — and the prototype is a Claude artifact

Everything gets built as a published claude.ai artifact, styled with the group's own design system. So this column says which of two things a row is:

**Genuinely built**, using what the artifact runtime gives you — name the one it needs:

| The row needs to… | → |
|---|---|
| keep what people enter, across visits and viewers | stored data |
| show live data from a tool the org has connected | connector / MCP call |
| summarise, classify, draft, decide — the AI part | a Claude call from the page |
| search their own documents or records by meaning | retrieval over uploaded files |
| know who's looking | viewer identity |
| take files in, or hand a file back | file storage / download |

Before writing off a row as impossible, check that table again. The runtime does more than most people expect, and a row that really calls Claude, really stores what people enter, or really reads a connected tool is worth three that mime it.

**Mocked, with the flow intact.** Anything outside the ecosystem — sending real email, writing to a CRM, scraping the open web on a schedule, payments, SMS, public sign-ups — is faked on the page in a way that still shows the step happening. Not a dead button: an Outbox screen listing the email that *would* have gone, with its real generated content; a "last weekly run" panel over a fixed sample instead of a live crawler. Write it as `mocked — <what the user sees instead>`. Mimed steps teach nothing; a preserved flow demonstrates the whole service.

Default the judgment work to genuinely built and the outside-world integrations to mocked, then let the group argue. Brief §8 has already split some of this — start from it, and use the dataset it names.

Every row touching records or documents also carries its data source, set by the readiness verdict: **use directly** → a small real extract · **anonymise first** → anonymised locally before anything leaves · **synthetic only** → `synthetic-data-generator`, and no real record enters the artifact at any point.

This column is the real/mocked boundary `prototype-summary` reports in session 4. Keep it honest — nobody will be in the room to explain it.

### For real

What this row needs **outside Claude**, named rather than hand-waved: the account, dataset or infrastructure, who maintains it, roughly what it costs, and what the brief says is missing or broken. `"a proper backend"` is not an entry; `"an SMTP account and supplier records in a maintained database — brief §5 has no supplier table"` is.

The standing items belong here too when they apply: accounts for the public, scale, uptime, hosting that satisfies the constraints, and integrations with systems nobody has connected. Pull from brief §4–§7 and the readiness report's *fix before you prototype* list, citing sections rather than restating them — `data-brief.md` is the handover document and must stay the single copy.

## Part 3 — the screens

Three to six, from the Customer and Frontstage lanes, in step order, one line each: what the user sees and what they do there. `prototype-generate` builds from this list, and the blueprint has already decided it.

If the blueprint is bigger than that — and a ten-step one always is — say which screens make the **smallest version that shows the whole loop end to end** and list what's left out. A complete thin slice teaches more than four half-built screens, and the slice must include the row where the judgment happens, or the demo shows a form with no intelligence behind it.

## Writing the document — into the project

`plan.md` goes into the **project**: never only into the chat, never only into a local file. Write it with `project_write` at `plan.md`, then read it back to confirm it landed. The file is the memory — `plan-readiness` reads it next, `prototype-generate` builds from it the session after, and `prototype-summary` is written out of it. A plan that lives in a conversation is gone by session 3.

```markdown
# plan.md — <group / project name>

_Drafted <date> from mvp_service_blueprint.csv, data-brief.md and the readiness report. Data verdict: <use directly | anonymise first | synthetic only>. Technology column provisional — Claude's guess, for the review to challenge._

## What we're building
One paragraph, plain language.
**The one thing it must do:** one sentence.

## Scope
- Who uses it, how often, on what device
- Out of scope
- Success: we'll know it works because…
- When it gets it wrong: … — checked by …
- Maintained by: …

**Constraints** (hold in the prototype too)
- … (EU-hosted only / decisions stay human-led / quote figures, never paraphrase / suggestion only …)

## Screens
1. …

## Capabilities
> Provisional. Claude's first guess — `plan-readiness` challenges it next.

| Capability | Technology | In the prototype | For real |
|---|---|---|---|

**Moment of truth:** <from the blueprint>
**Where the judgment is:** <the row (or rows) only a model can do>

### Added after the blueprint
(only if the group added anything)

## Open questions
Anything marked [assumed — confirm] or deferred, anything still open from data-brief.md §9, any readiness Blocker, and any *fix before you prototype* item that has to happen before this gets built.

## Back to the data brief
(only if the plan contradicted it — what changed, so the group can update data-brief.md)
```

**The exercise is not finished until `plan.md` is in the project.** If the project can't be written to for any reason, say so in one plain line, give them the whole document to save themselves, and don't describe the exercise as done.

The brief is explicitly a first draft that gets revised once the problem is reframed, and it's the session-4 handover. So when the plan shows the brief is wrong — a field that doesn't exist, a volume far larger than stated, a sensitivity call that changed — record it under **Back to the data brief** and tell the group to run `data-brief-builder` again rather than letting the two drift apart.

In chat, report only: that `plan.md` is saved in the project, how many capability rows (and whether you collapsed any), how many followed a `Done by AI` / `Done by human` label and where you flagged a disagreement with one, where the judgment sits, what's genuinely built versus mocked, anything left assumed, and anything sent back to the brief. Do not paste the plan back.

## After

One line: run `plan-readiness` against `plan.md`, revise the Technology column and the mock/real split, then `prototype-generate` builds the artifact from this document and their design system..

## Rules

- All three inputs, in the project, before anything else. One missing → name it, name the skill that makes it, and stop.
- The blueprint is always `mvp_service_blueprint.csv`. A full blueprint doesn't replace it; rows and screens come only from the MVP file.
- `Done by AI` / `Done by human` at the end of a cell is the group's decision: strip it from the wording, follow it in the table, and flag — never silently overrule — where you'd disagree.
- Anything found outside the project gets saved into the project before you use it.
- `plan.md` is written to the project, in the brief's language, and read back. Not there, not done.
- Never ask for the data itself — the brief describes it for exactly that reason.
- Read all three before asking anything — including the blueprint's design principles, which answer two of the five questions. Ask only what they don't settle, three at a time at most.
- Rows come from the backstage lane and keep their step IDs; screens come from the customer and frontstage lanes; nothing is invented.
- About a dozen rows. Past that, one row per blueprint step and say so.
- Constraints get collected and written down. They bind the prototype, not just production.
- Fill the Technology column with your own guess and label it provisional. Never leave it blank.
- Close call → guess the AI version and name the simpler option beside it. Clearly a rule → keep the rule.
- Every plan should have at least one row only a model can do. If it doesn't, say where the judgment is hiding rather than inventing a row.
- The prototype is a Claude artifact. Anything outside the ecosystem is mocked with the flow intact, never mimed.
- No jargon in anything the group reads.
- An assumption written down and flagged beats a blank waiting for certainty.