# Hevy-Inspired Landing Page Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and verify a zero-dependency, Hevy-inspired GitHub Pages landing page (`docs/index.html`, `docs/landing.css`, `docs/landing.js`, `docs/assets/`) with automated anti-drift unit tests and CI integration.

**Architecture:** Static HTML5/CSS3/vanilla-JS site served from `docs/` alongside (without altering) the generated `docs/program.html` and `docs/program.css`. A Python 3 standard-library `unittest` suite (`scripts/test_landing_page.py`) dynamically loads the repo's data files and shipped programs to prevent metric/duration drift, enforce accessibility & policy disclosures, and validate CSS/JS invariants.

**Tech Stack:** HTML5, CSS3, Vanilla ES6+ JS, SVG, Python 3.9–3.13 stdlib (`unittest`, `html.parser`, `json`, `pathlib`, `subprocess`).

**Spec:** `docs/superpowers/specs/2026-12-04-landing-page-design.md`

## Global Constraints

- Zero external runtime dependencies in Python (`scripts/test_landing_page.py`) or frontend (`docs/index.html`, `docs/landing.css`, `docs/landing.js`); no npm, no bundlers, no external JS libraries.
- Python code in `scripts/test_landing_page.py` MUST be compatible with Python 3.9–3.13, pass `ruff` (`select = ["F", "E9", "B"]`, `line-length = 100`, `target-version = "py39"`), and pass `mypy` (`python_version = 3.10`, `no_implicit_optional = True`, `warn_unused_ignores = True`).
- NEVER modify `docs/program.html` or `docs/program.css` (`python3 scripts/render_program.py --check` must remain green).
- NEVER trigger `scripts/check_privacy_leaks.py` (no 20+ character fake API keys or `Bearer <token>` examples anywhere in HTML/CSS/JS/SVG).
- Exact verified counts only: `0` external deps, `9` QA gates, `451` cached exercise templates, `309` Consensus papers, `103` primary + `8` supplemental authority papers, `8` movement patterns, `3` shipped programs with exact nominal durations.
- Include explicit Hevy independence notice, affiliate link disclosure paired with `https://www.joinhevy.com/3Z4JDBZ/2CTPL/`, and non-medical-clearance / evidence-limits disclaimer.

## Review Focus

- **Broken relative links or missing SVG assets:** `docs/index.html` links to `./program.html`, `./landing.css`, `./landing.js`, `./assets/favicon.svg`, and `./assets/og-card.svg`; test resolves every local relative `href`/`src` against `docs/`.
- **Metric or session-duration drift:** Shipped program durations or template/paper counts changing out of sync with `docs/index.html` or `docs/landing.js`; test computes live counts from `data/*.json` and nominal minutes from `estimate_session_time.routine_seconds` and asserts exact presence.
- **Accidental secret-scanner false positive:** Long token-like strings in code snippets triggering `check_privacy_leaks.py`; test runs `check_privacy_leaks.run_checks` across all new/modified files.
- **Keyboard/screen-reader tab or mobile drawer breakage:** Missing `aria-selected`, `aria-controls`, `hidden`, or `aria-expanded` attributes on interactive tabs and mobile menu; test parses HTML structure and JS syntax (`node --check`).
- **Horizontal overflow or reduced-motion neglect in CSS:** Missing `box-sizing: border-box`, missing `@media` responsive breakpoints, or missing `@media (prefers-reduced-motion: reduce)`; test asserts required tokens and media rules in `docs/landing.css`.

---

### Task 1: Brand SVG Assets, Test Scaffold & CI Hook

**Files:**
- Create: `docs/assets/favicon.svg`
- Create: `docs/assets/og-card.svg`
- Create: `scripts/test_landing_page.py`
- Modify: `.github/workflows/ci.yml`

**Interfaces:**
- Produces: `docs/assets/favicon.svg`, `docs/assets/og-card.svg`, `scripts/test_landing_page.py` (runnable via `python3 scripts/test_landing_page.py` and `unittest discover`).

- [ ] **Step 1: Write `docs/assets/favicon.svg` and `docs/assets/og-card.svg`**
  - `favicon.svg`: Crisp 64×64 SVG with rounded `#267FE8` background and white geometric barbell + code-bracket mark (`< >` flanking a bar).
  - `og-card.svg`: 1200×630 SVG Open Graph card on `#FFFFFF` / `#F7F9FB` with `#267FE8` accent bar, title `Hevy Program Generator`, subtitle `Executable Training Programs · 9 QA Gates · Hevy Sync`, and verified metric pills (`0 External Deps`, `451 Templates`, `309 Papers`).

