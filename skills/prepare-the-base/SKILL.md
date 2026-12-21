---
name: prepare-the-base
description: Plainflow stage 5 - sets up the folder, the tools, the first save and, if wanted, a private online copy on GitHub. Use in a plainflow project before building starts, or when it has no saves (git) yet.
---

# Prepare the base

After this stage every change can be saved and undone, secrets stay out of the saves, and one command starts the project.

## Steps

1. Load the `plainflow-basics` skill. Read `STATUS.md`, including `Tools`, `Folder` and `Next step`. Skip any step below that is already done.
   - Called for the first save only (by `know-the-project`, or by a short path in a folder with no saves): do steps 3 and 4, then step 8 with `Online copy: not offered yet`, and return. The other steps run when the path reaches this stage; step 5 counts as done only when `Online copy` holds an address or "none, the person chose so".
2. Tools: list what the plan needs (git, Python 3.8 or newer for the code map and the learnings check, and anything the chosen toolkit needs). Check each one. Install what you can. Python on Windows: the installer from python.org with "Add python.exe to PATH" ticked, or `winget install Python.Python.3.13`; then open a new terminal before checking again. For the rest, guide the person one step at a time, saying what they should see, and check again afterwards.
3. Save identity: set, for this project only, the name the person wants shown on their saves and an email that is not their personal one. Ask once for the name. Until they have a GitHub account, use a stand-in that reaches no one (`<name>@users.noreply.invalid`); once the account exists, switch to GitHub's private no-reply address for the saves that follow. Tell the person that every new download of the project, on any computer, needs this identity set again before its first save there.
4. Saves:
   - Start the save history (`git init`) if there is none.
   - Add a `.gitignore` that keeps secrets (`.env`, key files), generated clutter and `plainflow/BATON.md` out of the saves.
   - Search the files for secrets (keys, tokens, passwords, files named like `credentials` or `secret`; `plainflow-basics`, REFERENCE.md, "Searching for secrets"). Add any you find to `.gitignore` and tell the person in plain words.
   - Look for files over 50 MB (pictures, sounds, videos, prepared builds; common in games). GitHub refuses files over 100 MB. List them for the person and agree, before any send, to keep them out of the saves or to store them with Git LFS (large-file storage).
   - Make the first save: `chore: começa o projeto` for a new project, `chore: guarda o projeto como estava` for an existing one, keeping it exactly as found. Explain in one sentence what a save is.
5. Online copy (recommended): explain in two sentences what it is (a copy of the saves on GitHub, safe if the computer breaks, and the usual way to publish for free). The person creates the GitHub account themselves, with your guidance. Create the project as **private**, connect it and send the first save. Then switch the save identity to the account's private no-reply address for every save after this one.
6. Starting point, when the project will have a screen and has no code yet: make the smallest version that runs with one command and shows something on screen. Show it with a screenshot (the first proof) and save it. A project that already has code keeps it untouched here. A project with no screen (documents, instructions for an AI) sets `Start` to how it is used instead.
7. Decisions and code map: add these lines to the project's instructions for AI (`CLAUDE.md`, created if missing; keep what is there), so any conversation finds the decisions, with or without plainflow. If the AI keeps a memory between conversations outside the project (a Claude Code Project, for one), add only the pointer line there (`plainflow-basics`, "One home for each thing"). Once the project has code, build the code map (`plainflow-basics`, "Code map and learnings"). Save both (`chore: guarda as decisões e o mapa do código`).

```
## Decisions and code map
- Decisions live in `.trail/learnings/` (Decided / Tried and ruled out / Watch out). Before changing a file, read the learnings whose `touches:` list it. Never go against one marked `kind: guardrail` without asking the person.
- `plainflow/MAP.md` maps the code: what each file defines, uses and is used by. Start with its top part (everything before `## Files`) to find where things are.
- Where the work stands: `plainflow/STATUS.md`. These files are the only copy; memory outside the project holds at most a line pointing here.
```
8. Write `STATUS.md`: tools, online copy, the `Start` command. If `Next step` names the stage that called this one, keep it; otherwise set it to the next stage of the path (usually `build-one-part`).

## Done when

The first save exists, `STATUS.md` records the online copy (or "none, the person chose so") and the start command, and, once the project has code, one command starts it and shows it on screen.
