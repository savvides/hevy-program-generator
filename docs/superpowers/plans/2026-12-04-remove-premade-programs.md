# Remove Premade Programs Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Remove all premade programs (`programs/starter_full_body_2x.py`, `programs/three_day_split_3x.py`, `programs/upper_lower_4x.py`) and `docs/program.html`, make `programs/` a strictly local gitignored workspace, generalize personal-program specifics, and preserve full QA and CI coverage via synthetic test fixtures and live synthesis verification.

**Architecture:** Introduce a neutral synthetic fixture helper (`scripts/program_fixtures.py`) for unit tests, update `program_loader.py` and CLI defaults so `programs/` can contain only `.gitkeep`, lock down `programs/*` (except `.gitkeep`) and `docs/program.html` via `.gitignore` and `check_privacy_leaks.py`, replace CI shipped-program loops with temp-dir synthesis checks, and update docs to a generate-first workflow.

**Tech Stack:** Python 3 standard library only (`unittest`, `argparse`, `pathlib`, `subprocess`, `tempfile`, `compileall`), GitHub Actions, `ruff`, `mypy`.

**Spec:** [2026-12-04-remove-premade-programs-design.md](../specs/2026-12-04-remove-premade-programs-design.md)

## Global Constraints

- Python 3 standard library only; zero external runtime dependencies.
- Zero tracked files in `programs/` except `programs/.gitkeep`; no `docs/program.html`.
- Normal commits on `main`; no git history rewrite and no mutation of existing tags (`v1.1.0`).
- Preserve historical release entries (`v1.0.0`, `v1.1.0`) in `CHANGELOG.md` unchanged.
- Do not modify `.worktrees/feat-landing-page`.
- `ruff check scripts/` and `mypy scripts/` must pass cleanly.

## Review Focus

1. Running any CLI or `program_loader.resolve_program_path()` on a fresh clone with no `HEVY_PROGRAM` and no `programs/program.py` — must raise an actionable `FileNotFoundError` pointing to `suggest_program.py`, AI synthesis, `--program`, and `HEVY_PROGRAM`, never referencing `starter_full_body_2x.py`. (Pinned in Task 2: `test_program_loader.py`.)
2. Importing `test_build_routines.py` or `build_routines.py` when `programs/` contains only `.gitkeep` (via `unittest discover` or `check_import_health.py`) — must succeed without reading `programs/`. (Pinned in Task 3: `test_check_import_health.py`.)
3. Running `render_program.py` when the output parent directory does not exist yet or when `--check` targets a missing/stale file — must create parent directories on write and exit 1 cleanly on missing/stale `--check`. (Pinned in Task 3: `test_audit_regressions.py`.)
4. Staging any file under `programs/` besides `.gitkeep` (`programs/program.py`, `programs/custom.py`, `programs/program.html`) or `docs/program.html` — `check_privacy_leaks.py` must reject all of them while allowing `programs/.gitkeep`. (Pinned in Task 4: `test_check_privacy_leaks.py`.)
5. Running `suggest_program.py` without `--focus` or `--output` — must default to `focus="General Strength & Conditioning"` and write to `programs/program.py` so `program_loader.load_program()` resolves it immediately. (Pinned in Task 2: `test_suggest_program.py`.)

---

### Task 1: Create Synthetic Test Fixtures (`scripts/program_fixtures.py`)

**Files:**
- Create: `scripts/program_fixtures.py`

**Interfaces:**
- Consumes: none (Python stdlib `copy`, `pathlib`, `typing`).
- Produces:
  - `make_ste_program() -> dict[str, Any]`
  - `make_plain_program() -> dict[str, Any]`
  - `write_program_file(path: Path, program: dict[str, Any]) -> Path`

- [ ] **Step 1: Write `scripts/program_fixtures.py`**

