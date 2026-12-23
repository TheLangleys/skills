# Council

Read this when the task sets `council`, or the operator asks for one. A council puts the verdict in the hands of several strong models from different providers. Different models miss different things, and in matters of taste one model's sensibility is not enough.

You run the council: you form it, brief it, combine what it returns, and hold the round as you would alone. The level still decides how deep the review goes. The council decides the verdict.

## Form it

- **Members:** the number the task's `council` sets, three when it gives none. One strong model from each provider, at high effort, unless the task or the operator names the members.
- **Resolve them** with `orchestrator_capabilities` in the environment that will run them. If you cannot fill a seat under the membership rules above, tell the dispatcher which seat and why. State in that report that the operator must rule before the council can proceed with fewer members or a substitute. Once membership is settled, start each member with `delegate_task`, in parallel.
- **Read-only.** Members review and report. They do not comment on the surface, change the work, or write to the task.

Give each member the surface and its head, the contract, the level, the round's [scope](../SKILL.md#round-scope) (including the previous reviewed head in remediation-only rounds) and the [skill](../SKILL.md) to review with, and ask for findings with severity, a verdict, and a score out of 10 when the task asks for scores. Do not give them each other's results.

At `high`, the round owner runs and verifies the [lenses](lenses.md) once for the council. Tell each member that the lens requirement and missing-lens handoff apply to the owner's combined verdict. Ask each member for their judgment of the work.

## Combine

- **Verify each finding yourself** before it goes on the surface, as you would a lens's. Merge duplicates, and keep the member who raised each.
- **The verdict is accepted only when every member accepts.** When members disagree on a finding, put both readings in the handoff and decide whether it blocks. When you cannot, escalate as the skill says.
- **Report a member that did not return** as `not run`. It is not an acceptance.
- **Keep the scope.** Each round, members find more to want. A finding outside the contract, an extra edge case that does not meet the immediate-fix criteria in the [maturity standard](../../standards/references/maturity.md#findings-in-0x), or a finding outside [Round scope](../SKILL.md#round-scope) is an issue, not a reason to reject. Holding the council to the contract and round scope is your job.

## Rounds and scores

A fresh review after remediation is a new round, with the same members. When the task asks for scores, keep them in a table in the pull request description, before the attribution line. Edit the description; do not post a comment for it.

```markdown
## Council review

Rounds: 2

| Member | Round 1 | Round 2 |
| --- | --- | --- |
| <model> | 7/10 | 9/10 |
| <model> | 8/10 | 10/10 |
| <model> | 7/10 | no score |
```

Write `no score` when a member gives none. Never invent one. With no pull request, the table goes in the handoff.
