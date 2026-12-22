---
name: public-assets
description: >
  Use when you need a public URL for an image, recording or file: media linked from a pull request's Markdown or issue, media for a report or Postplan page, or an attachment for Discord. Covers the `assets-wyrd-foo` bucket, object paths, uploading with the AWS CLI and checking the public URL. Not for deciding what evidence to collect (`executing`), publishing Markdown or embedded HTML pull request artifacts or private pull request visual proof (`pr-artifact`), or how to present a report (`reporting`).
---

# Public assets

Media goes in the public R2 bucket `assets-wyrd-foo`, through the AWS CLI profile of the same name, and is served at `https://assets.wyrd.foo/<object-path>`. Anyone with the URL can fetch it, so upload only what you would publish: no secrets, tokens, private URLs or local file paths in the file or its name. For structured Markdown or HTML pull request reports—and for private screenshots or short animated GIFs on private pull requests—use the [`pr-artifact` skill](../pr-artifact/SKILL.md) instead.

## Object paths

Name the object for what it belongs to:

| It belongs to | Object path |
|---|---|
| A pull request | `<repo>/pr-<number>/<file>` |
| An issue | `<repo>/issue-<number>/<file>` |
| A report with neither | `<repo>/reports/<report-name>/<file>` |

## Upload and check

```sh
aws --profile assets-wyrd-foo s3 cp ./login.png s3://assets-wyrd-foo/example-repo/pr-123/login.png
```

After the upload command exits successfully, fetch the exact public URL without credentials. A request before the upload completes can cache a 404.

```sh
curl -s -o /dev/null -w '%{http_code}\n' https://assets.wyrd.foo/example-repo/pr-123/login.png
```

Link the URL only after this prints `200`. If an early request left the URL serving `404` after a successful upload, upload under a fresh object path and check its public URL. If no public URL passes the check, put the content inline, such as the script and its output in the comment, and report the failed link.
