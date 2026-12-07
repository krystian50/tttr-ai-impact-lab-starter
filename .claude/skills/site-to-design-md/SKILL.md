---
name: "site-to-design-md"
description: "Extract a website's visual design into Google's open DESIGN.md format, lint it with the official @google/design.md CLI, and wire it into the current Claude project so generated UI follows it. Defaults to techtotherescue.org."
---

# Site → DESIGN.md

Turn a live website's look and feel into a spec-compliant `DESIGN.md` (Google's open format: YAML design tokens + markdown rationale), validate it with the official CLI, and — when running inside a Claude project — make it the design source of truth for every UI Claude builds there.

Spec: https://github.com/google-labs-code/design.md (format version `alpha`). CLI: `npx @google/design.md` (commands: `lint`, `diff`, `export`, `spec`). The CLI does **not** scrape sites — extraction is done by the script below; the CLI validates and exports.

## 0. Inputs

- **URL**: use the URL the user gave. If none, use `https://techtotherescue.org/`. Don't ask — just state which URL you're using.
- **Output path**: project root if in a Claude project (see step 6), otherwise the current working directory. File name is always `DESIGN.md`.

## 1. Load the current spec

Run `npx -y @google/design.md@latest spec --rules` and skim it. It's the authoritative schema and lint rules; if it conflicts with anything below, the CLI output wins (the format is alpha and evolving).

## 2. Extract design signals

Write the script at the end of this file to a temp dir and run it:

```bash
WORK="$(mktemp -d)/design-extract" && mkdir -p "$WORK" && cd "$WORK"
# save the script below as extract-design.mjs, then:
npm init -y >/dev/null && npm i playwright-core --silent
node extract-design.mjs "<URL>" signals.json
```

- It launches headless Chromium (Playwright-managed, then system Chrome/Edge, or `CHROMIUM_PATH`) and reads **computed styles**: text/background/border color frequencies, font families, the type scale (size|weight|line-height|letter-spacing|family), radii, paddings, gaps, shadows, max-widths, CSS custom properties on `:root`, plus samples of headings, buttons, links, inputs, cards, header, footer. It also saves `signals.png` (a viewport screenshot) — **Read it** to see the brand's actual feel.
- If no browser can launch, it falls back to **static** mode (HTML + linked CSS parsed for colors, fonts, sizes, radii, shadows, CSS vars, Google Fonts links). Mode is printed.
- If no browser is found and you want better fidelity, run `npm i playwright --silent && npx playwright install chromium` in the same dir once, then rerun.
- If both modes fail (exit 2: blocked/403/JS-only), fall back to the Claude-in-Chrome browser tool (run the same `page.evaluate` body via its JavaScript tool) or WebFetch the page and its CSS files. Tell the user fidelity is lower.
- For richer component coverage, optionally run it on one inner page too (e.g. an "About" or "Programs" page) and merge.
- Also note the site's voice from the title, meta description, and hero copy — this feeds the Overview.

## 3. Map signals → tokens

Build the YAML front matter. Use real extracted values only; never invent a brand color.

- `version: alpha`, `name:` (brand/site name), `description:` "Design system extracted from <URL> on <YYYY-MM-DD>".
- **colors** (hex `#rrggbb`, lowercase):
  - `primary` = the dominant brand color (most-used non-neutral in backgrounds/links/headers; CSS vars like `--brand`/`--primary` and `theme-color` are strong hints). `primary` is required.
  - `secondary`, `tertiary` = next distinct brand/accent colors (the CTA button background is usually one of them).
  - `neutral` = page background; `surface` = card/panel background; `on-surface` = main body text; `on-primary`/`on-secondary`/`on-tertiary` = text color used on those fills; `outline` = border/divider color; `error` only if observed.
  - Merge near-duplicates (ΔE tiny / off by a few units). Drop pure-black/white noise unless they are genuinely the ink/surface.
- **typography**: 6–12 levels named from the recommended set — `headline-display`, `headline-lg`, `headline-md`, `headline-sm`, `body-lg`, `body-md`, `body-sm`, `label-lg`, `label-md`, `label-sm`. Map h1→display/lg, h2→lg/md, h3/h4→md/sm, body text→body-md, buttons/nav→label-*. Each has `fontFamily` (first family only, no quotes/fallbacks), `fontSize` (px or rem), `fontWeight` (number), `lineHeight` (unitless ratio = computed px ÷ font size, rounded to 2 dp), `letterSpacing` in `em` when non-zero.
- **rounded**: from observed radii → `none`, `sm`, `md`, `lg`, `xl`, `full` (use `9999px` for pill/circle; ≥ 999px counts as full).
- **spacing**: derive the base unit (usually 4 or 8px) from paddings/gaps → `xs sm md lg xl` (+ `gutter`, `margin`, `container-max` from max-width if seen).
- **components** — only properties the spec allows: `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width`. Prefer `{colors.x}` / `{rounded.x}` / `{typography.x}` references over literals. Cover at least: `button-primary`, `button-secondary`, `link`, `card`, `input`, `header`/`nav`, `footer`, `page`. Add `-hover` variants only if observed. Reference every color token from some component (avoids `orphaned-tokens` warnings), e.g. a `divider` component using `outline`.

