---
name: write-the-plan
description: Plainflow stage 3 - turns the agreed idea into a short written plan (description) with the golden example and what is in and out, then stops for approval. Use in a plainflow project once the idea is understood and no plan is written yet.
---

# Write the plan

The plan records what was agreed. Later it is the ruler for building, checking and reviewing, so it must say what the person wants in their words.

## Steps

1. Load the `plainflow-basics` skill. Read `GLOSSARY.md`, `STATUS.md` and the `## Draft` section of `PLAN.md`. No golden example confirmed by the person there for this request means the interview hasn't happened (an earlier plan's example doesn't count): call `understand-the-idea` and come back after it, unless `Covered` lists it for this same request or the person chose to skip it.
2. Build the plan from what is already known. Ask only about a real gap, in one round.
3. Choose the tools: plain, free, well known and friendly to beginners. A simple web page beats an app with a server whenever it does the job. Give each choice one line of why.
4. Write the plan in the person's language, using glossary words; the draft section's content moves into it. A first plan goes in `plainflow/PLAN.md`. When `PLAN.md` already holds a plan (a new feature in a built project), keep it: write the new plan to `plainflow/plans/NN-short-name.md`, numbered after the last one there, and add a line to `PLAN.md` that links it.

```
# <Project name>: plan
Updated: <date>

## What we're making
<two or three sentences>

## For whom, and why
<who, and the problem it solves>

## Golden example
<the confirmed example, with its expected result>

## What people can do
1. As <who>, I can <do something>, so that <benefit>.
<a complete list: every moment from the interview>

## How it will be built
<kind of project, where it runs, main pieces, tools and why; no file paths or code>

## How we'll check
<the proof for each main moment: which screen, which result>

## Left for later
<what is out of this version>

## Risks
<what could go wrong, and what we do about it>
```

5. Stop point: give the person a summary in ten lines at most and the file's location. Ask for approval. Change and ask again until they say yes.
6. Write `STATUS.md`: plan location (the new file, for a feature), next step `split-into-parts`. Save (`docs: escreve o plano`).

## Done when

The person said yes to this version of the plan, and it is saved.
