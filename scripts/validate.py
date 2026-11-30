#!/usr/bin/env python3
"""Validate Rhetorica SKILL.md frontmatter against the Agent Skills spec basics."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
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


def main():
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
    print(f"Checked {len(skills)} skills.")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("All skills valid.")


if __name__ == "__main__":
    main()
