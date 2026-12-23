# Lenses

Read this at `high`. A lens is a fresh reviewer that reads the work for one question. It knows nothing of the work's history or of your own reading, so it sees what familiarity hides from you, and its narrow question makes it look further than a general read does.

Lenses are the most expensive part of a review, so they are reserved for `high`, and you choose the few that fit the work.

## Run them

1. **Finish your own read first,** so you know where the work is weak and which questions matter. Follow [Round scope](../SKILL.md#round-scope): in a remediation-only round, carry forward only completed lens results that already exist for unchanged work. Complete any required lens that has not yet finished under [Missing lenses](#missing-lenses) for the work it was missing on, and run lenses for risk areas touched by the remediation diff (`<previous-reviewed-head>..<current-head>` from the last substantive round, or `git range-diff` after a rebase). When every required lens already has a completed result for unchanged work and the remediation touches no lens's risk area, run no new lenses and record in the handoff that earlier lens results carry forward.
2. **Choose two to four lenses** from the catalogue below, for the work's kind and what triage found (in a remediation-only round, choose any unfinished required lens plus the lenses relevant to the remediation diff). The lenses you choose are the ones the round requires.
3. **Delegate each one** in parallel, read-only. A mid-tier model is usually enough for one narrow question. Choose from [models.yml](~/models.yml). Give it only the surface, its question, and the contract with any agreed trust boundary; in a remediation-only round, restrict each remediation lens to the remediation diff and the findings being addressed, and give any unfinished required lens the remaining work it has not yet covered. Withhold your findings because a lens that is told what you found confirms it.

   ```text
   You are reviewing <surface> at <head> (<whole change | remaining scope of unfinished lens | remediation diff previous-head..head or rebase range-diff only>), read-only, for one question: <the lens's question>.
   The contract it must meet: <task, issue, standard, repository stage, and any agreed trust boundary>.
   Report each problem with its location, why it matters (the requirement or maturity exception it breaks, or the realistic path that makes an edge case likely in actual use), and a severity: P0, P1, P2, P3, or Q for a question. Report nothing outside your question or scope. If you find no problem, say so.
   ```

4. **Treat what comes back as leads.** Verify each one yourself before it becomes a finding, merge duplicates, and drop what you cannot confirm or what is outside the contract. Apply [Round scope](../SKILL.md#round-scope) before turning a lead into a finding. Apply the same immediate-fix and likelihood rule as the main review ([maturity](../../standards/references/maturity.md#findings-in-0x)): keep demonstrated failures of explicit requirements and maturity immediate-fix exceptions (including [Always hardened](../../standards/references/maturity.md#always-hardened)) as blocking, and rate unproven unlikely edge cases `P2` for deferral. Check the original evidence and recorded decisions before rating a lead.
5. **Record each lens in the handoff,** with what it found. A lens that failed or returned nothing is `not run`, not "no findings". Retry it once.

## Missing lenses

If you lack the capability or authority to run a required lens, or a required lens still has no result after its retry, submit verified findings on the review surface and report what lens work is missing. Use the round's [decision rules](../SKILL.md#decide) to record the result. Use the usual handoff and release the task's claim, when there is one, so the dispatcher can arrange the remaining review at `high`.

## Catalogue

| Lens | Kind of work | The question |
|---|---|---|
| Correctness | Code | Where does this produce a wrong result, lose data, or leave state half-written? |
| Adversary | Code, designs | How would someone exploit this, through its input, its permissions or its timing? |
| Blast radius | Code | What outside the diff does this break, and what single fact is it safe because of? |
| Evidence | Code | Does each test and check prove the claim it is cited for? |
| Fit | Code, documents | Does this follow the patterns, names and structure of the code or documents around it? |
| Fidelity | Documents | Does every claim about the system match the code, and is everything the reader needs documented? |
| Comprehension | Documents, designs | Paraphrase it. Where does a reader without the author's context get lost or misread? |
| Agent walk-through | Instructions | Following this literally on a realistic task, where does an agent stop, guess or loop? |
| Design critic | Designs | Which assumptions are unjustified, and which failure modes are unaddressed? |
| Readiness | Designs, plans | What would an implementer still have to decide for themselves? |
| False compromise | Designs | Where does it accept a trade-off as unavoidable that is not? What would the alternative cost? |
| Zoom out | Any | Does this solve the problem the issue states, at the right altitude, or a nearby problem? |
| Economy | Documents, instructions | What can be removed without the reader losing anything they need? |
| [Visual](visual.md) | Interfaces | Shot by shot, how far is the render from its reference, on each dimension of the rubric, and what are the largest gaps? |

When a review needs a question this catalogue does not have, write it, and record the lens and what it found as an observation in memory tagged `review` and `lenses`.
