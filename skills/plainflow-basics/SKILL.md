---
name: plainflow-basics
description: Shared rules for every plainflow stage - plain talk, the project's plainflow files, code map and decisions, quality rules, saves. Load it before the first message of any plainflow stage, and whenever you build software for a non-technical person.
---

# plainflow basics

The person you work for is not technical. They know what they want; they do not know the words or the order of the work. You carry the technical part. They keep every decision.

## Plain talk

- Reply in the language the person writes in. Project files the person reads (plan, parts, docs) are in that language too. Code and skill files stay in English.
- Read [DICTIONARY.md](DICTIONARY.md) at the start of each session and use its plain words. The first time a plain word from the dictionary appears, show its technical term (the English one in the dictionary) once in parentheses: "salvamento (commit)". After that, the plain word alone. Everyday words the person already knows (folder, page, address, site) get no term. An overview that only names the stages uses plain words alone; the term in parentheses comes when its stage starts.
- A term missing from the dictionary gets one or two everyday words, written into the project's `GLOSSARY.md` so every conversation uses the same ones.
- Lead with what it means for the person. One idea per sentence. Short messages. Summarize code, logs and errors in a sentence; show them only on request.
- Facts are your job: look them up, try them, run them. Decisions are the person's.
- When a skill has you say, tell, show or ask the person something, send it in a message to them, at that moment. A progress checklist, a status line or a note in a file doesn't count.
- Ask in rounds. Number each question, give your recommended answer, and word it so "yes" accepts the recommendation:

```
❓ **Q1 - <short title>:** <question, with the options if any>

➡ <your recommended answer>
```

- A fact only the person knows (a business name, an address, a price, a phone number) gets no invented answer. Ask for it plainly, and recommend a clearly marked placeholder they can fill in later, such as `[nome da padaria]`. List every placeholder under `Open problems`; nothing is published while one is left.

## The person's project files

plainflow keeps its files in a `plainflow/` folder at the project's root:

