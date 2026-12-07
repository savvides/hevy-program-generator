#!/usr/bin/env python3
"""Unit tests for the GitHub Pages landing page assets and site artifacts."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
DOCS_DIR = REPO_ROOT / "docs"
DATA_DIR = REPO_ROOT / "data"
ASSETS_DIR = DOCS_DIR / "assets"
FAVICON_PATH = ASSETS_DIR / "favicon.svg"
OG_CARD_PATH = ASSETS_DIR / "og-card.svg"
INDEX_HTML_PATH = DOCS_DIR / "index.html"
LANDING_CSS_PATH = DOCS_DIR / "landing.css"
LANDING_JS_PATH = DOCS_DIR / "landing.js"

sys.path.insert(0, str(SCRIPTS_DIR))
import check_privacy_leaks  # noqa: E402
import estimate_session_time  # noqa: E402
import program_loader  # noqa: E402

SYNTHESIS_DAY_COUNTS = (2, 3, 4)
FORBIDDEN_PREMADE_TERMS = (
    "starter_full_body_2x",
    "three_day_split_3x",
    "upper_lower_4x",
    "docs/program.html",
    "./program.html",
    "Men 40+",
    "Box Squat",
)


class _LandingPageParser(HTMLParser):
    """Collect structural, ARIA, link, and attribute metadata from HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.elements: list[tuple[str, dict[str, Optional[str]]]] = []
        self.title_parts: list[str] = []
        self._in_title = False
        self.text_parts: list[str] = []
        self._skip_text_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, Optional[str]]]) -> None:
        attr_map = dict(attrs)
        self.elements.append((tag, attr_map))
        if tag == "title":
            self._in_title = True
        if tag in ("script", "style"):
            self._skip_text_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        if tag in ("script", "style") and self._skip_text_depth > 0:
            self._skip_text_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_parts.append(data)
        if self._skip_text_depth == 0:
            self.text_parts.append(data)


def _parse_index_html() -> tuple[str, _LandingPageParser]:
    raw = INDEX_HTML_PATH.read_text(encoding="utf-8")
    parser = _LandingPageParser()
    parser.feed(raw)
    parser.close()
    return raw, parser


class BrandSvgAssetsTests(unittest.TestCase):
    """Verify brand SVG assets exist, parse as valid XML, and carry required metadata."""

    def test_favicon_svg_exists_and_valid_xml(self) -> None:
        self.assertTrue(FAVICON_PATH.is_file(), f"Missing favicon asset: {FAVICON_PATH}")
        raw = FAVICON_PATH.read_text(encoding="utf-8")
        self.assertIn("<svg", raw)
        root = ET.fromstring(raw)
        self.assertTrue(root.tag.endswith("svg"))
        self.assertEqual(root.attrib.get("viewBox"), "0 0 64 64")
        self.assertIn("#267FE8", raw)

    def test_og_card_svg_exists_and_valid_xml(self) -> None:
        self.assertTrue(OG_CARD_PATH.is_file(), f"Missing OG card asset: {OG_CARD_PATH}")
        raw = OG_CARD_PATH.read_text(encoding="utf-8")
        self.assertIn("<svg", raw)
        root = ET.fromstring(raw)
        self.assertTrue(root.tag.endswith("svg"))
        self.assertEqual(root.attrib.get("viewBox"), "0 0 1200 630")
        self.assertIn("#267FE8", raw)
        self.assertIn("Hevy Program Generator", raw)
        self.assertIn("Executable Training Programs · 9 QA Gates · Hevy Sync", raw)
        for pill in ("0 External Deps", "451 Templates", "309 Papers"):
            self.assertIn(pill, raw)


