# Hevy-Inspired Landing Page Design Spec (`hevy-program-generator`)

**Date:** 2026-12-04
**Branch:** `feat/landing-page`
**Deployment Target:** GitHub Pages (`docs/` on `main` -> `https://savvides.github.io/hevy-program-generator/`)
**Autonomous `/goal` Ruling:** Because this task was invoked under `/goal` ("post a pr when you are done"), design decisions are settled autonomously using verified repository data and the live visual audit of `https://www.hevyapp.com`, then recorded in the SDD ledger and final PR summary.

---

## 1. Purpose, Audience & Brand Boundaries

`hevy-program-generator` is an open-source, zero-dependency Python 3 training & nutrition engine that treats resistance training programs as executable, test-driven software synced to the Hevy mobile app via REST API.

- **Primary Audience:** Lifters, strength coaches, and developers who use Hevy and want programmable guardrails (9 deterministic QA gates, calibrated session time budgets, offline Consensus literature grounding, Git-versioned routines, and AI-agent-native workflows).
- **Deployment Context:** The repository's GitHub Pages site already serves `/docs` from `main` at `https://savvides.github.io/hevy-program-generator/`. Adding `docs/index.html`, `docs/landing.css`, `docs/landing.js`, and `docs/assets/` creates the site root without touching `docs/program.html` or `docs/program.css` (which remain generated and drift-checked by `scripts/render_program.py`).
- **Inspiration vs. Originality:** The visual language is directly inspired by `https://www.hevyapp.com` (crisp light-mode clinical-fitness aesthetic, `#267FE8` athletic blue accent, `#F7F9FB`/`#F2F4F7` surface bands, 50/50 split hero with a "pop-out" multi-device UI composite, alternating zig-zag feature showcases with circular black checkmarks, directory rows with circular blue arrow badges, and dual conversion cards). All HTML/CSS/JS, SVG icons/brand marks, and copy are 100% original—zero Hevy trademarks, proprietary screenshots, or third-party assets are copied.

---

## 2. Visual Design System

### 2.1 Color Tokens
- **Canvases & Surfaces:**
  - `--bg: #FFFFFF` (primary page canvas: hero, feature bands, comparison, shipped programs, footer)
  - `--surface: #F7F9FB` (alternating full-bleed bands: mid-page clone banner, quickstart & docs directory, pre-footer dual cards)
  - `--surface-elevated: #F2F4F7` (feature visual frames, neutral secondary buttons, social/icon circles)
- **Accents & Semantics:**
  - `--accent: #267FE8` (`--accent-hover: #1B6FD4`, `--accent-soft: #EBF4FF`) — primary CTAs, hero middle headline, active nav/tab indicators, progress chart lines, directory arrow icons
  - `--ink: #191A1B` — primary headings & high-emphasis text
  - `--ink-secondary: #4B525A` — body copy & feature descriptions
  - `--muted: #656D76` — WCAG AA compliant secondary metadata, timestamps, legal links
  - `--border: #E4E6E9` — 1px hairlines & table/directory dividers
  - `--success: #15803D`, `--success-bg: #E9F9EF`, `--success-border: #BBF7D0` — completed-set & `[ PASS ]` badges
  - `--amber: #B45309`, `--amber-bright: #FF9D28`, `--amber-bg: #FEF3C7` — warmup `W` badge & `SKIP` indicator
- **Dark Hardware / Terminal Chrome (Mockups Only):**
  - `--chrome-bg: #11161D`, `--chrome-surface: #1A212C`, `--chrome-ink: #E6EDF3`, `--chrome-border: #2B3442`

### 2.2 Typography & Layout Rhythm
- **Fonts:** `'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif` for UI/editorial copy; `'JetBrains Mono', ui-monospace, "SF Mono", Menlo, Consolas, monospace` for Python definitions, CLI commands, and QA terminal output. Loaded via Google Fonts with clean system fallbacks so offline rendering remains crisp.
- **Scale:**
  - Hero `h1`: `clamp(2.5rem, 4.6vw, 4rem)` (`64px` desktop), `font-weight: 600`, `line-height: 1.15`, 3 stacked lines (`Write Programs.` / `Verify Science.` / `Sync to Hevy.`).
  - Section `h2`: `clamp(1.85rem, 3.2vw, 2.875rem)` (`46px` desktop), `font-weight: 600`, `line-height: 1.18`.
  - Card / Sub-heading `h3`: `1.375rem`–`1.5rem`, `font-weight: 600`.
  - Body / Checklist: `1rem` (`16px`), `line-height: 1.6`.