- [ ] **Step 2: Write initial failing tests in `scripts/test_landing_page.py` for SVG assets**
  - Test that `docs/assets/favicon.svg` and `docs/assets/og-card.svg` exist, are valid XML (`xml.etree.ElementTree.fromstring`), and contain `<svg`.

- [ ] **Step 3: Run `python3 scripts/test_landing_page.py` and `python3 scripts/check_import_health.py`**
  - Expected: PASS for asset tests and import health (`test_landing_page` compiles and imports cleanly).

- [ ] **Step 4: Add `python3 scripts/test_landing_page.py` to `.github/workflows/ci.yml`**
  - Add a step `Run Landing Page Unit Tests` in the `qa` job.

- [ ] **Step 5: Commit**
  - `git add docs/assets/favicon.svg docs/assets/og-card.svg scripts/test_landing_page.py .github/workflows/ci.yml`
  - `git commit -m "feat(docs): add brand SVG assets, landing page test scaffold, and CI hook"`

---

### Task 2: Semantic HTML5 Landing Page (`docs/index.html`)

**Files:**
- Modify: `scripts/test_landing_page.py`
- Create: `docs/index.html`

**Interfaces:**
- Consumes: `docs/assets/favicon.svg`, `docs/assets/og-card.svg`, `docs/program.html`, live counts from `data/*.json` and `programs/*.py`.
- Produces: `docs/index.html` with exact IDs/classes/attributes: `#main-content`, `#features`, `#qa-scorecard`, `#programs`, `#compare`, `#quickstart`, `#nav-menu`, `.nav-toggle`, `[data-qa-tab]`, `[data-qa-panel]`, `[data-qs-tab]`, `[data-qs-panel]`, `[data-copy-target]`.

- [ ] **Step 1: Extend `scripts/test_landing_page.py` with HTML, accessibility, anti-drift, and policy tests (RED)**
  - Parse `docs/index.html` using `html.parser.HTMLParser`.
  - Assert single `<h1>`, non-empty `<title>`, `<meta name="description">`, `<meta property="og:title">`, skip link `href="#main-content"`, `<main id="main-content">`, `<nav>`, `<footer>`.
  - Assert every local relative `href`/`src` (stripping `#fragment` and `?query`) resolves to an existing file under `docs/`.
  - Assert zero inline `on*=` attributes and zero external `<script src="http...">` tags.
  - Assert all 3 QA scorecard tab buttons (`starter`, `three_day`, `upper_lower`) and 2 Quickstart tab buttons (`cli`, `ai`) have `role="tab"`, `aria-selected`, `aria-controls`, and matching `role="tabpanel"` elements.
  - Assert live counts from `data/exercise_templates.json` (`451`), `data/consensus_cache.json` (`309`), `data/evidence_authority.json` (`103`, `8`), all 3 program filenames, and rounded nominal durations from `estimate_session_time.routine_seconds` appear in `docs/index.html` or `docs/landing.js`.
  - Assert independence notice, affiliate disclosure near `joinhevy.com`, and educational / non-medical-clearance disclaimer.
  - Assert `check_privacy_leaks.run_checks` returns `[]` for `docs/index.html`.

- [ ] **Step 2: Run `python3 scripts/test_landing_page.py` to verify RED**
  - Expected: FAIL (`docs/index.html` does not exist yet).

- [ ] **Step 3: Implement `docs/index.html`**
  - Implement all 10 sections from the spec with clean semantic HTML5, inline geometric SVG icons (no external icon library), accessible ARIA attributes, rich structured HTML mockups (hero pop-out Python + iPhone composite, 9-gate scorecard, time-cap bars, literature card, sync diff card, comparison table, 3 shipped program cards, quickstart tabs + docs directory, dual pre-footer conversion cards, 5-column footer).
  - Link `./landing.css` and `./landing.js` (`defer`).

- [ ] **Step 4: Run `python3 scripts/test_landing_page.py` to verify GREEN**
  - Expected: PASS.

- [ ] **Step 5: Commit**
  - `git add docs/index.html scripts/test_landing_page.py`
  - `git commit -m "feat(docs): add semantic Hevy-inspired landing page HTML"`

---

### Task 3: Hevy-Inspired Design System Stylesheet (`docs/landing.css`)

**Files:**
- Modify: `scripts/test_landing_page.py`
- Create: `docs/landing.css`

**Interfaces:**
- Consumes: classes and structure of `docs/index.html`.
- Produces: `docs/landing.css`.

