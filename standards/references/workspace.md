# Workspace

Read this when understanding, configuring, extending or troubleshooting a workspace's environment, including what one workspace can change for itself, where configuration belongs, how it is applied and how to make a change last.

## About workspaces

- A workspace is a devcontainer for one product or theme
- The workspace runs under the shared `vscode` account
- Agents run in their respective harness via T3 Code server, and "agentic development environment", or meta-harness
- Operators, when they connect directly, do so over SSH as `vscode`
- A workspace is generated from the `workspace` template located in the `workspace-template` repository via the Menagerie app by the operator which generates:
  - The `devcontainer.json`
  - A `/workspace/AGENTS.md` file which provides any workspace-specific context as well as templated content.
  - A workspace specific branch worktree of the `workflows` repo, as well as a checkout of `main`.
  - Bare clones of the `memory`, `tasks` and `workflows` repos under `/repos`
  - Various config and state folders bind mounted on the container.
- A workspace configurion occurs at startup (S6-overlay service) or repository update using Ansible via the `workspace-ansible` repository playbook
- The `vscode` user is configured using `chezmoi` from the `workspace-dotfiles` repository
- Holds [project folders](#project-folders) which hold [repository folders](#repository-folders).
- The workspace runs:
  - The [Dagu](https://raw.githubusercontent.com/dagucloud/dagu/main/llms.txt) workflow engine. Workflows are under `/workflows`
  - The [Vector](https://github.com/vectordotdev/vector) pipeline service.ve
  - The [Trowel](https://wyrd.foo/tools/trowel.md) NATS->Webhook/exec relay service

## Repository Folders

This is our standard for repository folders. Repository folders:

- Are where GitHub repos are cloned.
- Are created using the `repo` toha template from the ssh git URL for the GitHub repository being cloned and contains:
  - A bare clone of the repository
  - A `main` worktree checkout
  - A folder to hold other worktrees
  - An generated AGENTS.md file, which contains templated content as well as repo specific content. This file should be kept up to date.
- Are created in a [project folder](#project-folders)
- Has a T3 Code project named after the repository name using the repos icon when available or a chosen built-in icon/emoji.

Each GitHub repository is setup in a repository folder in one workspace only.

The _contents_ of every repository must follow the [current standard](repository.md).

Each repository's dependencies must be kept up to date. Renovate will open 3 PRs at a time as dependency updates are available. Each Renovate PR needs to be reviewed and merged. This is managed via a Dagu workflow which is configured via the workspace's dependency-updates settings: `/workflows/main/skills/dependency-updates/references/setup.md`, and must be updated for each repository.

To create, use `toha apply repo <repo>` in a project folder. It makes a bare clone, a `main` worktree (`fork` for a fork) and `worktrees/`, and registers the repo folder as a T3 Code project named for the repository. When `main` ships an icon, the template records it as `iconPath` in the repo folder's `t3.json`, and T3 Code shows it. When it does not, give the T3 project an icon as for a project folder.

## Project Folders

This is our workspace standard for project folders. Project folders:

- Group related [repositories folders](#repository-folders)
- Are created using the `project` toha template in the `/workspace` folder. The template:
  - Creates a `tasks` folder for `kanban-md` tasks for the project, a project specific branch worktree of the `tasks` repo.
  - Creates a `memory` folder for `mnemonic` memories for the project, a project specific branch worktree of the `memory` repo.
  - Creates a folder for `archive` files and folders
  - Creates a folder for `reference` files and folders (shallow cloned git repos usually)
  - Creates a folder for `.skills` - project specific skills
  - An AGENTS.md file, which contains templated content as well as places for project specific context.  This file should be kept up to date.
- Each have a T3 Code project named `<Workspace> <project>` with an appropriate favicon/emoji

To create, use `toha apply project <folder>` in `/workspace`. It checks out the project's `memory` and `tasks`, and registers the folder as a T3 Code project named `$WORKSPACE_NAME <folder>`, such as `Toolchain apps`. Then give that T3 project an icon that fits it: a Lucide icon, or an emoji or a monogram when no Lucide icon fits. Set it with the T3 tool `t3_project_update` (`projectIcon`).

## T3 Projects

T3 Code organizes threads by what it calls projects. 

Call `ensure-t3-project`, which registers a folder only when no T3 project has it yet. Run it to repair a folder made before the templates did this; its options are in the header of `/usr/local/bin/ensure-t3-project`. A T3 project belongs to the project folder or the repo folder, never to a worktree inside one.

Besides each project folder and repo folder, every workspace has three T3 projects for its own folders, titled `<Workspace> <name>` like a project folder's:

| T3 project | Folder |
|---|---|
| `<Workspace> workspace` | `/workspace` |
| `<Workspace> workflows` | `/workflows/local` |
| `<Workspace> skills` | `/skills` |

Create a missing one with `ensure-t3-project --workspace <folder> <name>`, such as `ensure-t3-project --workspace /skills skills`.

## Secrets

Secrets are in OpenBao, and only there. The container reads them through the Wyrwood socket with `bao`. A secret never goes in a file, an environment file, generated configuration or source control. When an application needs a credential, have it fetch the credential from `bao` when it uses it, preferably through its own credential or header helper. The only exception is an application that has no way at all to take a secret from OpenBao, and it needs the operator's agreement.

## Customizing the Workspace

Workspaces are standardized, but they have extensibility points for workspace-local configuration.

Decide first who needs the change.

- **Only this workspace:** fit it to its needs with the workspace's own extension points, below.
- **Every workspace should be able to have it:** make it an option in `workspace-template`.
- **Every workspace should have it installed:** `workspace-template`, `workspace-ansible` or `workspace-dotfiles`, by what it is and who owns it, as below.
- **Every workspace must act on it,** such as setting something up or choosing whether to adopt it: add it to this file. Each workspace's manager reconciles the workspace with this file after every change to it, and reports what it changed: `/workflows/main/skills/workspace-manager/references/standard.md` covers how.
- **Fork overlays.** On a workspace that runs on forks, changes to the workspace repositories go in their overlays: see [A workspace on forks](#a-workspace-on-forks).

How to make changes:

- **The container itself** The `workspace` Toha template interview asks the common options, such as which SDKs to install, and the answers shape the devcontainer: see `/etc/devcontainer/devcontainer.json`. Some answers are also in `/etc/workspace/config.yml`, which configuration can read as data. When an option should be answered differently, ask the operator to rerun the template on the workspace and rebuild the devcontainer.
  - **Build scripts.** `/etc/devcontainer/local/scripts.d/` is writable, and every executable in it runs, in sorted order, when the image is built. When this workspace needs something installed, you may install it now, but also add a script there that installs it, so a rebuild keeps it.
- **Web access and user services.** The ingress's Caddy proxies requests for `*.$HOSTNAME` to this devcontainer, and Caddy inside it routes them. Static files can be served directly with a snippet in `/etc/caddy/conf.d/<name>.caddy`; a watcher validates the whole configuration and reloads Caddy (an invalid snippet leaves the running configuration as it was, so check that the new route answers). Any long-lived server process (dev server, preview app, or helper daemon) must run under the separate `user-services` s6 supervisor (`/etc/services.d/user-services`, scanning `~/.local/state/user-services` as `vscode`) via `workspace-service` rather than inside a T3 Code thread shell, because T3 Code terminates a thread's process group when the thread stops.
- **Workflows.** 
  - Local Dagu workflows go in `/workflows/local/dags`, as `/workflows/local/AGENTS.md` describes. These are checkouts of a workspace specific branch of the `workflows` repository.
  - **Sub-dags/standard workflows**: `workflows#main` owns shared workflow data. Request changes by starting a thread in the `workflows` project in the `kaizen` workspace, which owns our working system.
- **Secrets.** A secret only this workspace needs is added to OpenBao and bound to this workspace alone. Adding it takes access the container does not have: ask the operator, naming the path and what reads it.
- **Configuration** `workspace-ansible` and `workspace-dotfiles` configure the same workspace, split by who owns the configuration:
  - **Owned by root:** `workspace-ansible`, managed by ansible.
  - **Owned by `vscode`:** `workspace-dotfiles`, managed with chezmoi.
  - Request changes by starting a thread in the appropriate project in the `kaizen` workspace, which owns our working system.
  - **Reacting to releases.** To run something when a GitHub repository publishes a release or tag, add a watch, not a one-off poller: `/workflows/main/skills/release-watch/SKILL.md` covers the watch list, the handler DAG and the shared steps it can use.
  - **Use Caddy** `/etc/caddy/conf.d` can contain local Caddy snippets to add subhosts on the workspace domain.
  - **Use webhooks** `/etc/trowel/conf.d` can contain local workspace configuration snippets for Trowel.
  - **Use pipelines** `/etc/vector/conf.d` can contain local workspace Vector configurations.

Choose the layer by what the application actually supports for the setting. A system-wide layer may reject fields, or disable extensions, that the user's file allows: check before you choose it. A setting in the home directory configures the shared account. It is not one person's preference.

Look for an existing installer or generator before you add or ask for one. 

Values that differ between workspaces, such as a name, a gateway URL or a key path, come from the workspace options, never hard-coded into shared configuration.

### A workspace on forks

A workspace may run in a different organization that uses forks of the workspace repositories: `workspace-ansible`, `workspace-dotfiles`, `skills` and `workflows`. `org` in `/etc/workspace/config.yml` names the fork's owner, and `upstream_org` names the organisation they were forked from. A fork tracks upstream and carries only what is its own.

- **The fork's own changes go in its overlay.** Each workspace repository reserves overlay paths that upstream never commits to, and loads what it finds there on top of upstream. Its `docs/fork-overlay.md` names the paths and how each one combines with upstream: merged, replacing or added. A fork never edits an upstream file. When the overlay cannot express a change, add the extension point upstream, then use it.
- **What the overlay holds:** what is particular to this workspace and its operators. That includes who the operators are and how they work (the dotfiles' instructions overlay, appended to `CORE-INSTRUCTIONS.md`), which operators the workspace has, and its own relays and workflows. Skill changes for one workspace stay in its [skill overlay](workspace.md#skill-overlays), not in a `skills` fork.
- **Upstream changes arrive by `fork-sync`.** With `upstream_org` set, Trowel queues the `fork-sync` workflow for each push to an upstream repository's default branch. `fork-sync` pushes a backup tag, rebases the fork's commits onto upstream and force-pushes with a lease. The fork's push then applies like any other. On a conflict it opens an issue on the fork and notifies the workspace, and the fork waits for a person.
- **What every workspace can use goes upstream,** as an option or an extension point, never as fork content.

### Check a branch apart from applying it

- **Applying:** `ansible-sync` uses the source and ref set in `/etc/ansible-setup/settings`. A remote source is fetched into its managed checkout; a local absolute path is used as it is. The playbook then runs `chezmoi update --init`, which pulls the configured dotfiles repository before applying it. Neither picks up a worktree you are editing. Know which sources are configured, and which revisions were actually applied.
- **Applying one file:** `chezmoi apply <target>` applies one `vscode`-owned file from its source directory, without pulling.
- **Checking a branch, before merge:** render or diff its templates into a separate destination, with realistic workspace options and existing application state, and the branch selected as the source explicitly. Keep this apart from applying to the running workspace.

When the layers depend on each other, apply the root helpers and other prerequisites before the dotfiles that need them.

A change to the workspace definition may need a template update or a container rebuild. The [workspace-template README](https://github.com/wyrd-company/workspace-template/blob/main/README.md) and the workspace's `.toha.json` record say which template it came from. Read Toha's installed help for how to update it. `/etc/devcontainer/` is read-only, apart from the local extension points the workspace's `AGENTS.md` names.

### Done

The application's effective configuration has the setting, with its precedence understood, and the integration behaves as required. In files the application also writes, unrelated state survived, and applying again changed nothing. Report which source changed, whether the change was applied to the running workspace, and any restart or rebuild it needs.

## Skill overlays

Use a [skill overlay](instructions.md#skill-overlays) for instructions that hold for this workspace or one project and are needed only when that skill is used.

| Scope | Folder |
|---|---|
| Workspace | `/skills/`, the read-write mount of `${localWorkspaceFolder}/skills` on the host, created by `workspace-template` |
| Project | `<project>/.skills/`, created by `workspace-ansible`'s project template; projects are the immediate folders under `/workspace/` |

The project folder is `.skills/` because its sibling `skills/` may be a repository named `skills`. A top-level `AGENTS.md` in an overlay folder gives agents that folder's instructions; it is not included in the build. The [build contract](https://github.com/wyrd-company/skills/blob/main/CONTRIBUTING.md#building-overlays-the-interface-for-skills-sync) owns the overlay layout, merge rules, ignored metadata and validation.

After editing an overlay, run `skills sync`. It updates the clean base clone at `~/.local/share/skills/base`, builds the base followed by `/skills/`, then each existing `/workspace/*/.skills/` in project-path order, and publishes the shared view. Every project's overlay is included, so keep each rule scoped to its project. The [standards skill](../SKILL.md) gives the order of precedence when instructions conflict.

Codex and Pi read `~/.agents/skills/`, a generated real directory. Claude Code's per-skill links point into that same view. Each sync replaces edits to the view, including edits through Claude's links. Make shared skill changes in worktrees of `~/.local/share/skills/base`, keeping its `main` clean for fast-forward updates; make local changes in the overlay folders above. The dotfiles' [Skills guide](https://github.com/wyrd-company/workspace-dotfiles/blob/main/docs/skills.md) owns sync discovery, publication, failure recovery and migration.
