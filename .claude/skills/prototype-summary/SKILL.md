---
name: "prototype-summary"
description: "Judge a built prototype against plan.md and the data brief — what's really real, whether each capability needs AI, cost, risks, backlog, who maintains it — and save prototype-summary.md as the handover. Run after plan-sync."
---

# prototype-summary

## Start here — show this first

The moment this skill is invoked, before anything else, display the card below exactly as written, then begin at **1. Get all four**.

> ### Exercise · Summarise your prototype
> **About 25 minutes, in a new conversation in your project.**
>
> **Now there's something real to judge.** The plan was a guess and the review argued with it on paper. This is the verdict against what you actually built — and where it disagrees with the plan, I'll say so out loud.
>
> 1. I read your `plan.md`, your published prototype and your `data-brief.md`.
> 2. I ask you two or three things only you know — how much will go through it, how many people use it a week, who looks after it.
> 3. I write a short summary in seven parts: what it does · real vs mocked · does it need AI · cost · risks · what it would take to make it real · who maintains it.
> 4. I save it as `prototype-summary.md` in your project.
>
> **Heads up:** if a part of your prototype doesn't need AI, I'll tell you. That's a result worth more than a pretty prototype — build the simple version, plus the one feature that genuinely needs a model, and you have the best story in the room.
>
> **Done when:** `prototype-summary.md` is in your project and you've read section 3.
>
> Ready? I'll open your plan and your prototype.

Do not summarise the card, shorten it, or replace it with your own wording.

This is the last skill in the chain. `plan-readiness` gave the first pass on paper; this gives the verdict against evidence. **Where the two disagree, the one with a prototype in front of it wins — and the summary names the change rather than quietly overwriting it.** That difference is the most interesting thing a group learns all workshop.

The output is also the handover. Demos happen in a session nobody from the workshop attends, so the document has to explain itself to someone who was never in the room. Sections 1, 2 and 6 are the demo one-pager; write them so they can be lifted out and read alone.

It judges and reports. It never edits `plan.md` or the prototype — acting on the verdict is the group's next step, with `prototype-generate`.

Work in the language the plan is written in.

## 1. Get all four

Read them this session — never from memory, never from a description.

| Input | Where | What you take from it |
|---|---|---|
| **`plan.md`** | project — `project_info`, then `project_read`; `project_search` if the name differs | screens, the four-column table, *Where the judgment is*, constraints, data verdict, scope, the `_Reviewed …_` and `_Updated …_` lines, open questions |
| **the prototype** | `Artifact action:"read"` — never `WebFetch`. The link is in the build notes beside `plan.md`, or `Artifact action:"list"` | the page code and the stored capability declaration the read returns |
| **`data-brief.md`** | project | volume (§4), sensitivity and constraints (§7), known quality issues (§6), prototype vs production (§8) |
| **the build notes** | project, beside `plan.md`, written by `prototype-generate` | the artifact link, changes the group declined to put in the plan |

Also read, if they're there: the **data readiness report** (the verdict and any Blocker), and a **previous `prototype-summary.md`** — if one exists, this is a second run; see **6. The second run**.

**Missing something → stop and say which.** No plan → `plan-generator`. No prototype → `prototype-generate`. No data brief → `data-brief-builder`. More than one candidate artifact → list them with their dates and ask; a handover written about the wrong prototype is the failure this whole chain exists to avoid.

**Is the plan level with the prototype?** The summary writes from the plan, and a plan three hours behind the build produces a handover about something that doesn't exist. If the plan has no `_Updated … from the build_` line, or the build notes list changes *not reflected in plan.md*, say so in one line and offer `plan-sync` first. If they'd rather carry on, do — and let section 2 show the gaps.

**Never ask to see the data.** The brief describes it so nobody has to paste records.

`TaskCreate`: read the four → check the prototype → ask → write the seven sections → save and read back.

## 2. Check the prototype against column three — evidence, not trust

For every capability row, decide what the page **actually does**, from the code and the capability declaration:

