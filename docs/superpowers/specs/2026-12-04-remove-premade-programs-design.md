# Remove Premade Programs Design Spec

**Date:** 2026-12-04
**Status:** Proposed

## Goal

Remove every premade training program (`programs/starter_full_body_2x.py`, `programs/three_day_split_3x.py`, `programs/upper_lower_4x.py`) and the pre-rendered plan (`docs/program.html`) from the repository. Convert `programs/` into a strictly local, gitignored workspace, generalize leftover personal-program specifics in scripts and documentation, and keep full QA and CI coverage through synthetic test fixtures and live synthesis checks.

## Non-Goals

- Do not rewrite git history or mutate existing tags (`v1.1.0` stays intact).
- Do not edit historical release sections in `CHANGELOG.md`.
- Do not modify the separate gitignored worktree at `.worktrees/feat-landing-page`.

---

## Section 1: Privacy Boundary, `programs/` Workspace, and CLI Defaults

### Files Removed from Git

- `programs/starter_full_body_2x.py`
- `programs/three_day_split_3x.py`
- `programs/upper_lower_4x.py`
- `docs/program.html`

### Private Workspace and Leak Prevention

1. Add `programs/.gitkeep` so fresh clones contain the `programs/` directory.
2. Update `.gitignore`:
   - Replace `programs/program.py` with:
     ```gitignore
     programs/*
     !programs/.gitkeep
     ```
   - Add `docs/program.html`.
3. Update `scripts/check_privacy_leaks.py`:
   - Replace the `^programs/program\.py$` rule in `FORBIDDEN_FILE_PATTERNS` with `^programs/(?!(\.gitkeep)$).+`, matching the existing `data/workouts/` rule.
   - Add `^docs/program\.html$` to `FORBIDDEN_FILE_PATTERNS` so a rendered plan cannot be staged or committed.
   - Update remediation messages to state that all custom programs live under gitignored `programs/` (with `programs/program.py` as the default local entry point).

### Program Resolution and CLI Defaults

1. **`scripts/program_loader.py`:**
   - Remove the `programs/starter_full_body_2x.py` fallback from `resolve_program_path()`.
   - Resolve programs in three steps:
     1. Explicit `--program <path>` argument.
     2. `HEVY_PROGRAM` environment variable (including `.env`).
     3. Local private `programs/program.py`.
   - When no step resolves a file, raise `FileNotFoundError` with an actionable message instructing the user to run `python3 scripts/suggest_program.py --days 3`, ask their AI assistant to synthesize `programs/program.py`, pass `--program <path>`, or set `HEVY_PROGRAM`.
2. **`scripts/suggest_program.py`:**
   - Change default `--focus` from `"Men 40+ Joint Health"` to `"General Strength & Conditioning"`.
   - Change default `--output` from `programs/suggested_program.py` to `programs/program.py` so a synthesized program works immediately with `qa_program.py`, `render_program.py`, and `build_routines.py` without extra flags.
3. **`scripts/render_program.py`:**
   - Remove `DEFAULT_PROGRAM = "programs/starter_full_body_2x.py"`.
   - Default `--program` to `None` so `load_program(args.program)` resolves via `program_loader.py`.
   - Change default `--output` from `docs/program.html` to `programs/program.html` (gitignored alongside `programs/program.py`), creating parent directories if needed before writing.
   - Keep `docs/program.css` as the shared stylesheet template embedded by `render_program.py`.
4. **`scripts/build_routines.py`:**
   - Update `--program` help text to `(default: HEVY_PROGRAM or programs/program.py)`.
   - Keep the existing import-time `try/except (FileNotFoundError, ValueError, ImportError)` guard so importing `build_routines` succeeds when no local program exists.

---

## Section 2: Test Fixtures, Gate Script Fixes, and CI Pipeline

### Synthetic Test Fixture Helper

Create `scripts/program_fixtures.py` (named without a `test_` prefix so `unittest discover` does not collect it as a test module, while `check_import_health.py` still verifies it). It contains only neutral, generic exercises and zero personal program data, exporting:

- `make_ste_program()`: returns a complete, schema-valid 2-day program dictionary using standard catalog lifts (e.g., Back Squat, Bench Press, Lat Pulldown, Romanian Deadlift, Overhead Press, Seated Cable Row, Split Squat, Plank) that declares `writing_standard: "ASD-STE100"`, includes `start_time`, `"per side"` unilateral reps, `details`, and grounded citations passing all 9 QA gates (`[ PASS ]` on Gate 9).
- `make_plain_program()`: returns a minimal valid program dictionary without `writing_standard` (`[ SKIP ]` on Gate 9).
- `write_program_file(path, program)`: serializes a program dictionary to a valid Python module on disk.

### Gate and Script Fixes

1. **`scripts/test_build_routines.py`:**
   - Stop calling `load_program(PROGRAM_PATH)` at module import time so `check_import_health.py` and `unittest discover` pass when `programs/` contains only `.gitkeep`. Load the target program lazily inside `main()` or the active test runner.
   - Remove the two personal-split regression tests (`test_friday_vo2_and_sunday_strength_schedule` and `test_three_day_split_schedule`).
   - Retain all generic tests covering catalog resolution, payload structure, reconcile matching, supersets, warmups, RPE bounds, volume, and session duration.
2. **`scripts/check_import_health.py` and `scripts/test_check_import_health.py`:**
   - Guard `compileall.compile_dir` with `d.is_dir()` while preserving inspection of `scripts/` and any local `programs/*.py`.
   - Update `scripts/test_check_import_health.py` to remove the `"three_day_split_3x.py"` assertion and verify `programs/` discovery using a temporary directory fixture.

