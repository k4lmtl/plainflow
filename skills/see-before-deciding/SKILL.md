---
name: see-before-deciding
description: Plainflow stage 2 (optional) - makes two or three quick throwaway drafts so the person chooses by looking. Use in a plainflow project when how something looks or feels matters and the person can't decide from words or asks to see options first.
---

# See before deciding

Drafts answer one question fast. They are for deciding, so their code is quick and disposable.

## Steps

1. Load the `plainflow-basics` skill.
2. Name the one question the drafts answer, in a sentence the person agrees with: "Which layout for the home screen?"
3. Build two or three clearly different drafts in `drafts/<question-name>/`. Keep them quick: made-up data (the golden example when it fits), no automatic tests, no polish. Each one opens with one command or a double-click on an HTML file.
4. Show them side by side: a screenshot of each, labelled A, B, C, with one sentence on what makes each different. Without screenshots, tell the person exactly how to open each one.
5. The person picks one, or mixes parts of several. Ask a round only if the choice leaves a real question open.
6. Write the choice and the reason into `plainflow/PLAN.md` (in its `## Draft` section if the plan isn't written yet), and any new words into `GLOSSARY.md`.
7. Save the drafts (`chore: guarda os rascunhos de ...`). The real build follows the decision and starts its own clean code.

## Done when

The person has chosen, and the choice and its reason are written down.
