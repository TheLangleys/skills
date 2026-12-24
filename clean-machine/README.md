# clean-machine

The skill an agent uses to run a check on a clean, disposable machine: Linux on [Boat](https://boat.dev), macOS on [Revyl](https://revyl.com), or Windows on [Modal](https://modal.com) through `windows-run`. It covers when a clean machine proves more than the workspace or a CI runner can, choosing the system, cost, keeping secrets off the machine, evidence, and deleting every machine it made. It records machines through [ledger](../ledger/SKILL.md). `executing`, `review`, `standards` and `upstream` point to it from proving work, user-acceptance testing, release checks and cleanup.

The workspace installs the commands and their OpenBao-backed wrappers through `workspace-dotfiles`; see its [Boat](https://github.com/wyrd-company/workspace-dotfiles/blob/main/docs/boat.md), [Revyl](https://github.com/wyrd-company/workspace-dotfiles/blob/main/docs/revyl.md) and [windows-run](https://github.com/wyrd-company/workspace-dotfiles/blob/main/docs/windows-run.md) documents.

| File | What it is for |
|---|---|
| [SKILL.md](SKILL.md) | When to use a clean machine, choosing the system, cost, secrets, evidence and cleanup |
| [references/linux.md](references/linux.md) | Boat sandboxes: one command, several steps, and a URL for a person to try |
| [references/mac.md](references/mac.md) | Macs on Revyl |
| [references/windows.md](references/windows.md) | Windows machines through `windows-run` |
| [references/proof-inputs.md](references/proof-inputs.md) | Preparing a Git checkout or tool installation the proof needs |

## Sources

The skill is written in our own words. It draws on no other skill. The Mac and Windows commands, and the state of those machines, were checked on 2026-12-23 by installing and running released command-line tools on them.

Formats and tools the skill uses, rather than drew on:

| Source | License | Use |
|---|---|---|
| [Boat CLI](https://docs.boat.dev/cli-reference), version 1.0.100 | Proprietary | The commands and options the skill names, read from the CLI's `--help`. |
| [Boat billing](https://docs.boat.dev/billing), read 2026-11-14 | Proprietary | How included hours, machine sizes and the wallet are charged. |
| `wyrd-company/workspace-dotfiles`: [docs/boat.md](https://github.com/wyrd-company/workspace-dotfiles/blob/0b46c2cdc46f60dfe071950229a6a1250d0e90f7/docs/boat.md) | Ours | How the Boat CLI is installed and gets its API key. |
| [Revyl computers](https://docs.revyl.com/computers) and the [Revyl CLI](https://github.com/RevylAI/revyl-cli), version 0.3.97 | Proprietary service, MIT CLI | The Mac commands, their limits and what the image holds. |
| [Modal Windows Sandboxes](https://modal.com/docs/guide/sandbox-windows), read 2026-12-23 | Proprietary | What the Windows machine is and how it is billed. |
| [GitHub-hosted runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners), read 2026-12-23 | Documentation | That standard runners are free for public repositories. |