- **Container & Radii:** Max width `1180px`, horizontal padding `24px` (`16px` on mobile). Radii: `12px` for visual containers, cards, and mockups; `10px` for primary CTA buttons; `7px` for secondary buttons; `999px` for pills and circular checkmark/arrow badges.
- **Zero Scroll-Jacking & Reduced Motion:** Subtle hover lift (`translateY(-2px)`) and focus rings only; `@media (prefers-reduced-motion: reduce)` disables transitions and animations.

---

## 3. Verified Repository Metrics (Single Source of Truth)

All numbers rendered on the landing page must match the repository's live files:
- `0` external Python dependencies (Python 3.10+ stdlib only)
- `9` deterministic QA gates (`scripts/qa_program.py`)
- `451` cached Hevy exercise templates (`data/exercise_templates.json`)
- `309` offline bibliographic records (`data/consensus_cache.json`)
- `103` primary reviewed corpus papers + `8` explicit program-citation supplements (`data/evidence_authority.json`)
- `8` fundamental movement patterns (`scripts/movement_patterns.py`)
- `3` shipped programs with exact nominal durations from `scripts/estimate_session_time.py`:
  1. `programs/starter_full_body_2x.py` — *Full-Body 2x — Strength + Polarized Cardio* (`60` min cap; Full-Body A `50 min` [40–60], Full-Body B `51 min` [41–61]; `30` work sets/wk; `9/9 PASS` including Gate 9 ASD-STE100 + BLUF)
  2. `programs/three_day_split_3x.py` — *Three-Day Split 3x — Strength & Polarized Cardio* (`60` min cap; Tuesday Upper `49 min` [39–59], Friday Anterior Lower `45 min` [36–54], Sunday Posterior `36 min` [29–43]; `48` work sets/wk; `8/9 PASS`, Gate 9 `SKIP`)
  3. `programs/upper_lower_4x.py` — *Upper / Lower 4x — Hypertrophy & Aerobic Base* (`50` min cap; Upper A `37 min` [29–44], Lower A `31 min` [25–37], Upper B `31 min` [25–37], Lower B `30 min` [24–36]; `39` work sets/wk; `8/9 PASS`, Gate 9 `SKIP`)

---

## 4. Section-by-Section Page Architecture

1. **Sticky Top Navigation (`72px`, `#FFFFFF`, `1px solid #E4E6E9` bottom border)**
   - **Left:** Original geometric SVG mark (`docs/assets/favicon.svg`) + `Hevy Program Generator` wordmark (`v1.1.0` subtle pill).
   - **Center:** `Features` (`#features`), `QA Gates` (`#qa-scorecard`), `Programs` (`#programs`), `Compare` (`#compare`), `Quickstart` (`#quickstart`).
   - **Right:** `View Live Plan` link (`./program.html` in `#267FE8`) + solid `#267FE8` `GitHub Repo` CTA button + mobile menu toggle (`aria-expanded`, `aria-controls`).
2. **Hero Section (50/50 Split on `#FFFFFF`)**
   - **Left:** 3-line stacked `h1` (*"Write Programs."* / *"Verify Science."* in `#267FE8` / *"Sync to Hevy."*), concise subtitle explaining executable Python training routines validated by 9 QA gates before syncing to Hevy, primary CTA (`Get Started` -> `#quickstart`), secondary CTA (`Inspect Live Plan` -> `./program.html`), `1px` `#E4E6E9` divider, and verified metric proof strip (`0 external deps · 9 QA gates · 451 cached templates · 309 Consensus papers`).
   - **Right:** Multi-layered "pop-out" product composite: dark Python/QA code window (`starter_full_body_2x.py` + `qa_program.py` green output) layered behind a crisp dark-bezel iPhone preview of *Full-Body A — Squat / Bench / Pull* featuring popped-out green completed-set (`1 · 3-5 @ RPE 8 · [ PASS ]`) and amber warmup (`W · 5, 5, 3`) cards extending slightly outside the bezel.
