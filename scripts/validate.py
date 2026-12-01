#!/usr/bin/env python3
"""Validate Rhetorica SKILL.md frontmatter against the Agent Skills spec basics.

Also checks that the skill counts written in README.md match skills/.
Run with --fix to rewrite stale counts in place.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Skills that run other lenses rather than applying a framework of their own.
ORCHESTRATORS = {"full-review"}
NUMBER_WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
                "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
                "seventeen", "eighteen", "nineteen", "twenty"]
REQUIRED_SECTIONS = ["## When to use", "## Modes", "## Procedure", "## Output format", "## Self-check", "## Guardrails", "## Sources"]


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, "frontmatter must start on line 1 with ---"
    end = text.find("\n---", 4)
    if end == -1:
        return None, "frontmatter is not closed with ---"
    fields = {}
    for line in text[4:end].splitlines():
        m = re.match(r"^([a-z_-]+):\s*(.*)$", line)
        if m:
            fields[m.group(1)] = m.group(2).strip()
    return fields, None


def as_words(n):
    return NUMBER_WORDS[n] if 0 <= n < len(NUMBER_WORDS) else str(n)


def check_counts(skill_names, fix):
    """Compare the hand-written counts in README.md with skills/; optionally rewrite them."""
    readme_path = ROOT / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    total = len(skill_names)
    lenses = len([n for n in skill_names if n not in ORCHESTRATORS])
    errors = []

    # "Rhetorica is a library of 15 open [Agent Skills]"
    library_re = re.compile(r"(a library of )(\d+)( open \[Agent Skills\])")
    # The brief list names a few lenses in bold bullets, then "And **ten more**, one lens each."
    brief = re.search(r"The lenses, in brief:\n\n((?:- \*\*.*\n)+)", readme)
    more_re = re.compile(r"(- And \*\*)([a-z0-9]+)( more\*\*, one lens each)")

    checks = [(library_re, str(total), "library count")]
    if brief:
        named = len(brief.group(1).splitlines())
        checks.append((more_re, as_words(lenses - named), '"more" lens count'))
    else:
        errors.append("README.md: can't find the 'The lenses, in brief:' list")

    for pattern, expected, label in checks:
        m = pattern.search(readme)
        if not m:
            errors.append(f"README.md: can't find the {label}")
        elif m.group(2) != expected:
            if fix:
                readme = pattern.sub(lambda mm: mm.group(1) + expected + mm.group(3), readme, count=1)
                print(f"README.md: {label} {m.group(2)} -> {expected}")
            else:
                errors.append(f"README.md: {label} says {m.group(2)}, expected {expected} "
                              "(run python3 scripts/validate.py --fix)")

    if fix:
        readme_path.write_text(readme, encoding="utf-8")
    return errors


def main():
    fix = "--fix" in sys.argv[1:]
    errors = []
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    for path in skills:
        folder = path.parent.name
        text = path.read_text(encoding="utf-8")
        fm, err = parse_frontmatter(text)
        if err:
            errors.append(f"{folder}: {err}")
            continue
        try:  # strict YAML check when PyYAML is installed
            import yaml
            parsed = yaml.safe_load(text[4:text.find("\n---", 4)])
            fm["name"] = str(parsed.get("name", ""))
            fm["description"] = str(parsed.get("description", ""))
        except ImportError:
            pass
        except Exception as exc:
            errors.append(f"{folder}: invalid YAML frontmatter ({exc.__class__.__name__})")
            continue
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            errors.append(f"{folder}: missing name")
        elif name != folder:
            errors.append(f"{folder}: name '{name}' does not match folder")
        elif len(name) > 64 or not NAME_RE.match(name):
            errors.append(f"{folder}: name must be lowercase-hyphenated, <= 64 chars")
        if not desc:
            errors.append(f"{folder}: missing description")
        elif len(desc) > 1024:
            errors.append(f"{folder}: description is {len(desc)} chars (max 1024)")
        if "grounded-in:" not in text:
            errors.append(f"{folder}: missing metadata.grounded-in")
        for section in REQUIRED_SECTIONS:
            if section not in text:
                errors.append(f"{folder}: missing section '{section}'")
    errors += check_counts([p.parent.name for p in skills], fix)
    print(f"Checked {len(skills)} skills.")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("All skills valid. README counts match.")


if __name__ == "__main__":
    main()
