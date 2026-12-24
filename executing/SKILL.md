---
name: executing
description: >
  Use whenever you do work of any kind. Covers verifiable units and their commits, scope and authority, when to decide and when to ask, being blocked, proof that the work is done, and handing it over for review, merge and finalizing. Not for answering a question without doing work.
---

Complete the work end to end: from understanding why it exists to a result that someone else can check without asking you.

## Understand

If you do not know why the work has been requested, you cannot make good decisions or judge when it is done.

- Why is the work being performed?
- What is the definition of done?
- How will the output be used, and by whom?

The GitHub issue, when there is one, answers these questions; otherwise the operator's prompt has to carry the context. A task is a ticket to do work, not what, why, or how that allows you to understand. The task may provide additional detail on how to measure done but you should not need it to understand.

Read what already exists before you start: repository documentation, issues, earlier notes on the task, the branch history, and the repository's own instructions. Check claims against the source that would establish them. Read the file at the stated revision for a claimed edit and inspect the live system and date the observation for a live-state claim. If something is ambiguous and the context does not settle it, report the ambiguity with the reading you chose. Do not guess silently.

## Tasks

- Tasks are the normal "ticket" for doing more than trivial work. You should [expect one](../task-ownership/SKILL.md) or [write one](../task-authoring/SKILL.md).
- Anything else that is low risk and can be accomplished in a few turns does not need a task.
- The sections above the log are agreed scope. Do not change them without approval.

## Scope and authority

- The task and/or the user's prompt is the contract. When the request names a means of doing it, read the decision that set the requirement. Where that decision leaves the means open, say what behaviour your choice delivers and what it depends on. If the contract is wrong, point out the problem to its author and get it corrected.
- **Make the minimal change that meets the contract.** Build the smallest, simplest change that satisfies the goal, requirements and Definition of Done. Do not add defensive code, fallbacks, configuration options or abstractions for speculative or unlikely edge cases that the contract does not ask for. Match the depth of hardening and edge-case handling to the repository's stage in the [maturity standard](../standards/references/maturity.md); record any real follow-up worth doing later as an issue rather than expanding this change.
- Do not edit the goal or definition of done to match what you built. 
- The repository's rules are part of the contract. In a fork this includes the fork's own boundary: read its rules and find the check that enforces them before you design anything. If the work cannot be done inside the boundary, stop and ask; do not widen the boundary to fit the design.
- Base the work on the branch it will integrate into, which is not always `main`, and confirm the base is current before substantive work. When the shared checkout holds someone else's edits, prepare the integration in a separate checkout. Coordinate any update to the shared checkout with its holders and verify that their staged and unstaged work survives.

## Sequence work into verifiable units

Order the work as a sequence of small units, each ending in a state you can check, and do not advance until the current one is verified.

A problem caught at the unit that caused it is cheap to find. A problem caught after a batch is buried, and you have already built further on a broken base. The same sequence, delivered as commits, lets a reviewer replay the work instead of trusting it.

- Pick the smallest unit that ends in a check.
- Start from a known-good state, make one change and run its check before advancing. For a scripted replacement, check that each target matches once before writing. Read the diff for the intended change before relying on a check that only validates structure.
- Order the units so the sequence builds confidence on its own, for you while executing and for a reviewer reading it afterwards.

When available, track the units in the todo list your harness provides (e.g. `update_plan`,`TodoWrite`,`TaskCreate`).

## Commit each unit

Commit when a small, logical step is complete. Use the conventional commit format. Your git operator must be set before you commit.

- One type of work per commit: a refactor, a behaviour change, or a cleanup. If the message needs "and", split the commit.
- Each commit leaves the work in a valid state: checks pass and nothing is half-wired.
- Stage by explicit path. Tools that format, generate or test can change files you did not edit, so read `git status` after running them and before staging. A change you did not make on purpose is a finding: undo it, or keep it and say so in the commit message.

## Keep track of resources

Keep scratch outside Git worktrees, even in ignored directories. Create scratch directories with `ledger scratch` and scratch files with `ledger scratch --file`, which create `/tmp/agent.XXXXXXXX` and record it in the thread's [ledger](../ledger/SKILL.md) automatically. Before a run that will produce large disposable output, check available space on the filesystem it will use, and pass `--dir <parent>` to `ledger scratch` when another filesystem has room, separate from evidence the reviewer needs to keep. A later cleanup can remove the scratch and the worktree without guessing what must survive.