## 4. Write the prose (markdown body)

`##` sections, in exactly this order (omit a section only if truly nothing applies):

1. `## Overview` — brand personality, audience, emotional tone (from screenshot + copy). 3–6 sentences. Name the org's mission context if clear.
2. `## Colors` — one bullet per key color: `**Primary (#hex):** evocative name — role and when to use it.`
3. `## Typography` — families, pairing logic, hierarchy, casing rules (e.g. uppercase labels if `text-transform` showed it).
4. `## Layout` — grid/container width, spacing rhythm, section density, mobile behavior.
5. `## Elevation & Depth` — observed shadows (spell out values) or how flat hierarchy is achieved.
6. `## Shapes` — corner radius language (pills vs. soft vs. sharp), imagery/iconography shapes.
7. `## Components` — buttons, links, cards, inputs, nav, footer: how each looks and behaves.
8. `## Do's and Don'ts` — 6–10 concrete guardrails an agent can follow (e.g. "Do use tertiary only for the primary CTA", "Don't introduce colors outside the palette", "Do keep WCAG AA contrast").

Keep prose descriptive of what the site *does*, grounded in extracted values.

## 5. Lint and fix

```bash
npx -y @google/design.md@latest lint DESIGN.md
```

- Exit 1 = errors (e.g. `broken-ref`) → fix and re-lint until 0 errors.
- Resolve `section-order`, `unknown-key`, `token-like-ignored`, `missing-primary`, `missing-typography`, `orphaned-tokens` warnings.
- `contrast-ratio` warnings reflect the real site: **don't change brand colors to silence them.** Keep the true values and add a Do's/Don'ts line (e.g. "Use `on-tertiary` text on tertiary only at ≥ 18px bold; for small text use primary on neutral").
- If a `DESIGN.md` already existed, before overwriting run `npx -y @google/design.md@latest diff DESIGN.md DESIGN.new.md` and summarize the token changes for the user. If the old file isn't tracked by git, keep it as `DESIGN.prev.md`.

## 6. Wire into the Claude project

Treat the current directory as a Claude project if any of these exist at the repo root (`git rev-parse --show-toplevel`, else cwd): `CLAUDE.md`, `.claude/`, or a `.git` repo. If none apply, skip to step 7 and just deliver the file.

In a Claude project:

1. Save `DESIGN.md` at the project root.
2. Add (or replace, if the markers already exist) this block in the root `CLAUDE.md` — create the file if missing. The `@DESIGN.md` line is Claude Code's import syntax, so the full design system is loaded into context at the start of every session:

```markdown
<!-- design-md:start -->
## Design system

@DESIGN.md

`DESIGN.md` (Google DESIGN.md format, extracted from <URL>) is the single source of truth for all visual design in this project. When generating or editing any UI — pages, components, apps, emails, slides, charts:

- Use only its tokens: colors, typography levels, spacing, radii, and component specs. Never hard-code a color, font, radius, or spacing value that isn't in DESIGN.md; if something is missing, derive it from existing tokens and propose adding it.
- Follow the prose sections (Overview, Components, Do's and Don'ts) for tone and usage.
- Wire tokens into the stack instead of copying literals: Tailwind v4 → `npx @google/design.md export --format css-tailwind DESIGN.md > src/design-tokens.css`; Tailwind v3 → `--format json-tailwind` into `theme.extend`; otherwise → CSS custom properties or `--format dtcg` tokens.
- After changing DESIGN.md, run `npx @google/design.md lint DESIGN.md` and keep it at 0 errors.
<!-- design-md:end -->
```

3. If the project already uses Tailwind (`tailwind.config.*` or `@import "tailwindcss"` in CSS), offer — don't force — to generate the matching export now and hook it up.
4. Never touch other content in `CLAUDE.md`; only add/replace the marked block.

## 7. Report

Tell the user, briefly: the URL used, extraction mode (browser/static/fallback), where `DESIGN.md` was saved, lint summary (errors/warnings, notable contrast issues), whether `CLAUDE.md` was updated, and 3–5 headline tokens (primary color, fonts, radius style). Mention they can rerun the skill anytime to refresh from the site.

## Extractor script (`extract-design.mjs`)

