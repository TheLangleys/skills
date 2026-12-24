---
name: ledger
description: >
  Use when you create something that has to be removed later (a sandbox, worktree, branch, container, process, deployment or scratch directory), when you hand work and what it holds to another thread or task, or when you clean up after a thread or task. Covers the `ledger` CLI: keys, scratch paths, cleanup commands and instructions, handoff between ledgers, and cleaning up a ledger. Not for running a sandbox (`clean-machine`) or the rest of finishing work (`executing`).
---

Each thread keeps a ledger: a list of everything it acquired, with the command or instructions that remove each one. Whoever cleans up, whether you later, another agent or a person, works from the ledger instead of searching your transcript. `ledger --help` lists the commands; [ledger.md](https://github.com/wyrd-company/workspace-dotfiles/blob/main/docs/ledger.md) in the dotfiles says how it works.

## Which ledger

When `--db` and `LEDGER_DB` are unset, `ledger` uses `$T3CODE_THREAD_ID`. When a resource belongs to a task, such as a sandbox the next task in an epic will use or a branch whose pull request is still open, hand it off to `task-<board>-<id>` (see [Hand off](#hand-off)). Use the board directory name for `<board>`, such as `memory-backlog`, so tasks with the same number on different boards keep separate ledgers.

## Record

Record a resource right after you create it, before anything else can fail:

```sh
ledger acquire worktree:/workspace/r/worktrees/x \
  --cleanup "git -C /workspace/r worktree remove /workspace/r/worktrees/x" \
  --verify "test -d /workspace/r/worktrees/x || exit 1"
ledger acquire gh:pr/wyrd-company/r/12 --instructions "Close PR #12 if it was not merged, then delete branch feat-x"
```

- **Key.** `kind:name`, naming the resource itself, so that every ledger names it the same way: `boat:sandbox/<id>`, `service:<name>`, `worktree:<path>`, `branch:<repo-path>/<branch>`, `gh:branch/<owner>/<repo>/<branch>`, `docker:container/<name>`, `process:<pid>`, `dir:<path>`, `file:<path>`, `thread:<id>`. No whitespace or `@`, and case is ignored.
- **Scratch.** Create scratch directories with `ledger scratch`, scratch files with `ledger scratch --file`, and scratch on another filesystem with `ledger scratch --dir <parent>` instead of calling `mktemp` by hand. `ledger scratch` prints the absolute path and records `dir:<path>` or `file:<path>` with a literal cleanup command and verify check, so cleanup never depends on shell variables or reading paths back from temp files.
- **`--cleanup`** is one shell command that removes the resource completely, with absolute paths and explicit ids, because it runs later from any directory. It must be safe to run twice: a resource handed off halfway can end up in two ledgers. Give `--cleanup` whenever a command can do the job.
- **`--instructions`** replaces `--cleanup` when removing the resource needs judgement or a person: closing an unmerged pull request, deleting data someone may still want.
- **`--verify`** is optional. It exits 0 while the resource exists and 1 once it is gone. `ledger clean` uses it to release what was already removed without running the cleanup. Make any other failure exit with another status, so that an error is never read as "gone".
- **Processes.** Record the PID when starting the process, or use its exact service identity. Check that the identity still belongs to the process you started before stopping it. A broad command-line pattern can match the cleanup shell because the shell receives the whole command as an argument.

Boat sandboxes record themselves: the `boat` wrapper acquires the sandbox after `boat new` and `boat fork`, and releases it after `boat delete`. The `revyl` wrapper does the same for Macs, as `revyl:computer/<id>`, except a persistent one: record that yourself, as the wrapper's warning says. `workspace-service` acquires `service:<name>` on `up` (with `workspace-service rm --missing-ok <name>` as cleanup and `workspace-service exists <name>` as verify) and releases it on `rm`. Check `ledger list` once after creating one; each wrapper warns rather than fails when it cannot record.

## Hand off

When a resource has to outlive your thread, move it to the ledger that is now responsible for it. Record the exact destination ledger name in the handoff.

```sh
ledger handoff --to task-release-tests-42 boat:sandbox/sbx_123
```

Hand off to the thread or task that will use it next, and when nothing will, to the task the work belongs to. The receiving thread's own work then decides when it is removed.

## Clean up

Remove tracked files, directories, worktrees, and branches through `ledger clean` rather than running ad-hoc `rm` or `rmdir` commands (wrappers that release their own ledger entries, such as `boat delete` and `revyl computer stop`, may be called directly or through `ledger clean`). Run `ledger clean` in its own shell command, never chained with `rm`, `rmdir`, `bash -c`, or multi-step shell scripts: harness removal safety checks evaluate the entire command string and deny the whole call when any part uses an unguarded variable, command substitution, glob after `cd`, or inline shell script.

Use `ledger release <key>` after confirming a resource is gone. To remove a specific resource, preview with `ledger clean --dry-run <key>` and run `ledger clean <key>`. When resources depend on each other, make one cleanup call per key in the order the resources can be removed. For a checked-out branch, follow [Removing a worktree and its branch](references/worktree-cleanup.md).

When a direct `rm` or `rmdir` is required for an untracked path, pass literal absolute paths (or guard a variable as `"${VAR:?}"`) instead of unguarded variables, command substitutions such as `$(cat ...)`, or `cd <dir> && rm *`. When a harness removal check denies a command because of a variable, substitution, or glob, resolve the path first and retry with the literal path rather than abandoning the cleanup as a `BY HAND` ledger entry.

With no keys, `ledger clean` tears down the entire selected ledger. Use it when every entry is in scope for teardown and the thread is settled or the task is closed.

1. Run `ledger list` and hand off anything other work still needs.
2. Follow [Removing a worktree and its branch](references/worktree-cleanup.md) for each worktree and its associated branch entries. Clean the worktree first, then its branch entries, using one call per key and verifying each removal. Continue once every worktree and associated branch entry has been cleared or handed off.
3. Run `ledger clean --dry-run` to preview the remaining entries, then `ledger clean`. It releases entries whose `--verify` says they are gone and runs cleanup for the rest, releasing those that succeed.
4. Follow any instructions on entries it keeps, and retry failed cleanup by key. Release a key once its resource is gone. Hand off what you cannot remove, such as a pull request still under review.

Teardown is done when `ledger list` is empty.

To clean up another thread's or task's ledger, pass `--db <name>` after the thread settles or the task closes. `ledger list --all` shows every ledger. If an older task ledger uses only a number, match its keys to the board's task record first. In a shared ledger, clean only the keys whose ownership you verified.