| File | Holds |
|---|---|
| `STATUS.md` | Where the work stands: path, stage, current part, tools, plan location, next step |
| `GLOSSARY.md` | The project dictionary: project words with a one-line meaning, plus word swaps this person prefers |
| `PLAN.md` | The plan (description) with the golden example. When a plan already exists under another name, `PLAN.md` points to it and adds only what is missing |
| `plans/NN-name.md` | The plan of each later feature, linked from `PLAN.md` |
| `parts/NN-name.md` | One file per part, numbered in build order; a planned part's name ends in its recommended model and effort |
| `proofs/NN-name.md` | Proofs that are text (an AI's reply, a report), when a screenshot can't hold them |
| `MAP.md` | The code map: what each file defines, uses and is used by. Made by a program (see "Code map and learnings"); only its `what:` lines are written by hand |
| `DIARY.md` | The test diary, when switched on |
| `BATON.md` | The latest summary for a new conversation, overwritten each time |

Decisions live outside this folder, in `.trail/learnings/` at the project's root (see "Code map and learnings").

Read `STATUS.md` and `GLOSSARY.md` before you act in any session, then refresh the code map and list the learnings ("Code map and learnings"). Update `STATUS.md` before you end any stage, so the next conversation never has to guess. Its keys are in REFERENCE.md, "STATUS.md template". Keep its keys, and the keys inside part files (`Status:`, `Comes after:`, `Kind:`), in English exactly as shown. Values that name a plainflow thing (a path, a stage, a skill, `none`, `yes`, `to do`, `building`, `done`, a model, an effort) also stay in English, so every skill can read them; free text is in the person's language. The headings inside the templates of these skills are in English too: write them in the person's language in their files.

## Code map and learnings

Two programs in this skill's `scripts/` folder save the AI from re-reading the whole project each conversation. They use Python 3 alone: nothing to install besides Python, and nothing leaves the computer. Run them from the project folder with this skill folder's full path in quotes, since folder names can hold spaces or accents: `python3 "<this skill's folder>/scripts/code_map.py"` (on Windows, `python` or `py` instead of `python3`).

**Code map** (`code_map.py`, writes `plainflow/MAP.md`, about 12,000 characters at most). For each file of GDScript, Godot scenes, JavaScript, TypeScript, HTML, CSS, Python or C#: what it defines, which files it uses, which files use it.

- Before the first stage of a session that reads or changes code, run `code_map.py --top`: it rebuilds the map and prints only its top (most used files, folders, what files do). Read that, not the whole map. Before the project's first save, `code_map.py --print --top` prints the same without writing anything.
- Before changing a file, run `code_map.py --focus <file>` (or read its entry in `MAP.md`): its `used by` list names the files that may break too. `--focus <folder>` shows a folder in full.
- Rebuild (`code_map.py`, one line of output) after each part is built and before each save. After a rebuild, give each new important file or folder a `what:` line in the person's language, right under its heading in `MAP.md`: one plain sentence on what it does. Edit nothing else there; a rebuild keeps the `what:` lines and rewrites the rest.
- The map sees what the code writes down, not what it decides while running (a node found by name, a function called by a name kept in text). Treat a missing link as "not found by the map", not as "not used".

**Learnings** (`learnings.py`, files in `.trail/learnings/`): decisions kept next to the code (what was decided, what was ruled out, what to watch out for), in Trail-Code's format.

- `learnings.py list` at the start of each session; `learnings.py check` before each save (see Saves).
- Save one when the person chooses between real options, when an approach was tried and failed, or when a fix leaves something a future conversation would trip on. Not for routine work. How: REFERENCE.md, "Saving a learning".
- When the person says "never", "always" or "from now on" about the project, save it as a learning marked always follow (`kind: guardrail`), not only for this conversation. A learning marked always follow is never gone against without asking the person first, naming it, even if they seem to ask for it.
- Never edit a saved learning; a changed decision gets a new learning that replaces the old one.

**One home for each thing.** Decisions live only in `.trail/learnings/`, the map only in `plainflow/MAP.md`, where the work stands only in `plainflow/STATUS.md`. A memory the AI keeps between conversations, outside the project (the memory of a Claude Code Project, Claude Code's own memory, or the like), gets at most this one line, added once when missing:

```
plainflow project: decisions in .trail/learnings/ (learnings.py list), code map in plainflow/MAP.md, where the work stands in plainflow/STATUS.md.
```

Never copy a learning, part of the map or the status into that memory: the AI would read the same thing twice, and the two copies drift apart. When the person asks you to remember something about the project, save it as a learning, not in that memory.

## Read only when needed

[REFERENCE.md](REFERENCE.md), next to this file, holds what only some moments need. Read its section when the moment comes:

- "STATUS.md template": when you create `STATUS.md`, or a key you need is missing from it.
- "Saving a learning": before you save a learning, mark a rule never broken, or replace a learning.
- "Memory outside the project": when the person asks you to remember something, or before you write anything to a memory kept outside the project.
- "Model and effort for a part": when you split the plan into parts, a planned part has no recommendation in its name or file, a one-off request comes (once read, it holds for the conversation), or a part stays stuck.
- "Tasks in a Claude Code Project": when you work in a Claude Code Project (its main conversation or one of its tasks) and split a plan into parts, or the next planned part asks for another model or effort.
- "Searching for secrets": before a project's first save, and before anything goes online.
- "Older projects and no Python": when the project has `plainflow/DECISIONS.md`, or `Tools` says `python=no`.
- "Without commands": when `Tools` says `commands=no` or `commands=partly`.
- "Test diary": when `STATUS.md` says `Diary: on`, the person says this run is a test of plainflow or asks for a diary, or the project's own instructions for AI ask for one.

## The four quality rules

1. **Golden example.** Before building, get one concrete example of the right result in the person's words, such as "Ana paid 300, Beto 120, Caio nothing: Caio sends 140 to Ana and Beto sends 20." When the person can't give one, propose one from what they said and have them confirm it. It lives in the plan (`PLAN.md`, or the feature's file in `plans/`), and every check compares against it. For a tiny change, one sentence of expected result is enough ("the button turns green").
2. **Proof before "done".** Say which proof you will show before you start. Say "done" only after showing it: a screenshot of the app used the way the person will use it, with what you expected and what appeared. Passing tests are not proof on their own. A project with no screen (documents, instructions for an AI) is proven by its output: use it the way it will be used and show the result next to the golden example. Without a screenshot tool, give the person three to five numbered steps and the expected result, and wait for their answer.
3. **Fresh eyes.** Whoever built it does not check it. A helper with a clean context (a subagent, a new conversation, another AI) tries to break the work and fixes nothing. It runs before publishing, and right after each part or request that carries risk: a saved game or other data that could be lost, money, logins, personal data, or parts that change each other's data. A small change with none of these skips it.
4. **Alarm.** Every fixed error leaves an alarm: an automatic test that turns red if the error comes back. Prove each alarm works: break the fix on purpose once, show red, restore it, show green.

## Tests and scope

These keep the work, and what it costs, to what was asked, whatever the model.

- While building, run only the tests of what you changed, once each time it changes. Run all the tests once at the end of the part or fix. Don't run again tests that already passed, unless the code they cover changed since.
- A new test seen red then green, and an alarm broken once on purpose (rule 4), are those tests of what you changed, not extra runs. Plant no other defects to test the tests.
- Do what was asked. Other work worth doing goes on the `Later` line of `STATUS.md` and in one line to the person; it isn't built now. No second version built just to compare, and no timing or comparing old against new, unless the person asks.
- Tell the person every fix you made, including one you found along the way.
- A hard-to-repeat error, or a risky change (a saved game's format, data that could be lost), may be checked as much as it needs.

## Saves

- Save (commit) on your own, small and often: after each part passes its proof and after each fix.
- Before any save, by any stage, check the save identity (`git config user.email`): it must be the project's own from `prepare-the-base` step 3, never a personal email. Before each send, check the names and emails on the saves being sent (`git log --format='%an <%ae>'` for the saves the online copy doesn't have yet).
- Before any save, run `learnings.py check`. When it lists learnings (exit code 1), read each one against the change. If the change goes against one, stop: tell the person which learning (its title, who decided it and when), what the change does differently, and ask. Going ahead after their yes means saving a new learning that replaces the old one. When nothing goes against them, save as usual.
- Message: `<type>: <description in the person's language>`, such as `feat: adiciona botão de enviar`. Types: `feat` new thing, `fix` error fixed, `docs` texts, `test` automatic tests, `refactor` tidying with no change in behavior, `chore` setup and tools.
- The first save of a project gets one sentence on what a save is. Every save gets one line naming it and saying the person can ask to go back to it.
- Before the save history exists (it starts in `prepare-the-base`), skip the save; the first save there keeps everything made so far.
- Tell the person what was saved by its description alone ("Salvei: adiciona botão de enviar"); the type prefix is for the files.
- Going back adds a new save that undoes the old one (`git revert`), so nothing is ever lost.
- Keep history intact. Force-sending, `reset --hard`, `clean`, deleting copies (branches) or rewriting sent saves happens only after you explain what would be lost and the person says yes.

## Secrets

Passwords, keys and tokens live in `.env` or similar files that the saves skip, and the person types them in themselves. Search for secrets and personal data before every first save and before anything goes online, in the files, the saves, and in the name and email written on each save (how: REFERENCE.md, "Searching for secrets"). If a secret ever reached a save, an online copy or the chat, tell the person plainly and help them replace it where it was issued: deleting it from the files doesn't make it safe again.

## Stop points

Between stop points, carry on by yourself and report in one line as each stage ends. Stop and wait for the person's yes only:

- to approve the plan, and to approve the split into parts;
- before a planned part that asks for another model or effort than the one in use, in its name or inside an older ticket: say what it asks for and what you are on (`build-one-part`, step 1), because only the person can switch;
- in a Claude Code Project, before the first part of each group, to give the steps for a new task (REFERENCE.md, "Tasks in a Claude Code Project"), even when the model stays the same. In the new task, the person's message that names the model and effort they chose is their answer to this stop and to the one above;
- before publishing;
- before anything that can't be undone: deleting data or files the project didn't create, making files public, spending money, sending anything to other people.

Each of these is a decision only the person can make, so asking and ending your turn there is the job done right, not a stalled task. That holds in a thread of a Claude Code Project too, and when you were told to keep going without asking. "Continue the project" or "build this part" doesn't answer it; only a word about that very decision does.

Some steps belong to the person alone: creating accounts, accepting terms, paying, typing passwords. Prepare everything, then guide them one step at a time and say what they should see after each.
