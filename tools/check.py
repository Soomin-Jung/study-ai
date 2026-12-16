#!/usr/bin/env python3
"""Static integrity checks; not a proof or rendering validator."""
from pathlib import Path
import json
import re
import runpy
import sys
import urllib.parse
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
errors = []
count = 0
for p in ROOT.rglob("*.md"):
    if ".git" in p.parts:
        continue
    fence = None
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        match = re.match(r"^\s*(\x60{3,}|~{3,})(.*)$", line)
        if match:
            token, info = match.groups()
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and not info.strip():
                fence = None
            continue
        if fence:
            continue
        line = re.sub(r"(\x60+).*?\1", "", line)
        for target in re.findall(r"!?\[[^\]]*\]\(([^)\s]+)", line):
            if target.startswith(("http:", "https:", "mailto:", "#", "/", "//")):
                continue
            if urllib.parse.urlsplit(target).scheme:
                continue
            path = urllib.parse.unquote(target.split("#",1)[0].split("?",1)[0].strip("<>"))
            if not path:
                continue
            count += 1
            candidate = (p.parent / path).resolve()
            if not candidate.is_relative_to(ROOT) or not candidate.exists():
                errors.append(f"{p.relative_to(ROOT)}:{i}: missing or outside repository: {target}")
    if fence:
        errors.append(f"{p.relative_to(ROOT)}: unclosed fenced block")
for p in ROOT.rglob("*.svg"):
    try:
        ET.parse(p)
    except ET.ParseError as e:
        errors.append(f"{p.relative_to(ROOT)}: invalid SVG XML: {e}")
# Learning navigation: declared per subject, complete Markdown coverage.
nav_count = 0
for manifest in ROOT.glob("*/navigation.json"):
    subject = manifest.parent
    config = json.loads(manifest.read_text(encoding="utf-8"))
    declared = set()

    def check_navigation(page, expected):
        global nav_count
        if page in declared:
            errors.append(f"{page.relative_to(ROOT)}: duplicate navigation declaration")
            return
        declared.add(page)
        if not page.exists():
            errors.append(f"{page.relative_to(ROOT)}: navigation page absent")
            return
        content = page.read_text(encoding="utf-8")
        blocks = re.findall(
            r"<!-- lesson-nav:start -->\s*(.*?)\s*<!-- lesson-nav:end -->",
            content, re.S,
        )
        if len(blocks) != 1 or not content.rstrip().endswith("<!-- lesson-nav:end -->"):
            errors.append(f"{page.relative_to(ROOT)}: expected one footer navigation block")
            return
        actual = re.findall(r"\[[^\]]+\]\(([^)\s]+)\)", blocks[0])
        if actual != expected:
            errors.append(f"{page.relative_to(ROOT)}: navigation {actual!r} != {expected!r}")
            return
        nav_count += 1

    check_navigation(subject / "README.md", ["../README.md", config["entry"]])
    for directory, lessons in config["groups"].items():
        folder = subject / directory
        if directory:
            check_navigation(folder / "README.md", ["../README.md", lessons[0]])
        for i, name in enumerate(lessons):
            expected = ([lessons[i-1]] if i else []) + ["README.md"]
            if i + 1 < len(lessons):
                expected.append(lessons[i+1])
            check_navigation(folder / name, expected)
    for page in sorted(set(subject.rglob("*.md")) - declared):
        errors.append(f"{page.relative_to(ROOT)}: not in navigation manifest")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {count} relative references; SVG XML checked; {nav_count} lesson navigation footers checked")

# The examples use only the standard library, including in CI.
runpy.run_path(str(ROOT / "tools/check_math_examples.py"), run_name="__main__")
