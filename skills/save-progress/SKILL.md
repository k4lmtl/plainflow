---
name: save-progress
description: Plainflow stage 8 - makes a small save (commit) with a plain note, sends it to the online copy and says how to go back. Use in a plainflow project when the person asks to save, see earlier saves, or go back to an earlier point.
---

# Save progress

Saves let the person experiment without fear: any save can be brought back.

## Saving

1. Load the `plainflow-basics` skill. If there is no save history yet, call `prepare-the-base` for the first save only, which keeps everything made so far, and stop here. Otherwise look at what changed (`git status`, `git diff`).
2. Keep secrets out: if `.env`, keys or passwords show up among the changes, take them out of the save and add them to `.gitignore`. Check the save identity (`git config user.email`): if it is a personal email, or not set for this project, set the project's identity from `prepare-the-base` step 3 before saving.
3. Rebuild the code map, then run the learnings check (`plainflow-basics`, Saves). If the change goes against a learning, stop and ask as that rule says; nothing is saved until the person answers.
4. One save per change that makes sense alone. Note: `<type>: <description in the person's language>`, short, saying what changed for the person (`feat: mostra quanto cada um deve`).
5. Send it to the online copy if there is one, with a normal send to the current copy. Once `STATUS.md` has a live address that updates by itself from the online copy, a send is a publish: ask the person first, as in `publish-online`.
6. Tell the person in one line, by the description alone: "Saved: shows how much each one owes. You can ask me to go back to this point at any time." On the project's first save, add one sentence on what a save is.

## Going back

1. List the recent saves in plain words: date and note, newest first.
2. The person picks one. Undo with a new save that reverses the later changes (`git revert`), so nothing is lost. Then run `check-it-works` to show the result.
3. To only look at an old version, open it in a temporary copy (branch), show it, and return.

## Guardrail

Force-sending, `reset --hard`, `clean`, rewriting saves already sent, and deleting copies all destroy history. Use one only after explaining exactly what would be lost and getting the person's yes.

## Done when

The save exists, it is sent if there is an online copy, and the person knows its name and that they can go back to it.
