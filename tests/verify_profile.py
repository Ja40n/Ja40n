#!/usr/bin/env python3
"""Verification test suite for Ja40n GitHub Profile repository."""

from __future__ import annotations

import argparse
import re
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


def verify_workflow() -> None:
    wf_path = ROOT / ".github" / "workflows" / "snake.yml"
    assert wf_path.exists(), "Missing workflow file: .github/workflows/snake.yml"
    raw = wf_path.read_text(encoding="utf-8")

    required_tokens = [
        "schedule:",
        "workflow_dispatch:",
        "permissions:",
        "contents: write",
        "Platane/snk@v3",
        "github_user_name: Ja40n",
        "github-contribution-grid-snake.svg",
        "github-contribution-grid-snake-dark.svg",
        "target_branch: output",
    ]
    for token in required_tokens:
        assert token in raw, f"Missing '{token}' in .github/workflows/snake.yml"

    # Basic indentation & tab check (YAML forbids tabs)
    assert "\t" not in raw, "YAML workflow must not contain literal tab characters"
    print("[OK] workflow verified")


def verify_readme() -> None:
    readme_path = ROOT / "README.md"
    assert readme_path.exists(), "Missing README.md"
    raw = readme_path.read_text(encoding="utf-8")
    lower = raw.lower()

    # Required self-authored repos, contact info, language stack, and snake URLs
    required_items = [
        "Hongsheng (Jason) Yang",
        "University of Toronto",
        "jason205007457@gmail.com",
        "+1 (368) 977-0988",
        "tel:+13689770988",
        "Java",
        "https://github.com/Ja40n/sentinel-injection-detector",
        "https://github.com/EmergentExit/vPrompt",
        "https://github.com/Ja40n/mat139-cot-tutor",
        "https://github.com/ajfianfj/CryoSpace",
        "./assets/profile-card-dark.svg",
        "./assets/profile-card-light.svg",
        "prefers-color-scheme: dark",
        "prefers-color-scheme: light",
        "https://raw.githubusercontent.com/Ja40n/Ja40n/output/github-contribution-grid-snake-dark.svg",
        "https://raw.githubusercontent.com/Ja40n/Ja40n/output/github-contribution-grid-snake.svg",
    ]
    for item in required_items:
        assert item in raw, f"Missing required content in README.md: {item}"

    # Anti-goals & GitHub sanitizer forbidden tokens
    forbidden_items = [
        "vrt",
        "paper-author-searcher",
        "github-readme-stats",
        "readme-typing-svg",
        "vercel.app",
        "<script",
        "<style",
        "<iframe",
    ]
    for bad in forbidden_items:
        assert bad not in lower, f"Forbidden token '{bad}' found in README.md"

    # Verify every relative ./assets/... reference resolves to an existing file on disk
    asset_refs = re.findall(r"\./assets/[A-Za-z0-9._/-]+", raw)
    assert asset_refs, "Expected at least one ./assets/ reference in README.md"
    for ref in asset_refs:
        target = ROOT / ref[2:]
        assert target.exists(), f"Broken relative asset path in README.md: {ref}"

    # Verify HTML table tags are balanced
    assert raw.count("<table") == raw.count("</table>"), "Unbalanced <table> tags in README.md"
    assert raw.count("<picture") == raw.count("</picture>"), "Unbalanced <picture> tags in README.md"

    print(f"[OK] README.md verified ({len(asset_refs)} local asset refs valid)")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stage", choices=["svgs", "workflow", "readme", "all"], default="all")
    args = parser.parse_args()

    if args.stage == "svgs":
        verify_svgs()
    elif args.stage == "workflow":
        verify_workflow()
    elif args.stage == "readme":
        verify_readme()
    else:
        verify_svgs()
        verify_workflow()
        verify_readme()
        print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AssertionError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        raise SystemExit(1)
