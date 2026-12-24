# Dispatch

Read this when a task is ready for its next agent to implement, remediate, review or accept it. It covers preflight, the prompt and model selection.

## Before every dispatch

Read the record yourself, not a summary of it: the status, the claim, the blocked mark, and the task's own gates (`hitl`, `council`, its dependencies, and anything its Definition of Done says about order or approval). If these do not add up to one clear next step, do not dispatch: escalate.

`hitl` names the people who take part, by role. For `work`, dispatch the agent that helps them, and name them in its prompt. For `judge` or `accept`, the step that needs them waits: notify them, and log the hold.

Confirm that any handoff before this one is complete and that the previous agent has stopped.

Before dispatching a review or recheck, confirm that the task is in `review` with its claim released and that the latest handoff names the live head on the review surface. Ask the reviewer to recheck the task state and head at entry and return a stale dispatch to the pass. Apply the CI gate and queue rules in [Review queue](review-queue.md). Use [review triage](../../review/references/triage.md#before-dispatch) to set the level and check that the reviewer can do the required work. When the record leaves the risk signal unclear, escalate that question before dispatch.

Check fixture identity and authorization requirements before dispatching the review, as [executing](../../executing/SKILL.md#independent-review) directs.

## The prompt

Dispatch each task to its own agent session, which outlives the pass. Keep the prompt minimal and do not paste the task into it:

```text
<Implement|Remediate|Review|Accept> task <id> on board <dir>. Epic task: <id>.
Base: <epic branch> at <sha>
Merge on acceptance: <yes, as the Authority section delegates | no: accept and hand off> (reviews only)
Surfaces in play: <for parallel siblings: what else is being touched, and by which task>
```

For every review dispatch, including follow-up rounds, tell the reviewer to read and follow [review](../../review/SKILL.md) at the level triage set or higher, submit the verdict on the review surface, and include the submitted review's URL in the handoff for a GitHub pull request. Authorize fresh, read-only [lens reviewers](../../review/references/lenses.md) whenever the round runs at or rises to `high`. After a rejection on GitHub, dispatch the follow-up round to a reviewer that posts under the identity whose changes request is open, and name that identity.

Tell each child to stop unneeded running resources at handoff and transfer the remaining epic-owned resources to the epic's [ledger](../../ledger/SKILL.md). Record the child's thread link on the epic task when you dispatch.

Look up the model and effort in [models.yml](~/models.yml). Use the task's `complexity` for execution, defaulting to `normal`, and use the level triage set as the review `risk`. The task's `model` and `effort`, when set, override the lookup for its executor. Send remediation back to the executor's own session: it holds the context, and its claim names its thread.

When dispatching siblings that share a base or an integration seam, use [Parallel siblings](parallel-siblings.md).
