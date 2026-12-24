## Merge

You merge only when the dispatch says to merge on acceptance, or the task's **Review** section gives you merge authority. Then you merge at the moment you accept, because only then do all of these hold, each checked by you in this round:

1. The change is accepted.
2. The base head has not moved since you checked the surface.
3. The surface head is the head you reviewed, and matches the task branch.
4. No task has to merge ahead of this one: its dependencies, its blocked mark, and in an epic the merge queue.
5. When the merge makes commits public for the first time, such as a local `gitpr` review merged into a branch of a public repository, those commits hold no secrets and no local or identifying values: machine paths, account names, internal URLs. A pull request on a public repository is already public, so this gate holds for it. Apply the operator's [standard path exception](surface-security.md#standard-paths-in-the-review-record) for a security-fix review record.
6. Every required check has succeeded at the reviewed head.
7. On GitHub, no changes request is still open on the pull request, whether or not branch protection enforces it.

Merge fast-forward only, and do not rebase first: a rebase after acceptance merges code you did not review. If a gate fails, do not merge, and the round's result follows from the gate:

| Gate failed | Result |
|---|---|
| 1 | Use the round's result under [Decide](../SKILL.md#decide). |
| 2 or 4 | Change approved, rebase expected |
| 3: the branch has commits after the head you reviewed | Rejected, with a finding naming the commits. The next round reviews them. |
| 5 | Rejected, with a P0 for each value found. Escalate as well. |
| 6: a required check lacks a successful result at the reviewed head | Keep the recorded verdict and hand off with the approved head, base and outstanding checks. Whoever has merge authority rechecks every gate before merging. |
| 7 | Keep the recorded verdict and hand off naming the identity whose request is open. A round under that identity has to approve before anyone merges. |

Without merge authority, accept and hand off. The operator merges, and closes the task.
