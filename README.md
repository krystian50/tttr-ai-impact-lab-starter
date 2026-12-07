# TTTR AI Impact Lab — starter kit (code-heavy track)

A common starting point for teams on the **code-heavy track** of the Tech To The Rescue AI Impact Lab, from the design phase through to the review phase of prototyping.

Clone it, and from your first commit the work is yours. You can move it to your own repo at any time, during or after the programme. **Nothing is ever sent back to this kit:** it holds no one's work.

---

## Your prototype

> Fill this in during the review phase ("Make it yours"). Until then, the rest of this page is about the kit.

**What it does:** _one sentence_

**Run it (three commands):**

```bash
# 1. install
# 2. configure (copy .env.example to .env and add your key)
# 3. run
```

**What works:** _built and tested rows from plan.md_

**Who uses it / who checks it / who maintains it:** _name roles, not "the team". The answers are already in your problem statement, blueprint, RACI and prototype-summary.md._

---

## Set up once (before the design phase)

1. **Install Claude Code and log in.** Run `claude`, then `/login` with your Claude account.
2. **Install git and tell it who you are** (once per laptop):
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.org"
   ```
3. **Clone the kit:**
   ```bash
   git clone https://github.com/nirmay/tttr-ai-impact-lab-starter my-prototype
   cd my-prototype
   ```
4. **Install Superpowers in Claude Code** (once per laptop). Start `claude` and run:
   ```
   /plugin marketplace add obra/superpowers-marketplace
   /plugin install superpowers@superpowers-marketplace
   ```
   If it asks where to install, choose your user. Then `/exit` and start `claude` again.
5. **Check everything:**
   ```bash
   ./check-setup
   ```
   It lists the fix for anything that fails.

On Windows, run these in Git Bash or WSL.

## What's in here

| Path | What it holds |
|---|---|
| `CLAUDE.md` | Rules Claude Code reads every time: plain language, the plan layers, and your stack once you choose it |
| `.claude/settings.json` | Safe permissions, Superpowers switched on, the safety hook |
| `.claude/skills/` | The TTTR skills (`/site-to-design-md`, `/prototype-phase-readiness`, `/plan-generator`, `/plan-readiness`, `/plan-sync`, `/prototype-summary`) |
| `docs/` | Empty in the kit. Your own files go here (see `docs/README.md`) |
| `seed/` | Synthetic data, if your readiness verdict needs it |
| `eval/` | Test cases and results (review phase) |
| `NOTES.md` | Your team's decisions, open questions and review notes |
| `.env.example` | Copy to `.env` and add your API key. `.env` is never committed |
| `check-setup` | Checks your laptop and the repo |

There is no stack chosen for you. Your team chooses it in the plan phase, with Superpowers' brainstorming and a mentor, and records it in `CLAUDE.md`.

## The phases

| Phase | What you do | What it leaves in the repo |
|---|---|---|
| Design | First the visual design: `/site-to-design-md`, then a preview page to see it (below). Then copy your four documents into `docs/` and check them with `/prototype-phase-readiness` | `DESIGN.md`, `design-preview.html`, your documents in `docs/` |
| Plan | Plan with `/plan-generator` and `/plan-readiness`. Then the prototype architecture with Superpowers' brainstorming | `docs/plan.md`, the design doc, your stack in `CLAUDE.md` |
| Build | Build with Superpowers: writing-plans, then subagent-driven-development, tests first. Your own review. `/plan-sync` | Code and tests, review notes in `NOTES.md` |
| Review | Act on the review, build the eval, `/prototype-summary`, make it yours | `eval/`, `docs/prototype-summary.md`, this README filled in |

### See your design (design phase)

DESIGN.md is text. To see it, ask Claude Code:

> Make design-preview.html: one plain HTML page using DESIGN.md's tokens to show the header, buttons, a card, a form field and body text. No framework.

Then open `design-preview.html` in your browser. It's a throwaway preview, built without any stack, so it doesn't decide anything for the plan phase. If fonts look different from the website, that font isn't on your laptop; DESIGN.md names a fallback.

## Two kinds of skills

- **TTTR skills run with a slash:** `/plan-generator`, `/plan-sync` and the others.
- **Superpowers skills start by themselves** when the task fits. To be sure, name one in plain words: _"Use the brainstorming skill to design the MVP in docs/plan.md."_

Superpowers is installed in setup step 4. To check it's on, ask Claude Code: _"Do you have superpowers?"_ or run `/plugin`.

## Three safety rules

1. **Your API key lives in `.env`.** Never in chat, never committed.
2. **Keep the permissions as shipped.** Don't switch to skipping permission prompts.
3. **No real personal data.** Synthetic or anonymised only, as your readiness verdict says. A hook blocks anything in `data/real/`.

## Moving to your own repo (optional)

Any time you like. Check that `.env` is not included.

First, disconnect your copy from the kit: `git remote remove origin`. Then pick one:

- **GitHub CLI:** `gh repo create --source . --private --push`
- **GitHub Desktop:** File → Add local repository, then Publish.
- **Any git host:** create an empty repo, then `git remote add origin <url>` and `git push -u origin HEAD`.

## Licence

MIT. See `LICENSE`.
