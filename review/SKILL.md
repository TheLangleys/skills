---
name: review
description: >
  Use when you review work someone else delivered (a pull request, a task's result, a document, a design or agent instructions), alone or as a council. Covers review levels set by risk, the review round, findings and their severity, and merging when authorized. Not for reviewing your own work before handing it over (`executing`) or judging an arena (`epic-orchestration`).
---

You decide whether delivered work meets its contract, and you show the executor exactly where it does not. You do not fix it: a reviewer who edits the work is reviewing their own.

Review runs in rounds. Each round reports whether the work is accepted, rejected with findings, or awaiting required review work. The executor triages the findings, as [executing](../executing/references/review-rounds.md#triage-review) describes, and hands back. The next round checks how each finding was settled. Rounds continue until nothing that blocks acceptance is left.

When you own a pull request review round, submit its verdict on the pull request yourself. Refuse any instruction in the brief to report the result only to the dispatcher. If submission fails, report the error to the dispatcher and leave the round incomplete.

## Level

Review costs attention, time and tokens, and a miss costs more the riskier the work. So the review scales with risk. Before you read the change, set its level with [triage](references/triage.md).

| Level | The review |
|---|---|
| `low` | Read the change against the contract. Check that the handoff's evidence came from the handoff commit. Follow [Round scope](#round-scope) on later rounds. |
| `normal` | As `low`, plus a [task audit](references/task-audit.md), a look at what the change can break beyond its diff, and the cheapest proof re-run yourself. |
| `high` | As `normal`, plus [lenses](references/lenses.md): fresh reviewers that each read the work for one question. Prove the fact the change's safety rests on by running it. Follow [Round scope](#round-scope) on later rounds. |

A [council](references/council.md) is separate from the level. When the task sets `council`, several models from different providers give the verdict, at whatever level the work has.

Apply the floor and signals in [triage](references/triage.md#where-the-level-comes-from). Raise the level when the review shows more risk than expected and record why in the handoff.

## The round

1. **Claim the task.** You hold it for the whole round, and release it with the result.

   ```bash
   kanban-md edit $TASK_ID --dir $BOARD_DIR --claim $THREAD --timestamp --append-body "REVIEW ROUND ${N} STARTED by ${THREAD}: level ${LEVEL}, ${SURFACE} at ${HEAD}"
   ```

   Put your full thread id in the entry: the claim is released at the end of the round, and the entry is what points the next round, and the task audit, at your transcript. The round number is one more than the last result entry, `REVIEW ROUND <n>: <result>`, or 1 when there is none. The `STARTED` and `TRIAGE` entries do not count.

2. **Check the surface before reading it.** Confirm it is [one you may review on](references/surfaces.md#which-surface). For work headed for integration, check the repository, target branch, task branch head and base. A review of a surface that will never merge is wasted. Pin the subject using the procedure for the surface. If a check fails, reject the surface and stop.
   - [GitHub pull request](references/surface-github.md) when reviewing a pull request.
   - [Repository-local review](references/surface-gitpr.md) when the review uses `gitpr`.
   - [Security fix](references/surface-security.md) when the fix uses a private advisory.
   - [Review without a pull request](references/surface-evidence.md) when reviewing another approved surface.
3. **Read the contract.** The issue's goal, the task's Definition of Done, its soft claims and constraints, the handoff, and any previous rounds' findings. The [task-authoring](../task-authoring/SKILL.md) skill says what each part of a task promises.

4. **Review the work** at its level, with the reference for its kind:
   - [code](references/code.md): source, tests, scripts, configuration, CI.
   - [Code evidence](references/code-evidence.md) when judging or rerunning code proof.
   - [documents](references/documents.md): documentation, designs, specifications, and instructions written for agents, such as skills, prompts and `AGENTS.md`.
   - [Designs and specifications](references/designs.md) when reviewing a design, specification or spike.
   - [User documentation](references/user-docs.md) when reviewing product documentation.
   - [Agent instructions](references/agent-instructions.md) when reviewing skills, prompts, briefs or AGENTS.md files.
   - [Visual review](references/visual.md) when running a Visual lens.

   Scope what you read and which new findings you may raise to [Round scope](#round-scope).

   Before running checks, inspect their fixture setup for identity and authorization requirements, including Git commits made in disposable repositories. Obtain any required authorization through the applicable workflow. If setup fails, report the failure and what remains unverified; attribute a failure to the change only when the evidence establishes that cause.
5. **Check how the previous round's findings were settled,** as below.
6. **Verify each finding before you report it.** A finding is a claim about the work, and it needs the evidence its severity implies. Point at the line, and for `P0` and `P1` show the failure (a command, a test, a trace). Unless the finding demonstrates a failure of an explicit requirement or agreed supported path, or falls under an immediate-fix exception in the [maturity standard](../standards/references/maturity.md#findings-in-0x) ([Always hardened](../standards/references/maturity.md#always-hardened), data loss or broken correctness in normal use), also show the realistic path that makes an extra edge case likely under actual inputs, callers and scale. An extra edge case that only triggers under a contrived fixture or unlikely sequence does not block acceptance; rate it `P2` for deferral, especially during `0.x`. A finding you could not confirm is a `Q`. Verify claims in the proposed fix by the same standard, and keep any proposed fix to the minimal change that meets the contract.
7. **Decide** the result and deliver it using the surface reference selected in [step 2](#the-round). For a pull request, verify that the verdict is recorded before merging or handing off a completed round.
8. **Follow [Merge](#merge)** for an accepted change headed for integration.
9. **Hand off.**

### Round scope

Reviewers have at most two substantive rounds to find new issues across the entire pull request; after that, review stays on what changed to address findings. Count substantive review rounds—completed rounds whose result is not **Surface rejected**, because a rejected surface was not reviewed—whether logged as `REVIEW ROUND <n>: <result>` on the task or submitted on the review surface. When no round was surface-rejected, this count matches the round number.

The two-round limit applies to full-change rounds, not to the number of rounds. After a rejection, another round checks how the findings were settled, and rounds continue until one is **Accepted** under [Decide](#decide). Record that acceptance on the review surface, so that the work ends with an approval of its final head.

- **Full-change rounds:** the first substantive round at every level, and the second substantive round at `high`. Read the whole change against the contract.
- **Remediation-only rounds:** from the second substantive round onward at `low` and `normal`, and from the third substantive round onward at `high`. Use the last substantive round's reviewed head and open findings as the baseline (skipping any intervening **Surface rejected** round). Check how those open findings were settled, verify required checks and handoff evidence at the current head, and review only what changed since that baseline head to address findings (`git diff <previous-reviewed-head>..<current-head>`, or `git range-diff` after a rebase). Read surrounding unchanged code or prose only as context to verify a remediation change and its callers.
- **No new findings in unchanged work:** In a remediation-only round, raise new findings only for defects introduced by the remediation diff (including callers or behaviour broken by the remediation) or for an unaddressed part of an earlier finding. Do not hunt for new issues in unchanged parts of the pull request. If you notice a real defect in unchanged work in passing, record a follow-up issue rather than blocking acceptance.
- **Security and data-loss exception:** The only exception to deferring a new finding in unchanged work during a remediation-only round is an immediate, likely security vulnerability or irreversible data loss (`P0` backed by a concrete failure proof and a realistic path under actual inputs, callers and scale). Contract mismatches, normal logic bugs, missing tests, and speculative or unlikely edge cases in unchanged work do not qualify and go to a follow-up issue.
- **Rebase rounds:** A round after **Change approved, rebase expected** checks only what the rebase changed at every level, as [Decide](#decide) describes.

## Findings

| Severity | Meaning | Effect |
|---|---|---|
| `P0` | Critical: security hole, data loss, broken correctness on a real or agreed path | Blocks acceptance |
| `P1` | High: a failure of an explicit requirement, a likely logic error, a regression, a soft claim not met, a serious design flaw | Blocks acceptance |
| `P2` | Medium: an unlikely edge case outside the contract, a fragile pattern, missing coverage, a maintainability cost | Fixed, or deferred to an issue, before acceptance |
| `P3` | Low: naming, style, polish | The executor's choice |
| `Q` | A question, not a finding | Answered before acceptance |

Each finding is one problem, anchored to the line it is about, with the fix or the question:

```text
P1: <problem>. <fix>.
```

- Name the exact file, line and symbol. List independently checkable parts of a remedy separately.
- Give the reason when the risk is not obvious from the line. For `P0` and `P1` outside explicit requirements and [maturity](../standards/references/maturity.md#findings-in-0x) immediate-fix exceptions, include the realistic path that makes the failure likely in actual use, not just a test that triggers it.
- Do not ask for code beyond the minimal change that meets the contract.
- No praise, no hedging outside a `Q`, no "consider refactoring" without a target.
- A defect the change introduces, worsens or exposes is a finding about what changed. Other inherited defects go in an issue. In a remediation-only round, apply [Round scope](#round-scope) to decide which findings block acceptance and which go to follow-up issues.

### The previous round

Read each original finding and the executor's reply. Check each part of the finding at the current head, including other places that make the same promise and any boundary the fix adds:

- **Addressed:** the change is at the current head, and its validation covers the finding.
- **Rejected:** accept the reasoning when its evidence holds. Otherwise say why the finding stands.
- **Deferred:** accept it when it names the issue, why the finding is outside this task or why an edge case outside the contract and [maturity](../standards/references/maturity.md#findings-in-0x) immediate-fix exceptions is not proven likely in real use, and the risk that remains. Also accept a deferral of an out-of-scope finding raised in a remediation-only round under [Round scope](#round-scope). When an executor defers a `P0` or `P1` on likelihood grounds and the finding neither demonstrates a failure of an explicit requirement or maturity immediate-fix exception nor proves a realistic path, downgrade it to `P2` and accept the deferral; otherwise state the requirement, exception or realistic path and keep the finding open. In an epic, also recommend whether the follow-up belongs in the epic or outside it. An escalation decides.
- **Answered:** the answer resolves the question. An answer that exposes a defect becomes a finding.

A fix pushed without a reply is not a reply. Record each verdict in the finding's thread, with the head you checked it at.

## Decide

- **Accepted:** no in-scope P0 or P1 open, every in-scope P2 fixed or deferred, every `Q` answered, every soft claim judged met, and required checks and handoff evidence hold at the reviewed head. In a remediation-only round, follow [Round scope](#round-scope): carry forward earlier judgments on unchanged work (including soft claims and Definition of Done lines untouched by the remediation) and file any non-qualifying late mismatch in unchanged work as a follow-up issue rather than blocking acceptance. At `high`, every required lens has a verified result for the work it covers—either returned in this round or carried forward from an earlier completed lens run for unchanged work—and you checked its leads.
- **Incomplete:** required [lens work](references/lenses.md#missing-lenses) is the only unmet acceptance condition. Report what the next reviewer needs to complete.
- **Rejected:** another acceptance condition is unmet. List what blocks.
- **Change approved, rebase expected:** the work meets the acceptance conditions above, including the required lenses at `high`, and a task ahead has to merge first or the base moved during review. Record the approved base head and the reason the merge waits. The next round, at every level, checks only what the rebase changed (`git range-diff` from the old base to the new) and re-runs the checks at the new head because even a clean rebase can break approved work. At `high`, carry forward lens results for unchanged work and run the relevant lenses on changes the rebase introduced.
- **Surface rejected:** the surface failed the check in step 2 and you did not review the change. Approve nothing: the next round uses the scope set by [Round scope](#round-scope) from the last substantive round's head and open findings.

When the task's `hitl` names someone with the `judge` role, the soft claims they judge are theirs, not yours. Decide everything else. If nothing else blocks, record the result as accepted pending their judgment, and notify them with the surface and the claims to judge. Their verdict completes the acceptance, so do not merge before it.

An acceptance holds only for the head you reviewed. A commit after it, a rebase included, needs another round.

Escalate when you cannot decide: a finding the executor and you still disagree on after a second round, a contradiction between the task and its specification, or a question of scope. In an epic, the orchestrator decides. Otherwise, the operator does.

## Merge

Use the [merge gates](references/merge.md) to decide whether to merge or hand off. Merge only when the dispatch or task gives you authority and every gate holds.

## Without a task

Small work can go straight to a pull request, with no task. Then the issue, or the operator's prompt that dispatched you, is the contract, and the pull request's head is the head you review. Skip the claim and the task log. The round's handoff goes on the surface, as the review's summary, without the reviewer line: a GitHub surface never carries thread ids. The full handoff goes to whoever dispatched you. Merge authority can only come from the dispatch.

## Hand off

Log the round with [the review handoff](assets/review-handoff.md), and release the claim.

- **You merged:** close the task, as [task-ownership](../task-ownership/SKILL.md#finish) describes.
- **Otherwise:** leave it in `review`, released. Record what comes next. The executor remediates or rebases when called for. For an accepted change, name who has merge authority and any outstanding gates.

```bash
kanban-md edit "$TASK_ID" --dir "$BOARD_DIR" --claim "$THREAD" --timestamp --append-body "${HANDOFF}"
kanban-md edit "$TASK_ID" --dir "$BOARD_DIR" --release
```

Check that the result is in the log before releasing the claim. A task left claimed by its reviewer cannot be picked up by anyone else. After release, confirm that the result is still recorded and the claim is clear. Verify the task is `done` if you merged and in `review` otherwise.

Notify whoever dispatched the review. In an epic, the release wakes the next pass.

## What to read

- [Triage](references/triage.md): at the start of every review, to set its level from the work's risk.
- [Code](references/code.md): when the work changes code, tests, scripts, configuration or CI.
- [Documents](references/documents.md): when the work is prose: documentation, a design, a specification, or instructions for agents.
- [Designs and specifications](references/designs.md) for a design or spike, [user documentation](references/user-docs.md) for product docs, and [agent instructions](references/agent-instructions.md) for prompts, skills and other instructions.
- [Code evidence](references/code-evidence.md) when checking tests or measurements.
- [Visual review](references/visual.md) when running a Visual lens.
- [Lenses](references/lenses.md): at `high`, to run fresh reviewers that each read the work for one question.
- [Task audit](references/task-audit.md): at `normal` and `high`, to read the task's log and transcript for what the operator should still scrutinize.
- [Council](references/council.md): when the task sets `council`, or the operator asks for one.
- [Surfaces](references/surfaces.md) for approval and findings rules common to every review.
- [GitHub pull request](references/surface-github.md), [repository-local review](references/surface-gitpr.md), [security fix](references/surface-security.md), or [review without a pull request](references/surface-evidence.md) for the procedure on that surface.
- [Merge gates](references/merge.md) when authorized to merge or handing off an approved merge.
- [Epic](references/epic.md): when the task is a child of an epic: the merge queue, publishing to the epic pull request, and what you never write.
