---
name: look-after-it
description: Plainflow stage 12 - after a project is built or live, makes a reported error happen again, fixes it with a proven alarm, and looks back on the session. Use in a plainflow project when something is broken or wrong, or to look back on a session.
---

# Look after it

A live project keeps changing. Each error fixed should stay fixed, and each session should make the next one easier.

## When something is wrong

1. Load the `plainflow-basics` skill. Ask the person what they did, what they expected and what happened. A screenshot helps. Keep technical questions for yourself to answer.
2. Make it happen again first. Find a way to trigger the error on demand, ideally an automatic test that fails because of it. Theories wait until the error repeats.
3. Find the cause and fix the smallest thing that causes it.
4. Alarm (quality rule 4): the automatic test is red with the error and green with the fix. Prove it: undo the fix on purpose and show red; restore it and show green. Tell the person in one line each. Every fix gets this proof.
5. When the cause would surprise a future conversation (a trap in a tool, a rule of the game engine, a fix that looks wrong but isn't), save a learning with it under `## Watch out`, touching the fixed files (`plainflow-basics`, REFERENCE.md, "Saving a learning").
6. Run `check-it-works` on the real flow, then `save-progress` (`fix: ...`). If the project is live, publishing the fix goes through the stop point in `publish-online`.

## Looking back on a session

1. Go over the session: where work got stuck, what the person had to repeat, which mistakes happened, which questions were hard for them.
2. Suggest up to five improvements, most important first: a new alarm, a glossary word, a learning (or a rule never broken, when the person keeps repeating the same instruction), a line in the project's instructions for AI, a missing tool, a stage that needs changing.
3. Apply only what the person approves.
4. If the diary is on (`plainflow-basics`, REFERENCE.md, "Test diary"), close it with a summary of what to change.

## Done when

For an error: the alarm went red and green in front of the person, and the fix is saved. For a look back: the person has the suggestions and the approved ones are applied.
