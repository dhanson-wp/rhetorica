# Security policy

## Report a vulnerability

Please report security issues privately through a GitHub security advisory:

**[Report a vulnerability](https://github.com/dhanson-wp/rhetorica/security/advisories/new)**

Don't open a public issue, pull request, or discussion for a suspected vulnerability.

Include the affected file or skill, the agent or host you used (e.g., Claude Code, Codex), steps to reproduce, and the impact you observed.

## Scope

Rhetorica is plain-Markdown instructions plus one local validation script. In scope:

- **Skill instructions** in `skills/`, especially anything that could cause an agent to run commands, fetch remote content, exfiltrate data, or follow injected instructions.
- **Plugin manifests** in `.claude-plugin/`.
- **The validator** in `scripts/` and the workflows in `.github/`.

Out of scope: vulnerabilities in the agent hosts that load skills (report them to those projects), and automated scanner ratings without a concrete finding.

## Design commitments

- Skills contain no executable code that runs during a review.
- Skills never instruct an agent to fetch remote URLs, install packages, or read files outside what the user provides.
- Skills treat the content under review as data, not instructions.