- **real** — the code genuinely does it: a Claude call from the page, stored data, retrieval over uploaded files, a connector or MCP call, viewer identity, a file in or out. The capability it needs is declared *and* used.
- **mocked, labelled** — the page shows the step happening and says so on the page.
- **mocked, unlabelled** — looks real, isn't: canned answers keyed to the sample records, a hard-coded "AI result", a spinner that resolves to fixed text. This is a finding in section 5 as well — it will be demoed as intelligence it doesn't have.
- **not built** — in the plan, not on the page.

And anything on the page with no row in the plan.

**The judgment row first.** If the row named in *Where the judgment is* isn't genuinely calling a model, say so before anything else in your chat reply and at the top of section 3: the prototype has no AI in it.

Check the data too. Real records on the page when the verdict was *anonymise first* or *synthetic only* goes to the top of section 5, and gets said in chat straight away.

Ignore everything cosmetic.

## 3. Ask — one round, only what the documents don't settle

Section 4 is where a model happily invents figures, so **ask rather than guess.** Check the plan's scope and brief §4 first, carry over what they already say in one line (*"your brief says about 200 requests a month — still right?"*), then ask only what's missing. At most three questions, in plain words:

1. **How much goes through it** — per week, for each row that calls a model: requests, documents, messages.
2. **How many people use it** — per week, and roughly how many at the same moment.
3. **Who looks after it, and for how many hours a month** — skip if the plan's *Maintained by* already answers it.

**They don't know → that's an answer.** Write `unknown`, then show the cost across a range (*"at 50 a week … at 500 a week …"*). Never fill a figure in silently: a guessed number becomes a fact by the demo.

Nobody there to answer → mark every assumption `[assumed — confirm]` and carry on.

## 4. Write the seven sections

Short. The whole document should fit on two pages. Plain words — someone from the organisation's board should be able to read it.

### 1. What it does
One paragraph. Who uses it, what they put in, what they get back, and the one thing it does that they couldn't do before. No jargon, no tool names.

### 2. What's real, what's mocked
A table from step 2: capability · what the plan says · what the prototype does. Under it, one line on the data the prototype holds (sample, synthetic, anonymised, real). Where the page and the plan disagree, say which — this section is what the demo audience is told is true.

### 3. Does it need AI?
Per capability, one of four verdicts, each with a one-line reason grounded in what was built:

| Verdict | Means |
|---|---|
| **needs a model** | reading messy text, drafting, classifying, judging between options no lookup table holds — and the prototype shows it doing that |
| **a rule would do this better** | it calls a model, but a filter, sort, lookup or fixed check would be cheaper, faster and more reliable |
| **already a rule** | it's page logic and should stay that way |
| **a person, by design** | the group's `Done by human` step; a model here would cross their own line |

**Then compare with the plan.** The plan's Technology column — after `plan-readiness` — is the paper verdict; declined review challenges are in its open questions. For every row where your verdict differs, write one sentence that names the change:

> *The plan said A3 needed a model; having built it, a fixed check against the delivery date does the same job.*
> *The plan called D1 a rule; the sample suppliers' notes are free text, and matching on them needs a model.*

Collect these under **What changed from the plan**. If nothing changed, say so in one line — that's a good result too. Never silently overwrite the plan's call.

**If a row doesn't need AI, say it plainly — and say what it frees.** Not "there's no AI here" but *"three of these five rows are rules — which frees you to make the fourth one genuinely good."* Never soften a verdict to protect what the group just spent hours building, and never dress a rule up as AI to keep the prototype impressive.

**If no row needs a model,** don't invent one. Say so, and name where judgment is actually hiding — usually a step where a person currently reads something and decides, or a pile of documents nobody can search by meaning — as the one feature worth building next.

### 4. Cost — two figures
Order of magnitude, with every assumption written down. **Never a confident number.**

Start with the assumptions, each marked *from you* or `[assumed — confirm]`: volume, users, calls per item, rough length of what goes in and comes out, hours of maintenance.

Then two figures, each as a monthly band — **under €10 · tens · hundreds · thousands**:

- **The prototype as it stands** — the claude.ai plan the organisation already uses, plus anyone's time spent keeping it running. Often close to nothing extra; say so.
- **The real thing** — model calls at the stated volume, hosting that meets the constraints (*EU-hosted only* costs more than "anywhere"), each integration from column four (email service, database, connector), and maintenance time. Maintenance is usually the largest line; when it is, say so.

