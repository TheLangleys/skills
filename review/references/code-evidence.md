## Judging the evidence

The handoff's evidence is a claim too. Check it the way you check the code:

- **A test proves what it asserts, nothing more.** A test that greps a template proves the string is there, not that the generated code runs or that the branch is reached. Check that the fixture reaches the disputed boundary and would distinguish a wrong result.
- **A guard is proved when breaking it fails a named test.** Break independent guards separately and confirm which assertion catches each. For a surviving mutation, check whether the fixture reaches the guard and whether another guard masks its effect. Build failures and harness timeouts leave a guard unproved. Read the mutation report when there is one. At `normal` and above, reproduce one guard proof.
  - Start with the smallest test selection that exercises each guard. Reuse cached dependencies and unchanged build outputs, and check that each trial runs the changed code. Widen the selection if the guard survives the focused run.
  - Check the runner's output for the tests that actually ran in each trial. Record their names and the result for each guard, including the failing assertion when a test catches the mutation. A run that executes zero tests leaves the guard unproved even when the runner exits successfully.
  - For a test cited as evidence of a behavior change, run it at the reviewed head, then restore only the previous behavior in the disposable copy and rerun the same test with the same fixture. The reviewed behavior should pass and the previous behavior should fail at the expected assertion. If both pass, the test leaves the behavior change unproved.
- **A claim in prose needs an assertion.** For each sentence the change adds saying the system will or cannot do something, find the test that holds it. If removing the guard leaves the suite green, the guarantee lives only in the prose. At the first high review, check each test-backed requirement, including successful results.
- **A property across an event needs the event.** Survival across a restart, recovery after a crash and expiry over time are proved only by a test that performs the event, with something that held state from before it. Observe the affected resource while the conditions that triggered the event still hold.
- **A skipped check is not a pass,** and a green run at an older head proves nothing about this one. Repeat timing-sensitive checks without the cache and report passes and failures.

Re-run the cheapest check that proves the main Definition of Done line yourself, at `normal` and above. Use the repository's own commands. When the proof needs a clean machine, such as an install, re-run it in a [boat](../../boat/SKILL.md) sandbox. Run state-changing probes in a disposable copy at the reviewed head.