Implement `make_ste_program()`, `make_plain_program()`, and `write_program_file(path: Path, program: dict[str, Any]) -> Path` using neutral catalog exercises (`data/exercise_templates.json`), ASD-STE100 + BLUF text (`writing_standard: "ASD-STE100"`), `session_time_cap_minutes: 60`, `min_recovery_buffer_hours: 48`, `start_time` on all routines and cardio entries, `details`, and grounded citations:
- **Monday 07:00 (`Monday — Full Body A`):**
  - `Squat (Barbell)`: `compound=True`, `warmup_reps=[5, 5, 3]`, `work_sets=3`, `reps="5"`, `rpe=8`, `rest_seconds=120`, `muscle_groups=["quadriceps", "glutes"]`
  - `Bench Press (Barbell)`: `compound=True`, `warmup_reps=[5, 5, 3]`, `work_sets=3`, `reps="5-8"`, `rpe=8`, `rest_seconds=120`, `muscle_groups=["chest", "triceps", "shoulders"]`
  - `Lat Pulldown (Cable)`: `compound=True`, `warmup_reps=[5, 5, 3]`, `work_sets=3`, `reps="8-10"`, `rpe=8`, `rest_seconds=90`, `muscle_groups=["lats", "upper_back", "biceps"]`
  - `Seated Leg Curl (Machine)`: `compound=False`, `warmup_reps=None`, `work_sets=3`, `reps="10-12"`, `rpe=9`, `rest_seconds=60`, `muscle_groups=["hamstrings"]`
  - `Plank`: `compound=False`, `warmup_reps=None`, `work_sets=3`, `reps="45s"`, `rpe=8`, `rest_seconds=45`, `muscle_groups=["abdominals"]`
- **Friday 07:00 (`Friday — Full Body B`):**
  - `Romanian Deadlift (Barbell)`: `compound=True`, `warmup_reps=[5, 5, 3]`, `work_sets=3`, `reps="6-8"`, `rpe=8`, `rest_seconds=120`, `muscle_groups=["hamstrings", "glutes"]`
  - `Overhead Press (Barbell)`: `compound=True`, `warmup_reps=[5, 5, 3]`, `work_sets=3`, `reps="5-8"`, `rpe=8`, `rest_seconds=120`, `muscle_groups=["shoulders", "triceps"]`
  - `Lunge (Dumbbell)`: `compound=False`, `warmup_reps=None`, `work_sets=3`, `reps="8 per side"`, `rpe=8`, `rest_seconds=90`, `muscle_groups=["quadriceps", "glutes"]`
  - `Seated Cable Row - V Grip (Cable)`: `compound=False`, `warmup_reps=None`, `work_sets=3`, `reps="10-12"`, `rpe=9`, `rest_seconds=75`, `muscle_groups=["upper_back", "lats", "biceps"]`
  - `Face Pull`: `compound=False`, `warmup_reps=None`, `work_sets=3`, `reps="12-15"`, `rpe=9`, `rest_seconds=60`, `muscle_groups=["shoulders", "biceps"]`
- **Cardio (`CARDIO_SCHEDULE`):** Tuesday `07:00` (`Zone 2`, `Stationary Bike`, 45 min), Wednesday `07:00` (`VO2 Max 4x4`, `Stationary Bike`, 40 min), Sunday `09:00` (`Zone 2`, `Stationary Bike`, 60 min).
- **Citations included:** `Grgic et al. 2022`, `Currier et al. 2026`, `McGill 2010`, `Seiler 2010`, `Milanović et al. 2015`, `Schumann et al. 2022` (plus `Andersen et al. 2017` if referenced in cues).
- **STE & export rules:** Every prose section starts with `BLUF:`; sentences ≤20 words, active voice, no banned words (`check_writing_standard.py`); exercise `notes` ≤140 chars and exported Hevy notes ≤250 chars.
- **`make_plain_program()`:** Deep copy of `make_ste_program()` with `writing_standard` popped from `PROGRAM_METADATA`.
- **`write_program_file(path: Path, program: dict[str, Any]) -> Path`:** Writes `PROGRAM_METADATA`, `ROUTINES`, and `CARDIO_SCHEDULE` via `repr` (excluding `_file_path`), creates parent directories if missing, and returns `path`.

- [ ] **Step 2: Verify both fixtures pass all QA gates and `test_build_routines.py`**