3. **Compatibility & Ecosystem Strip (`#FFFFFF`, subtle top/bottom `#E4E6E9` rules)**
   - Centered label *"Works natively with your stack & coding agent"* + crisp inline badges/SVG marks for **Python 3.10+ Stdlib**, **Hevy REST API**, **Consensus Academic**, **Claude Code**, **Cursor**, **Gemini CLI**, and **GitHub Actions**.
4. **Alternating 50/50 Feature Showcases (`#features`)**
   Each section pairs a `#F2F4F7` `12px`-rounded visual frame with a `46px` `h2`, concise lead, and checklist with solid `#191A1B` circular checkmark icons:
   - **4a. Programs as Executable Python** (Visual Left / Text Right): Declarative Python schema (`PROGRAM_METADATA`, `ROUTINES`, `CARDIO_SCHEDULE`) + 4 checklist items (Git-versioned routines, 451 cached Hevy templates, unilateral `"per side"` preservation, strict `program_loader.py` validation).
   - **4b. Interactive 9-Gate QA Scorecard (`#qa-scorecard`)** (Text Left / Visual Right): Live interactive tab switcher (`Full-Body 2x`, `3-Day Split`, `Upper / Lower 4x`) displaying all 9 deterministic gates (`PASS` / `SKIP`), session time estimates vs cap, and weekly work sets, plus an explicit note that green QA checks validate configured rules—not medical clearance or optimal programming.
   - **4c. Calibrated Session Time Simulator** (Visual Left / Text Right): Clean SVG/HTML bar visualization comparing nominal vs ±20% planning range against the `60 min` cap (`50 min` & `51 min` for Full-Body 2x) + `calibrate_session_time.py` calibration against logged workouts.
   - **4d. Offline-First Literature Grounding** (Text Left / Visual Right): Visual preview of `309` cached bibliographic records, `103` primary Consensus review papers + `8` supplements, separating study findings & population limits from coaching choices.
   - **4e. Idempotent Hevy Sync & Privacy Guardrails** (Visual Left / Text Right): Diff/reconcile flow (`PUT /v1/routines/{id}` / `POST /v1/routines`, orphan flagging, `fetch_workouts.py` gitignored JSON, `check_privacy_leaks.py` pre-commit hook).
5. **Mid-Page Clone Banner (Full-bleed `#F7F9FB`)**
   - Centered `h2`: *"Train with Version-Controlled Precision"* + copyable `git clone https://github.com/savvides/hevy-program-generator.git` pill + `Open Docs & Quickstart` CTA.
6. **Connector vs. Engine Comparison Table (`#compare`, `#FFFFFF`)**
   - Fair, balanced 6-row comparison table sourced directly from `README.md` (*Hevy ChatGPT / Claude Connector* vs *`hevy-program-generator`*) across Setup & UX, Pre-sync Validation, Session Duration, Evidence & Citations, Sync & Versioning, and Data & Portability.
7. **Shipped Programs Grid (`#programs`, `#FFFFFF`)**
   - 3-column card grid (`12px` radius, `#F7F9FB` cards with `#E4E6E9` borders) showcasing `starter_full_body_2x.py` (with direct link to `./program.html`), `three_day_split_3x.py`, and `upper_lower_4x.py`, each showing verified session counts, nominal time ranges, and QA status.
8. **Quickstart & Documentation Directory (`#quickstart`, Full-bleed `#F7F9FB`)**
   - 2-column asymmetric split:
     - **Left:** Interactive Quickstart card with `CLI Quickstart` and `AI Assistant Prompt` tabs and copy-to-clipboard buttons.
     - **Right:** Stacked `#FFFFFF` directory card (`#E4E6E9` dividers) with 4 clickable rows prefixed by circular `#267FE8` arrow badges linking to `README.md`, `docs/evidence_base.md`, `docs/nutrition_evidence_base.md`, and `docs/architecture.md` on GitHub.
9. **Pre-Footer Dual Conversion Cards (`#FFFFFF` canvas, two `#F7F9FB` cards)**
   - **Left — Offline Engine (Zero API Keys):** *"For Local Synthesis & Validation"* — synthesize, run all 9 QA gates, and render `docs/program.html` with zero keys or subscriptions (`Clone on GitHub` CTA).
   - **Right — Hevy Pro Cloud Sync:** *"For Two-Way Hevy App Sync"* — push routines and pull workout history via `HEVY_API_KEY` (`Sign Up for Hevy Pro` affiliate link `https://www.joinhevy.com/3Z4JDBZ/2CTPL/` with clear inline affiliate disclosure).
