# Review rounds

## Check the review result

For each GitHub review round, open the [submitted review](../../review/references/surface-github.md#verify-the-submitted-review) from the handoff and verify that it records the round's verdict and reviewed commit. Before handing off or merging an accepted pull request, confirm that the review is `APPROVED` and its commit is the live pull request head.

When the handoff reports [missing lenses](../../review/references/lenses.md#missing-lenses), verify any submitted findings. Arrange the remaining review at `high` with a reviewer who can run the required lenses before handing off an acceptance.

If the review is missing, was dismissed, or records the wrong verdict or commit, send the round back for the reviewer to complete on GitHub. If the pull request head moved after the review, dispatch a new round for the new head.

## Triage Review

Triage verified findings from the review surface, including findings from an incomplete round.

Do not fix a finding just because it is technically reproducible or carries a high severity label. Weigh each finding against the minimal change that meets the contract, [Round scope](../../review/SKILL.md#round-scope), and the immediate-fix criteria in the [maturity standard](../../standards/references/maturity.md#findings-in-0x): for findings in scope for the round, fix demonstrated failures of explicit requirements or agreed supported paths, [Always hardened](../../standards/references/maturity.md#always-hardened) work, data loss, broken correctness in normal use, and extra edge cases proven likely under real inputs, callers and scale.

For each finding from the reviewer decide:

- **Accept.** Fix the finding in this change when it meets the immediate-fix criteria above, using the minimal fix that settles it. When successive findings share a cause, or when fix rounds keep spawning new edge cases in the fix code and inflating the change, stop patching case by case: compare removing the extra complexity or simplifying the design with fixing each case, and give whoever owns the scope the trade-off, the trend in findings across rounds, and the cost of continuing. Check every place the affected claim or behaviour appears. Replay the finding with the same inputs at the last reviewed revision and at the fix, and include the comparison in the handoff.
- **Reject.** Reply on the review thread with the evidence that the finding is incorrect.
- **Defer.** Defer when the finding is real and either falls outside the agreed change, is an extra edge case that does not meet the immediate-fix criteria in the [maturity standard](../../standards/references/maturity.md#findings-in-0x) (especially during `0.x`), or is outside [Round scope](../../review/SKILL.md#round-scope) in a remediation-only round. Do not defer an in-scope finding that demonstrates a failure of an explicit requirement or agreed supported path, or is covered by [Always hardened](../../standards/references/maturity.md#always-hardened), data loss, or broken correctness in normal use, and do not defer a finding that meets the exception in [Round scope](../../review/SKILL.md#round-scope). Explain why the fix is out of scope, why it falls outside the round's scope, or why the edge case is unlikely, state the risk that remains, and file the follow-up. For epic work, recommend whether the epic should take it and record epic follow-up as a task, an issue, or both as appropriate. Record other follow-up as an issue. If a reviewer refuses a valid deferral on an unlikely edge case or an out-of-scope remediation-round finding and blocks acceptance, escalate to the orchestrator or operator rather than chasing the fix across rounds.

After a rejected round, get another one once every finding is settled, even when all were rejected or deferred and the head has not moved: dispatch it, or in an epic release the task for it. On GitHub, have it submitted under the same identity as the open changes request, because another reviewer's approval does not clear that request. The limit in [Round scope](../../review/SKILL.md#round-scope) can narrow what that round looks for, but does not stop it. The work is not ready to hand off as accepted or to merge until a round approves the live head and no changes request is still open.

Record the settlement of each round on the review surface, including rounds without blocking findings. Link the submitted review and state the verdict and how each finding was settled. When the task asks for council scores, point to the [council's score table](../../review/references/council.md#rounds-and-scores). For a pull request, that table is in its description. Post replies one at a time and read them back on their finding threads as [review](../../review/references/surface-github.md#reply-to-the-previous-round) describes, and link them in the handoff. Report any missing reply separately from the verified fix.
