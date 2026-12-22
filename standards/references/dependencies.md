# Dependencies

Read this when evaluating, adopting, vendoring, forking, pinning, updating, reviewing or removing a dependency or piece of infrastructure software (including language packages, package managers, runtimes, container base images and CI actions), configuring Renovate, or asking maintainers for a change. For release cooldowns, install scripts and audits, read [Dependency security](dependency-security.md). Every repository also carries `renovate.json` and committed lockfiles, and `LICENSES/` when it includes third-party code or assets, as the [repository standard](repository.md) specifies. Not for choosing an application's primary framework ([stack](stack.md)) or installing tools into a devcontainer ([workspace](workspace.md)).

## Build, adopt, vendor or fork

- **Adopt non-trivial infrastructure and libraries; own trivial code.** Adopt an existing third-party implementation for non-trivial infrastructure and dependencies unless no suitable one exists. Conversely, use the standard library or a small amount of owned code instead of pulling in a single-purpose micro-package, because every added package expands audit, upgrade and supply-chain surface.
- **Evaluate candidates before adopting.** Suitability is a judgement call rather than a rigid formula; a less popular specialist library can still be the right answer. Weigh:
  - **Standing and adoption:** established reputation (for example over 1,000 GitHub stars or research confirming real-world adoption).
  - **Active maintenance:** consistent release cadence (consistency matters more than interval length), issue age and responsiveness, and pull-request merge history.
  - **Source inspection:** take a shallow clone of the latest release in the project folder's `references/` directory (beside the repository folders). Inspect its install and build scripts, any bundled binaries or minified or obfuscated code, network or filesystem access on import, and recent maintainer changes, and record the inspection result in the adoption pull request.
  - **License and weight:** compatibility with the repository's [license](repository.md#license) (no unintended strong copyleft such as AGPL or SSPL in Apache-2.0 or MIT projects) and a transitive dependency tree proportionate to what the package provides.