### Unit Test Updates

Update existing tests to consume `scripts/program_fixtures.py` or live `suggest_program.py` temporary outputs instead of shipped files in `programs/`:

- `scripts/test_program_loader.py`: use synthetic temporary files for `load_program()` and `HEVY_PROGRAM` resolution tests, and test the actionable `FileNotFoundError` when neither `HEVY_PROGRAM` nor `programs/program.py` exists.
- `scripts/test_audit_regressions.py`: replace `starter_full_body_2x.py`, `three_day_split_3x.py`, and `upper_lower_4x.py` paths with `program_fixtures` temporary files, and verify `render_program.py --check` against a temporary HTML output path.
- `scripts/test_writing_standard.py`: replace shipped program paths with `make_ste_program()` and `make_plain_program()`.
- `scripts/test_eval_evidence_grounding.py`: replace `STARTER_PROG` and `THREE_DAY_PROG` with `program_fixtures` temporary files.
- `scripts/test_evidence_authority.py`: replace `programs/starter_full_body_2x.py` with a `program_fixtures` temporary file.
- `scripts/test_recovery_interference.py`: test live 2-, 3-, and 4-day schedules produced by `suggest_program` instead of globbing `programs/*.py`.
- `scripts/test_check_privacy_leaks.py`: assert `programs/.gitkeep` is allowed while any other file under `programs/` (such as `programs/program.py`, `programs/custom.py`, or `programs/program.html`) and `docs/program.html` are rejected.
- `scripts/test_setup_hevy.py`: replace `HEVY_PROGRAM=programs/upper_lower_4x.py` with `HEVY_PROGRAM=programs/program.py`.
- `scripts/test_suggest_program.py`: align assertions with the new default `--focus` (`"General Strength & Conditioning"`) and default `--output` (`programs/program.py`).

### CI Pipeline (`.github/workflows/ci.yml`)

- Remove the `for program in programs/*.py` loops and the `render_program.py --check` call against `docs/program.html`.
- Add an end-to-end synthesis verification step using a temporary directory:
  - Synthesize 2-, 3-, and 4-day programs via `scripts/suggest_program.py` (which executes all 9 gates in `qa_program.py` pre-flight).
  - Run `python3 scripts/test_build_routines.py --program` on each synthesized program.
  - Render an HTML plan to a temporary file via `scripts/render_program.py` and verify it with `--check`.
- Update lint and type-check commands from `ruff check --output-format=github scripts/ programs/` and `mypy scripts/ programs/` to `ruff check --output-format=github scripts/` and `mypy scripts/`, because `programs/` has no tracked Python files and `mypy` errors on an empty directory.

---

## Section 3: Documentation and Personal-Detail Cleanup

Update repository documentation and configuration templates to reflect the generate-first workflow and remove personal-program specifics:

- **`README.md`:** Update Quick Start to generate a local program first (`python3 scripts/suggest_program.py --days 3` to `programs/program.py`, or via an AI assistant), then run `qa_program.py`, `render_program.py` (`programs/program.html`), and `build_routines.py`. Remove references to `starter_full_body_2x.py`, `three_day_split_3x.py`, `upper_lower_4x.py`, and `docs/program.html`. Replace personal examples (`Men 40+`, `Box Squat (Barbell)`, `Hip Abduction (Machine)`, and `"my 2-day starter program"`) with neutral generic examples, and rephrase the demographic-inference policy note without referencing `"Men 40+"`.
- **`AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.cursorrules`:** Remove shipped program references and `docs/program.html`; document `programs/` as a gitignored local workspace (`programs/program.py` default, `programs/program.html` rendered plan); update the `AGENTS.md` schema snippet to neutral generic lifts and focus; explain Gate 9 `writing_standard = "ASD-STE100"` opt-in without citing a default starter program; update `ruff` and `mypy` commands to target `scripts/`.
- **`docs/architecture.md`:** Update the architecture diagram and program resolution order to three tiers (CLI argument, `HEVY_PROGRAM`, `programs/program.py` with no fallback file), and update the privacy section to note that all `programs/*` files (except `.gitkeep`) and `docs/program.html` are blocked.
- **`.env.example`:** Update the `HEVY_PROGRAM` comment and example path to `programs/program.py`.
- **`CONTRIBUTING.md`:** Forbid committing personal programs under `programs/*` and update verification commands for a repo with no tracked programs.
- **`CHANGELOG.md`:** Preserve existing released version entries (`v1.0.0`, `v1.1.0`) unchanged, and add an `[Unreleased]` section summarizing the removal of premade programs, the private `programs/` workspace, and updated CLI defaults.

---

## Verification Criteria

The implementation is complete when all of the following pass:

1. `git ls-files programs/ docs/program.html` returns only `programs/.gitkeep`.
2. `python3 scripts/check_privacy_leaks.py --all` exits 0.
3. `python3 scripts/check_import_health.py` exits 0.
4. `python3 -m unittest discover -s scripts -p "test_*.py"` passes all unit tests.
5. End-to-end synthesis of 2-, 3-, and 4-day programs into a temporary directory passes `suggest_program.py` pre-flight (`qa_program.py`), `test_build_routines.py --program`, and `render_program.py` + `--check`.
6. `ruff check scripts/` and `mypy scripts/` pass cleanly.
7. A repository grep finds zero remaining references to `starter_full_body_2x`, `three_day_split_3x`, `upper_lower_4x`, `docs/program.html`, or `Men 40+` outside historical `CHANGELOG.md` release notes and this spec.
