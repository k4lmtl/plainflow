# plainflow basics: read only when needed

Each section is read at the moment `SKILL.md` ("Read only when needed") names. Everything in `SKILL.md` still applies.

## STATUS.md template

```
# Status
Updated: <date and time>
Folder: <project folder>
Path: <tiny | quick | small | full | careful>
Stage: <plainflow skill name>
Covered: <stages an adopted plan or earlier work already covers, or none>
Current part: <parts/NN-name.md or none>
Paused path: <path, stage and part to return to after a side job, or none>
Tools: commands=<yes/no/partly> browser=<yes/no/partly> screenshots=<yes/no/partly> git=<yes/no/partly> python=<python3/python/py/no> github=<yes/no/partly> computer=<own/another> (after partly, say what is missing)
Start: <the one command or action that starts the project, or none yet>
Plan: <path>
Online copy: <address or none>
Live address: <address or none>
Diary: <on/off>
Later: <ideas parked for a future version>
Open problems: <known problems left for later>
Next step: <one sentence>
```

## Saving a learning

Write it in the person's language, short, with no secrets or personal data. Run from the project folder:

`learnings.py save --title "<what it is about>" --touches <files the decision is about>`

with the text on standard input under the headings `## Decided`, `## Tried and ruled out` (when there is something) and `## Watch out` (when there is something). A touch can name a folder (`levels/`) or one name in a file (`player.gd#jump`). On Windows, standard input can garble accents: write the text to a temporary file outside the project, pass `--body-file "<that file>"`, then delete it.

- **Always follow**: add `--always-follow` only when the person says the rule must never be broken ("never", "always", "under no circumstances").
- Never edit a saved learning (except to take out private data before publishing). When a decision changes, save a new one with `--replaces <old id>`; the old one stops being shown.

## Memory outside the project

- Something about the person rather than the project (how they like to be talked to) can stay in that memory.
- Found a decision in that memory that no learning holds: save it as a learning. Then, with the person's yes, take it out of the memory; the pointer line stays.

## Searching for secrets

Look in the files (the learnings in `.trail/learnings/` and `plainflow/MAP.md` included), in every save (`git log -p`), and in the name and email written on each save (`git log --format='%an <%ae>'`). A personal email on a save counts as personal data. Found in the files: keep it out of the saves (`.gitignore`) and tell the person in plain words. Found in a save, an online copy or the chat: `.gitignore` doesn't fix that; follow "Secrets" in `SKILL.md` (replace it where it was issued).

## Older projects and no Python

**Older projects** with `plainflow/DECISIONS.md`: turn each of its entries into a learning (keep its date in the text), then delete `DECISIONS.md` in the same save.

**Without Python** (it can't be installed): skip the map and note it under `Open problems`. Keep learnings by hand in the same format, one file per learning in `.trail/learnings/` named `<date>-<few-words>.md`, and before each save read the ones whose `touches:` list a changed file.

## Without commands

When you can't run commands (`Tools` says `commands=no`, or `partly` for the commands that fail), give the person one command at a time, ready to paste, with what they should see, and ask them to paste back what appeared. Save once per part instead of more often. For alarms and automatic tests, give the one command that runs them and read the result they paste back. If even that isn't possible, say plainly that alarms are skipped for now and note it under `Open problems`.

## Test diary

The diary is on when the person says this run is a test of plainflow, asks for a diary, or the project's own instructions for AI ask for one; set `Diary: on` then. When `STATUS.md` says `Diary: on`, add one entry to `plainflow/DIARY.md` as each stage ends: date, stage, what you asked the person, where you got stuck, where the person had to help, saves made.