- **Vendor, fork or build separately when no suitable active package exists:**
  - **Vendor** small, useful older or abandoned projects before creating a fork, recording their third-party license in `LICENSES/` ([repository](repository.md#license)).
  - **Fork** an older, abandoned or smaller project when it is likely to be needed across future projects or still carries value for the wider community. Ask the operator to create the fork, and maintain it under the [repository fork rules](repository.md#forks).
  - **Build as a separate project** when nothing in the ecosystem provides the needed non-trivial infrastructure, so it stays reusable across projects and can be shared back with the community.
- **One library per job, one major version per graph.** Reuse the dependency the repository already carries for a concern (HTTP, dates, CLI parsing, serialisation) rather than adding a second one. When a change adds a duplicate major version of a shared dependency to the lockfile, inspect the graph (`cargo tree -d`, `pnpm why`, `uv tree`) and consolidate to one version unless an upstream transitive dependency forces the split.
- **Scope dependencies accurately.** Put test, lint, formatting and build-only tools in development or build dependency groups, never in runtime dependencies.

## Pinning and reproducibility

- **Commit lockfiles for applications; keep ranges compatible for libraries.**
  - Applications, services and internal tools commit their lockfile ([repository](repository.md#gitignore)) so every developer and CI run resolves identical packages.
  - Published libraries declare compatible version ranges in their package manifest so downstream consumers can resolve one shared version without conflict.
- **Enforce frozen installs in CI.** Run installations with the ecosystem's lockfile check (`pnpm install --frozen-lockfile`, `uv sync --locked`, `cargo ... --locked`) so manifest-to-lockfile drift fails the build instead of re-resolving silently.
- **Pin the whole build chain.** Reproducibility stops at the first unpinned tool:
  - **Package managers and runtimes:** declare the exact package manager (`packageManager` in `package.json`) and the runtime or compiler floor (`.python-version`, `rust-toolchain.toml`, `engines`, `requires-python`).
  - **Container base images:** pin by digest (`image:tag@sha256:...`), keeping the tag for readability.
  - **CI actions:** pin third-party GitHub Actions to a full commit SHA with a trailing version comment (`uses: owner/action@<40-char-sha> # vX.Y.Z`).

- **Verify the pinned toolchain.** When a pin changes, run the affected checks in a clean environment and verify that they use the pinned versions.

## Updating and reviewing

- **Put an update plan in place when adopting or forking.** Whenever adopting infrastructure software, adding a dependency reference in the project folder's `references/` directory, or creating a fork, put a mechanism in place to keep it current right away (or at the next opportunity if missed): [Renovate](repository.md#files), a scheduled Dagu workflow ([workspace](workspace.md#customizing-the-workspace)), or checks during development tasks or deployments. When the mechanism cannot be implemented immediately, check whether an issue or task already tracks it and file one if none exists.
- **Update on a steady, small-batch cadence.** Group low-risk updates (linters, type definitions, patch releases) on a regular schedule so they stay small and reviewable. Use the shared preset's groups and add project-specific groups where needed.
- **Keep dependency updates isolated.** Land dependency updates in their own commits and pull requests, separate from feature work and refactors, so regressions bisect and revert cleanly.
- **Read release notes; never automerge.** Automated dependency updates are never automerged on green CI alone. Read the upstream release notes or changelog for bug fixes, security fixes, deprecations and behavioural changes before merging.
- **Verify behavioural changes on high-risk majors.** A green test suite proves only what the tests already assert. When a major upgrade touches a library that shapes output (a template engine, serialiser or parser), sits on a security boundary (authentication, cryptography, sandboxing), or formats error text that later passes through redaction or logging:
  - treat the upgrade as `high` risk in [triage](../../review/references/triage.md#high-a-miss-is-expensive-or-cannot-be-undone) rather than a mechanical bump;
  - read the upstream upgrade guide and changed defaults;
  - compare the old and new versions against representative inputs when existing tests do not pin formatting, error messages or edge cases.
- **Document consumer-visible effects.** When a dependency update raises a minimum runtime or compiler version, changes documented behaviour or alters an upgrade step, update the repository's documentation and release-note mechanism in the same change.

## Configuring Renovate

- **Check what the repository inherits first.** Before editing the repository's root `renovate.json`, read its `extends` entries and the presets they reference. Check which rules apply to the update in question. If the effective configuration already does what you need, leave it in place.
- **Put organisation-wide policy in the shared preset.** Use the owning organisation's `.github` repository for rules intended to apply consistently across repositories that inherit the preset. Examples include release cooldowns, full-SHA pins, and queue limits. Find consumers by searching repository configs for the preset reference in `extends`. Check the effect on representative consumers and their overrides before changing the default. The Wyrd Company preset is [`renovate-config.json`](https://github.com/wyrd-company/.github/blob/main/renovate-config.json), with its defaults explained in the [preset README](https://github.com/wyrd-company/.github#renovate).
- **Keep project-specific rules in the repository.** Use the repository's root `renovate.json` for rules tied to its dependencies, tests, or release process. Examples include holding a dependency for runtime compatibility, grouping packages tested together, and scheduling updates around the project's releases. Keep the shared preset in `extends` and scope each rule to the updates it needs to change. When a local group combines updates with different inherited schedules, give the group an explicit `schedule` in its package rule. To change an inherited schedule without regrouping updates, set `schedule` in a matching repository `packageRules` entry. A local schedule replaces the inherited schedule, so include any weekly window you want to keep. Use `lockFileMaintenance.schedule` for lockfile refreshes and preserve a weekly window when adjusting it around a release freeze.

## Asking upstream for a change

An issue, comment, discussion or pull request to a project we do not own follows the [upstream skill](../../upstream/SKILL.md).

## Pruning and lifecycle

- **Remove unused dependencies.** Delete dependencies when the code that used them goes, and check periodically or in `task lint` for orphans (`knip` for JavaScript and TypeScript, `cargo-machete` for Rust, `deptry` for Python).
- **Track end-of-life runtimes and archived upstreams.** When a runtime, framework or direct dependency reaches end of life or is archived upstream, file an issue with its replacement or exit plan rather than waiting for a build break.

## Enforcement

Prefer an automated check over a review habit ([instructions](instructions.md#every-instruction)):

| Rule | Enforced by |
|---|---|
| Lockfile freshness and reproducibility | CI (`--frozen-lockfile` / `--locked`) |
| No automerge and weekly lockfile maintenance | [Organisation Renovate preset](#configuring-renovate) |
| Scheduled groups for low-risk updates | [Organisation Renovate preset](#configuring-renovate) and repository rules for project-specific groups |
| Full-SHA pins for GitHub Actions and digest pins for container images | [Organisation Renovate preset](#configuring-renovate) for supported dependencies and pull request review for new pins |
| Keeping infrastructure applications, `references/` clones and forks current | Renovate, scheduled Dagu workflows, deployment/task checks, or a tracked issue or task |
| Unused dependencies | `task lint` or scheduled cleanup (`knip`, `cargo-machete`, `deptry`) |
| Release-note and behavioural review | Pull request review |
| Upstream requests | Review the draft against the [upstream skill](../../upstream/SKILL.md) before the operator approves it |
