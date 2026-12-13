#!/usr/bin/env python3
"""Validate YAML frontmatter, internal links, and portability of human-writing-skills."""

import glob
import os
import re
import sys

try:
    import yaml
except ImportError:
    yaml = None

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse_frontmatter(text: str, path: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError(f"Missing YAML frontmatter: {path}")
    block = m.group(1)
    if yaml is not None:
        meta = yaml.safe_load(block)
    else:
        meta = {}
        for line in block.splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    if not isinstance(meta, dict) or not meta.get("name") or not meta.get("description"):
        raise ValueError(f"Incomplete frontmatter (need name & description): {path}")
    return meta


def main() -> int:
    errors = []
    skill_files = [os.path.join(REPO_ROOT, "SKILL.md")] + sorted(
        glob.glob(os.path.join(REPO_ROOT, "skills", "*", "SKILL.md"))
    )

    print(f"Checking {len(skill_files)} SKILL.md files...")
    for sf in skill_files:
        text = open(sf, encoding="utf-8").read()
        try:
            meta = parse_frontmatter(text, sf)
            rel = os.path.relpath(sf, REPO_ROOT)
            print(f"  OK  {meta['name']:26s} ({len(text.splitlines()):3d} lines)  {rel}")
        except Exception as exc:
            errors.append(str(exc))

    all_md = sorted(glob.glob(os.path.join(REPO_ROOT, "**", "*.md"), recursive=True))
    print(f"\nChecking links and portability across {len(all_md)} markdown files...")
    for f in all_md:
        text = open(f, encoding="utf-8").read()
        base = os.path.dirname(f)
        rel_f = os.path.relpath(f, REPO_ROOT)

        # Reject hardcoded personal home paths
        if re.search(r"/home/[a-zA-Z0-9._-]+/", text) or re.search(r"/Users/[a-zA-Z0-9._-]+/", text):
            errors.append(f"Hardcoded home path in {rel_f}")

        # Check relative markdown links to local files
        for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if link.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target = link.split("#", 1)[0]
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(base, target))
            if not os.path.exists(resolved):
                errors.append(f"Broken link in {rel_f}: {link}")

        # Check backticked skills/... and references/... paths
        for ref in re.findall(r"`((?:skills|references)/[a-zA-Z0-9_./-]+\.md)`", text):
            if "<" in ref:
                continue
            resolved = (
                os.path.join(REPO_ROOT, ref)
                if ref.startswith("skills/")
                else os.path.join(base, ref)
            )
            if not os.path.exists(resolved):
                errors.append(f"Missing referenced path in {rel_f}: {ref}")

    if errors:
        print("\nVALIDATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("  OK  All frontmatter, links, and portability checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
