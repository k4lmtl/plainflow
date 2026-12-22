---
name: split-into-parts
description: Plainflow stage 4 - splits the plan into small parts, each working and checkable on its own, each with a recommended model and effort in its name, then stops for approval. Use in a plainflow project when a plan exists (including one adopted from an earlier SPEC.md or phase list) and building hasn't started, or when the person asks which model or effort each part needs.
---

# Split into parts

A **part** is a thin slice that works from end to end: the screen, what happens behind the scenes, and anything stored, all together. Building in parts means something works after the very first one, and every part can be checked and saved on its own.

## Steps

Parts already exist and the person only asks which model or effort they need: give each `to do` part without a recommendation one (step 3, naming as in step 5, `Current part` included), save, show the list of step 7 and stop there.

1. Load the `plainflow-basics` skill. Read the plan (`STATUS.md` says where) and `GLOSSARY.md`.
2. Draft the parts:
   - The first part is the thinnest version that runs at all: one screen, one action, one result.
   - Each part shows the person something new they can see or try.
   - Each part fits in one conversation, a few hours of work at most.
   - Setup that later parts need comes first.
   - A plan that already has phases keeps their order; each phase becomes one or more parts.
3. For each part decide: a title, what the person will see when it's done, which parts must come before it, and its proof (which screen, which result; the golden example where it fits). Then choose its model and effort by the table in `plainflow-basics`, REFERENCE.md, "Model and effort for a part". Where the order allows it, put parts with the same recommendation next to each other, so the person switches less.
4. Stop point: show the person the parts as a numbered list, one line each: the name with its model and effort, and the proof it will show. Ask: is the size right, is the order right, should any part be merged or split? Change and ask again until they say yes.
5. Write one file per part, `plainflow/parts/NN-short-name-<model>-<effort>.md` (`03-pulo-duplo-opus-medium.md`), numbered in build order and after the highest number already in `parts/`, so earlier parts are never overwritten:

```
# NN: <title> (<model> <effort>)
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
7. Show the final list, one line per part: its name, then why that model and effort in a few words. Say once that it is advice and the person does the switching.

```
1. O rato anda e pula (opus medium): é a base do jogo
2. Mais dois inimigos (sonnet medium): repete o que já existe
3. Contador de moedas (opus low): é novo, mas simples e fácil de conferir
4. Salvar a partida (opus high): um erro aqui perde dados
```

## Done when

The person approved the parts and every part has its file with a proof, and they saw the list with the model and effort of each.
