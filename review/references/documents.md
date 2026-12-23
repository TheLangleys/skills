# Documents

Read this when the work is prose: documentation, a design, a specification, or instructions written for agents. Prose fails differently from code. It compiles whatever it says, so nothing stops it being wrong, unclear or out of step with the system it describes, and its reader acts on it anyway.

## Read in this order

1. **The contract,** and the standard the document is judged against: its soft claims, a template, a style guide, the pattern of its neighbours.
2. **The change** selected by [Round scope](../SKILL.md#round-scope). In a full-change round, read the whole changed document before any line-level reading, then write a paraphrase in a few sentences: what it proposes or instructs, and how it says the existing system works. If you cannot write one for a section, that section is a finding. Compare the paraphrase with the task's intent: a wrong paraphrase is a finding too.
3. **What it describes:** the code, the other documents, the skills it refers to.

## What to look for

- **Truth:** each claim about the system matches the system. Read the code or run the command; do not trust the document's own word. A claim about tested behaviour matches its test.
- **Completeness for its reader:** each term is defined or linked, and nothing assumes a prerequisite the reader does not have. Read from where its reader starts, not from where you start.
- **One source:** each contract has one authoritative definition. Other documents link to it or to its generated reference instead of copying it. Published user pages use the generated reference. Two copies of a rule will disagree.
- **Calibration:** each claim is as strong as its evidence. Each caveat names the decision it affects, or it goes.
- **Economy:** cut what the reader does not need. A sentence that changes nothing is a cost every reader pays.
- **Durable content:** repository documents do not carry `TODO` items, remaining-work checklists or backlog work; track open work in issues or tasks instead, as the [repository standard](../../standards/references/repository.md#durable-documentation) requires.
- **Structure:** it follows the template or standard it is held to, and its headings let a reader find the part they need.
