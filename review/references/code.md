# Code

Read this when the work changes source, tests, scripts, configuration or CI. It covers what to read and where defects hide.

## Read in this order

1. **The contract,** so you know what the change is for before you see how it does it.
2. **The diff** selected by [Round scope](../SKILL.md#round-scope) at the reviewed head. Note every symbol it adds, changes or removes, and what now behaves differently, including what the diff does not spell out: a default that changed, an error path that moved.
3. **The handoff's evidence,** against the Definition of Done: which line each check proves, and whether the run came from the handoff commit. Use [Code evidence](code-evidence.md) when judging or rerunning a check.
4. **Beyond the diff,** at `normal` and `high`, as below.

## What to look for

Ask of every change, at every level:

- **Correctness:** wrong logic, broken contracts or explicit requirements, state left half-written, races between two actors, and missed edge cases (empty, zero, the maximum, a missing field) that are required by the contract, covered by [Always hardened](../../standards/references/maturity.md#always-hardened), or likely under the code's real inputs and stage ([maturity](../../standards/references/maturity.md#findings-in-0x)).
- **Failure:** errors swallowed, caught too broadly or turned into success; resources not released on every exit path; work with no bound on size or time.
- **Security:** input from outside trusted without checks (injection, path traversal, request forgery, unsafe deserialization), authorization checked in the wrong place or not at all, secrets or personal data in logs, errors or commits. Trace each security guarantee the change relies on through every stage that can change authority or expose data.
- **Fit:** the change follows the patterns the repository already uses, puts responsibility where its neighbours expect it, and does not add a dependency the rest of the code avoids.
- **Removal:** dead code, flags nothing reads, branches nothing reaches, compatibility shims nobody needs, and defensive handling or abstractions for speculative cases the contract does not require. The target is the minimal change that meets the contract; less code is a finding worth making.

Check performance only where the code is hot or the data is large: a query inside a loop, an unbounded read, an allocation on every request.

A change to an interface a person uses is also held to the [interface standard](../../standards/references/interface.md). Judge it rendered, not from the diff: in each state it can be in and at the sizes it ships at, from the executor's screenshots or your own. At `high`, run the Visual [lens](lenses.md) on it.

## Beyond the diff

The diff shows what changed, not what it breaks. Listing callers is not the job, because anyone can grep for those. The job is the breakage a search does not show:

- **Find the fact the change is safe because of.** Most changes that look risky are safe because of one fact, such as "this only drops entries already expired". Find it. If it holds, most of the risks fall with it; if it does not, that is the finding.
- **Follow what a symbol search misses:** a field in JSON another service reads, a database column, a file format, a flag read from the environment, a script in CI, another language reading the same bytes, code several calls away. Check that data and identity remain consistent through changes to the inputs these readers depend on.
- **Read the library, not your memory of it.** Check the pinned version's source or documentation when the change depends on how it behaves. Trace the path a caller takes from the public entry point through the calls and fallbacks that run under the conditions the safety fact depends on.
- **Search for the rule the change bends.** When it adds an exception to something stated as always or never, search for every other place that states it: docs, comments, tables, other skills. A statement the exception now contradicts is a finding.

How sure you are about the safety fact, from weakest to strongest:

1. Someone said so.
2. You pointed at the line.
3. You walked the failure step by step and it cannot happen.
4. You ran it: a script or test calls the real code and fails loudly if you are wrong.
5. You reproduced it in the running system.

At `high`, get the safety fact to step 4, or say in the handoff that it is unproven. At `normal`, say which step you reached.