Run:
```bash
python3 -c '
import tempfile, subprocess, sys
from pathlib import Path
sys.path.insert(0, "scripts")
from program_fixtures import make_ste_program, make_plain_program, write_program_file
with tempfile.TemporaryDirectory() as d:
    ste = write_program_file(Path(d) / "ste.py", make_ste_program())
    plain = write_program_file(Path(d) / "plain.py", make_plain_program())
    for p, g9 in ((ste, "[ PASS ]"), (plain, "[ SKIP ]")):
        r = subprocess.run([sys.executable, "scripts/qa_program.py", "--program", str(p)], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout + r.stderr
        assert g9 in [l for l in r.stdout.splitlines() if "9. WRITING" in l][0], r.stdout
        t = subprocess.run([sys.executable, "scripts/test_build_routines.py", "--program", str(p)], capture_output=True, text=True)
        assert t.returncode == 0, t.stdout + t.stderr
print("FIXTURES OK")
'
```
Expected: `FIXTURES OK` with exit code 0.

- [ ] **Step 3: Commit**

```bash
git add scripts/program_fixtures.py
git commit -m "test: add neutral synthetic program fixtures helper"
```

---

### Task 2: Update Program Resolution and CLI Defaults

**Files:**
- Modify: `scripts/program_loader.py:224-265`
- Modify: `scripts/suggest_program.py:314-325,458-495`
- Modify: `scripts/render_program.py:13-15,107-125`
- Modify: `scripts/build_routines.py:421-425`
- Test: `scripts/test_program_loader.py:58-177`, `scripts/test_suggest_program.py:24-177,275-312`, `scripts/test_setup_hevy.py:92-112`

**Interfaces:**
- Consumes: `program_fixtures.make_ste_program`, `program_fixtures.write_program_file`.
- Produces:
  - `program_loader.resolve_program_path(explicit_path: Optional[str] = None) -> Path` (3-tier resolution + actionable `FileNotFoundError`)
  - `suggest_program.DEFAULT_FOCUS = "General Strength & Conditioning"` and default `--output` `REPO_ROOT / "programs" / "program.py"`
  - `render_program.main()` (`--program` default `None`, `--output` default `ROOT / "programs/program.html"`)

- [ ] **Step 1: Write failing tests in `test_program_loader.py`, `test_suggest_program.py`, and `test_setup_hevy.py`**

1. In `scripts/test_program_loader.py`:
   - Replace `"programs/starter_full_body_2x.py"` in `test_optional_context_preserves_unknown_and_reported_values` and `test_invalid_optional_context_returns_schema_errors` with `make_ste_program()` (or temp `write_program_file`).
   - Update `test_hevy_program_env_valid` to load a temp fixture via `HEVY_PROGRAM`.
   - Update `test_load_dotenv_sets_hevy_program_without_overriding` to use `programs/program.py` instead of `programs/upper_lower_4x.py`.
   - Add `test_missing_default_program_raises_actionable_error`:
     ```python
     def test_missing_default_program_raises_actionable_error(self):
         with tempfile.TemporaryDirectory() as directory:
             fake_loader = Path(directory) / "scripts" / "program_loader.py"
             fake_loader.parent.mkdir()
             with mock.patch.object(program_loader, "__file__", str(fake_loader)), \
                     mock.patch.dict(os.environ, {}, clear=True):
                 with self.assertRaisesRegex(FileNotFoundError, "suggest_program\\.py"):
                     program_loader.resolve_program_path()
     ```
2. In `scripts/test_suggest_program.py`:
   - Replace `"Men 40+ Hypertrophy"` / `"Men 40+ Joint Health"` test strings with `"Adults 50+ Hypertrophy"` / `"General Strength & Conditioning"`.
   - Add `test_cli_defaults_to_general_focus_and_programs_program_py`: mock `REPO_ROOT` to a temp directory, invoke `suggest_program.main(["--days", "2", "--no-qa"])`, assert `tmp_root / "programs" / "program.py"` exists and `PROGRAM_METADATA["target_demographic"] == "General Strength & Conditioning"`.