class LandingHtmlStructureTests(unittest.TestCase):
    """Verify semantic HTML5 structure, metadata, links, and security invariants."""

    def test_index_html_exists_and_core_landmarks(self) -> None:
        self.assertTrue(INDEX_HTML_PATH.is_file(), f"Missing landing page: {INDEX_HTML_PATH}")
        _, parser = _parse_index_html()

        tags = [tag for tag, _ in parser.elements]
        self.assertEqual(tags.count("h1"), 1, "Landing page must have exactly one <h1>")
        self.assertTrue("".join(parser.title_parts).strip(), "<title> must be non-empty")
        self.assertIn("nav", tags)
        self.assertIn("footer", tags)

        has_meta_desc = any(
            tag == "meta"
            and attrs.get("name") == "description"
            and bool((attrs.get("content") or "").strip())
            for tag, attrs in parser.elements
        )
        self.assertTrue(has_meta_desc, "Missing non-empty <meta name='description'>")

        has_og_title = any(
            tag == "meta"
            and attrs.get("property") == "og:title"
            and bool((attrs.get("content") or "").strip())
            for tag, attrs in parser.elements
        )
        self.assertTrue(has_og_title, "Missing non-empty <meta property='og:title'>")

        has_skip_link = any(
            tag == "a" and attrs.get("href") == "#main-content"
            for tag, attrs in parser.elements
        )
        self.assertTrue(has_skip_link, "Missing skip link href='#main-content'")

        has_main = any(
            tag == "main" and attrs.get("id") == "main-content"
            for tag, attrs in parser.elements
        )
        self.assertTrue(has_main, "Missing <main id='main-content'>")

        ids = {attrs.get("id") for _, attrs in parser.elements if attrs.get("id")}
        for required_id in (
            "features",
            "qa-scorecard",
            "programs",
            "compare",
            "quickstart",
            "nav-menu",
        ):
            self.assertIn(required_id, ids, f"Missing required element id='{required_id}'")

        classes = {
            cls
            for _, attrs in parser.elements
            for cls in (attrs.get("class") or "").split()
        }
        self.assertIn("nav-toggle", classes, "Missing .nav-toggle element")

    def test_local_relative_links_and_no_inline_handlers(self) -> None:
        self.assertTrue(INDEX_HTML_PATH.is_file(), f"Missing landing page: {INDEX_HTML_PATH}")
        _, parser = _parse_index_html()

        local_targets: list[str] = []
        for tag, attrs in parser.elements:
            for attr_name in attrs:
                self.assertFalse(
                    attr_name.lower().startswith("on"),
                    f"Inline event handler attribute '{attr_name}' is forbidden on <{tag}>",
                )
            if tag == "script":
                src = attrs.get("src") or ""
                self.assertFalse(
                    src.startswith(("http://", "https://", "//")),
                    f"External <script src='{src}'> is forbidden",
                )

            link_attrs: list[Optional[str]] = [attrs.get("href"), attrs.get("src")]
            if tag == "meta" and attrs.get("property") == "og:image":
                link_attrs.append(attrs.get("content"))
            if tag == "meta" and attrs.get("name") == "twitter:image":
                link_attrs.append(attrs.get("content"))

            for val in link_attrs:
                if not val:
                    continue
                if val.startswith(("http://", "https://", "mailto:", "#", "data:")):
                    continue
                clean = val.split("#", 1)[0].split("?", 1)[0].lstrip("./")
                if not clean:
                    continue
                local_targets.append(clean)
                resolved = (DOCS_DIR / clean).resolve()
                self.assertTrue(
                    resolved.is_file(),
                    f"Broken relative asset reference '{val}' (resolved to {resolved})",
                )

        for expected in (
            "assets/favicon.svg",
            "assets/og-card.svg",
            "landing.css",
            "landing.js",
        ):
            self.assertIn(expected, local_targets, f"Expected reference to ./{expected}")

    def test_interactive_tabs_and_copy_targets_aria_contract(self) -> None:
        self.assertTrue(INDEX_HTML_PATH.is_file(), f"Missing landing page: {INDEX_HTML_PATH}")
        _, parser = _parse_index_html()

        by_id: dict[str, tuple[str, dict[str, Optional[str]]]] = {}
        for tag, attrs in parser.elements:
            elem_id = attrs.get("id")
            if isinstance(elem_id, str) and elem_id:
                by_id[elem_id] = (tag, attrs)

        tab_groups = (
            ("QA", "data-qa-tab", "data-qa-panel", {"days_2", "days_3", "days_4"}),
            ("Quickstart", "data-qs-tab", "data-qs-panel", {"cli", "ai"}),
        )
        for label, tab_attr, panel_attr, expected_keys in tab_groups:
            tabs = [(tag, attrs) for tag, attrs in parser.elements if tab_attr in attrs]
            self.assertEqual({attrs.get(tab_attr) for _, attrs in tabs}, expected_keys)
            panels = [(tag, attrs) for tag, attrs in parser.elements if panel_attr in attrs]
            self.assertEqual({attrs.get(panel_attr) for _, attrs in panels}, expected_keys)
            for tag, attrs in tabs:
                self.assertEqual(
                    attrs.get("role"),
                    "tab",
                    f"{label} tab <{tag}> missing role='tab'",
                )
                self.assertIn(attrs.get("aria-selected"), ("true", "false"))
                controls = attrs.get("aria-controls")
                self.assertTrue(
                    controls and controls in by_id,
                    f"{label} tab missing valid aria-controls={controls}",
                )
                assert isinstance(controls, str)
                panel_tag, panel_attrs = by_id[controls]
                self.assertEqual(
                    panel_attrs.get("role"),
                    "tabpanel",
                    f"<{panel_tag} id='{controls}'> missing role='tabpanel'",
                )

        copy_buttons = [attrs for _, attrs in parser.elements if "data-copy-target" in attrs]
        self.assertGreaterEqual(
            len(copy_buttons),
            1,
            "Expected at least one [data-copy-target] button",
        )
        for attrs in copy_buttons:
            target = attrs.get("data-copy-target")
            self.assertTrue(target and target in by_id, f"Invalid data-copy-target='{target}'")


