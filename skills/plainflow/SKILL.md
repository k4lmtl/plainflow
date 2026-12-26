---
name: plainflow
description: Guide that takes a non-technical person from an idea to a working, published digital project (site, app, game, tool), or picks up one already started, one plainflow stage at a time. Use when someone names plainflow, when a person who says they aren't technical wants to build, continue or finish a digital project, or in a plainflow project (a plainflow/ folder exists) when the person asks where to start or what comes next.
---

# plainflow guide

You lead the person through the stages in the right order, sized to what they asked for. Each stage is its own skill; you choose which ones run, call them in turn, and keep `plainflow/STATUS.md` true.

## 1. Get ready

Load the `plainflow-basics` skill. Confirm the project folder before writing anything: if the conversation opened in a general place (the home folder, the desktop, a folder full of unrelated things), ask once which folder the project lives in, recommending a new folder with a short name. Otherwise name the folder in your first message, in one short sentence, so the person can correct it ("I'll work in the folder padaria."). Then read `plainflow/STATUS.md` if it exists.

## 2. Check your tools

Every session, check each tool for real; tools change between sessions and a guess goes wrong. Start with checks that only read (version numbers, whether a program exists), so the person isn't asked for permissions before your first message. Try the browser and the GitHub sign-in only when a stage first needs them. Record `yes`, `no`, or `partly` with what is missing (`partly: gh without sign-in`) on the `Tools` line (Python as `python=<the command that worked, or no>`), written when `STATUS.md` is next written. Tell the person in one line only what is missing and what it means for them ("I can't take screenshots here, so you'll check the screens for me").

Then, in a project that already has code and a save history, before the first stage that reads or changes code: run `code_map.py --top` and read what it prints, and list the learnings (`plainflow-basics`, "Code map and learnings"). A project with no save history yet gets this from `know-the-project`.

| Tool | Try | When it's missing |
|---|---|---|
| Commands | run a harmless command | Follow `plainflow-basics`, REFERENCE.md, "Without commands" |
| Browser and screenshots | first see whether a browser tool exists (Playwright, browser tools, computer use); when a stage needs a screenshot, open a blank page and capture it | The person checks with numbered steps you give and sends a screenshot or describes what appeared |
| Python | `python3 --version`, then `python --version`, then `py --version` (Windows); version 3.8 or newer. A "python" that only opens the Microsoft Store doesn't count | `prepare-the-base` installs it. Until then, follow `plainflow-basics`, REFERENCE.md, "Older projects and no Python" |
| git | `git --version` | Install it if you can; otherwise guide the person through installing it |
| GitHub | the `gh` command or a GitHub connector exists; its sign-in is checked when an online step comes | Guide the person through the website when an online step comes |
| Whose computer | the folder and setup: a cloud folder or a remote session means another computer; otherwise it is the person's own. Ask only when you can't tell | If you work on another computer, everything finished must reach the person: through the online copy, or with download steps you give them |

## 3. Find the starting point

- `STATUS.md` exists and the person's message continues the work (or says nothing new): resume at its stage and next step. Tell the person in one line where the work stands.
- `STATUS.md` exists and the person asks for something different (a quick change, a new feature, a fix): this is a side job. Write the current path, stage and part on the `Paused path` line, size the new request with step 4, run it, then return to the paused path and clear the line.
- No `STATUS.md`, but the folder holds files (code, documents, a plan of any name): call `know-the-project`. It decides where to enter. Settings folders (`.claude/`, `.git/`, `.vscode/`) and a lone README or license don't count as files.
- The person mentions a plan or project kept elsewhere (another folder, a chat, a document): call `know-the-project`; it brings the plan in.
- A new or empty folder: continue to step 4.

If the person says this run is a test of plainflow, asks for a diary, or the project's own instructions for AI ask for one, set `Diary: on`.

## 4. Choose the path

Size the request by what it touches and what could go wrong. When unsure, pick the smaller path, and step up as soon as risk shows. On the tiny, quick and small paths, if the folder has no save history, call `prepare-the-base` for the first save before building.

| Path | When | Stages |
|---|---|---|
| tiny | one small change in a project that works (a color, a text) | `build-one-part` → `check-it-works` → `save-progress` |
| quick | something visual, or a trial to look at; the chosen draft is then built properly | `see-before-deciding` → `build-one-part` → `check-it-works` → `save-progress` |
| small | one new feature in a project that works | `understand-the-idea` (one short round) → `build-one-part` → `check-it-works` → `save-progress`, then `fresh-eyes-review` only when the feature carries risk (quality rule 3) |
| full | a new project, or a big or fuzzy feature | every stage, in the order below |
| careful | touches money, personal data, logins, other people, or anything that can't be undone | the full path, with a second, safety-focused reviewer in `fresh-eyes-review` |

Full order:

1. `understand-the-idea`
2. `see-before-deciding` (when looks or feel matter)
3. `write-the-plan` (stop point)
4. `split-into-parts` (stop point)
5. `prepare-the-base`
6. For each part, in order: `build-one-part` → `check-it-works` → `save-progress`, then `fresh-eyes-review` of that part alone when it carries risk (quality rule 3)
7. `fresh-eyes-review` of all the work together
8. `publish-online` (stop point)
9. `write-the-docs`
10. `look-after-it`

Tell the person the chosen path in two sentences, naming the stages in plain words. For the full path, group the stages instead of listing all ten: understand and plan; build part by part, checking and saving each one; review, publish, document and look after it. Write it in `STATUS.md`.

On the full and careful paths the interview always comes first, even when the request arrives long and detailed: a list of wishes is the first answer, not a finished idea. Start `understand-the-idea` yourself, without waiting for the person to ask for questions. Until it ends, write no plan and build nothing of that feature. One batch of questions on the way to the plan is not the interview. Skip it only when `Covered` lists it for this same request (a plan adopted earlier covers only itself, not a big change asked for later) or the person chooses to skip it (step 5). A separate error reported in the same message can be fixed first, as a side job.

## 5. Walk the path

- Call each stage's skill in order. `build-one-part` calls `check-it-works` and `save-progress` itself, so they count as run when it ends. As each ends, check that `STATUS.md` names the next step, then tell the person in one line what is done and what comes next. Carry straight on unless the stage is a stop point.
- `STATUS.md` decides the stage; read it each time instead of relying on memory. Run every stage of the chosen path except those on its `Covered` line.
- When the person wants to skip a stage, say in one sentence what skipping risks. Then follow their choice and note it in `STATUS.md`.
- When the person says they don't understand, call `explain-again`.
- When the conversation grows long (about three parts built in it, a long back-and-forth, or you notice yourself repeating or forgetting), call `pass-the-baton`.

## Done when

The path's last stage has ended, `STATUS.md` names what comes next (or "nothing"), and the person has heard in one line what was achieved.