3. In `scripts/test_setup_hevy.py`:
   - Replace `HEVY_PROGRAM=programs/upper_lower_4x.py` with `HEVY_PROGRAM=programs/program.py`.

- [ ] **Step 2: Run targeted tests to verify the new tests fail**

Run: `python3 -m unittest scripts/test_program_loader.py scripts/test_suggest_program.py scripts/test_setup_hevy.py`
Expected: FAIL on `test_missing_default_program_raises_actionable_error` and `test_cli_defaults_to_general_focus_and_programs_program_py`.

- [ ] **Step 3: Update `program_loader.py`, `suggest_program.py`, `render_program.py`, and `build_routines.py`**

1. `scripts/program_loader.py` (`resolve_program_path`): remove the `programs/starter_full_body_2x.py` fallback block; raise `FileNotFoundError` telling the user no active program was found and instructing them to generate `programs/program.py` with `python3 scripts/suggest_program.py --days 3` (or ask their AI assistant), pass `--program <path>`, or set `HEVY_PROGRAM`.
2. `scripts/suggest_program.py`: define `DEFAULT_FOCUS = "General Strength & Conditioning"`, use it as the default for `generate_program_code(..., focus: str = DEFAULT_FOCUS)` and `--focus`, and set default `--output` to `REPO_ROOT / "programs" / "program.py"` (updating `--output` help text accordingly).
3. `scripts/render_program.py`: remove `DEFAULT_PROGRAM`, set `--program` `default=None`, set `--output` `default=ROOT / "programs/program.html"`, and call `args.output.parent.mkdir(parents=True, exist_ok=True)` before `args.output.write_text(expected)`.
4. `scripts/build_routines.py`: update `--program` help text to `"Path to training program python file (default: HEVY_PROGRAM or programs/program.py)"`.

- [ ] **Step 4: Run targeted tests to verify they pass**

Run: `python3 -m unittest scripts/test_program_loader.py scripts/test_suggest_program.py scripts/test_setup_hevy.py`
Expected: PASS (exit 0).

- [ ] **Step 5: Commit**

```bash
git add scripts/program_loader.py scripts/suggest_program.py scripts/render_program.py scripts/build_routines.py scripts/test_program_loader.py scripts/test_suggest_program.py scripts/test_setup_hevy.py
git commit -m "refactor: remove starter fallback and update program CLI defaults"
```

---

### Task 3: Migrate `test_build_routines.py`, `check_import_health.py`, and Remaining Tests Off `programs/*.py`

**Files:**
- Modify: `scripts/test_build_routines.py:23-35,348-416,440-456`
- Modify: `scripts/check_import_health.py:79-90`
- Modify: `scripts/test_check_import_health.py:22-33`
- Modify: `scripts/test_audit_regressions.py`
- Modify: `scripts/test_writing_standard.py:204-217`
- Modify: `scripts/test_eval_evidence_grounding.py:20-56,349-355`
- Modify: `scripts/test_evidence_authority.py:97-102`
- Modify: `scripts/test_recovery_interference.py:42-46`

**Interfaces:**
- Consumes: `program_fixtures` (`make_ste_program`, `make_plain_program`, `write_program_file`), `suggest_program.generate_program_code`.
- Produces: lazy-loading `test_build_routines.py` (`_load_active_program(program_path: Optional[str] = None) -> None`) safe to import when `programs/` is empty.

- [ ] **Step 1: Update `scripts/test_build_routines.py` and `scripts/check_import_health.py`**

1. In `scripts/test_build_routines.py`:
   - Initialize module globals lazily (`PROGRAM_PATH = None`, `ACTIVE_PROG = {}`, `METADATA = {}`, `ROUTINES = []`) and add `_load_active_program(program_path: Optional[str] = None) -> None` to populate them; call `_load_active_program(_parse_program_path())` at the start of `run()`.
   - Delete `test_friday_vo2_and_sunday_strength_schedule` and `test_three_day_split_schedule`.
2. In `scripts/check_import_health.py`:
   - Filter `SOURCE_DIRS` to `[d for d in SOURCE_DIRS if d.is_dir()]` before calling `compileall.compile_dir(...)`.

