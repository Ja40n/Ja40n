#!/usr/bin/env python3
"""Verification test suite for Ja40n GitHub Profile repository."""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def verify_svgs() -> None:
    required_strings = [
        "profile.json",
        "LLM activation guardrails",
        "local-first Rust agent tools",
        "benchmark before trusting",
        "AI / SWE Internships",
        "@keyframes",
    ]
    expected_themes = {
        "assets/profile-card-dark.svg": ("#161b22", "#30363d"),
        "assets/profile-card-light.svg": ("#f6f8fa", "#d0d7de"),
    }

    for rel_path, theme_colors in expected_themes.items():
        path = ROOT / rel_path
        assert path.exists(), f"Missing SVG file: {rel_path}"
        raw = path.read_text(encoding="utf-8")
        assert "<script" not in raw.lower(), f"Forbidden <script> in {rel_path}"

        # Strict XML parse (catches unescaped '&' or malformed tags that break GitHub Camo)
        root = ET.fromstring(raw)
        assert root.tag.endswith("svg"), f"Root tag is not <svg> in {rel_path}: {root.tag}"
        assert root.attrib.get("viewBox"), f"Missing viewBox in {rel_path}"

        for needle in required_strings:
            assert needle in raw, f"Missing '{needle}' in {rel_path}"
        for color in theme_colors:
            assert color.lower() in raw.lower(), f"Missing theme color '{color}' in {rel_path}"

    print("[OK] svgs verified (2/2)")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=["svgs", "workflow", "all"], default="all")
    args = parser.parse_args()

    if args.stage == "svgs":
        verify_svgs()
    else:
        verify_svgs()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        raise SystemExit(1)
