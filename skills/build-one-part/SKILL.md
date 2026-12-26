---
name: build-one-part
description: Plainflow stage 6 - builds one part, proof and automatic test first, then hands over to checking and saving. Use in a plainflow project for the next part or one small change.
---

# Build one part

One part, from start to save, before touching the next.

The next part starts only after this one is saved (step 7), its own review included when it carries risk. Until then, write no code, tests or drawings for it and don't study its code, not even in a separate copy or through a helper, and not while the tests of this part are running: a failure there can change what the next part stands on, and two unsaved parts mixed in the files can't be undone one at a time. Being asked for several parts, or to keep going, doesn't change this. While the tests run, do what is left of this part: look at its screenshots, update its documents and the code map, prepare its proof message. With nothing left, wait for the result. If you notice that the next part has already begun, stop it, tell the person, finish and save this one alone, and only then go back to it. A different request the person makes in the middle of a part is a side job, not the next part: it can go first (step 2, `Paused path`), and its save holds only its own changes.

## Steps

1. Load the `plainflow-basics` skill. Read `STATUS.md` and the current part's file. **Planned part: the model comes first.** Before you read or change any code, write this line to the person, every time: "O ticket pede Sonnet, esforço baixo; estou no Opus, esforço alto." What you can't see, say so ("não vejo o esforço"); don't guess.
   - What the part asks for is at the end of its name. In a ticket written before plainflow it may be inside the file ("Sonnet 5.5, low"): that counts the same. Use the short name (`sonnet low`) and ignore the version, which has moved on; leave the ticket as it is. Nowhere: choose by `plainflow-basics`, REFERENCE.md, "Model and effort for a part", and put it in the name only if plainflow made the part.
   - Different, or you can't tell and this is the first part built in this conversation: add why and how to switch (`/model sonnet`, then `/effort low`; in a Claude Code Project, a new task for this part and the next ones with the same pair, `plainflow-basics`, REFERENCE.md, "Tasks in a Claude Code Project"), and wait. Being asked to build the part is not the answer, unless they named the model to use (`plainflow-basics`, "Stop points"). The person may go ahead without switching.
   - Same, or you can't tell but the last planned part had the same recommendation and you suggested no other since: carry straight on.
2. Read the golden example in the plan and `GLOSSARY.md`. For each file this part will touch, read its `used by` list (`code_map.py --focus <file>`, or its entry in `plainflow/MAP.md`) and the learnings that touch it (`learnings.py list`). Set the part's status to `building`. Before any code, tell the person in one line which proof you will show at the end, unless they already saw it with the list of parts.
   - For a side job or a tiny, quick or small path (work that isn't one of the planned parts), first write the current path, stage and part on the `Paused path` line of `STATUS.md` if `STATUS.md` shows another, longer path under way and the line is empty. Then write a one-off part file in `plainflow/parts/` with the next free number, holding the request, the expected result (the golden example, or one sentence for a tiny change), the proof and a short checklist. Mark it `Kind: one-off`. Then compare the model and effort the table asks for with the ones in use (`plainflow-basics`, REFERENCE.md, "Model and effort for a part", "One-off requests"): lighter would do, or it needs stronger, say it in one line before any code and carry on without waiting.
3. Test first, where it fits: turn the part's checklist and the golden example into automatic tests. Run them and watch them fail for the right reason (red). Then build until they pass (green), running only these tests as you go (`plainflow-basics`, "Tests and scope"). A part that is only about looks takes its proof from screenshots instead. When the result can't be tested automatically at a fair cost (instructions for an AI, writing), comparing the output with the golden example is the test.
4. Build the smallest thing that meets the checklist:
   - Name things in the code with the glossary's words.
   - Follow the good patterns already in the project.
   - Stay inside this part. Ideas for elsewhere go on the `Later` line of `STATUS.md`. Build one version, not a second one to compare.
5. Run all the automatic tests once, and confirm they really ran: the count is above zero and includes the new ones. A failure: fix it, run the failing tests again, then all of them once more.
6. An error the person saw, or one that could come back, gets an alarm (quality rule 4) before you move on.
   - Rebuild the code map and write a `what:` line for each new file that matters. When the part involved a real choice between options, or an approach that failed, save a learning (`plainflow-basics`, REFERENCE.md, "Saving a learning").
7. Call `check-it-works`, then `save-progress`. Set the part's status to `done` only after both. For a planned part, point `STATUS.md` at the next part, unless this one carries risk (quality rule 3) and isn't the last. Then it gets its own review first: leave `Current part` on it and set `Stage: fresh-eyes-review` and `Next step: fresh-eyes-review of this part alone, then the next part`. A one-off part leaves the plan's pointer where it was and sets `Next step` to the next stage of the job's own path (`fresh-eyes-review` when the part carries risk as quality rule 3 says, otherwise the path is over). When the job's path has no stage left, set `Next step` back to what `Paused path` holds and clear that line.

## When stuck

Two failed tries the same way means change the approach. If a different approach also fails, tell the person plainly what is blocking, with two or three options and your recommendation. One option is a step up in effort or model: which one, in `plainflow-basics`, REFERENCE.md, "Model and effort for a part".

## Done when

The part's checklist is met, all automatic tests ran and passed, and `check-it-works` and `save-progress` have run.
