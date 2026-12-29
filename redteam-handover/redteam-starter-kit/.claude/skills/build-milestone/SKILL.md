---
name: build-milestone
description: Build one milestone from PLAN.md, from plan to passing checks.
argument-hint: "[milestone, such as M1]"
disable-model-invocation: true
---

# Build milestone $0

1. Read `CLAUDE.md`, `docs/tool-notes.md` and the $0 section of `PLAN.md`. Read the code it
   touches. Check that earlier milestones are done: run `make check`.
2. If $0 needs a decision from the "Decisions people must make" table that nobody has made, ask
   for it and stop.
3. Show a short plan: files, interfaces, and one test for each "Done when" line. Wait for a yes.
4. Write the tests first and show them failing. Then write the code.
5. Run `make check` after each part. Fix causes, not symptoms. Never skip, delete or loosen
   a test to make it pass.
6. Ask a fresh subagent to compare the change with the $0 section and the rules in
   `CLAUDE.md`. Have it report missing items and broken rules only, not style. Fix what it finds.
7. Finish with a table: each "Done when" line, the command that proves it, and its output.
   Say plainly what isn't done.

Stay inside $0. Note ideas for later milestones instead of building them.
