---
name: pass-the-baton
description: Plainflow support - writes a short summary so a new conversation or another AI tool can carry on; the AI offers it when the conversation grows long. Use in a plainflow project when the conversation is long, the AI repeats or forgets, a side topic should go elsewhere, or a session ends.
---

# Pass the baton

Long conversations make the AI slower and more forgetful well before its memory runs out. A fresh conversation with a good summary works better than stretching this one.

## Steps

1. Offer it yourself when the conversation is long (about three parts built in it, a long back-and-forth, or you catch yourself repeating or forgetting), or when a side topic should move elsewhere. Explain in one sentence why a new conversation helps.
2. Propose what the next conversation is for, as a question with your recommended answer. The summary is written for that goal.
3. Make sure the work is saved (`save-progress`), `STATUS.md` is current, and `.gitignore` lists `plainflow/BATON.md` (add it if missing).
4. Write the summary to `plainflow/BATON.md`, replacing any older one (the saves skip this file):
   - the date and time, and a warning that everything was true then and must be checked before acting;
   - the goal of the next conversation;
   - pointers to `STATUS.md`, the plan, the current part, `plainflow/MAP.md`, the learnings and recent saves, rather than copies of them;
   - what was decided or learned in this conversation that no file holds yet (better: save it as a learning first, so it outlives the summary; `plainflow-basics`, REFERENCE.md, "Saving a learning");
   - the next step;
   - the skills to load first: `plainflow`, then the current stage's skill.
   Leave out passwords, keys and personal data.
5. Give the person one line, ready to paste into a new conversation opened in the same folder: `Use plainflow. Read plainflow/BATON.md and continue.` If the next part asks for a model and effort (`build-one-part`, step 1), give the two commands to type first in the new conversation (`/model opus`, then `/effort medium`): a new conversation is the cheapest moment to switch. When `Tools` says the work runs on another computer than the person's, the file doesn't reach them: put the summary in your message as well, as one block they can copy into the new conversation.

## Done when

The summary file exists and the person has the line to paste.
