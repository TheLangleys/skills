---
name: pr-artifact
description: Use when publishing, updating, listing, viewing, restoring or deleting Markdown or embedded HTML pull request artifacts with gh pr-artifact. Covers artifact types, commit pinning, media handling inside GitHub's sandbox, GitHub App token limits and output verification. Not for deciding what evidence to collect (`executing`), hosting standalone public media or videos (`public-assets`), submitting review findings (`review`) or publishing reports outside a pull request (`reporting`).
---

# Pull request artifacts

`gh pr-artifact` attaches versioned UTF-8 text documents directly to a GitHub pull request, associated with a commit SHA. Pull request artifacts are in GitHub public preview and require sign-in even on public repositories, so always keep a concise, self-contained summary in the pull request description linking to the artifacts.

## Artifact types and media

Choose the type by what the reader needs to see:

| Type | Use for | Media and sandbox rules |
| --- | --- | --- |
| `generic` (default, Markdown) | Verification reports, test logs, UAT briefs, structured summaries | Embed publishable PNG, JPEG or animated GIF images via `https://` URLs from [public-assets](../public-assets/SKILL.md). External video URLs render as clickable links only; GitHub strips HTML `<video>` tags in Markdown. |
| `embedded_html` (`.html`, `.htm`, or `--type embedded_html`) | Interactive comparisons, visual proof grids, screenshots and short animated GIFs (private proof on private repositories only) | GitHub's iframe sandbox allows inline CSS, inline JS, inline SVG and base64 `data:` URI images (`image/png`, `image/jpeg`, `image/gif`). The API accepts bodies up to at least 10 MB (~7.5 MB of raw media after base64). The sandbox blocks external `https://` images and videos and blocks `<video>` elements, including `data:video/*`. |

- **Private visual proof (private repositories only):** on a private pull request whose readers are authorized to see the evidence, encode screenshots or short animated GIFs (converted from recordings with `ffmpeg` or `gifsicle`) as base64 `data:` URIs inside an `embedded_html` artifact so nothing leaves the repository's access boundary. Any signed-in GitHub user can view artifacts on a public pull request, so artifacts on public repositories must contain only publishable evidence.
- **Longer recordings or audio (MP4/WebM):** upload with [public-assets](../public-assets/SKILL.md) (publishable content only) and link from a `generic` Markdown artifact or the pull request description.
- **Do not use `--attach` with GitHub App tokens:** both GitHub's direct `user-attachments` upload endpoint and the Actions upload-grant endpoint return `404` under workspace GitHub App installation tokens.

## Commands

Run inside a repository checkout, pass `-R OWNER/REPO`, or pass a full pull request or artifact URL.

### List and view

```sh
gh pr-artifact list "$PR" -R "$REPO" --commit "$HEAD" --json number,name,type,commitOid,url
gh pr-artifact list "$PR" -R "$REPO" --commit all --json number,name,type,commitOid,url
gh pr-artifact view "$PR" "$NUMBER" -R "$REPO"
gh pr-artifact view "$PR" "$NUMBER" -R "$REPO" --version 2
gh pr-artifact view "$PR" "$NUMBER" -R "$REPO" --json versions
```

`list` defaults to versions associated with the current pull request head plus unassociated fallbacks. Pass `--commit "$HEAD"` to select versions for a specific commit, or `--commit all` to list the newest retained version of each artifact across commits. `view` requires an artifact number (or artifact URL), never a name, and shows the newest version unless `--version N` is given; when a later commit republished the same artifact name, read the exact version matching a commit from `--json versions` or `--version N`.

### Publish

```sh
gh pr-artifact publish "$PR" -R "$REPO" --name verification --commit "$HEAD" --body-file ./verification.md
gh pr-artifact publish "$PR" -R "$REPO" --name visual-proof --commit "$HEAD" --body-file ./visual-proof.html
```

- `publish` creates or updates your own artifact by name in one atomic request without calling `GET /user`, so it works with GitHub App installation tokens.
- Pass `--commit "$HEAD"` with the full 40-character lowercase SHA of the commit verified (it defaults to the live pull request head; pass `--commit ''` only for unassociated artifacts that should stay visible across commits).
- Reuse stable names across review rounds (for example `verification`, `visual-proof`, `uat-brief`) so each handoff creates a new version on the same artifact while `list` shows the current commit's version.
- An artifact's type (`generic` vs `embedded_html`) cannot change after creation, and names must start and end with a letter or number (avoid all-digit names, which `edit` and `delete` parse as artifact numbers).

### Edit, restore and delete

```sh
gh pr-artifact edit "$PR" verification -R "$REPO" --body-file ./verification.md --commit "$HEAD"
gh pr-artifact edit "$PR" "$NUMBER" -R "$REPO" --restore-version 1
gh pr-artifact delete "$PR" verification -R "$REPO" --yes
```

- `edit <pr> <name> --body`, `--body-file` and `--commit`, and `delete <pr> <name> --yes`, go straight to the API and work under GitHub App tokens.
- `edit <pr> <name> --restore-version` fails with `HTTP 403` under GitHub App tokens because resolving a name for history lookup calls `GET /user`. Always pass the artifact number (from `list`) or artifact URL when using `--restore-version`.
- Pass `--yes` to `delete` in non-interactive sessions. Deletion cannot be undone.

## Verify publication and content hygiene

- In non-TTY output, `publish` and `edit` emit tab-separated `status`, `artifact-number`, `name`, `source` and `reason`. Confirm exit status `0`, status `created`, `updated` or `restored`, and an empty `reason`, then read back the artifact for that exact commit via `gh pr-artifact list "$PR" -R "$REPO" --commit "$HEAD" --json number,name,type,commitOid,url` (or `view --json versions` if a newer commit moved the head) and confirm `commitOid` matches `"$HEAD"`.
- Pull request artifacts are part of the GitHub pull request surface: never include secrets, tokens, private workspace paths, task IDs, board names or agent thread IDs.
- Keep security fixes private on `gitpr` until advisory publication ([surface-security](../review/references/surface-security.md#security-fix)).
