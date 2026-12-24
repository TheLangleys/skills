# A page served from this workspace

Read this when a page needs what Postplan cannot give it: scripts loaded from elsewhere, live data from this workspace, a running dev server, or more than Postplan's upload limit. The workspace's Caddy serves the page under a subdomain of the container's hostname. The [workspace standard](../../standards/references/workspace.md) describes how requests reach it.

## Serve it

1. **Put static files somewhere that outlives the session,** not under `/tmp`, such as the `briefings` folder for the task.
2. **Choose a free subdomain** not already declared in any file under `/etc/caddy/conf.d/`. For a backing server, also check `workspace-service list` so `<name>` does not collide with an existing service.
3. **Serve the site:**
   - **Static files (no backing process):** write a fragment at `/etc/caddy/conf.d/<subdomain>.caddy`:

     ```caddy
     http://<subdomain>.{$HOSTNAME} {
         root * /absolute/path/to/site
         file_server
     }
     ```

     Record the fragment with the [`ledger` skill](../../ledger/SKILL.md) right after writing it.
   - **Dev server, preview app, or any backing server process:** run it through `workspace-service` (see [Web access and user services](../../standards/references/workspace.md#customizing-the-workspace) for why servers cannot run inside a T3 Code thread shell). Choose a free loopback port and pass that same `127.0.0.1` host and port to the command (using strict-port mode where the server has one; `--port` only tells `workspace-service` what to wait on and proxy to):

     ```sh
     workspace-service up <name> --cwd /absolute/path/to/app --port <port> --caddy -- <command...>
     ```

     Pass `--subdomain <subdomain>` when the Caddy subdomain differs from `<name>`, or omit `--caddy` for an internal helper server that Caddy should not expose. `workspace-service up` writes the managed Caddy fragment and records `service:<name>` in `ledger` once it succeeds. Inspect logs with `workspace-service logs <name>`.
4. **Check that the route answers with the page you meant to serve.** Caddy's watcher validates the configuration and reloads asynchronously (an invalid fragment leaves the running configuration unchanged), and a dev server can still return `403` (for example Vite host checks) or `500` even after the proxy connects:

   ```sh
   curl -sS -i -H "Host: <subdomain>.$HOSTNAME" http://127.0.0.1/ | head -n 20
   ```

   Done when the status line is `200` and the body is the page you meant to serve. The reload can take a few seconds.
5. **Give the reader the URL** `https://<subdomain>.$HOSTNAME` (the `url=` printed by `workspace-service up`), with the hostname written out in full. It reaches only people who can reach this workspace's ingress. For anyone else, use [Postplan](postplan.md).

## Clean up

A static fragment stays until removed; a `workspace-service` stays running until removed or until a container rebuild, after which it must be started again with `workspace-service up` or its Caddy fragment deleted. If the reader still needs the page when your thread finishes, hand off its ledger entry before thread teardown ([Hand off](../../ledger/SKILL.md#hand-off)). Once the reader no longer needs the page, remove a managed service (with its Caddy fragment and ledger entry) using `workspace-service rm <name>` or `ledger clean service:<name>`, or remove a static fragment through `ledger clean file:/etc/caddy/conf.d/<subdomain>.caddy`.