```js
// extract-design.mjs — pull raw design signals from a live site.
// Usage: node extract-design.mjs <url> [out.json]
// Tries a headless browser (Playwright) first for computed styles; falls back to
// static HTML + CSS parsing when no browser is available.
import fs from 'node:fs';

const url = process.argv[2] || 'https://techtotherescue.org/';
const out = process.argv[3] || 'design-signals.json';

const count = (arr) => Object.entries(arr.reduce((m, k) => ((m[k] = (m[k] || 0) + 1), m), {}))
  .sort((a, b) => b[1] - a[1]);

function toHex(c) {
  const m = c && c.match(/rgba?\(\s*(\d+)[,\s]+(\d+)[,\s]+(\d+)(?:[,\s/]+([\d.]+))?/);
  if (!m) return c && /^#[0-9a-f]{3,8}$/i.test(c) ? c.toLowerCase() : null;
  if (m[4] !== undefined && parseFloat(m[4]) < 0.5) return null; // skip mostly-transparent
  return '#' + [m[1], m[2], m[3]].map((n) => (+n).toString(16).padStart(2, '0')).join('');
}

async function viaBrowser() {
  let chromium;
  try { ({ chromium } = await import('playwright')); }
  catch { try { ({ chromium } = await import('playwright-core')); } catch { return null; } }
  const proxy = process.env.HTTPS_PROXY || process.env.https_proxy;
  const base = { headless: true };
  if (proxy) base.proxy = { server: proxy, bypass: process.env.NO_PROXY || process.env.no_proxy || 'localhost,127.0.0.1' };
  const tries = [
    process.env.CHROMIUM_PATH && { ...base, executablePath: process.env.CHROMIUM_PATH },
    base,                              // Playwright-managed Chromium
    { ...base, channel: 'chrome' },    // system Google Chrome
    { ...base, channel: 'msedge' },    // system Edge
  ].filter(Boolean);
  let browser = null;
  for (const o of tries) { try { browser = await chromium.launch(o); break; } catch {} }
  if (!browser) { console.error('no launchable browser; falling back to static'); return null; }
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 }, ignoreHTTPSErrors: !!proxy });
  const resp = await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => null);
  await page.waitForTimeout(1500);
  const failed = !resp || resp.status() >= 400 || (await page.evaluate(() => document.body?.classList.contains('neterror')));
  if (failed) { await browser.close(); console.error('browser could not load page; falling back to static'); return null; }
  const raw = await page.evaluate(() => {
    const els = [...document.querySelectorAll('body *')].slice(0, 4000);
    const vis = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
    const pick = (e) => { const s = getComputedStyle(e); return {
      tag: e.tagName.toLowerCase(), cls: (e.className && e.className.baseVal === undefined ? e.className : '').toString().slice(0, 80),
      text: (e.innerText || '').trim().slice(0, 40), color: s.color, bg: s.backgroundColor,
      border: s.borderTopWidth !== '0px' ? s.borderTopColor : null,
      font: s.fontFamily, size: s.fontSize, weight: s.fontWeight, lh: s.lineHeight, ls: s.letterSpacing,
      tt: s.textTransform, radius: s.borderTopLeftRadius, pad: s.padding, gap: s.gap,
      shadow: s.boxShadow !== 'none' ? s.boxShadow : null, maxW: s.maxWidth }; };
    const all = els.filter(vis).map(pick);
    const sel = (q) => [...document.querySelectorAll(q)].filter(vis).slice(0, 12).map(pick);
    const cssVars = {};
    for (const sh of document.styleSheets) { try { for (const r of sh.cssRules) {
      if (r.selectorText === ':root' || r.selectorText === 'html') for (const p of r.style)
        if (p.startsWith('--')) cssVars[p] = r.style.getPropertyValue(p).trim(); } } catch {} }
    return { title: document.title, meta: document.querySelector('meta[name=description]')?.content || '',
      themeColor: document.querySelector('meta[name=theme-color]')?.content || null,
      body: pick(document.body), all, cssVars,
      headings: { h1: sel('h1'), h2: sel('h2'), h3: sel('h3'), h4: sel('h4') },
      buttons: sel('button, a[class*=btn], a[class*=button], [role=button], input[type=submit]'),
      links: sel('p a, nav a'), inputs: sel('input:not([type=hidden]), textarea, select'),
      cards: sel('[class*=card], article'), nav: sel('header, nav').slice(0, 2), footer: sel('footer').slice(0, 1),
      fontsLoaded: [...document.fonts].filter((f) => f.status === 'loaded').map((f) => `${f.family} ${f.weight}`) };
  });
  await page.screenshot({ path: out.replace(/\.json$/, '') + '.png', fullPage: false }).catch(() => {});
  await browser.close();
  return { mode: 'browser', ...raw };
}

async function viaStatic() {
  const res = await fetch(url, { headers: { 'user-agent': 'Mozilla/5.0 (design-md extractor)' } });
  if (!res.ok) throw new Error(`static fetch failed: HTTP ${res.status} for ${url}`);
  const html = await res.text();
  const cssUrls = [...html.matchAll(/<link[^>]+rel=["']?stylesheet[^>]*>/gi)]
    .map((m) => m[0].match(/href=["']([^"']+)/)?.[1]).filter(Boolean).map((h) => new URL(h, url).href).slice(0, 15);
  let css = [...html.matchAll(/<style[^>]*>([\s\S]*?)<\/style>/gi)].map((m) => m[1]).join('\n');
  for (const u of cssUrls) { try { css += '\n' + (await (await fetch(u)).text()); } catch {} }
  const cssVars = Object.fromEntries([...css.matchAll(/(--[\w-]+)\s*:\s*([^;}{]+)/g)].slice(0, 400).map((m) => [m[1], m[2].trim()]));
  return { mode: 'static', title: html.match(/<title>([^<]*)/i)?.[1] || '',
    meta: html.match(/name=["']description["'][^>]*content=["']([^"']*)/i)?.[1] || '',
    themeColor: html.match(/name=["']theme-color["'][^>]*content=["']([^"']*)/i)?.[1] || null,
    cssVars, stylesheets: cssUrls,
    colorsRaw: count([...css.matchAll(/#[0-9a-f]{6}\b|#[0-9a-f]{3}\b|rgba?\([^)]+\)/gi)].map((m) => toHex(m[0])).filter(Boolean)).slice(0, 30),
    fontsRaw: count([...css.matchAll(/font-family\s*:\s*([^;}]+)/gi)].map((m) => m[1].trim())).slice(0, 12),
    sizesRaw: count([...css.matchAll(/font-size\s*:\s*([\d.]+(?:px|rem|em))/gi)].map((m) => m[1])).slice(0, 20),
    radiiRaw: count([...css.matchAll(/border-radius\s*:\s*([^;}]+)/gi)].map((m) => m[1].trim())).slice(0, 12),
    shadowsRaw: count([...css.matchAll(/box-shadow\s*:\s*([^;}]+)/gi)].map((m) => m[1].trim())).slice(0, 8),
    googleFonts: [...html.matchAll(/fonts\.googleapis\.com\/css2?\?[^"']+/g)].map((m) => m[0]) };
}

function summarize(r) {
  if (r.mode !== 'browser') return r;
  const a = r.all;
  const px = (v) => (v && v.endsWith('px') ? v : null);
  return {
    mode: r.mode, url, title: r.title, meta: r.meta, themeColor: r.themeColor, cssVars: r.cssVars,
    fontsLoaded: [...new Set(r.fontsLoaded)],
    body: r.body,
    textColors: count(a.map((e) => toHex(e.color)).filter(Boolean)).slice(0, 12),
    bgColors: count(a.map((e) => toHex(e.bg)).filter(Boolean)).slice(0, 12),
    borderColors: count(a.map((e) => toHex(e.border)).filter(Boolean)).slice(0, 8),
    fontFamilies: count(a.map((e) => e.font)).slice(0, 6),
    typeScale: count(a.filter((e) => e.text).map((e) => `${e.size}|${e.weight}|${e.lh}|${e.ls}|${e.font.split(',')[0]}`)).slice(0, 20),
    radii: count(a.map((e) => px(e.radius)).filter((v) => v && v !== '0px')).slice(0, 10),
    paddings: count(a.map((e) => e.pad).filter((v) => v && v !== '0px')).slice(0, 15),
    gaps: count(a.map((e) => e.gap).filter((v) => v && v !== 'normal' && v !== '0px')).slice(0, 10),
    shadows: count(a.map((e) => e.shadow).filter(Boolean)).slice(0, 6),
    maxWidths: count(a.map((e) => e.maxW).filter((v) => v && v !== 'none' && v.endsWith('px'))).slice(0, 6),
    headings: r.headings, buttons: r.buttons, links: r.links, inputs: r.inputs, cards: r.cards, nav: r.nav, footer: r.footer,
  };
}

let result = null;
try { result = await viaBrowser(); } catch (e) { console.error('browser mode failed:', e.message); }
if (!result) {
  try { result = await viaStatic(); }
  catch (e) { console.error(e.message + ' — use WebFetch / the browser tool instead.'); process.exit(2); }
}
fs.writeFileSync(out, JSON.stringify(summarize(result), null, 1));
console.log(`wrote ${out} (mode: ${result.mode})`);
```