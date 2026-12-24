---
name: know-the-project
description: Plainflow stage for a project that already exists - reads it, saves it as found, builds the project dictionary, shows where things stand and enters the right stage. Use when a non-technical person brings an existing folder, app, game, site or written plan and wants to continue it.
---

# Know the project

The person has already put work in. Respect it: understand it fully before suggesting anything, and reuse what exists.

## Steps

1. Load the `plainflow-basics` skill.
2. If the person points to a plan kept somewhere else (another folder, a chat, a document), copy it into the project folder first, under its own name.
3. Map first: read the code map (`plainflow-basics`, "Code map and learnings"); before the project's first save, use `code_map.py --print --top`, which writes nothing, so that first save keeps the project exactly as you found it. The map file is written later with plainflow's own files. The map shows the most used files and which parts talk to which, so you read the right files instead of all of them. If `.trail/learnings/` exists, list the learnings too: the project already keeps decisions there.
4. Read before changing anything: front page (README), plans of any name (`SPEC.md`, `PLAN.md`, roadmap, `TODO`), instructions for AI (`CLAUDE.md`, `AGENTS.md`) and the AI's memory for this project if it keeps one, the list of files, how the project starts (`package.json` scripts and similar), the last twenty saves if there is a history, and `plainflow/` if present.
5. The project's own instructions for AI win where they differ from plainflow (a different save style, a folder rule). Follow them, and tell the person in one line which plainflow habit changes because of it.
6. No save history yet: write `STATUS.md` with `Next step: know-the-project, continue after the first save`, then call `prepare-the-base` for the first save only. Its first save keeps the project exactly as you found it; tools, the online copy and any starting point wait until the path reaches that stage. Then carry on here from step 7.
7. If the project has code, start it (record the command on the `Start` line) and take screenshots when you can; otherwise ask the person to open it and describe what they see. Note what works, what is half done and what breaks.
8. Write `plainflow/GLOSSARY.md` with the words people use for this project (its screens, features, characters, things; thirty at most), each with a one-line plain meaning. Keep the code's name beside the plain word so both sides can find it.
9. Tell the person, in six short lines at most, what the project is, what already works (with a screenshot, when there is something to show), what is half done and what looks broken. Say only what you saw.
10. Ask one round: what do they want now? Give your recommended answer, based on the plan and the state you found.
11. Choose where to enter, using the first row that fits:

| What you found | Enter at |
|---|---|
| A written plan already split into parts that match how plainflow builds | Get the golden example first if the plan has none (ask, or propose one and confirm it), then `build-one-part` at the first part not done. The tickets stay as they are; a model and effort written inside them counts (`build-one-part`, step 1) |
| A written plan that is mostly built already | Adopt it as below, then `split-into-parts` for only what is left; parts already built are not split again |
| A written plan, with phases, tasks or only a description | Adopt it as the plan; write no new one. Write a short `plainflow/PLAN.md` that points to it and adds only what is missing, usually the golden example (ask the person for it). Then `split-into-parts`: each phase becomes one or more parts, in the plan's order |
| Something broken that the person wants fixed | `look-after-it`, on the small path |
| Working code, and the person wants something new | the `plainflow` guide sizes it (step 4), usually the small or full path |

12. Write `STATUS.md`: path, stage, plan location, start command, next step. When you adopted a plan, the path is `full` and `Covered` lists `understand-the-idea`, `see-before-deciding` and `write-the-plan`. Save the plainflow files this stage made (`docs: começa a usar o plainflow`). Hand back to the `plainflow` guide, or call the next stage yourself.

## Done when

The project is saved as found, `STATUS.md` is written, `GLOSSARY.md` holds the project's words, and the person agreed on what comes next.
