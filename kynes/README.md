# kynes

The skill an agent uses when it is given a Kynes token: an operator's signed statement of what a thread or workflow may do on their behalf. It points to `kynes skill`, the `kynes` CLI's own guide to verifying a token, acting on its grants and directives, and delegating part of it, and says what to do when `kynes` is not installed. The rules stay in the CLI so they match the installed version, as `contact` does with `deck skill`.

The workspace installs `kynes` through `workspace-dotfiles`; its tool manifest lists it for `workspace-tools`.

| File | What it is for |
|---|---|
| [SKILL.md](SKILL.md) | Where the rules for a token live, and what to do without the CLI |

## Sources

The skill is written in our own words. It draws on no other skill.

Formats and tools the skill uses, rather than drew on:

| Source | License | Use |
|---|---|---|
| Kynes, its `kynes skill` guide and `kynes verify` | Ours | The CLI the skill names, and the guide it points to. |
