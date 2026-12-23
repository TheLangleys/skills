## GitHub pull request

### Check the surface

```bash
gh pr view $PR -R $REPO --json number,url,isDraft,headRefOid,baseRefName,reviewDecision,statusCheckRollup
git fetch origin
git rev-parse "origin/$TASK_BRANCH" "origin/$BASE"
git merge-base --is-ancestor "origin/$BASE" "origin/$TASK_BRANCH" && echo base contained
```

The pull request's `url` must be on the repository the work targets: the fork, for work meant for upstream. `baseRefName` must be the branch the work is meant to integrate into: the base in the dispatch, the task's, or the default branch for stand-alone work. `headRefOid` must equal the task branch head, and the base must be an ancestor of the branch. Ancestry alone does not show the target: a pull request aimed at the wrong branch can pass it and show a different diff. Record both heads: every comment and verdict applies to that pair.

When the pull request links [pull request artifacts](../../pr-artifact/SKILL.md) (requires the `gh pr-artifact` extension), list them for the exact reviewed commit with `gh pr-artifact list $PR -R $REPO --commit "$REVIEWED_HEAD" --json number,name,type,commitOid,url` and verify each evidence artifact's `commitOid` matches `$REVIEWED_HEAD`. When reading an artifact whose stable name was updated on another commit, inspect the version matching `$REVIEWED_HEAD` with `gh pr-artifact view $PR <number> -R $REPO --json versions` or `--version <N>`. Findings, verdicts and thread replies stay in `gh pr-review`, never in artifacts.

Identify the required hosted checks from the repository's rules and verify each result at the reviewed head. When the rollup is empty or ambiguous, look up check runs and commit statuses for that SHA. Report missing, pending and unsuccessful checks separately from local evidence.

### Read the previous rounds

```bash
gh pr-review review view $PR -R $REPO --unresolved --not_outdated
```

Drop the filters when an outdated thread may still be unanswered.

### Comment

Submit one review for every round, including follow-up rounds, anchored to the commit you reviewed:

```bash
gh pr-review review --start --commit "$REVIEWED_HEAD" -R $REPO $PR
gh pr-review review --add-comment --review-id $REVIEW_ID --path "$FILE" --line $LINE --body "P1: <problem>. <fix>." -R $REPO $PR
gh pr-review review --submit --review-id $REVIEW_ID --event $EVENT --body "$SUMMARY" -R $REPO $PR
```

Pass `--commit "$REVIEWED_HEAD"` to `--start` so the review never attaches to a commit pushed after you began. Use `--start-line` for a range. When there are no inline comments, skip `--add-comment` and submit the review with `--body "$SUMMARY"`. The summary opens with the result, the count by severity and the top concern. For a finding outside the diff, use a nearby changed line and give the actual path and line. Use the review body if there is no suitable inline anchor.

Before submitting `APPROVE`, recheck the live pull request (`gh pr view`) and base branch (`git fetch origin` and `git rev-parse "origin/$BASE"`). If the pull request head moved past `$REVIEWED_HEAD`, submit `REQUEST_CHANGES` naming the unreviewed commits. If the target branch changed, reject the surface with `REQUEST_CHANGES`. If the base moved, submit `REQUEST_CHANGES` as **Change approved, rebase expected** naming the base head you reviewed against.

- **Accepted:** `APPROVE` (including when only non-blocking `P3` findings remain). Submitting `APPROVE` records acceptance on GitHub and clears any earlier `REQUEST_CHANGES` from this reviewer.
- **Rejected, Surface rejected, or Change approved, rebase expected:** `REQUEST_CHANGES` (the pull request must not merge in this state).
- **Accepted pending a judge's verdict, incomplete, or standalone non-blocking comments:** `COMMENT`. Keep approval pending until the judge or required independent review completes the acceptance.

An independent reviewer can submit a verdict on a draft pull request. When GitHub refuses a verdict because the reviewer authored the pull request, report it to the dispatcher for an independent reviewer. A comment can record verified findings while the required verdict is outstanding.

### Verify the submitted review

Check the individual GitHub review's state and commit. GitHub's REST API gives the review's `state`, `commit_id` and `html_url`. GitHub records `APPROVE` as `APPROVED` and `REQUEST_CHANGES` as `CHANGES_REQUESTED`. The pull request's overall review decision can include earlier reviews.

For an acceptance, the review commit must match the live pull request head. If the head moved after submission, report the commit you approved and request another round for the new head.

Include the submitted review's URL in the handoff to the dispatcher and in the task log when there is one.

### Reply to the previous round

```bash
gh pr-review comments reply $PR -R $REPO --thread-id $THREAD_ID --body "Fixed at <head>: <what you checked>."
gh pr-review threads resolve $PR -R $REPO --thread-id $THREAD_ID
```

Open each reply with its verdict and the head you checked: fixed, still open, rejection accepted, deferral accepted, or answered. Post replies one at a time, waiting for each command to finish before starting the next: concurrent replies can leave comments pending even when the commands succeed. Resolve a thread only after you have verified the finding is settled. If the extension fails, try resolution through the GitHub API under the same identity and read back the thread state. When GitHub denies resolution, keep the published reply and say once in the summary that the threads await the pull request's owner.

Before handoff, read back each finding thread, including all pages, and confirm every intended reply's own `state` is `SUBMITTED`. A review can be submitted while a reply in it is pending, and `gh pr-review review view` does not show comment state. For each thread, run:

```bash
GH_REPO="$REPO" gh api graphql --paginate -F id="$THREAD_ID" -f query='query($id:ID!, $endCursor:String){node(id:$id){... on PullRequestReviewThread{comments(first:100, after:$endCursor){pageInfo{hasNextPage endCursor} nodes{id url state author{login} body pullRequestReview{id state}}}}}}'
```

If a reply is missing, check for a pending review before posting it again. If a reply is in a pending review that contains only your round's comments, submit that review and read the thread again. If your reply is pending but its review is already submitted or absent, save its body, delete that pending comment with the GraphQL `deletePullRequestReviewComment` mutation, and, when no pending review is open, post it again on its own and read the thread again. If a pending review contains other work, do not submit it; seek its owner's help. In the handoff, name each reply that is not published or that you could not verify, with its thread.

### Merge

Only with merge authority, and only when the [gates](merge.md) hold. Merge by pushing the reviewed head to the base, fast-forward only, so GitHub closes the pull request as merged:

```bash
git push origin "${REVIEWED_HEAD}:refs/heads/${BASE}"
```

A push needs the thread's git operator. A refused push is a stop, not something to work around: never force-push.