- [ ] **Step 2: Update the remaining test files to use `program_fixtures` and live `suggest_program`**

1. `scripts/test_check_import_health.py`: remove `self.assertIn("three_day_split_3x.py", names)`; assert `test_build_routines.py` is in `names`, passes `check_file()`, and verify `python_files()` collects `.py` files from a temporary `programs/` dir via patched `SOURCE_DIRS`.
2. `scripts/test_audit_regressions.py`:
   - Replace `load_program("programs/starter_full_body_2x.py")` with `make_ste_program()` / `write_program_file(...)` temp files.
   - Replace `"Men 40+ Hypertrophy"` with `"Adults 50+ Hypertrophy"` and `"Box Squat (Barbell)"` with `"Squat (Barbell)"`.
   - Update `TestQaGateFailurePaths.test_valid_programs_exit_zero_and_a_skipped_gate_is_not_shown_as_pass` to test temp STE (`[ PASS ]` on Gate 9) and temp plain (`[ SKIP ]` on Gate 9) fixture files.
   - Update `test_readable_plan_includes_all_sets_and_detects_drift` to pass `--program <temp_ste_path>`, verify `render_program.py` creates missing parent directories when writing `--output <nested/dir/program.html>`, and verify `--check` exits 1 cleanly when the output file is missing or stale.
   - Update `ACTIVE_PROGRAM` in `TestHevySyncEndToEnd` to create a temp STE program in `setUp()`.
3. `scripts/test_writing_standard.py`: test `cws.main` against temp files written from `make_ste_program()` (`PASS:`) and `make_plain_program()` (`SKIP:`).
4. `scripts/test_eval_evidence_grounding.py`: replace `STARTER_PROG` / `THREE_DAY_PROG` with temp files from `make_ste_program()` and synthesized 3-day output (`generate_program_code(days=3)`).
5. `scripts/test_evidence_authority.py`: replace `programs/starter_full_body_2x.py` in `test_evaluation_fails_closed_on_bad_authority` with a temp file from `make_ste_program()`.
6. `scripts/test_recovery_interference.py`: replace `glob("programs/*.py")` in `test_program_schedules_pass` with `suggest_program.generate_program_code(days=d)` for `d in (2, 3, 4)`.

- [ ] **Step 3: Run the unit test suite and import-health gate**

Run:
```bash
python3 -m unittest discover -s scripts -p "test_*.py" && python3 scripts/check_import_health.py
```
Expected: All unit tests PASS and `check_import_health.py` exits 0.

- [ ] **Step 4: Commit**

```bash
git add scripts/test_build_routines.py scripts/check_import_health.py scripts/test_check_import_health.py scripts/test_audit_regressions.py scripts/test_writing_standard.py scripts/test_eval_evidence_grounding.py scripts/test_evidence_authority.py scripts/test_recovery_interference.py
git commit -m "test: migrate test suite and import gate off premade programs"
```

---

### Task 4: Remove Premade Programs and `docs/program.html`; Enforce Private `programs/` Boundary

**Files:**
- Delete: `programs/starter_full_body_2x.py`, `programs/three_day_split_3x.py`, `programs/upper_lower_4x.py`, `docs/program.html`
- Create: `programs/.gitkeep`
- Modify: `.gitignore:6-8`
- Modify: `scripts/check_privacy_leaks.py:21-28,250-255`
- Test: `scripts/test_check_privacy_leaks.py:22-46`

**Interfaces:**
- Produces: `check_privacy_leaks.FORBIDDEN_FILE_PATTERNS` blocking `^programs/(?!(\.gitkeep)$).+` and `^docs/program\.html$`.

- [ ] **Step 1: Write failing tests in `scripts/test_check_privacy_leaks.py`**

Update `test_allowed_file_paths` and `test_forbidden_custom_program`:
- Assert `cpl.check_file_path("programs/.gitkeep") == []` and remove `programs/starter_full_body_2x.py` from allowed paths.
- Assert `cpl.check_file_path` returns errors for `programs/program.py`, `programs/custom.py`, `programs/program.html`, and `docs/program.html`.