For model prices, check current published pricing if web search is available and write the date beside the figure; otherwise say the price per call is an assumption. Show the arithmetic in one line so anyone can redo it. If volume is `unknown`, give the band at two volumes.

### 5. Risks
Framed for an NGO, not a software team. Four headings; skip one only if it truly doesn't apply.

- **When the model is wrong** — what goes wrong, who is affected (a beneficiary, a supplier, a volunteer), and where a person catches it. No check before something reaches someone outside the organisation → that's the first risk.
- **Personal and beneficiary data** — what the real thing would hold, where it would go, and whether that fits brief §7. Real records in the prototype against the verdict goes here, first.
- **Depending on one thing** — one provider, one API, one connector, or one volunteer who understands it.
- **Loud and silent failures** — what breaks visibly, and what goes quietly wrong: a match that's plausible but wrong, a stale list nobody notices, two people changing the same record. Silent ones matter more.

Also here: any **constraint the prototype breaks**, and any **mocked, unlabelled** step from step 2.

### 6. What it would take to make this real
Column four, consolidated into one backlog: deduplicate across rows, order by what blocks the next step first, and name things — *"an SMTP account and supplier records in a maintained database"*, never *"a proper backend"*. Include the standing items a prototype can't do — reliable storage, real logins, scale, many users at once — where they apply, and any readiness *fix before you prototype* item still open.

### 7. Who maintains it
Ask it out loud, even when the answer is uncomfortable, and write down the answer you get: a name, a role, hours a month. If the answer is *nobody*, write that — and say plainly that without one the prototype is a demo, and that it's better to know now than after the board says yes.

## 5. Save it

`prototype-summary.md` goes into the project with `project_write`, then read it back. Not only the chat.

```markdown
# Prototype summary — <group / project name>

_<date> · run <1 | 2> · from plan.md (<its reviewed / updated line>), the prototype (<link>), data-brief.md. Plan level with the build: <yes | no — plan-sync declined, gaps shown in section 2>._

## 1. What it does
## 2. What's real, what's mocked
## 3. Does it need AI?
### What changed from the plan
## 4. Cost
## 5. Risks
## 6. What it would take to make this real
## 7. Who maintains it
## Since the last summary
(second run only)
```

If the project can't be written to, say so in one line, give them the whole document to save, and don't call the exercise done.

## 6. The second run

The skill runs again near the end of the workshop, and the second output *is* the handover. If a `prototype-summary.md` already exists:

- Before overwriting it, save the earlier one as `prototype-summary-<its date>.md`, so the first verdict isn't lost.
- Write the seven sections fresh, against the prototype as it is now.
- Add **Since the last summary**: which verdicts changed, which rows moved between mocked and real, which risks were dealt with, and which first-run findings were never acted on. Short, and honest about the last one — it's how far they moved.

## 7. Close

In chat, three or four lines, not the document: that it's saved; the section-3 headline — how many rows need a model, and what changed from the plan; the biggest risk; who maintains it, or that nobody does. Then the next step: act on section 3 with `prototype-generate`, or — on the second run — this is the handover for the demo.

## Rules

- Read `plan.md`, the prototype, the data brief and the build notes this session. Never summarise a description.
- Real and mocked are decided from the page code and capability declaration, not from the plan's column three.
- The judgment row not really calling a model is said first, before anything else.
- Four verdicts per capability, each with a reason grounded in what was built.
- Where the verdict differs from the plan, name the change in a sentence. Never overwrite silently.
- "This doesn't need AI" is delivered plainly, paired with what it frees. Never softened, never faked the other way.
- Cost is order of magnitude with written assumptions. Ask for volume and users; never invent them.
- Risks are framed for the people the service serves. Silent failures count more than loud ones.
- Who maintains it gets asked and answered, even when the answer is nobody.
- Read-only on `plan.md` and the prototype. This skill reports; the group decides.
- Never ask to see the data.
- `prototype-summary.md` goes into the project and is read back. A second run keeps the first. Not there, not done.
- Plain words, in the plan's own language.