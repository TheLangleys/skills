# Windows: windows-run

Read this to run a check on a clean Windows machine, which Modal hosts. The dotfiles describe the command: [windows-run](https://github.com/wyrd-company/workspace-dotfiles/blob/main/docs/windows-run.md).

**Cost.** Usage draws on Modal's free monthly credit, and Modal's budget stops it there, so a run costs nothing or is refused. When Modal refuses a run over its budget, going on means spending money: ask first.

```sh
windows-run --push check -- powershell -NoProfile -ExecutionPolicy Bypass -File check.ps1
```

It starts a clean Windows Server machine, copies the directory made for the check to `C:\work`, runs the command there as an administrator, exits with its exit code and deletes the machine. Each run is a new machine, so put a check of several steps in one script.

- End a PowerShell script with `exit $LASTEXITCODE` after the program under test, or its failure is lost.
- `windows-run` exits 1 for a code a shell cannot hold, and gives the original on its last line of standard error. `-1073741515` there means a missing DLL.
- It is Windows Server, not Windows 11. Say so when the claim is about a user's desktop.

If its output does not say `deleted`, the run was cut off, and the machine ends at its own time limit.
