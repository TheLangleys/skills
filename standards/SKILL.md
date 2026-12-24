---
name: standards
description: >
  Use when doing or reviewing work that one of our standards covers, to know the rules it is held to. Covers how design documents, documentation for users and developers, and instructions for agents are written, how interfaces are built, what they are built with, how published applications are configured, what released programs need to run on supported operating systems, how much ceremony a change needs at a repository's stage, how dependencies and infrastructure software are evaluated, adopted, pinned, audited, updated and pruned, how Dev Container Features are built, packaged, documented, released and tested across repositories, what every repository holds, and how the workspace environment is configured, including on forks of the workspace repositories. Not for how to do or check the work (`executing`, `review`), or raising an issue or pull request with an outside project (`upstream`).
---

A standard is a rule the work is held to. The executor follows it and the reviewer checks it, so both read the same text here instead of each keeping their own copy.

Read the standard for the work at hand:

- [Documentation](references/documentation.md): how design documents are written: vision, specifications, technical designs, decision records and the other design documents.
- [User documentation](references/user-documentation.md): documentation for users of a product and developers who build on it: audiences, tutorials, how-to guides, reference and explanation, generated reference, published links and interface captures.
- [Instructions for agents](references/instructions.md): how skills, `AGENTS.md` files and briefs to delegates are written, and which home each kind of instruction belongs in.
- [Interface](references/interface.md) covers building and reviewing graphical interfaces, including usability, accessibility, states, layout, colour, type, motion, copy and rendered proof.
- [Marketing UX](references/marketing-ux.md) extends [Interface](references/interface.md) for Persuade and Show web surfaces: composition, expressive motion, choreography, scroll storytelling, creative rendering, budgets, fallbacks and proof.
- [Terminal](references/terminal.md) covers building and reviewing command-line tools and terminal interfaces, including help, output, exit codes, prompts and keyboard controls.
- [Stack](references/stack.md): what a website or a web application is built with, and the template it starts from.
- [Application configuration](references/configuration.md): how published applications load, name, validate and document runtime configuration: files, environment variables, CLI flags, precedence and secret retrieval.
- [Released programs](references/released-programs.md) covers building and reviewing releases that run on clean installs of supported operating systems.
- [Dependencies](references/dependencies.md) covers choosing, vetting, vendoring, forking, pinning, updating, reviewing and pruning dependencies and infrastructure software, and configuring Renovate. Asking their maintainers for a change is in [upstream](../upstream/SKILL.md).
- [Dependency security](references/dependency-security.md) covers configuring and reviewing release cooldowns, install-script policy, vulnerability and license audits, and their enforcement.
- [Maturity](references/maturity.md): how much ceremony a change needs at the repository's stage: decision records, migrations, hardening, and the depth of tests and review.
- [Dev Container Features](references/devcontainer-features.md): how Dev Container Features are structured, validated, supervised with s6-overlay, integrated with Caddy and OpenBao, documented, released and tested in any repository.
- [Repository](references/repository.md): what every repository holds, and the templates it starts from: its README, `AGENTS.md`, `CONTRIBUTING.md`, license, automation with Task and Lefthook, configuration and layout, and how a fork is treated.
- [Workspace](references/workspace.md) covers provisioning and configuring the workspace environment, including local extensions, workspaces on forks, where configuration belongs and how it is applied as well as setting up workspace project and repo folders.

When instructions conflict, apply them in this order: the repository's own `AGENTS.md` and docs, then its project's skill overlays, then the workspace's skill overlays, then the base skill or standard. Apply each overlay rule within the workspace or project it names.

## Gaps

These standards are incomplete. When the work needs a rule that is missing here, follow the repository's existing practice, say so in your handoff, and record the gap as an observation in memory.
