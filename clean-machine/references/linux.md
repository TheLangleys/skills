# Linux: Boat

Read this to run a check on a clean Linux machine, or to give a person a URL to try. A Boat sandbox is a Linux VM that starts in seconds. The dotfiles describe how its command is installed: [Boat](https://github.com/wyrd-company/workspace-dotfiles/blob/main/docs/boat.md).

## Before you start

- **Cost.** A sandbox uses the plan's included hours while it runs; time beyond them, and a start past the plan's limits, is paid from the wallet. Estimate the sandbox's whole lifetime, not only your command's: its bound (`--timeout` for `boat run`, `--ttl` for `boat new`), plus the time to copy the work in, plus 15 minutes for the auto-stop when a run is cut off before it deletes the sandbox. Convert it at the machine's rate: the plan counts `default` machine hours, and `small` uses half as many, `large` twice as many. Then run `boat limits --json`, before each start and again before each `boat extend`. The run is covered only when `canStart` is `true`, `nextStartDollars` is `0`, and `planIncluded.vmHoursRemaining` is at least twice the estimate.
- **Size.** Use `--type small` unless the check needs more.
- **Secrets.** Pass `--no-env`, so the account's stored secrets stay off the sandbox, and send none with `-e`, `--file` or a pushed file.

## One command: `boat run`

Prefer `boat run` when one command proves the claim. It creates a sandbox, copies a directory in, runs the command, prints its output and cost, and deletes the sandbox. It exits with the command's exit code, so there is nothing to clean up. If its last line does not end with `deleted`, the run was cut off: find the sandbox in `boat list` and delete it.

```sh
boat run --no-env --type small --timeout 900 --push . ./install.sh
```

`boat run --push` and `boat push` copy files Git tracks or does not ignore, including uncommitted changes, without Git metadata. To prove a commit, run from a clean worktree checked out at that commit and record its SHA with the result. When the check needs Git metadata or a tool installed during setup, follow [Preparing proof inputs](proof-inputs.md).

## Several steps: `boat new`

Use `boat new` when the check takes several commands, or a person needs a URL.

```sh
boat new --no-env --type small --no-snapshots --ttl 3600 --name <task-or-branch> --json
```

- **Use the sandbox's id everywhere.** Take it from the `created` line of the JSON output and pass it to every later command. Your shell does not keep state between tool calls, so `current` and `BOAT_CURRENT_ID` do not reach the next call.
- **The wrapper records the sandbox in your thread's ledger** as `boat:sandbox/<id>`. Check `ledger list`; when it warns that it could not, record it yourself. When the work has a task, log the id there too.
- **Get the work on it** with `boat push <id> <dir>`.
- **Run commands.** Put options before the sandbox id in `boat exec --timeout <secs> <id> <command>`. Arguments after the command go to the command. The default timeout is 30 seconds. For a long run, start it with `--detach`, omit `--timeout`, and record the returned PID. Run `boat exec --attach <pid> <id>` for the command's output and exit code. For foreground commands with `--json`, expect one JSON event per line when you pass `--stream` or set `--timeout` to `0` or more than `600` seconds. Read each line separately and take the result from the `exit` event. Use `boat ssh -t <id> <command>` when the command needs a terminal.

## Let a person try it

Start the service on the sandbox first, with `boat exec --detach`. `boat host <id> <port>` exposes a port the service listens on for every address (`0.0.0.0`) on an HTTPS URL. A service that listens only on localhost, as many development servers do by default, needs `boat host --localhost <id> <port>`. Open the URL yourself and check that it serves the result before you give it to anyone.

The URL is private by default, but its token is part of the URL: anyone who has it can open it. Post it only where the people meant to use it will read it. `--public` drops the token; use it only when the operator agrees.

Set the lifetime to cover when the person will look, with `boat extend <id> --hours <n>`, after checking the cost again. In the brief, say when the sandbox expires and that it will be deleted after the acceptance.

## Evidence and cleanup

`boat history <id>` lists the commands run in a sandbox that still exists, and `boat history <id> <command-id>` prints one's stored output.

Delete a sandbox with `boat delete <id> --yes`, which also releases it from the ledger. `boat stop` is not cleanup: it keeps a snapshot for 14 days.

`boat --help` and `boat <command> --help` are current for the installed version. The [CLI reference](https://docs.boat.dev/cli-reference) covers the rest.
