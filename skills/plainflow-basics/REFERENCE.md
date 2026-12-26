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

## Model and effort for a part

The recommendation is advice, and the person does the switching. Write it the way Claude Code takes it: the model's short name (`sonnet`, `opus`), which always means the newest version, so never a version number, and the effort.

| Kind of part | Recommend |
|---|---|
| A small exact change: a text, a color, a number, a setting | `sonnet low` |
| More of what the project already has (another enemy, item or page like the existing ones), or mostly writing | `sonnet medium` |
| Something new that is well defined and easy to check (a coin counter, a pause button) | `opus low` |
| Everything else: the first part, anything new that isn't that simple, movement, animation, 3D, screens where looks matter | `opus medium` |
| Systems that change each other, data that could be lost (a saved game too), money, logins, personal data, an error nobody knows the cause of | `opus high` |

- The hardest thing in the part decides. In doubt, `opus medium`.
- Never `sonnet` above `medium`: `opus low` does better for about the same cost. `xhigh`, `max` and `fable` never go in a name; they are for after a failure.
- **Step up after a failure.** The AI skipped something (a file, a check): one effort higher (from `sonnet medium`, to `opus low`). It had everything it needed and still got it wrong: from `sonnet` or `opus low` to `opus medium`; from there to `high`, then `xhigh`. After that, split the part or change the approach. `fable` costs twice as much per token as `opus` and some plans charge it apart: say so, and leave the choice to the person.
- **Changing it before the part starts:** change the title, the file name and `Current part` in `STATUS.md` together.
- **Switching:** `/model opus`, then `/effort medium`, one at a time. The choice stays for later conversations. In a Claude Code Project, prefer a new task for each group of parts ("Tasks in a Claude Code Project"); to switch in the same task, use the model picker under its message box. A new model reads the whole conversation again, so switch between parts, never in the middle of one; in a long conversation, offer to do it in a new one (`pass-the-baton`) or to carry on without switching. Changing only the effort costs nothing extra.
- **One-off requests** (work outside the planned parts): no recommendation in the name, and no stop. When the table gives something lighter or stronger than what is in use, say so in one line, with the commands, before any code, and carry on.
  - Lighter: "Para pedidos pequenos como este, basta o Sonnet no esforço baixo: `/model sonnet`, depois `/effort low`. Vale a partir da sua próxima mensagem." In a long conversation (about three parts built in it), suggest only a lower effort.
  - Stronger: "Isto mexe no jogo salvo e pede o Opus no esforço alto. Vou seguir assim; para trocar antes, aperte Esc, digite `/model opus`, depois `/effort high`, e peça para continuar."
  - Say each kind once per conversation, but a request that carries risk (the table's last row) gets the stronger notice every time.
  - Can't tell the model or the effort in use: word it as an "if" ("se estiver acima do baixo").
- **Another AI tool:** use its own names for its lighter and its main model. When you don't know them, leave the recommendation out of the names.

Checked: 2026-12-22, with Opus 5.6 and Sonnet 5.6. Score and cost per task then (Artificial Analysis): `sonnet` low 46, $0.56; medium 49, $0.74; high 54, $1.42. `opus` low 59, $1.44; medium 59, $1.62; high 61, $2.20; xhigh 62, $3.48; max 65, $11.56. When you know of a newer version, or this date is more than three months old, check first if you can: the names and levels at https://code.claude.com/docs/en/model-config, the scores and costs at https://artificialanalysis.ai. If a row no longer holds, recommend by what you found and tell the person in one line. If you can't check, use the table.

## Tasks in a Claude Code Project

In a Claude Code Project, a main conversation starts tasks (threads), each a conversation of its own. There, don't build every part in one long task with the person changing the effort in the middle, and don't open a task for every part either: each new task has to read the project again.

- **One task per group.** A group is the parts next to each other, in the plan's order, with the same model and effort: parts 5 to 8 on `opus medium` are one group, part 9 on `opus high` is the next. Split a group longer than about four parts in two. The conversation that did the interview and the plan is already long, so the first group starts in a new task too.
- **One task at a time.** The parts build on each other, and two tasks in the same folder can overwrite each other's changes.
- **Before the change of task:** the last part is checked and saved, its own review is done when it carries risk (quality rule 3), and `STATUS.md` points at the next part. A task that runs in the cloud works in a copy of its own that starts from the online copy's main one, so the finished parts must be sent and combined into the main copy first. A task on the person's computer finds them in the folder, unless each task there gets its own copy (worktree): then combine them first too.
- **What the person does.** The main conversation can pick a task's model when asked, but the effort of new tasks is a setting of the Project that only the person changes. Give them these steps, filled in, and end your turn:
  1. In **Project settings > General > Threads**, choose the model and the effort of the next group.
  2. In the Project's main conversation, send one ready message. It says where the task runs, which parts, that they go one at a time from what is saved, and the pair they chose: "Comece uma tarefa nova no meu computador para as partes 5 a 8, uma por vez, com o plainflow, a partir do que está salvo. Já deixei o Opus no esforço médio. Pare quando a parte 8 terminar."
  3. Check that the new task's model picker shows that pair.
- **In the new task,** a message of the person that names the model and effort they chose answers the stop before the group's first part, whether it reached you directly or the main conversation passed on their words. Say the line of `build-one-part`, step 1, and carry on, even when you can't see the effort. The exception: you can see that the task runs on another model or effort than the one they named. Then the choice didn't take effect: say so and wait. When the group's last part is done, stop and give the steps for the next group.
- **Long conversations.** The change of task does the job of `pass-the-baton`: the next task reads the project's files. Inside a group, don't offer `pass-the-baton` because of the number of parts, only when you catch yourself repeating or forgetting.
- The person may prefer to stay in the same task and switch in its model picker, or not switch. Follow their choice, and don't offer the change of task again before the next group.
- When you can't tell whether this is a Project, treat it as an ordinary conversation.

Checked: 2026-12-26, at https://code.claude.com/docs/en/claude-projects. The names of the settings may change; if the person doesn't find one, look there.

## Searching for secrets

Look in the files (the learnings in `.trail/learnings/` and `plainflow/MAP.md` included), in every save (`git log -p`), and in the name and email written on each save (`git log --format='%an <%ae>'`). A personal email on a save counts as personal data. Found in the files: keep it out of the saves (`.gitignore`) and tell the person in plain words. Found in a save, an online copy or the chat: `.gitignore` doesn't fix that; follow "Secrets" in `SKILL.md` (replace it where it was issued).

## Older projects and no Python

**Older projects** with `plainflow/DECISIONS.md`: turn each of its entries into a learning (keep its date in the text), then delete `DECISIONS.md` in the same save.

**Without Python** (it can't be installed): skip the map and note it under `Open problems`. Keep learnings by hand in the same format, one file per learning in `.trail/learnings/` named `<date>-<few-words>.md`, and before each save read the ones whose `touches:` list a changed file.

## Without commands

When you can't run commands (`Tools` says `commands=no`, or `partly` for the commands that fail), give the person one command at a time, ready to paste, with what they should see, and ask them to paste back what appeared. Save once per part instead of more often. For alarms and automatic tests, give the one command that runs them and read the result they paste back. If even that isn't possible, say plainly that alarms are skipped for now and note it under `Open problems`.

## Test diary

The diary is on when the person says this run is a test of plainflow, asks for a diary, or the project's own instructions for AI ask for one; set `Diary: on` then. When `STATUS.md` says `Diary: on`, add one entry to `plainflow/DIARY.md` as each stage ends: date, stage, what you asked the person, where you got stuck, where the person had to help, saves made.