10. **Footer (`#FFFFFF`, `#E4E6E9` top divider)**
    - 5-column layout: Brand mark + GitHub link on left, plus **Engine**, **Programs**, **Evidence**, and **Project** link columns.
    - Bottom legal & compliance bar: MIT License (`Copyright (c) 2026 Philippos Savvides`), independent project notice (*"hevy-program-generator is an independent open-source project and is not officially affiliated with or endorsed by Hevy."*), affiliate disclosure, and educational / non-medical-clearance disclaimer.

---

## 5. File Structure & Technical Constraints

- **Files to Create:**
  - `docs/index.html` — Semantic HTML5 landing page
  - `docs/landing.css` — Self-contained stylesheet (`#FFFFFF` / `#F7F9FB` / `#267FE8` design tokens, responsive breakpoints for `1024px`, `768px`, `390px`, `320px`)
  - `docs/landing.js` — Vanilla JS (`Program QA Scorecard` tabs, `Quickstart` tabs, clipboard copy with fallback, mobile nav drawer with Escape & outside-click close)
  - `docs/assets/favicon.svg` — Original geometric SVG favicon & nav mark
  - `docs/assets/og-card.svg` — 1200×630 Open Graph preview card
  - `scripts/test_landing_page.py` — Zero-dependency Python stdlib `unittest` suite verifying structure, a11y, anti-drift data counts/timings, policy disclosures, CSS tokens, JS syntax, and privacy scan
- **Files to Modify:**
  - `.github/workflows/ci.yml` — Add `python3 scripts/test_landing_page.py` step to CI QA job
  - `README.md` — Add a concise link/badge to the live landing page (`https://savvides.github.io/hevy-program-generator/`)
- **Untouched Files (Hard Invariant):**
  - `docs/program.html` and `docs/program.css` must remain untouched (`python3 scripts/render_program.py --check` must pass).

---

## 6. Verification Strategy

1. **Automated Unit & Drift Tests:** `python3 scripts/test_landing_page.py` and `python3 -m unittest discover -s scripts -p "test_*.py"` (all existing 342+ tests + new landing page tests pass).
2. **Existing Repo Gates:** `qa_program.py` on all 3 programs, `render_program.py --check`, `check_import_health.py`, `check_privacy_leaks.py --all`, and `node --check docs/landing.js`.
3. **Live Headless Browser Visual & Interactive Audit:** Serve `docs/` locally over `127.0.0.1` and inspect at `1440×900`, `1024×768`, `768×1024`, `390×844`, and `320×844` for zero console/network errors, zero horizontal overflow, above-the-fold hero fit, visual polish, and full interactive tab/copy/drawer functionality.

---

## 7. Revision Note (Post-`95ebde4` Generate-First Update)

Following `95ebde4`..`c51c0d6` on `main` (which removed premade programs and `docs/program.html`, converted `programs/` into a strictly local gitignored workspace, and switched CLI scripts to generate-first defaults):
- Replaced `./program.html` and deleted `programs/*.py` links across the nav, hero, Section 7, and footer with `docs/evidence_base.md`, `#qa-scorecard`, `#quickstart`, and `scripts/*.py` links.
- Reframed Hero, Feature 4a, Feature 4b (`days_2`, `days_3`, `days_4` tabs), Feature 4c (`48 min` / `49 min`), Feature 4e, Section 7 (*Synthesize Any Split On Demand*), Section 8 (CLI quickstart), and Section 9 (`programs/program.html`) around live 2-, 3-, and 4-day `suggest_program.py` outputs (`48/49`, `43/43/37`, `37/36/44/42 min`; `30`, `36`, `48` work sets/wk; Gates 1–8 `PASS`, Gate 9 opt-in `SKIP`) and neutral lifts (`Squat (Barbell)`).
- Upgraded `scripts/test_landing_page.py` to synthesize live 2/3/4-day splits into a temporary directory via `suggest_program.py` and reject any stale premade program references across `docs/` landing assets.