- [ ] **Step 1: Extend `scripts/test_landing_page.py` with CSS invariant tests (RED)**
  - Assert `docs/landing.css` exists and defines `--bg: #FFFFFF` (case-insensitive), `--surface: #F7F9FB`, `--surface-elevated: #F2F4F7`, `--accent: #267FE8`, `--ink: #191A1B`.
  - Assert `box-sizing: border-box`, `@media (max-width: ...)` responsive rules (covering `1024px` and `768px` or `640px`), and `@media (prefers-reduced-motion: reduce)` are present.
  - Assert `check_privacy_leaks.run_checks` returns `[]` for `docs/landing.css`.

- [ ] **Step 2: Run `python3 scripts/test_landing_page.py` to verify RED**
  - Expected: FAIL (`docs/landing.css` does not exist yet).

- [ ] **Step 3: Implement `docs/landing.css`**
  - Implement the complete design system: CSS custom properties, typography scale, sticky `72px` header + mobile drawer, 50/50 split hero with layered dark-editor + iPhone pop-out composite, alternating `#FFFFFF` / `#F7F9FB` full-bleed bands, `#F2F4F7` `12px`-rounded feature frames, interactive scorecard & quickstart tab styling, responsive comparison table wrapper, 3-column program cards, directory rows with circular `#267FE8` arrow badges, dual pre-footer cards, 5-column footer, focus-visible rings, and responsive breakpoints down to `320px`.

- [ ] **Step 4: Run `python3 scripts/test_landing_page.py` to verify GREEN**
  - Expected: PASS.

- [ ] **Step 5: Commit**
  - `git add docs/landing.css scripts/test_landing_page.py`
  - `git commit -m "feat(docs): add Hevy-inspired stylesheet and responsive layout"`

---

### Task 4: Interactive Behavior & Scorecard Data (`docs/landing.js`)

**Files:**
- Modify: `scripts/test_landing_page.py`
- Create: `docs/landing.js`

**Interfaces:**
- Consumes: `docs/index.html` DOM hooks (`[data-qa-tab]`, `[data-qa-panel]`, `[data-qs-tab]`, `[data-qs-panel]`, `[data-copy-target]`, `.nav-toggle`, `#nav-menu`).
- Produces: `docs/landing.js`.

- [ ] **Step 1: Extend `scripts/test_landing_page.py` with JS & syntax verification tests (RED)**
  - Assert `docs/landing.js` exists, passes `node --check docs/landing.js` (when `node` is on `PATH`), contains no `eval(` or `innerHTML =` with untrusted inputs, and passes `check_privacy_leaks.run_checks`.

- [ ] **Step 2: Run `python3 scripts/test_landing_page.py` to verify RED**
  - Expected: FAIL (`docs/landing.js` does not exist yet).

- [ ] **Step 3: Implement `docs/landing.js`**
  - Wrap in `'use strict'` IIFE.
  - Implement accessible tablist switching (click + ArrowLeft/ArrowRight/Home/End keyboard navigation) for both `[data-qa-tab]` (QA Scorecard) and `[data-qs-tab]` (Quickstart).
  - Implement clipboard copy (`navigator.clipboard.writeText` with textarea fallback) for `[data-copy-target]` / `[data-copy-text]`, updating button text temporarily (`Copied!`) and announcing via `aria-live="polite"`.
  - Implement mobile nav drawer toggle (`aria-expanded`, Escape key close, outside-click close, link-click close).

- [ ] **Step 4: Run `python3 scripts/test_landing_page.py` and `node --check docs/landing.js` to verify GREEN**
  - Expected: PASS.

- [ ] **Step 5: Commit**
  - `git add docs/landing.js scripts/test_landing_page.py`
  - `git commit -m "feat(docs): add interactive tabs, copy controls, and mobile nav"`

---

### Task 5: README Link & Full Suite Verification

**Files:**
- Modify: `README.md`

**Interfaces:**
- Links to `https://savvides.github.io/hevy-program-generator/`.

- [ ] **Step 1: Add GitHub Pages badge and link to `README.md`**
  - Add a clean badge/link near the top of `README.md` pointing to `https://savvides.github.io/hevy-program-generator/`.

- [ ] **Step 2: Run full repository verification**
  - Run `python3 -m unittest discover -s scripts -p "test_*.py"`
  - Run `python3 scripts/test_landing_page.py`
  - Run `for p in programs/*.py; do python3 scripts/qa_program.py --program "$p"; done`
  - Run `python3 scripts/render_program.py --check`
  - Run `python3 scripts/check_import_health.py`
  - Run `python3 scripts/check_privacy_leaks.py --all`
  - Expected: All commands exit 0.

- [ ] **Step 3: Commit**
  - `git add README.md`
  - `git commit -m "docs: link GitHub Pages landing page from README"`
