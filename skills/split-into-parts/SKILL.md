---
name: split-into-parts
description: Plainflow stage 4 - splits the plan into small parts, each working and checkable on its own, then stops for approval. Use in a plainflow project when a plan exists (including one adopted from an earlier SPEC.md or phase list) and building hasn't started.
---

# Split into parts

A **part** is a thin slice that works from end to end: the screen, what happens behind the scenes, and anything stored, all together. Building in parts means something works after the very first one, and every part can be checked and saved on its own.

## Steps

1. Load the `plainflow-basics` skill. Read the plan (`STATUS.md` says where) and `GLOSSARY.md`.
2. Draft the parts:
   - The first part is the thinnest version that runs at all: one screen, one action, one result.
   - Each part shows the person something new they can see or try.
   - Each part fits in one conversation, a few hours of work at most.
   - Setup that later parts need comes first.
   - A plan that already has phases keeps their order; each phase becomes one or more parts.
3. For each part decide: a title, what the person will see when it's done, which parts must come before it, and its proof (which screen, which result; the golden example where it fits).
4. Stop point: show the person the parts as a numbered list, one line each, with the proof each will show. Ask: is the size right, is the order right, should any part be merged or split? Change and ask again until they say yes.
5. Write one file per part, `plainflow/parts/NN-short-name.md`, numbered in build order and after the highest number already in `parts/`, so earlier parts are never overwritten:

```
# NN: <title>
Status: to do
Comes after: <none, or part numbers>

## What the person will see
<one or two sentences>

## Proof
<what you will show: screen, actions, expected result>

## Done checklist
- [ ] <criterion>
- [ ] <criterion>
```

6. Write `STATUS.md`: current part, the first new part; next step `prepare-the-base` while there is no save history, or the project needs code and `Start` is `none yet`; otherwise `build-one-part`. Save (`docs: divide o plano em partes`).

## Done when

The person approved the parts and every part has its file with a proof.