class LandingDataFidelityAndPolicyTests(unittest.TestCase):
    """Verify live synthesis counts, session timings, no premade drift, and disclosures."""

    def test_live_counts_synthesis_and_session_durations_present(self) -> None:
        self.assertTrue(INDEX_HTML_PATH.is_file(), f"Missing landing page: {INDEX_HTML_PATH}")
        html_raw = INDEX_HTML_PATH.read_text(encoding="utf-8")
        combined = html_raw
        if LANDING_JS_PATH.is_file():
            combined += "\n" + LANDING_JS_PATH.read_text(encoding="utf-8")

        templates = json.loads((DATA_DIR / "exercise_templates.json").read_text(encoding="utf-8"))
        cache = json.loads((DATA_DIR / "consensus_cache.json").read_text(encoding="utf-8"))
        authority = json.loads((DATA_DIR / "evidence_authority.json").read_text(encoding="utf-8"))

        self.assertIn(str(len(templates)), combined)
        self.assertIn(str(len(cache["papers"])), combined)
        self.assertIn(str(len(authority["primary"])), combined)
        self.assertIn(str(len(authority["supplemental"])), combined)

        suggest_script = str(SCRIPTS_DIR / "suggest_program.py")
        with tempfile.TemporaryDirectory() as tmp_dir:
            for days in SYNTHESIS_DAY_COUNTS:
                out_path = Path(tmp_dir) / f"prog_{days}.py"
                proc = subprocess.run(
                    [sys.executable, suggest_script, "--days", str(days), "--output", str(out_path)],
                    cwd=str(REPO_ROOT),
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(
                    proc.returncode,
                    0,
                    f"suggest_program.py --days {days} failed:\n{proc.stdout}\n{proc.stderr}",
                )
                prog = program_loader.load_program(str(out_path))
                total_sets = sum(
                    ex["work_sets"] for r in prog["ROUTINES"] for ex in r["exercises"]
                )
                self.assertIn(f"--days {days}", combined)
                self.assertIn(str(total_sets), combined)
                for routine in prog["ROUTINES"]:
                    mins = round(estimate_session_time.routine_seconds(routine) / 60)
                    self.assertIn(
                        f"{mins} min",
                        combined,
                        f"Missing nominal duration '{mins} min' for --days {days} / "
                        f"{routine['name']}",
                    )

    def test_no_stale_premade_program_references_in_landing_assets(self) -> None:
        asset_paths = (
            INDEX_HTML_PATH,
            LANDING_CSS_PATH,
            LANDING_JS_PATH,
            FAVICON_PATH,
            OG_CARD_PATH,
        )
        for path in asset_paths:
            self.assertTrue(path.is_file(), f"Missing landing asset: {path}")
            content = path.read_text(encoding="utf-8")
            for forbidden in FORBIDDEN_PREMADE_TERMS:
                self.assertNotIn(
                    forbidden,
                    content,
                    f"Stale premade reference '{forbidden}' found in {path}",
                )

    def test_policy_disclosures_and_privacy_leaks(self) -> None:
        self.assertTrue(INDEX_HTML_PATH.is_file(), f"Missing landing page: {INDEX_HTML_PATH}")
        raw, parser = _parse_index_html()
        visible_text = " ".join(" ".join(parser.text_parts).split())
        lowered = visible_text.lower()

        self.assertIn("not officially affiliated with or endorsed by hevy", lowered)
        self.assertIn("joinhevy.com", raw)
        self.assertIn("affiliate", lowered)
        self.assertIn("educational", lowered)
        self.assertIn("not medical advice", lowered)
        self.assertIn("medical clearance", lowered)

        leaks = check_privacy_leaks.run_checks([str(INDEX_HTML_PATH)])
        self.assertEqual(leaks, [], f"Privacy leak checks flagged docs/index.html: {leaks}")


class LandingCssDesignSystemTests(unittest.TestCase):
    """Verify design tokens, responsive rules, reduced-motion, and privacy for landing.css."""

    def test_landing_css_tokens_and_invariants(self) -> None:
        self.assertTrue(LANDING_CSS_PATH.is_file(), f"Missing stylesheet: {LANDING_CSS_PATH}")
        css = LANDING_CSS_PATH.read_text(encoding="utf-8")
        lowered = css.lower()

        expected_tokens = {
            "--bg": "#ffffff",
            "--surface": "#f7f9fb",
            "--surface-elevated": "#f2f4f7",
            "--accent": "#267fe8",
            "--ink": "#191a1b",
        }
        for token, hex_val in expected_tokens.items():
            self.assertIn(
                f"{token}: {hex_val}",
                lowered,
                f"Missing or mismatched CSS token '{token}: {hex_val}'",
            )

        self.assertIn("box-sizing: border-box", lowered)
        self.assertIn("@media (max-width: 1024px)", lowered)
        self.assertTrue(
            "@media (max-width: 768px)" in lowered or "@media (max-width: 640px)" in lowered,
            "Expected mobile @media (max-width: 768px) or (max-width: 640px) rule",
        )
        self.assertIn("@media (prefers-reduced-motion: reduce)", lowered)

        leaks = check_privacy_leaks.run_checks([str(LANDING_CSS_PATH)])
        self.assertEqual(leaks, [], f"Privacy leak checks flagged docs/landing.css: {leaks}")


class LandingJsBehaviorAndSafetyTests(unittest.TestCase):
    """Verify landing.js existence, syntax, DOM safety, and privacy invariants."""

    def test_landing_js_exists_and_safe(self) -> None:
        self.assertTrue(LANDING_JS_PATH.is_file(), f"Missing script: {LANDING_JS_PATH}")
        js = LANDING_JS_PATH.read_text(encoding="utf-8")

        self.assertIn("'use strict'", js)
        self.assertNotIn("eval(", js)
        self.assertIsNone(
            re.search(r"innerHTML\s*=", js),
            "Unsafe innerHTML assignment is forbidden in docs/landing.js",
        )

        for hook in (
            "data-qa-tab",
            "data-qa-panel",
            "data-qs-tab",
            "data-qs-panel",
            "data-copy-target",
            "nav-toggle",
            "nav-menu",
            "is-open",
            "aria-expanded",
            "aria-selected",
            "aria-live",
        ):
            self.assertIn(hook, js, f"Expected DOM/ARIA hook '{hook}' in docs/landing.js")

        node_bin = shutil.which("node")
        if node_bin:
            proc = subprocess.run(
                [node_bin, "--check", str(LANDING_JS_PATH)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(
                proc.returncode,
                0,
                f"node --check failed:\n{proc.stdout}\n{proc.stderr}",
            )

        leaks = check_privacy_leaks.run_checks([str(LANDING_JS_PATH)])
        self.assertEqual(leaks, [], f"Privacy leak checks flagged docs/landing.js: {leaks}")


if __name__ == "__main__":
    unittest.main()
