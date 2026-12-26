---
name: understand-the-idea
description: Plainflow stage 1 - interviews the person in rounds with suggested answers until the idea is clear; saves the project dictionary and a golden example. Use in a plainflow project (a plainflow/ folder exists) when a new idea or feature has no written plan yet, even if the request is already long and detailed.
---

# Understand the idea

Reach a shared understanding before anything is built. Picture the idea as a tree of decisions: each answer opens the questions that hang off it.

## Steps

1. Load the `plainflow-basics` skill. Read `plainflow/GLOSSARY.md` and `plainflow/STATUS.md` if they exist. If `STATUS.md` has no `Folder`, use the folder the guide named; confirm it with the person only when no guide ran. Then create `plainflow/` there.
2. A detailed request already answers some questions: write those answers down, don't ask them again, and ask about what they leave open, what they change in what exists, and what bothers the person today. Tell the person how many rounds you expect and what each is about.
   Ask in rounds, aiming for three; go further only while a big decision is still open, and tell the person why. A round holds the questions the person can answer now, without waiting on another open answer: at most five, easiest first, each numbered and with your recommended answer. Wait for the answers, then work out the next round. Cover, as the tree needs:
   - who it is for, and the problem it solves for them;
   - the main moments: what someone does with it, start to finish;
   - where it lives: phone, computer, a web address, printed;
   - what must be in the first version, and what can wait;
   - look and feel, with examples they like;
   - limits: money, deadline, accounts they already have.
3. Look up facts yourself (what tools exist, what something costs, what their folder holds). Put only decisions to the person.
4. Keep the words straight. When the person names a project thing, check `GLOSSARY.md`. A new word goes in at once with a one-line meaning. A fuzzy word, or two words for one thing, gets one question; pick one word and list the others as words to avoid.
5. Get the golden example. Ask for one concrete case with the result they expect. When they can't give one, propose one built from their answers and ask "is this right?". For work without numbers (a game, a site), the golden example is a short scene: "I open it on my phone, I see X, I tap Y, Z happens."
6. Write as you go: each confirmed answer and the golden example go straight into a `## Draft` section of `plainflow/PLAN.md`, so nothing lives only in the chat.
7. On the small path, one short round plus the golden example is enough; they stay in the draft section as the plan for this feature.

## Done when

The tree has no open question, the golden example is confirmed, and `GLOSSARY.md` holds every project word. Sum up the shared understanding in eight lines at most and ask the person to confirm it. Then write `STATUS.md` with the next step: on the small path `build-one-part`; otherwise `see-before-deciding` when looks matter, or `write-the-plan`.

On the small path, done means one round answered, the golden example confirmed and both in the draft section.
