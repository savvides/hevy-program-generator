#!/usr/bin/env python3
"""Unit tests for the GitHub Pages landing page assets and site artifacts."""
from __future__ import annotations

import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"
FAVICON_PATH = ASSETS_DIR / "favicon.svg"
OG_CARD_PATH = ASSETS_DIR / "og-card.svg"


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


if __name__ == "__main__":
    unittest.main()
