# Dependency security

Read this when configuring or reviewing release cooldowns, install scripts, vulnerability checks or license audits for dependencies.

## Supply-chain security

- **Enforce a 3-day release cooldown.** Require newly published package versions to soak for 3 days before Renovate proposes them or a package manager installs them, so fresh account-takeover and typosquatting releases are caught upstream before landing. Set `minimumReleaseAge: 4320` in `pnpm-workspace.yaml` or `exclude-newer = "3 days"` under `[tool.uv]` in `pyproject.toml` to apply the cooldown during dependency resolution and lockfile refreshes.
- **Exempt what we maintain.** The cooldown guards against publishers we cannot vouch for, so releases your organization publishes, and releases of a project where one of your operators is a maintainer, do not wait. Everything they depend on still does. Exempt them by exact package name, or by a scope or namespace only your organization can publish to. Never exempt by source repository URL, because any publisher can claim yours. For Renovate, list them in your organization's [shared preset](dependencies.md#configuring-renovate) with `minimumReleaseAge: null`. Its README names them; a repository rule that sets the age overrides it. For pnpm, wherever `minimumReleaseAge` is set, add your scope, such as `"@your-org/*"`, and the exact name of each package you maintain outside it to `minimumReleaseAgeExclude`. For uv, set each package to `false` in `exclude-newer-package`.
- **Make any other exception temporary, and only for an urgent security fix.** If the package manager's cooldown blocks a fix, scope the exception to the affected dependency and the fixed version where supported. For pnpm, use `name@version` in `minimumReleaseAgeExclude`. For uv, set a cutoff for the affected package in `exclude-newer-package` that admits the fixed release's artifacts. Record the advisory and removal date in the pull request. Remove the exception once the fix passes the normal cooldown.
- **Disable install lifecycle scripts by default.** In JavaScript and TypeScript repositories, block arbitrary `postinstall` execution and allow only packages that compile native code. For npm, use `ignore-scripts=true`. For pnpm, use the `allowBuilds` allowlist in version 11 and later, or `onlyBuiltDependencies` in earlier versions. pnpm can write a placeholder in `allowBuilds` for an unreviewed build; replace it with an explicit allow (`true`) or deny (`false`) decision under this policy, since leaving it undecided can block installation or lockfile regeneration.
- **Audit vulnerabilities and licenses in CI.** Run offline license and policy checks (such as `cargo deny` license rules) in `task check`, and run live vulnerability audits (`cargo audit`, `pnpm audit`, `pip-audit`, or `osv-scanner`) in CI when a manifest or lockfile changes and on a scheduled workflow so a newly published advisory does not block unrelated pull requests. When an advisory is unreachable in the repository, record a scoped, time-boxed ignore with the reason and review date rather than suppressing the check globally.
- **Record third-party licenses for included code or assets.** Any vendored or bundled third-party code or asset carries its license file in `LICENSES/` ([repository](repository.md#license)).

## Enforcement

| Rule | Enforced by |
|---|---|
| 3-day cooldown for Renovate proposals | [Organisation Renovate preset](dependencies.md#configuring-renovate) where release timestamps are available. The preset also names the packages we maintain, which do not wait. npm updates require a timestamp, and repositories can require timestamps for other datasources. Vulnerability-alert PRs bypass Renovate's proposal cooldown. The package manager can still enforce its own cooldown during lockfile updates. |
| 3-day cooldown during dependency resolution | Repository package-manager configuration. For weekly lockfile refreshes, Renovate passes the age limit to npm and Poetry. |
| Blocked install lifecycle scripts | Repository package-manager configuration (`.npmrc` or `pnpm-workspace.yaml`) |
| Licenses and dependency policy | `task check` / CI (`cargo deny` and ecosystem policy checks) |
| Known vulnerabilities | CI on manifest or lockfile changes and on a scheduled workflow (`cargo audit`, `pnpm audit`, `pip-audit`, `osv-scanner`) |
