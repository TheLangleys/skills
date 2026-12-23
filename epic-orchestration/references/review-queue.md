# Review queue

Read this when a child has been released for review, a review is waiting its turn, the recorded queue needs updating, or a merge has landed.

Every child gets its own independent review, as in [executing](../../executing/SKILL.md). The executor completes the checks it owns, records any outstanding CI in the handoff, releases the task for review and stops. Dispatch each review in turn.

Before dispatching a review, verify that required CI has passed at the live head on the review surface. Send CI failures to the executor for remediation.

- **One active reviewer per target branch.** During remediation or a logged hold, let the next eligible child use the slot. Requeue a task when it is released again or its hold clears, using the pattern's queue order.
- **The merge queue lives in the epic task's log.** Log the order whenever it changes. After each merge, log the new head and remaining order. When a child reaches the front of the queue, compare its live diff with intervening merges. If it needs a rebase or needs to wire a sibling's changes, send it back to the executor with the current base and the changes to integrate. A reviewer reads the queue and starts final checks once any merge ordered ahead of it has landed.
- **Ordering is yours to prevent.** If X must not merge before Y, do not dispatch X's review. If you miss it, the reviewer approves the change and rejects the review as "rebase expected", so the next round only checks the rebase.

A reviewer releases the task in `review` with a `REVIEW ROUND` entry that says the result. Rejected, or approved with a rebase expected: send remediation to the executor's session when its turn comes.

When a round is incomplete because lenses are missing, send any open findings to the executor's session for triage. Arrange the remaining review as [Review rounds](../../executing/references/review-rounds.md#check-the-review-result) describes once the executor hands back or when there are no open findings. If no capable reviewer is available, log the hold and let the next eligible child use the slot.

For an accepted review, see [Merge a child](merge-child.md).

To dispatch the next review, use [dispatch](dispatch.md).
