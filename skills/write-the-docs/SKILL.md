---
name: write-the-docs
description: Plainflow stage 11 - writes the front page (README) and records the decisions that are hard to undo, in plain words. Use in a plainflow project after publishing or when the person asks for documentation.
---

# Write the docs

The front page is the first thing anyone sees on the online copy. The decision record stops a future conversation from undoing something without knowing why it was done.

## Steps

1. Load the `plainflow-basics` skill. Read the plan, `STATUS.md`, `GLOSSARY.md` and the learnings (`learnings.py list`).
2. Write `README.md` in the person's language (add an English version if they want strangers to find it):
   - what it is, in two sentences, and the live address;
   - a screenshot;
   - how to use it, in numbered steps;
   - how to start it on a computer: the exact commands;
   - what comes next;
   - license and credits, if any.
3. Follow the "how to start" steps exactly as written, in a fresh download of the project when you can. Fix every step that doesn't work as written.
4. Save a learning (`plainflow-basics`, REFERENCE.md, "Saving a learning") for each decision of this version that is hard to undo, would surprise someone without the context, was a real choice between options, and has no learning yet: what was decided and why under `## Decided`, what else was considered under `## Tried and ruled out`.
5. Save (`docs: ...`) and send, following `save-progress` (a live site that updates by itself from the online copy means asking first).

## Done when

The front page's steps were followed and worked, and every hard-to-undo decision of this version has a learning.
