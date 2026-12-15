# organization-onboarding

Bring a new organization onto the workspace stack by creating upstream-tracking forks, connecting organization-controlled identities and services, and proving they work in one pilot workspace.

| File | What it is for |
| --- | --- |
| [SKILL.md](SKILL.md) | Inputs, repository and overlay choices, rollout and acceptance |
| [GitHub Apps and webhooks](references/github.md) | App ownership, signing, installation and the fork event chain |
| [Discord and Deck](references/discord.md) | Bot ownership, installation, channel grants and verification |
| [Homelab, workspace services and Cloudflare](references/workspace-services.md) | Existing and separate homelab deployments, workspace provisioning, and optional edge configuration |

## Sources

| Source | License | What we drew on |
| --- | --- | --- |
| [Workspace standard](https://github.com/wyrd-company/skills/blob/e121d0d446280c93347565d6709aa5867db96b8b/standards/references/workspace.md#a-workspace-on-forks) | CC0-1.0 | The four upstream-tracking repos and scope of fork, workspace and project changes. |
| [workspace-ansible](https://github.com/wyrd-company/workspace-ansible/tree/5c63465d73e3a559ad6e81fa79b4f51a0646fae4/docs) | MIT | Ansible overlay behavior, bootstrap inputs and GitHub App configuration. |
| [workspace-dotfiles](https://github.com/wyrd-company/workspace-dotfiles/tree/f0f28c4738d2b4d50b652d5412850b0b7b2c0d55/docs) | MIT | Dotfiles overlay behavior, GitHub App key import and signing, and skills discovery. |
| [workflows](https://github.com/wyrd-company/workflows/blob/bf49ea9b2cda805d666687344823acba3af56749/README.md#fork-sync) | Ours | Fast-forward and rebase paths, required permissions and event-driven fork updates. |
| [workspace-template](https://github.com/wyrd-company/workspace-template/blob/46a31307ba2e7026971a6543d1a0d58d2a80f6f3/docs/devcontainers.md) | MIT | Workspace configuration, private memory checkout, services, host bindings and provisioner requirements. |
| [GitHub App Transit signer](https://github.com/wyrd-company/gh-vault-agent-app-token/blob/f430ab45dc0c73115e7138c48ec096fe03428b77/internal/transit/transit.go) | Apache-2.0 | The signing request path and hash algorithm field used when minting App tokens. |
| [Public homelab Ansible example](https://github.com/TheLangleys/homelab/tree/819ab741c8183ab2c3cee4952e81c9b5ab730686) | No license declared | The division between tracked host configuration and external service enrollment, and how shared provisioner and broker access can affect a pilot. |

The deployment's infrastructure runbook supplies the instance-specific Deck, Trowel, Menagerie and Cloudflare settings when the skill is used.
