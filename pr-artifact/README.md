# pr-artifact

The skill an agent uses to publish, update, list, view, restore and delete pull request artifacts with `gh pr-artifact`. `executing`, `review` and `reporting` point to it for commit-pinned pull request evidence, visual proof, UAT briefs and pull request reports.

The workspace installs the `github/gh-pr-artifact` GitHub CLI extension through `workspace-dotfiles`.

| File | What it is for |
| --- | --- |
| [SKILL.md](SKILL.md) | Artifact types, media sandbox rules, CLI commands, GitHub App token limits and verification |

## Sources

The skill is written in our own words and adapted to workspace GitHub App authentication and observed GitHub sandbox behaviour.

| Source | License | What the skill drew on |
| --- | --- | --- |
| [github/gh-pr-artifact](https://github.com/github/gh-pr-artifact/blob/4d2c0cf4880172b850a69530961169727aa487d0/skills/gh-pr-artifact/SKILL.md) (`skills/gh-pr-artifact/SKILL.md`, commit `4d2c0cf`) | MIT | Command grammar, commit-association rules, name constraints, `GET /user` constraint for name lookups and non-TTY result format. |

Formats and tools the skill uses, rather than drew on:

| Source | License | Use |
| --- | --- | --- |
| [gh-pr-artifact](https://github.com/github/gh-pr-artifact), version 0.5.1 | MIT | GitHub CLI extension for managing Markdown and embedded HTML pull request artifacts. |
