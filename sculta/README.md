# sculta

The skill an agent uses to make a 3D model with the `sculta` CLI: parts to 3D-print, assets for the web or a game engine, and rendered views or dimensioned drawings for diagrams and documents. It holds what the tool's own reference (`sculta spec`) does not: the workflow, the unit and format for each use, how to check the geometry and every output, and what the installed build cannot do.

The workspace installs the `sculta-3d` npm package through the `workspace-dotfiles` tool manifest. The skill uses the CLI, not the package's MCP server, because a CLI costs context only in the sessions that use it.

| File | What it is for |
|---|---|
| [SKILL.md](SKILL.md) | The modelling workflow, the unit and format for each use, checking outputs, and the installed build's limits |

## Sources

The skill is written in our own words. Version-specific claims (the output units, the build's limits, the drawing defect) were checked against `sculta-3d` 0.4.6 on 2026-12-15.

| Source | License | What the skill drew on |
|---|---|---|
| [sculta `SKILL.md`](https://github.com/wrong-nebula/sculta/blob/c2d1aa94b5be42c4445678d0114efd30eaaed51a/SKILL.md) | GPL-3.0-or-later | The modelling traps (`--scene`, through-cuts, overlapping joins, `_` helpers, bevel before shell) and the 3D-printing advice (millimetres, `segs=64`, fitted holes first). The skill does not take its MCP-first interface choice. |
| [sculta `docs/agent-setup.md`](https://github.com/wrong-nebula/sculta/blob/c2d1aa94b5be42c4445678d0114efd30eaaed51a/docs/agent-setup.md) | GPL-3.0-or-later | The rule never to pass `--no-strict` to get a result. |

Formats and tools the skill uses, rather than drew on:

| Source | License | Use |
|---|---|---|
| [sculta](https://github.com/wrong-nebula/sculta) (`sculta-3d` on npm) | GPL-3.0-or-later | The modelling CLI. |
| [agent-browser](https://github.com/vercel-labs/agent-browser) | Apache-2.0 | Viewing SVG drawings. |
