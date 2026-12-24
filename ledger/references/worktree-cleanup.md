# Removing a worktree and its branch

Match the full worktree path and branch to the task record. A checkout still in use belongs with the task using it.

1. Inspect staged and unstaged changes and untracked material, including ignored artifacts. Preserve any work still needed and record where it can be recovered. Keep the checkout if the preserving copy cannot be verified.
2. Check that the commits are recoverable before removing their branch. Look at retained branches and pull request head refs, including closed pull requests. If the work was rebased or squashed, check the task record and verify the equivalent changes in the retained history. Record the preserving ref or retain the branch.
3. Run `ledger clean <worktree-key>` first, in its own command and from a working directory outside the worktree being removed. Worktree cleanups remove checkouts with `git -C <repo> worktree remove` rather than raw `rm -rf`, and running from inside the target checkout breaks worktree pruning and trips working-directory removal checks. Confirm that the path is absent and `git worktree list` no longer shows it. If the branch is also in scope and its work is recoverable, run `ledger clean <branch-key>` and verify that its ref is absent. For a different ledger, pass `--db <name>` on each call. When a check fails, keep the entry and retry it after resolving the failure.
