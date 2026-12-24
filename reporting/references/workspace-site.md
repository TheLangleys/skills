# A page served from this workspace

Read this when a page needs what Postplan cannot give it: scripts loaded from elsewhere, live data from this workspace, a running dev server, or more than Postplan's upload limit. The workspace's Caddy serves the page under a subdomain of the container's hostname. The [workspace standard](../../standards/references/workspace.md) describes how requests reach it.

## Serve it

1. **Put static files somewhere that outlives the session,** not under `/tmp`, such as the `briefings` folder for the task.
2. **Choose static Caddy serving or `workspace-service`:**
   - **Static files (no backing process):** write a fragment at `/etc/caddy/conf.d/<name>.caddy`, named for the report, choosing a subdomain not already in use there:

     ```caddy
     http://<name>.{$HOSTNAME} {
         root * /absolute/path/to/site
         file_server
     }
     ```

     Caddy runs under its own top-level s6 service, so static files already outlive your T3 Code thread. Test that the watcher reloaded Caddy:

     ```sh
     curl -s -o /dev/null -w '%{http_code}\n' -H "Host: <name>.$HOSTNAME" http://127.0.0.1/
     ```

     Done when it prints `200`. The reload can take a few seconds. Record the fragment in `ledger` so teardown removes it.
   - **Dev server, preview app, or any backing server process:** run it through `workspace-service` instead of launching it from your T3 Code thread shell. T3 Code terminates a thread's process group when the thread stops, which kills servers started inside the thread; `workspace-service` runs the server under the separate `user-services` s6 supervisor, writes the managed Caddy fragment, checks that the route answers, and records `service:<name>` in `ledger` automatically:

     ```sh
     workspace-service up <name> --cwd /absolute/path/to/app --port <port> --caddy -- <command...>
     ```

     Pass `--subdomain <subname>` when the Caddy subdomain differs from `<name>`, or omit `--caddy` for an internal helper server that Caddy should not expose. Inspect logs with `workspace-service logs <name>`.
3. **Give the reader the URL** `https://<name>.$HOSTNAME`, with the hostname written out in full. It reaches only people who can reach this workspace's ingress. For anyone else, use [Postplan](postplan.md).

## Clean up

A static fragment or `workspace-service` stays running until removed. Stop and remove a managed service (along with its Caddy fragment and ledger entry) with `workspace-service rm <name>` or `ledger clean`; delete static fragments when the reader no longer needs the page.
