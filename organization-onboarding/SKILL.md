---
name: organization-onboarding
description: Use when onboarding a new organization to the workspace stack on an existing homelab or a separate deployment, or resuming its first workspace rollout. Covers upstream-tracking forks, organization overlays, GitHub and Discord Apps, infrastructure access, Cloudflare when needed, and pilot acceptance. Not for configuring a single workspace (`standards`) or contacting someone in Discord (`contact`).
---

# Organization onboarding

Bring up one pilot workspace that uses the new organization's repositories, identities and services. Keep the onboarding record in a private task on the operator's board, using [task-authoring](../task-authoring/SKILL.md) if a task is needed. Record each resource's account or destination, current state, owner, access decision, secret reference where applicable, source revision, and verification or next step. Link the record in the handover. Inventory existing resources before creating anything, reuse those that match, and resume from the first unverified dependency.

## Gather the inputs

Assume the operator can provide signed-in browser sessions for GitHub and the Discord Developer Portal, a human `gh auth login`, and `wrangler login`. Check the effective account and its authority in each service you use. Where the workspace's GitHub App shim supports human mode, use `gh --as-user` for authorized bootstrap commands. Use the workspace App identities for acceptance.

Discover these inputs from existing configuration and ask the operator for the missing ones together. Ask for access or for the named administrator to perform a specific step.

- **GitHub:** Target and upstream owners, the authority to create forks and install organization-owned Apps, and the organization webhook owner when event routing is in scope. Confirm enabled harnesses, existing repository names, whether existing repositories are safe to reuse, and where the pilot's backup should live.
- **Discord:** The organization-controlled developer team, the server and pilot channel IDs, and who can install the bot and grant its channel permissions. Confirm the intended bot and which workspaces should reach which channels.
- **Homelab and workspace services:** A pilot slug unique across the deployment, the host and domain, the infrastructure repository and who can preview and apply its changes. Agree who may share host access, credentials, event feeds, recorded data and workspace login in both directions. Identify the administrators who can provision the host, configure Menagerie, import GitHub App keys into OpenBao, bind Wyrwood policies, issue Xolotl access, and update Deck and Trowel. Collect the human Git operator handles and public signing keys or confirm the existing operator policies.
- **Cloudflare when used:** Account, zone and intended hostname, the service to expose or deploy, and who can change the relevant Worker, DNS, Tunnel or Access policy. Capture the intended exposure and allowed audience.

Keep private keys, tokens and webhook secrets in the service's approved secret store. Use the operator's secure input or direct secret-store entry for a secret only they can supply. Record secret references and resource IDs in the onboarding record.

## Prepare the GitHub organization

1. Fork `workspace-ansible`, `workspace-dotfiles`, `skills` and `workflows` into the target owner with their upstream names. Check each resulting GitHub repository's fork parent, visibility and default branch. The current sync workflow expects `main` on both sides. For an existing same-name repository with a different parent, ask its owner how to reconcile it. Use the [workspace standard](../standards/references/workspace.md#a-workspace-on-forks) and [GitHub's fork API](https://docs.github.com/en/rest/repos/forks).
2. Prepare the target organization's private `memory` repository with an initialized `main` and its own `tasks` repository. Reuse the organization's existing stores when they fit. Give automation the read and branch write access its workspace and project setup needs. Use the shared `workspace-template` unless the operator has chosen another supported template. Check the workspace backup destination separately because it has its own credential and data ownership.
3. Set up the Apps and plan signed event delivery using [GitHub Apps and webhooks](references/github.md). Land the fork configuration and review the App installations and intended signing grants before the first apply. Use the [event audience check](references/workspace-services.md#verify-event-recipients-before-activation) before activating new webhooks or the Discord bot.

## Apply organization settings through extension points

Read the selected revisions' overlay and provisioning docs. Keep each organization-specific change at the extension point that owns it.

| Repository or layer | What to configure |
| --- | --- |
| `workspace-ansible` | Put the new organization's complete `github_apps` map in `fork/vars.yml`. Add root-owned settings there, use `fork/templates/etc/` for added or replacement templates, and use `fork/tasks/*.yml` for tasks that run after provisioning. Track upstream changes to any template the fork replaces. |
| `workspace-dotfiles` | Put operator data and relevant client defaults in `.chezmoidata/zz-fork/`. Maps merge and lists replace, so supply the full intended operator list. Put organization agent instructions in `.includes/fork/`. |
| `skills` | Use the fork as the base. Put workspace-specific additions under `/skills` and project-specific additions under the project's `.skills/` using the [overlay layout](../standards/references/workspace.md#skill-overlays). |
| `workflows` | Keep shared `main` aligned with upstream. Put workspace jobs and settings on `workspace/<slug>`, which becomes `/workflows/local`. |

When a needed organization setting has no supported extension point, propose that point upstream and record the dependency. Before a pilot apply, review the fork diff against upstream and render changes with the pilot options. Use the repository's focused overlay and GitHub App checks where applicable.

## Bring up one pilot

1. Prepare the host and service configuration using [Homelab, workspace services and Cloudflare](references/workspace-services.md). Confirm effective grants before binding the pilot. Set `org` to the target GitHub owner and `upstream_org` to the upstream owner in the template answers. Configure an organization-owned or explicitly approved backup remote. Provision the pilot, apply the approved source revisions, then [recheck signing against the applied bindings](references/workspace-services.md#recheck-signing-after-provisioning). Verify the running workspace's effective config, service destinations, repository remotes and applied revisions.
2. After the event audience check, enable the [GitHub webhook](references/github.md#wire-repository-events) and configure [Discord and Deck](references/discord.md). Use the agreed pilot channel for a message and reply when the onboarding scope authorizes that test.
3. Exercise the normal entry points. In a fresh session for each enabled harness, verify App token minting through a target repo read and exercise an authorized write in a pilot repo when that harness needs it. Exercise human Git signing and an automation operation under their own identities. Run the [access and service checks](references/workspace-services.md#check-access-and-service-destinations-from-the-pilot), including the Dagu login allow and deny checks, then verify `skills sync`, memory, tasks, workflow checkouts and a Dagu run.
4. With an upstream event feed, observe the upstream push enqueue the `fork-sync` DAG and the resulting fork push enqueue its workspace update. Check each fork with an actual push or authorized redelivery and record which portions ran. A redelivery that leaves the fork head unchanged can show upstream routing, so confirm the fork update separately. When upstream events are unavailable, [run fork sync manually](references/github.md#choose-how-upstream-pushes-reach-fork-sync), verify the fork update and record automatic sync as pending.
5. Hand over the onboarding task with the resource inventory, source revisions, evidence links, maintenance owners and remaining steps. Record the Discord round trip and any scoped DNS, TLS, deployment or access checks. Mark unexercised paths as pending. Expand to other workspaces after the pilot meets the agreed acceptance checks.
