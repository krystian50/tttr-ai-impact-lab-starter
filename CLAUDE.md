# Working in this repo

This repo is an AI prototype built by a team in the Tech To The Rescue AI Impact Lab (code-heavy track). The team works for a nonprofit. Most of them are not developers.

## How to talk to the team

- Plain language. No jargon without a one-line explanation.
- Before you change files, say in a sentence or two what you will change and why.
- When you need a decision, ask one question at a time and offer a recommendation.
- If the team says "I don't know", record it as an open question in `NOTES.md` and carry on with a sensible default you name.

## The phases, in order

When the team asks what to do next, follow this order:

1. **Design:** `/site-to-design-md` → `design-preview.html` (a plain HTML preview of DESIGN.md) → copy the four documents into `docs/` → `/prototype-phase-readiness`.
2. **Plan:** `/plan-generator` → `/plan-readiness` → Superpowers brainstorming for the prototype architecture and stack, approved by the team and a mentor.
3. **Build:** Superpowers writing-plans → subagent-driven-development; `/plan-sync` at the end of each build block.
4. **Review:** act on the review notes → the eval → `/plan-sync` → `/prototype-summary` → make it yours.

Start each skill in a fresh conversation (`/clear`).

## The files that matter

| File | What it is | Who writes it |
|---|---|---|
| `docs/` problem statement, service blueprint (.html, MVP framed), data brief, readiness report | The team's inputs | Copied in by the team, design phase |
| `DESIGN.md` (top of the repo) | Visual design: colours, type, components. Every screen you build follows it | `/site-to-design-md`, design phase |
| `docs/plan.md` | **What** the prototype does: rows, MVP, who checks what. The document the nonprofit reads | `/plan-generator` and `/plan-readiness`, plan phase |
| Superpowers design doc | **How** it works: screens, data, AI calls, tests. The prototype architecture | Superpowers brainstorming, plan phase, approved by the team and a mentor |
| Superpowers implementation plan | **Today's** tasks | Superpowers writing-plans, build phase |
| `NOTES.md` | Decisions, open questions, review notes, next loop | The team |

`docs/plan.md` is not the service blueprint. It is made from the blueprint and the other inputs.

When the build changes what the prototype does (a row added or dropped, a different person checks, a new data source), remind the team to run `/plan-sync` so `docs/plan.md` stays true. Cosmetic changes need no plan change.

## Using the TTTR skills in this repo

The TTTR skills in `.claude/skills/` were written for claude.ai projects. Use them as written, with these translations for a repo:

- **"The project"** means this repo, and the team's documents live in `docs/`. Where a skill says `project_info`, `project_search`, `project_read` or `project_write`, list, search, read or write files in `docs/` instead (for example `docs/plan.md`, `docs/prototype-summary.md`). Commit after writing.
- **The service blueprint** is the HTML file from service-blueprint-2 in `docs/`, with the MVP framed. Where `plan-generator` or `plan-readiness` asks for `mvp_service_blueprint.csv`, use that HTML blueprint and its MVP frame instead, and say so in one line. Don't stop because the CSV is missing.
- **"The prototype", "the published prototype" or "the artifact"** means the code in this repo, run locally. Read the code and tests to judge what is real and what is mocked; never look for a claude.ai artifact.
- **"In the prototype" (plan column three)** describes what the code does: real (a model call, stored data, retrieval, a connector), or mocked with the flow intact and labelled on screen.
- **"Build notes"** means `NOTES.md`.
- **`prototype-generate`** is not used in this track. Building and changing the prototype is Superpowers' flow (below).
- **Where a skill says to show a card or ask questions first**, do that, in plain language.

## How the work runs

- **Superpowers is the discipline.** Follow its own flow: brainstorming → writing-plans → subagent-driven-development (tests first) → requesting-code-review → finishing-a-development-branch. Use systematic-debugging when something breaks and verification-before-completion before calling anything done.
- **No code before the design doc is approved** by the team and a mentor.
- In the plan phase, stop after brainstorming has written the design doc. Writing the implementation plan belongs to the build phase.
- One change per prompt where possible. Commit after each working change, with a clear message.
- **Commits:** commit on the current branch; don't create new branches (Superpowers' own separate workspace is the only exception). No "Co-Authored-By", "Generated with" or other Claude or Anthropic credit lines in commit messages or pull requests. The kit's settings switch these off; don't add them by hand.
- **Don't push or suggest pushing.** A fresh clone still points at the starter kit, which nobody can push to. Pushing is only for a team that has moved to its own repo (see the README), and then only when they ask.
- **Runs on a laptop only.** No hosting, no deployment, no cloud setup.

## Stack

The team chooses the stack in the plan phase, during brainstorming, and a mentor approves it. **There is no default: don't recommend one unless the team asks.** Help them choose:

- Ask what languages and tools the team, and whoever will maintain it afterwards, already know. That matters most.
- Lay out two or three options that fit what they told you, each with its trade-offs in plain language: how much there is to learn, how many things there are to start, and how polished the screens will be in two build sessions.
- Whatever they choose must:
  - run on a laptop, started from the README in three commands or fewer
  - be something a person on the team, or a mentor, can support
  - follow `DESIGN.md` for every screen, using its tokens in whatever form the stack takes (CSS variables, a theme file, Tailwind)
  - keep the API key in `.env` and the data rules below

Once chosen, record it here: language and framework for the screens and for the backend, how to run it, and which AI model and API it calls.

_Chosen stack: not chosen yet._

## Data and secrets

- Use only synthetic or anonymised data, as the team's readiness verdict says. Synthetic data lives in `seed/`.
- Never read, copy or write anything in `data/real/`. A hook blocks it.
- The API key lives in `.env`. Never print it, never put it in code, never commit it. Read it from the environment.
- Every AI call: structured output you can check, a human check where the RACI says so, and a visible message when the AI fails or is unsure. If the AI step is mocked, the screen must say so.

## Build items

_Filled in during the review phase: what is mocked or partial, so the next build knows._