- [ ] **Step 2: Run privacy tests to verify failure**

Run: `python3 -m unittest scripts/test_check_privacy_leaks.py`
Expected: FAIL on `programs/custom.py`, `programs/program.html`, and `docs/program.html`.

- [ ] **Step 3: Update `check_privacy_leaks.py`, `.gitignore`, add `programs/.gitkeep`, and delete premade files**

1. In `scripts/check_privacy_leaks.py`:
   - Replace `(re.compile(r"^programs/program\.py$", re.IGNORECASE), ...)` with:
     - `(re.compile(r"^programs/(?!(\.gitkeep)$).+", re.IGNORECASE), "Personal or local program artifact (programs/*)")`
     - `(re.compile(r"^docs/program\.html$", re.IGNORECASE), "Rendered personal HTML plan (docs/program.html)")`
   - Update remediation line 252 to reference `gitignored 'programs/' (e.g., 'programs/program.py')`.
2. In `.gitignore`: replace `programs/program.py` with `programs/*` and `!programs/.gitkeep`, and add `docs/program.html`.
3. Create empty `programs/.gitkeep`.
4. Remove `programs/starter_full_body_2x.py`, `programs/three_day_split_3x.py`, `programs/upper_lower_4x.py`, and `docs/program.html` via `git rm`.

- [ ] **Step 4: Run tests and full privacy/import checks**

Run:
```bash
python3 -m unittest discover -s scripts -p "test_*.py" && python3 scripts/check_privacy_leaks.py --all && python3 scripts/check_import_health.py
```
Expected: All unit tests PASS, `check_privacy_leaks.py --all` reports ZERO leaks, `check_import_health.py` exits 0.

- [ ] **Step 5: Commit**

```bash
git add .gitignore programs/.gitkeep scripts/check_privacy_leaks.py scripts/test_check_privacy_leaks.py
git commit -m "feat!: remove premade programs and enforce private programs workspace"
```

---

### Task 5: Update CI Workflow (`.github/workflows/ci.yml`)

**Files:**
- Modify: `.github/workflows/ci.yml:27-43,108-112`

- [ ] **Step 1: Update `.github/workflows/ci.yml`**

1. Replace the `for program in programs/*.py` QA loop, `render_program.py --check`, and `for program in programs/*.py` `test_build_routines.py` loop with an end-to-end temp-dir synthesis step (`tmp_dir=$(mktemp -d)` with `trap 'rm -rf "$tmp_dir"' EXIT`, running `suggest_program.py --days $d --output "$tmp_dir/prog_${d}.py"` for `d in 2 3 4`, `test_build_routines.py --program "$tmp_dir/prog_${d}.py"`, and `render_program.py --program "$tmp_dir/prog_2.py" --output "$tmp_dir/plan.html"` + `--check`), alongside `python3 scripts/test_audit_regressions.py`.
2. Change `ruff check --output-format=github scripts/ programs/` to `ruff check --output-format=github scripts/` and `mypy scripts/ programs/` to `mypy scripts/`.

- [ ] **Step 2: Run the exact CI synthesis and lint/type commands locally**

Run:
```bash
tmp_dir=$(mktemp -d) && trap 'rm -rf "$tmp_dir"' EXIT && \
for d in 2 3 4; do
  python3 scripts/suggest_program.py --days "$d" --output "$tmp_dir/prog_${d}.py"
  python3 scripts/test_build_routines.py --program "$tmp_dir/prog_${d}.py"
done && \
python3 scripts/render_program.py --program "$tmp_dir/prog_2.py" --output "$tmp_dir/plan.html" && \
python3 scripts/render_program.py --program "$tmp_dir/prog_2.py" --output "$tmp_dir/plan.html" --check && \
ruff check scripts/ && mypy scripts/
```
Expected: Exit code 0 across all synthesized splits, HTML check, `ruff`, and `mypy`.

- [ ] **Step 3: Commit**

