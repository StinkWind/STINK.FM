#!/usr/bin/env python3
"""Offline checks for the published documentation and skill bundle."""
import re
from pathlib import Path
from install import ROOT, NAMES

REQUIRED = {
    "stink-fm-foundation": ("FOUNDATION", "HARDWARE", "ECOSYSTEM", "SOURCES", "ENGINEERING",
                            "DEVICE-SAFETY", "KNOWLEDGE"),
    "stink-fm-development": ("TOOLCHAIN", "DSP", "INTERFACE", "CONNECTIVITY", "STORAGE",
                             "GENERATIVE", "AUDIO-INFORMED", "TESTING"),
    "stink-fm-device-safety": ("RECOVERY",),
}
ROOT_FILES = ("README.md", "AGENTS.md", "INSTALL.md", "LICENSE", "TESTING.md", "CONTRIBUTING.md",
              "CHANGELOG.md")
TEXT_SUFFIXES = (".md", ".py", ".yml", ".yaml", ".toml", ".txt", ".json", ".svg")
# Public, generic privacy patterns. Owner-specific literal exclusions are local-only.
PRIVATE = re.compile(
    r"/home/[A-Za-z0-9_.-]+/|/Users/[A-Za-z0-9_.-]+/|\b[0-9]{16}\b|FACTORY-BACKUP-V\d+-|"
    r"\b(?:[0-9a-f]{2}:){5}[0-9a-f]{2}\b|"
    r"(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{12,}|"
    r"sk-(?:proj-)?[A-Za-z0-9_-]{20,}|AIza[A-Za-z0-9_-]{30,}|"
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|"
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    re.I,
)


def check(root=ROOT):
    root = Path(root)
    errors = []
    exclusion_file = root / "private" / "exclusions.txt"
    exclusions = ()
    if exclusion_file.is_file():
        exclusions = tuple(line.strip().casefold() for line in exclusion_file.read_text().splitlines()
                           if line.strip() and not line.lstrip().startswith("#"))
    skills = root / "skills"
    dirs = {p.name for p in skills.iterdir() if p.is_dir()} if skills.is_dir() else set()
    if dirs != set(NAMES):
        errors.append("Unexpected skill manifest")
    for name in NAMES:
        skill = skills / name
        p = skill / "SKILL.md"
        if not p.is_file():
            errors.append(f"Missing {p.relative_to(root)}")
            continue
        match = re.match(r"---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n", p.read_text())
        if not match:
            errors.append(f"Invalid frontmatter: {name}")
        elif match[1] != name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", match[1]) or len(match[2]) > 1024:
            errors.append(f"Invalid name or description: {name}")
        text = p.read_text()
        refs = skill / "references"
        for ref in REQUIRED.get(name, ()):
            if not (refs / f"{ref}.md").is_file():
                errors.append(f"Missing reference: {name}/references/{ref}.md")
            elif f"{ref}.md" not in text:
                errors.append(f"Reference not linked from SKILL.md: {name}/references/{ref}.md")
        if refs.is_dir():
            for extra in sorted(refs.glob("*.md")):
                if extra.name not in text:
                    errors.append(f"Orphan reference: {extra.relative_to(root)}")
    for name in ROOT_FILES:
        if not (root / name).is_file():
            errors.append(f"Missing root file: {name}")
    for p in root.rglob("*"):
        if not p.is_file() or {".git", "private", "__pycache__"} & set(p.relative_to(root).parts) or p.suffix not in TEXT_SUFFIXES:
            continue
        content = p.read_text(errors="replace")
        if PRIVATE.search(content) or any(term in content.casefold() for term in exclusions):
            errors.append(f"Possible private data: {p.relative_to(root)}")
        if p.suffix == ".md":
            for link in re.findall(r"\]\(([^)\s]+)\)", content):
                if "://" in link or link.startswith(("#", "mailto:")):
                    continue
                path = link.split("#", 1)[0]
                if path and not (p.parent / path).exists():
                    errors.append(f"Broken link: {p.relative_to(root)} -> {link}")
    return errors


if __name__ == "__main__":
    errors = check()
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print("PASS: manifest, frontmatter, required references, reference links, Markdown links, private-data patterns")
