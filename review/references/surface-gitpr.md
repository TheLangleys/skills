## `gitpr`

`gitpr` records reviews in the repository. Its commands check the heads for you.

```bash
gitpr review $ID      # the live basis: source_head_sha, base_head_sha, base_contained, verdict_hint
gitpr show $ID
gitpr comments $ID
```

Take the pair from the `basis:` block at the top, or from `verdict_hint`. Threads further down print the older pairs they were anchored to. `base_contained: false` means the base moved: reject the surface.

```bash
gitpr comment $ID --file "$FILE" --line-start $LINE --line-end $LINE --side new --text "P1: <problem>. <fix>." --basis "$SOURCE:$BASE"
gitpr comment $ID --thread $THREAD --text "Fixed at <head>: <what you checked>." --basis "$SOURCE:$BASE"
gitpr resolve $ID $THREAD
gitpr reject $ID --basis "$SOURCE:$BASE"
gitpr approve $ID --basis "$SOURCE:$BASE"
gitpr merge $ID
```

Use `--text-file` for text with backticks or several lines, and `--pr-level` for a finding with no line.

- **Accepted:** run `gitpr approve $ID --basis "$SOURCE:$BASE"` (including when only non-blocking `P3` findings remain).
- **Rejected, Surface rejected, or Change approved, rebase expected:** run `gitpr reject $ID --basis "$SOURCE:$BASE"` (the pull request must not merge in this state).
- **Accepted pending a judge's verdict, or incomplete:** post the summary with `--pr-level`. Keep approval pending until the judge or required independent review completes the acceptance.

`approve`, `reject` and `merge` are separate steps. `approve` records the verdict and refuses if either head has moved. `merge` merges the head recorded at approval, so check the base yourself just before it. Leave `--cleanup` off: the executor removes its worktree and branch.
