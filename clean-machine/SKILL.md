---
name: clean-machine
description: >
  Use when a check needs a clean, disposable machine, on Linux, macOS or Windows: proving an install, a released binary, setup steps or a clean clone on a fresh system, reproducing a failure seen on one system, running something that would change this workspace, looking at an app on a Mac desktop, running user acceptance on a fresh system, or giving a person an HTTPS URL to try a result. Covers choosing the machine, Boat sandboxes (`boat`), Macs (`revyl computer`), Windows machines (`windows-run`), cost, secrets, evidence and deleting what you made. Not for deciding what to prove or how to brief and record an acceptance (`executing`), or testing an app on a phone.
---

A clean machine holds nothing from this workspace. A result there shows what someone starting from nothing gets, not what this machine happens to have installed.

## When to use one

- **The claim is about a fresh machine:** an installer, a released program, a bootstrap script, setup instructions, "works from a clean clone".
- **The check would change this workspace:** system packages, the home directory, services you would have to undo.
- **The failure shows only on another system,** and you need to look into it there.
- **Acceptance starts from nothing, or a person needs to try the result on a URL.** [User-acceptance testing](../executing/references/user-acceptance-testing.md) says how to run it; this skill gives it the machine.

Three kinds of check need no clean machine:

- One that runs in a worktree, such as tests or a linter, stays there.
- One to repeat on every change belongs in the repository's CI, on its Linux, macOS and Windows runners. Standard GitHub runners are free for public repositories. Their images carry compilers, runtimes and package managers, so a program that is missing one of them still passes there: a pass on a runner does not prove a clean machine.
- One that reads a property from a file, such as the libraries an executable imports, runs on Linux on every build.

## Choose the machine

Use the operating system the claim is about, and Linux when it is about none in particular. Read its reference before you start one:

| System | Command | Read |
|---|---|---|
| Linux | `boat` | [Linux](references/linux.md) |
| macOS | `revyl computer` | [Mac](references/mac.md) |
| Windows | `windows-run` | [Windows](references/windows.md) |

Only Boat gives a person a URL. When the claim is about macOS or Windows, run the check there and report that no URL is available, rather than show the result on Linux.

## Before you start

- **Keys.** Each command on `PATH` reads its key from OpenBao on each call. A 403 is the Wyrwood policy: report it, as for any secret.
- **Cost.** Each bills by the time a machine runs. The system's reference says how to check that a run is covered. When it is not, or you cannot estimate it, going on may be spending money: [ask first](../executing/SKILL.md#when-to-decide-and-when-to-ask).
- **Secrets.** The machine is outside the workspace. Never send it a key, a token or a file that holds one. A check that cannot run without a secret is not a check for a clean machine: run it in the workspace, or ask the operator.
- **What you copy.** Copying a checkout also sends files Git does not track and does not ignore, such as local settings. To Boat, push from a clean worktree, or from a directory that holds only the files the check needs. To a Mac or Windows machine, always send such a directory, and put in it only what is public or what the operator agreed to send.

## Evidence

Hand over the command, the machine type, the operating system version, the version or commit under test, the output and the program's own exit code. Add the cost when the command reports one.

## Clean up

Delete each machine you created once its check is done, as its reference says. The time limit you set when you start one is a backstop for a machine you forget, not cleanup.

`boat` and `revyl` record a machine created as its reference shows in your thread's [ledger](../ledger/SKILL.md), and `windows-run` deletes its machine itself. Before you hand over, `ledger list` shows each machine of yours that remains: delete it, or hand it off if other work still needs it. Delete only your own: others on the account belong to other work.
