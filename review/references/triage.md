# Triage

Read this before dispatching a review and again at the start of the round, before the detailed read. It sets the level the review runs at: `low`, `normal` or `high`. What each level does is in the [skill](../SKILL.md#level).

The level answers one question: what does it cost if this work is wrong and the review misses it? Spend review where a miss is expensive. A `high` review of a typo wastes a day of tokens; a `low` review of a permission check ships a hole.

## Where the level comes from

- **The task's `risk` and the level in the dispatch brief** set the floor. Use the higher value when both are set.
- **Your triage** can raise it. Work it out from what the change touches, the files and the handoff, before the detailed read.
- **What you find** can raise it again during the review.

With no floor set and no matching signal, the level is `normal`.

## Before dispatch

Apply the signals below before choosing the reviewer. Trace who uses the changed instructions and what decisions they govern, even for a one-line diff. Carry forward any higher level recorded in the previous round's handoff. Name the level and the signals that set it in the brief.

For a `high` review, check that the selected environment exposes a delegation tool to the reviewer and permits delegated reviewers to use it. Use the environment's documented support for delegation from a reviewer session or a successful lens run from the same setup as evidence. If you cannot establish that capability, report what is missing and leave the review waiting for a capable reviewer.

## Signals

Read the change's file list, its diff stat, the handoff and the task's **Constraints**. Then take the highest level any signal gives.

### `high`: a miss is expensive or cannot be undone

- **It cannot be undone:** data migrations, deletions, releases, publishing, anything that sends messages or spends money.
- **Security:** authentication, authorization, secrets, crypto, input that crosses a trust boundary, sandboxing, the permissions of agents or tools. In a repository at the early stage of the [maturity standard](../../standards/references/maturity.md), this signal gives `normal`, unless the work is one of the cases that standard always hardens.
- **Contracts others depend on:** public APIs, schemas, wire and file formats, CLI flags others script against.
- **Shared foundations:** CI and release pipelines, build tooling, infrastructure, devcontainer definitions, code most of the repository calls.
- **High-risk dependency upgrades:** major upgrades to libraries that shape output (template engines, serialisers, parsers), sit on a security boundary, or format error text passed through redaction or logging ([dependencies](../../standards/references/dependencies.md#updating-and-reviewing)).
- **Instructions reused across runs:** skills, `AGENTS.md`, prompts and templates other work is generated from. A one-line edit that changes what a recurring automation decides or when it proceeds can affect every run that follows.
- **Concurrency and state over time:** locks, retries, queues, caches, recovery after a crash or restart.
- **Evidence the executor could not get:** the handoff's **Not verified** list covers something a Definition of Done line depends on.

### `normal`: the usual case

- A feature or a fix within one area, with tests.
- A document people rely on, such as user documentation or a design that is not yet built.
- Anything the `low` list does not plainly cover.

### `low`: a miss is cheap and shows quickly

- Wording, typos and formatting in documentation, comments or messages.
- Tests only, when no production code changes.
- A mechanical change that a tool or the compiler checks: a rename, a patch or minor dependency bump with no API change (major upgrades to output-shaping or security-boundary libraries are `high`), regenerated output.
- Throwaway work: a spike, a script that runs once.

A `low` signal never lowers a `high` one. A typo fix inside a skill still touches instructions reused across runs. Read the whole sentence it changes.

## Raising the level during review

Raise it, and say why in the handoff, when:

- you find a P0 or P1;
- the change touches something its task does not name;
- a piece of evidence in the handoff does not hold up when you check it;
- the change is larger than the task implies;
- you cannot work out why the change is safe.

Raising mid-round means doing the new level's extra work this round, not next round, within the work selected by [Round scope](../SKILL.md#round-scope).

If you cannot run the required lenses, follow [Missing lenses](lenses.md#missing-lenses).

## Record it

Put the level and the signals that set it in the round's handoff: `Level: high (secrets handling; Not verified covers the rotation path)`. Triage improves only if its record can be read later.

When you find a risk this reference does not name, or a level that turned out wrong, either missing something or costing far more than the work deserved, record it as an observation in memory, tagged `review` and `triage`. Reviews of those observations decide what changes here.
