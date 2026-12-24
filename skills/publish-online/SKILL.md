---
name: publish-online
description: Plainflow stage 10 - puts the project out for others (a website, a download, a public copy) with a checklist, a way back and the person's yes. Use in a plainflow project when the person asks to publish, launch or put it on the internet.
---

# Publish online

Publishing is a stop point: other people will see the result, and some steps are hard to take back.

## Steps

1. Load the `plainflow-basics` skill. Read the plan and `STATUS.md`.
2. Choose the place. Recommend the simplest free option that fits the kind of project, and explain it in two sentences: what it costs (and its free limits) and who will be able to see the project's files.
   - A website: GitHub Pages, Netlify or Vercel. On a free GitHub account, GitHub Pages works only when the project's files are public; Netlify and Vercel can publish from a private online copy.
   - A game or app people download: a version page on the online copy with the prepared file attached (a release), or a store made for it, such as itch.io for games. App stores for phones need the person's own paid account.
   - Something people copy and use, such as code, a tool or instructions for AI: make the online copy public.
   The place sets the proof in step 5: the live address, the download, or the public copy.
3. Run the checklist and report each item as done or missing:
   - `fresh-eyes-review` ran on all the work being published (a review of one part alone doesn't count) and no problem that blocks use is open;
   - all automatic tests pass;
   - no secrets or personal data in the files, in any save, or in the names and emails on the saves (`plainflow-basics`, REFERENCE.md, "Searching for secrets");
   - the learnings (`.trail/learnings/`) and the code map (`plainflow/MAP.md`) go out with the files: read every learning and the map's `what:` lines for secrets, personal data, private remarks about people, and the author names (they are the names on the saves). Take out what is found by editing that learning's file (the one time a saved learning is edited), or, with the person's yes, keep the folder out of what is published;
   - no placeholder left in what will be published (each one listed under `Open problems`);
   - it works at phone size, if people will use phones;
   - the last good save is named, as the way back.

   When the publish would open the saves to everyone (a public online copy) and personal data turned up in the saves, offer the ways out, with your recommendation:
   - publish a new online copy that holds one clean save of the current files, and keep the private copy with its full history (recommended: nothing is lost). Never send the full history to the new copy: each later publish puts one new clean save of the current files there. Record the new copy on the `Live address` line;
   - publish without opening the files, where the kind of project allows it (Netlify or Vercel from the private copy);
   - rewrite the history to remove the data, only after explaining what changes for every copy of the project and getting the person's yes (`plainflow-basics`, Saves).
4. Stop point. Tell the person what will happen, the address where it will appear, who can see it, what it costs, and how to take it down. Wait for their yes. Creating accounts, accepting terms and making files public are the person's steps: prepare everything and guide them.
5. Publish. Then use it the way a stranger would, from a place that never had the project: open the live address, download and open the file, or download a copy of the public online copy and follow its front page. Run `check-it-works` on that, with a screenshot or the output.
6. Mark the version: save (`chore: publica a versão 1`), add a version tag (`v1`, `v2`...), and send both the save and the tag to the online copy (the private one, when there are two).
7. Give the person the address and the way back in two lines. Write the live address in `STATUS.md`, next step `write-the-docs`.

## Done when

What was published opened for a stranger and passed its check, and the person has the address and knows how to go back.