Record every other resource you create in your thread's [ledger](../ledger/SKILL.md) as soon as it exists, with the command that removes it: Docker artifacts, VMs and [clean machines](../clean-machine/SKILL.md), running processes, worktrees and branches, threads you launched. When the work has a task, also log to the task what you provisioned.

## When to decide and when to ask

The default is to proceed. People supervise asynchronously, most work is reversible and reviewable, and a wrong decision usually costs less to correct than stalled work costs to unblock. Do the work, show the result, and explain the decisions you made along the way so they can be corrected afterwards.

Bring a human in when:

- **They asked to be.** The task, the issue or the operator said to check in at this point, or reserved this decision.
- **It cannot be undone.** Deleting data, force-pushing outside [Updating a pushed pull request branch](#updating-a-pushed-pull-request-branch), releasing, publishing, sending messages outside the company, spending money.
- **It needs something only they have.** Credentials, access, or an account you were not given. Do not look for another way in.
- **It changes the goal.** Product direction and the definition of done come from the people who own them. How to get there is yours.
- **The repository's stage reserves it.** The [maturity standard](../standards/references/maturity.md) says, for the repository's stage, which migrations, hardening and testing decisions are the operator's, and how much ceremony a change needs.

Everything else is yours to decide, including choices between valid options with no clear winner: pick one, say so out loud, record why on the task, and keep going. 

If the question is still open after real investigation, record what you investigated. While a question is open, carry on with whatever does not depend on the answer, and write anything that does depend on it as pending, not as settled.

When you do ask, make the question cheap to answer:

- Test any claim the question rests on first, and quote the result. The answer will be built on the claim, so an untested claim becomes the contract.
- Trace each option through every rule and document it touches, found by search and not from memory, and state what each option changes. A person can only rule on the consequences you show.
- Give your recommendation.

### Updating a pushed pull request branch

You may update a pushed pull request branch with an explicit leased push without asking the operator when all of these hold:

- **The pull request is still open, unapproved and targets a repository your organization owns.** Before rewriting, capture the known owned tip (`<expected-oid>`) and verify via a paginated GraphQL query on the pull request that `state` is `OPEN`, `headRefOid` equals `<expected-oid>` and no entry in `latestOpinionatedReviews` has state `APPROVED` (do not rely on `gh pr view --json latestReviews`, which drops to `COMMENTED` after thread replies). Run that same live check again just before pushing so a late merge, close or approval stops the push. If it was merged or closed, do not push; follow [Closing and merging](references/closing-and-merging.md#when-the-review-closes-without-you).
- **You created and still control the branch.** It is a single-purpose pull request branch that you created for this agent-opened pull request—not a branch created by a person, nor a default, target, epic, release or shared branch—and it carries no commits pushed by someone else.
- **Rewriting pushed history is called for before review or for a rebase.** Use it after rebasing onto a moved target branch (including after **Change approved, rebase expected**) or when cleaning up commits before the first review. During active remediation rounds, prefer adding normal commits when no rebase is needed so reviewers can diff round to round cleanly. Never push to or rewrite the branch between approval and merge ([Closing and merging](references/closing-and-merging.md#merge)).

Push the single destination ref on the pull request's head remote with a nonempty explicit lease pinned to that verified tip:

```bash
git push --no-follow-tags --force-with-lease="refs/heads/<pr-branch>:<expected-oid>" <remote> "HEAD:refs/heads/<pr-branch>"
```

Never pass plain `--force`, `-f`, an implicit lease without `:<expected-oid>`, or an empty `<expected-oid>`. Specifying `<remote>`, `--no-follow-tags` and one `HEAD:refs/heads/<pr-branch>` refspec keeps Git's `push.default` and `push.followTags` from updating other branches or publishing tags, and pinning a nonempty `<expected-oid>` ensures Git refuses the push if the branch was deleted (even after another worktree runs `git fetch --prune`) or moved to any other commit. If Git rejects the lease, stop and inspect what moved on the remote rather than overriding it.

When a pull request targets an outside repository—even if its head branch lives in an organization-owned fork—bring the operator in before rewriting pushed history and follow the upstream project's convention ([repository standard](../standards/references/repository.md#forks)).

## Being blocked

When you run into an obstacle, try what you can first. If you recall a workaround, read its source and check that it applies to the current environment before declaring the check blocked.

This is not a mandate to operate unethically or outside the spirit of the work, but to be resourceful.

If you are still stuck after real investigation, [record what you tried](assets/blocked.md) along with the [hand-off](assets/handoff.md), [mark the task blocked](../task-ownership/SKILL.md#blocked), and hand off.

Commit the work in progress, push the branch and remove the worktree, as for a handoff. Name the branch and commit in the log entry.

Notify the thread's operator or agent with delegated authority. How people are notified, and when a person must be brought in at all, is settled in another skill; until it is, use `contact`.

## Be visible

Anywhere where `log`, `report`, or `record` is mentioned refers to this sections instructions.

Record progress as it happens, as units land, at these levels:

- The thread itself.
- **Commits** record each step.
- **The task** is the working log. [Append an entry](../task-ownership/SKILL.md#log) as each unit lands: what landed, the commit, the state of verification, and what is next. Another agent must be able to resume from the task and the git history alone.
- **The GitHub issue or pull request** gets significant progress on the deliverable, written for the people who follow it. It is not a working log. An issue may be served by several tasks/work efforts, so say which part your update covers.

- Every record maps to a real action, and its linked evidence shows what the record claims. 
- Record the forks, pivots and abandoned approaches that shaped the work. 
- Record what you observed. Mark a conclusion as a conclusion.
- A cause or mechanism added after the task was written/work started is executed like the contract, so it carries the same duty: state whether it is measured, inferred or assumed. See [definition-of-done.md](references/definition-of-done.md).
- Link issues to pull requests.
- Add the pull request to the task, when it exists.
- Review findings and replies stay on the pull request; the record links them and records how each was settled.

## Prove it is done

Before starting a unit or a task, ask: "How will I prove this worked?" Then verify the real thing directly. Do not infer from proxies, self-reports, or "it compiles".

- Use the result the way its user will, as close to their experience as you can get.
- When the claim is about a fresh machine (an install, setup steps, a clean clone), or the check would change this workspace, prove it on a [clean machine](../clean-machine/SKILL.md) with the operating system the claim is about. When a check could reach shared state, verify its effective destinations and isolation from inside the run before it exercises that path.
- Read the actual value from its source. When you claim a write took effect, read the result back or use it in the next operation that depends on it. When verification fails, check that you observed the right thing before blaming the system.
- Take each result from the run that produced it, at the commit you are handing over. A skipped check is not a pass, and a run that went quiet has not finished. If a check cannot run, record what you tried and what remains unverified.
- Start anything you build that reports an outcome in a failed state. Report a pass only when its completion marker is reached. Check that the setup reaches the intended target. When a check expects a refusal, assert the expected failure at that target. A crash or an empty run cannot pass.
- When verifying delegated work, inspect the output itself (the diff, the file, the behaviour), not the delegate's summary.
- The strongest proof is a script that re-runs the comparison. Keep its output where a reviewer can re-run it.

When your change relies on a check for correctness or safety, follow [Prove the guards](references/guard-proof.md).

**Acceptance.** Working is not the same as meeting the user's need. When the bar includes a judgement only the user can make, or the issue or operator asks for it, the work also needs [user-acceptance testing](references/user-acceptance-testing.md). Run it yourself, as the user, before you ask anyone. Acceptance happens only when what you deliver can be used by its user on its own. A part that cannot, such as one child of an epic, is accepted with the whole, where the epic's plan says.

**Say what you observed, not what you concluded.** When you report a cause, name the evidence that rules out the alternatives. A claim that something is absent, or that a list is complete, needs a search, not a list built from the files you happened to open. Count a number yourself before you repeat it.

## Work you discover

Work inside the contract is yours to do. For anything outside it, search the board and issues first, then:

- when it must happen now for this task to finish: Write a task (see `task-authoring`) and record the dependency;
- otherwise raise an issue with its goal and bar, and link it from the log. Do not park it on the board.

If the task and/or issue already exists, update dependencies as appropriate and add/log a comment providing the context of how the task/issue relates to the current work.

## Once work is complete

Every Definition of Done element is met and no decision the work depends on is open at the commit you will be delivering.

Check to see if the target branch moved. If it has, rebase now and correct any merge conflicts; when the branch is already pushed for an open pull request, update it under [Updating a pushed pull request branch](#updating-a-pushed-pull-request-branch).

### Review your own work, then run the expensive checks

Use focused tests and cheap static checks while the work can still change. Read your own diff, tests and prose cold, commit every final change, and only then run the full, live or slow checks, once, on the settled commit. If a file changes afterwards, the earlier result no longer proves the current state: rerun what the change affects.

Hand over for review only when the checks passed at the commit you are handing over and no decision you need is still open; otherwise hand over as blocked, with the failure and the exact question.

### Prepare the review surface

Write the [handoff](assets/handoff.md).

Reread the handoff against its evidence. Each result quoted comes from a run at the handoff commit.

Work is reviewed after the fact, so include evidence that lets a person see the outcome without running anything or reading the transcript: screenshots, recordings, terminal captures, the output of the proving script.

Link the evidence from the pull request, issue and task so the reviewer can find it. For substantial pull request evidence (long verification logs or scripts, visual proof, HTML comparisons, UAT briefs), publish it with the [pr-artifact skill](../pr-artifact/SKILL.md). For public copy and artifacts, name and link the public issue or pull request so a reader can follow the evidence. Keep private task references and workspace details in the internal handoff. Commit evidence only when it will be reused elsewhere. Upload standalone public media and videos as the [public-assets skill](../public-assets/SKILL.md) says, and link its URL in GitHub descriptions and comments. A [security fix](../review/references/surface-security.md#security-fix) keeps its evidence private until it is published.

Note the target branch for the PR: Epics often use an epic branch as the target. Stand-alone work the default is `main`. Work meant for an upstream repository targets a branch of our fork, as the [repository standard](../standards/references/repository.md#forks) says. If you are unsure, ask.

Use a conventional commit-style PR title. When the repository's documentation specifies a different title convention, follow that convention.

Open the review on the surface [surfaces](../review/references/surfaces.md#which-surface) allows: a GitHub pull request (push the branch and open the pull request), unless the work is a security fix or the operator approved another surface. The reviewer rejects any other. When no allowed surface is open to you, stop and ask the operator. Do not choose another surface yourself.

### Independent review

Self-review is not a substitute; the point is eyes you cannot bring yourself.

When the task is a child of an epic, do not dispatch the review yourself: release the task for review and stop. The epic's orchestrator dispatches reviews one at a time, in the order it keeps, and sends remediation back to your session.

Otherwise, use [review triage](../review/references/triage.md#before-dispatch) to set the level and check that the reviewer can do the required work. Use the level triage set as the review `risk` for the model lookup in [models.yml](~/models.yml). Dispatch the independent review with handoff using `delegate_task`. The brief names the task's id and board, the review surface, and whether the reviewer merges on acceptance. Point at the task, which links its issues. For work with no task, the brief carries the Definition of Done and the issues instead, as the [instructions standard](../standards/references/instructions.md#briefs-to-delegates) says.

In every review brief, including follow-up rounds, explicitly tell the reviewer to read and follow [review](../review/SKILL.md) at the level triage set or higher and submit the round's verdict on the review surface. Authorize fresh, read-only [lens reviewers](../review/references/lenses.md) whenever the round runs at or rises to `high`. For a GitHub pull request, ask for the submitted review's URL in the handoff.

Before dispatch, check whether the review's required test fixtures create Git commits or need other identity authorization. Arrange the authorization required by the applicable workflow, or tell the reviewer what is needed and how to obtain it.

The reviewer may ask questions, answer them directly so they can finish their review.

### Triage review

When a review round returns, follow [Review rounds](references/review-rounds.md) to verify the verdict and settle findings.

### Close or merge

When a pull request closes while you are working, a review ends the work, or you have merge authority, follow [Closing and merging](references/closing-and-merging.md).

## Finalize

When available, check your plan/todo/task built-in tool for outstanding items.

Clean up what you provisioned through `ledger clean`, as [ledger](../ledger/SKILL.md#clean-up) says, rather than deleting tracked scratch paths or worktrees with ad-hoc `rm` commands. Hand off what other work still needs, clean up the rest, and settle the threads you launched. Inspect the evidence paths the handoff still links. Remove your reproducible output from them and verify who owns the evidence that remains. Your ledger is empty when you are done.

If it is needed beyond your work, it probably should be checked in or documented and provisioned as part of our workspace definition through a raised PR.

Fetch and fast forward main.

Provide a final report listing what was done.

When the task delivers only part of its issue, comment on the issue with what remains. A pull request that closes an issue should close it only when the goal is met.

If you were dispatched by another thread, let them know the work has been completed. If it was the user, notify them.