```bash
git add .github/workflows/ci.yml
git commit -m "ci: test live 2/3/4-day synthesis and lint scripts only"
```

---

### Task 6: Update Documentation, Templates, and Changelog; Final Verification

**Files:**
- Modify: `README.md`
- Modify: `AGENTS.md`
- Modify: `GEMINI.md`
- Modify: `CLAUDE.md`
- Modify: `.cursorrules`
- Modify: `docs/architecture.md`
- Modify: `.env.example`
- Modify: `CONTRIBUTING.md`
- Modify: `CHANGELOG.md`

- [ ] **Step 1: Update documentation and configuration templates**

1. `README.md`: update Quick Start to generate `programs/program.py` first (`python3 scripts/suggest_program.py --days 3`, or via an AI assistant), then run `qa_program.py`, `render_program.py` (`programs/program.html`), and `build_routines.py`. Remove references to `starter_full_body_2x.py`, `three_day_split_3x.py`, `upper_lower_4x.py`, and `docs/program.html`. Generalize schema snippet and natural-language prompt example (neutral lifts like `Squat (Barbell)`, `Leg Curl (Machine)`, focus `"General Strength & Conditioning"`), and rephrase the demographic-inference policy note without `"Men 40+"`.
2. `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.cursorrules`: remove shipped program names and `docs/program.html`; document `programs/` as a gitignored local workspace (`programs/program.py` default, `programs/program.html` rendered plan); update `AGENTS.md` schema snippet to neutral generic lifts/focus and describe Gate 9 `writing_standard = "ASD-STE100"` opt-in without referencing a starter program; update `ruff` and `mypy` commands to target `scripts/`.
3. `docs/architecture.md`: update Mermaid diagram and program resolution section to three tiers (no starter fallback), update privacy section for `programs/*` (except `.gitkeep`) and `docs/program.html`, and replace any shipped-program wording.
4. `.env.example` and `CONTRIBUTING.md`: point `.env.example` to `programs/program.py`; update `CONTRIBUTING.md` to forbid committing files in `programs/` (except `.gitkeep`) and align verification commands.
5. `CHANGELOG.md`: leave `v1.0.0` and `v1.1.0` sections untouched; add an `[Unreleased]` section at the top documenting the removal of premade programs, the private `programs/` workspace, and updated CLI defaults.

- [ ] **Step 2: Run all 7 verification criteria from the spec**

Run:
```bash
git ls-files programs/ docs/program.html && \
python3 scripts/check_privacy_leaks.py --all && \
python3 scripts/check_import_health.py && \
python3 -m unittest discover -s scripts -p "test_*.py" && \
ruff check scripts/ && mypy scripts/ && \
tmp_dir=$(mktemp -d) && trap 'rm -rf "$tmp_dir"' EXIT && \
for d in 2 3 4; do
  python3 scripts/suggest_program.py --days "$d" --output "$tmp_dir/prog_${d}.py"
  python3 scripts/test_build_routines.py --program "$tmp_dir/prog_${d}.py"
done && \
python3 scripts/render_program.py --program "$tmp_dir/prog_2.py" --output "$tmp_dir/plan.html" && \
python3 scripts/render_program.py --program "$tmp_dir/prog_2.py" --output "$tmp_dir/plan.html" --check
```
Plus stale-reference check:
```bash
grep -rnE "starter_full_body_2x|three_day_split_3x|upper_lower_4x|docs/program\.html|Men 40\+" --exclude-dir=.git --exclude-dir=__pycache__ --exclude-dir=.worktrees --exclude-dir=.mypy_cache --exclude-dir=.ruff_cache .
```
Expected: `git ls-files` outputs only `programs/.gitkeep`; all checks and synthesis tests pass; stale-reference `grep` matches only historical `CHANGELOG.md` release entries and the 2026-12-04 spec/plan docs.

- [ ] **Step 3: Commit**

```bash
git add README.md AGENTS.md GEMINI.md CLAUDE.md .cursorrules docs/architecture.md .env.example CONTRIBUTING.md CHANGELOG.md
git commit -m "docs: update workflow and privacy docs for local-only programs"
```
