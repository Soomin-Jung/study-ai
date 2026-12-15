#!/usr/bin/env python3
"""Static integrity checks; not a proof or rendering validator."""
from pathlib import Path
import json
import re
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
for p in ROOT.glob("migration/*.json"):
    doc = json.loads(p.read_text(encoding="utf-8"))
    for item in doc["migrated"]:
        if not (ROOT / item["target"]).is_file():
            errors.append(f"{p.relative_to(ROOT)}: target missing: {item['target']}")
for p in ROOT.rglob("*.svg"):
    try:
        ET.parse(p)
    except ET.ParseError as e:
        errors.append(f"{p.relative_to(ROOT)}: invalid SVG XML: {e}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {count} relative references; migration targets and SVG XML checked")
