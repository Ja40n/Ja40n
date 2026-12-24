#!/usr/bin/env python3
"""Strict verification test suite for Ja40n GitHub Profile repository."""

from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class StrictTagBalancer(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t not in VOID_TAGS:
            self.stack.append(t)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in VOID_TAGS:
            return
        if not self.stack:
            self.errors.append(f"Unexpected closing </{t}>")
            return
        if self.stack[-1] != t:
            self.errors.append(f"Mismatched closing </{t}>, expected </{self.stack[-1]}>")
            return
        self.stack.pop()

    def finalize(self) -> None:
        if self.stack:
            self.errors.append(f"Unclosed tags: {self.stack}")


def verify_svgs() -> None:
    required_strings = [
        "profile.json",
        "LLM activation guardrails",
        "local-first Rust agent tools",
        "benchmark before trusting",
        "AI / SWE Internships",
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

        root = ET.fromstring(raw)
        assert root.tag.endswith("svg"), f"Root tag is not <svg> in {rel_path}: {root.tag}"
        assert root.attrib.get("viewBox"), f"Missing viewBox in {rel_path}"

        kf_match = re.search(r"@keyframes\s+([A-Za-z0-9_-]+)", raw)
        assert kf_match, f"Missing @keyframes animation in {rel_path}"
        kf_name = kf_match.group(1)
        assert re.search(rf"animation\s*:\s*[^;]*\b{re.escape(kf_name)}\b", raw), (
            f"@keyframes '{kf_name}' is not referenced by any animation rule in {rel_path}"
        )

        for needle in required_strings:
            assert needle in raw, f"Missing '{needle}' in {rel_path}"
        for color in theme_colors:
            assert color.lower() in raw.lower(), f"Missing theme color '{color}' in {rel_path}"

    print("[OK] svgs verified (2/2)")


def parse_workflow_contract() -> tuple[str, list[str]]:
    wf_path = ROOT / ".github" / "workflows" / "snake.yml"
    assert wf_path.exists(), "Missing workflow file: .github/workflows/snake.yml"
    raw = wf_path.read_text(encoding="utf-8")
    assert "\t" not in raw, "YAML workflow must not contain literal tab characters"

    # Strip comment lines before validating structure
    active_lines = [line for line in raw.splitlines() if not line.lstrip().startswith("#")]
    active = "\n".join(active_lines)

    for pattern, label in [
        (r"(?m)^\s*schedule:\s*$", "schedule trigger"),
        (r"(?m)^\s*workflow_dispatch:\s*$", "workflow_dispatch trigger"),
        (r"(?m)^permissions:\s*\n\s+contents:\s*write\s*$", "top-level permissions.contents: write"),
        (r"uses:\s*Platane/snk(?:/svg-only)?@v3\b", "Platane/snk@v3 action"),
        (r"(?m)^\s*github_user_name:\s*Ja40n\s*$", "github_user_name: Ja40n"),
    ]:
        assert re.search(pattern, active), f"Missing or misindented {label} in .github/workflows/snake.yml"

    branch_match = re.search(r"(?m)^\s*target_branch:\s*([A-Za-z0-9._/-]+)\s*$", active)
    assert branch_match, "Missing target_branch in .github/workflows/snake.yml"
    target_branch = branch_match.group(1)
    assert target_branch == "output", f"Expected target_branch 'output', got '{target_branch}'"

    svg_outputs = re.findall(r"dist/([A-Za-z0-9._-]+\.svg)", active)
    assert "github-contribution-grid-snake.svg" in svg_outputs, "Missing light snake SVG output"
    assert "github-contribution-grid-snake-dark.svg" in svg_outputs, "Missing dark snake SVG output"
    return target_branch, svg_outputs


def verify_workflow() -> None:
    parse_workflow_contract()
    print("[OK] workflow verified")


def verify_readme() -> None:
    readme_path = ROOT / "README.md"
    assert readme_path.exists(), "Missing README.md"
    raw = readme_path.read_text(encoding="utf-8")
    lower = raw.lower()

    target_branch, svg_outputs = parse_workflow_contract()

    required_items = [
        "Hongsheng (Jason) Yang",
        "University of Toronto",
        "jason205007457@gmail.com",
        "+1 (368) 977-0988",
        "Java",
        "https://github.com/Ja40n/sentinel-injection-detector",
        "https://github.com/EmergentExit/vPrompt",
        "https://github.com/Ja40n/mat139-cot-tutor",
        "https://github.com/ajfianfj/CryoSpace",
        "./assets/profile-card-dark.svg",
        "./assets/profile-card-light.svg",
    ]
    for item in required_items:
        assert item in raw, f"Missing required content in README.md: {item}"

    # Cross-check workflow branch & SVG outputs against README snake URLs
    for svg_name in ("github-contribution-grid-snake-dark.svg", "github-contribution-grid-snake.svg"):
        assert svg_name in svg_outputs
        expected_url = f"https://raw.githubusercontent.com/Ja40n/Ja40n/{target_branch}/{svg_name}"
        assert expected_url in raw, f"README.md missing workflow-matched snake URL: {expected_url}"

    # GitHub SanitizationFilter strips tel: links -> forbid tel: links
    assert "tel:" not in lower, "GitHub strips tel: anchor schemes; render phone number as plain/code text instead"

    # Avoid right-floated <img> colliding with GitHub's ## h2 border-bottom & zero margin
    assert 'align="right"' not in lower, "Avoid align='right' float collision with GitHub headings; use a 2-column table"

    # Anti-goals & GitHub sanitizer forbidden tokens
    for pattern, label in [
        (r"\bvrt\b", "vRT"),
        (r"paper-author-searcher", "paper-author-searcher"),
        (r"github-readme-stats", "github-readme-stats"),
        (r"readme-typing-svg", "readme-typing-svg"),
        (r"vercel\.app", "vercel.app"),
        (r"<script\b", "<script>"),
        (r"<style\b", "<style>"),
        (r"<iframe\b", "<iframe>"),
    ]:
        assert not re.search(pattern, lower), f"Forbidden token '{label}' found in README.md"

    # Verify every relative ./assets/... reference resolves to an existing file on disk
    asset_refs = re.findall(r"\./assets/[A-Za-z0-9._/-]+", raw)
    assert asset_refs, "Expected at least one ./assets/ reference in README.md"
    for ref in asset_refs:
        target = ROOT / ref[2:]
        assert target.exists(), f"Broken relative asset path in README.md: {ref}"

    # Verify EVERY <picture> block pairs dark & light media queries with matching assets
    picture_blocks = re.findall(r"<picture>.*?</picture>", raw, flags=re.DOTALL)
    assert len(picture_blocks) == 2, f"Expected 2 <picture> blocks (profile card + snake), got {len(picture_blocks)}"
    for idx, block in enumerate(picture_blocks, start=1):
        dark_src = re.search(r'media="\(prefers-color-scheme:\s*dark\)"[^>]*srcset="([^"]+)"', block)
        light_src = re.search(r'media="\(prefers-color-scheme:\s*light\)"[^>]*srcset="([^"]+)"', block)
        assert dark_src, f"<picture> #{idx} missing prefers-color-scheme: dark <source>"
        assert light_src, f"<picture> #{idx} missing prefers-color-scheme: light <source>"
        assert "dark" in dark_src.group(1), f"<picture> #{idx} dark source should reference a dark SVG: {dark_src.group(1)}"
        assert "dark" not in light_src.group(1), f"<picture> #{idx} light source should not reference a dark SVG: {light_src.group(1)}"

    # Full HTML tag balancing check via stdlib HTMLParser
    parser = StrictTagBalancer()
    parser.feed(raw)
    parser.finalize()
    assert not parser.errors, f"HTML tag balance errors in README.md: {parser.errors}"

    print(f"[OK] README.md verified ({len(asset_refs)} local asset refs, {len(picture_blocks)} dual-theme <picture> blocks, strict HTML balanced)")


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
