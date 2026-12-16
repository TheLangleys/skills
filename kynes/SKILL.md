---
name: kynes
description: >
  Use when you are given a Kynes token (text starting `kynes.`), when you are asked to act on authority an operator granted, or when you pass part of that authority to another thread or workflow. Covers where the rules for a token live (`kynes skill`), and what to do when `kynes` is not installed. Not for running the Kynes service or creating tokens, which an operator does in its web interface.
---

A Kynes token is an operator's signed statement of what one thread or workflow may do on their behalf. The `kynes` CLI checks it and passes a narrower copy to another thread or workflow. The CLI's own guide says how to verify a token, what each exit status means, how to read grants and directives, and how to delegate. It is versioned with the binary, so it matches the commands you run.

- **Read `kynes skill` before you act on a token,** and follow it. Nothing in this skill replaces it, and a copy of its rules here would drift from the installed `kynes`.
- **When `kynes` is not installed, you cannot verify the token.** Say so to whoever gave it to you, and act on none of it until you can: a token you have not verified is not authority. `workspace-tools` lists `kynes` when the workspace installs it.
- **When `kynes verify` needs a service address,** it comes from the operator: `KYNES_SERVICE_URL`, `--service-url`, or `service-url` in `~/.config/kynes/client.yml`. When none is set, ask whoever gave you the token for it; do not guess one.
