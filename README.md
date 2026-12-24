# plainflow

*[Leia em português](README.pt-BR.md)*

plainflow is a set of AI skills that walks a non-technical person from an idea to a working, published digital project: a site, an app, a game, a tool. It can also pick up a project that someone already started.

You talk to the AI in your own language and in plain words. The AI does the technical work, checks it with screenshots before calling anything "done", saves your progress so any step can be undone, and stops to ask you only at the moments that matter.

## How it works

The **plainflow** guide skill leads the way. It looks at what you asked for, chooses how many stages it needs (a color change takes three; a new app takes them all), and runs them in order:

| Stage | Skill | What happens |
|---|---|---|
| Start | `plainflow` | The guide: checks the AI's tools, sizes the work, leads the stages |
| Existing project | `know-the-project` | Reads what is there and continues from the right stage |
| 1 | `understand-the-idea` | Questions in rounds, each with a suggested answer; a project dictionary; an example of the right result |
| 2 | `see-before-deciding` | Two or three quick drafts to choose by looking (optional) |
| 3 | `write-the-plan` | A short written plan, approved by you |
| 4 | `split-into-parts` | Small parts that each work on their own, approved by you, each with a recommended model and effort in its name |
| 5 | `prepare-the-base` | Folder, tools, first save, private online copy |
| 6 | `build-one-part` | One part at a time |
| 7 | `check-it-works` | Proof with screenshots: what was expected, what appeared |
| 8 | `save-progress` | Small saves, and how to go back to any of them |
| 9 | `fresh-eyes-review` | A helper who didn't build it tries to break it |
| 10 | `publish-online` | Online, only after your yes |
| 11 | `write-the-docs` | The project's front page and the important decisions |
| 12 | `look-after-it` | Fixing errors for good, and learning from each session |
| Support | `pass-the-baton` | A summary to continue in a new conversation |
| Support | `explain-again` | The same thing, simpler |
| Shared | `plainflow-basics` | Rules every stage follows, and the plain-words dictionary |

### Four quality rules

1. **Golden example.** Before building, you and the AI agree on one example of the right result. Everything is checked against it.
2. **Proof before "done".** The AI says it's done only after showing a screenshot of the app working, with what it expected and what appeared.
3. **Fresh eyes.** Whoever built it doesn't review it. A helper with a clean start tries to break it, before publishing and right after each risky part (saved games, money, logins, personal data), not after every small change.
4. **Alarm.** Every error fixed leaves an automatic test that warns if the error ever comes back, proven by breaking it on purpose.

To keep each task cheap with any Claude model, the AI runs only the tests of what it changed, and all of them once at the end; does what you asked and lists other ideas instead of building them; and builds no extra versions just to compare.

### Code map and decisions

Two small programs come with the skills, in `skills/plainflow-basics/scripts/`. They need only Python 3 and send nothing anywhere.

- `code_map.py` writes `plainflow/MAP.md`: for each file, what it defines, which files it uses and which use it. The AI reads it at the start of each conversation instead of re-reading the whole project. It reads GDScript and Godot scenes, JavaScript, TypeScript, HTML, CSS, Python and C#. The map stays under about 12,000 characters (roughly 3,000 tokens) even in projects of a thousand files; the rest is one command away (`--focus`).
- `learnings.py` keeps decisions in `.trail/learnings/` (what was decided, what was ruled out, what to watch out for), in the same format as [Trail-Code](https://github.com/trailhq/Trail-Code), and checks each change against them before saving. A decision marked "always follow" is never broken without asking you. These files are the only copy: if you use a Claude Code Project or another memory kept between conversations, it gets just one line pointing to them.

### Which model for each part

Each part's name ends in the model and effort that suit it. You see them, with the reason for each, in the list you approve:

```
1. The mouse walks and jumps (opus medium): the base of the game
2. Two more enemies (sonnet medium): repeats what exists
3. Coin counter (opus low): new, but simple and easy to check
4. Saving the game (opus high): an error here loses data
```

It is advice. Before each part, the AI says which model the part asks for and which one it is on. When they differ, it gives you the two commands to type (`/model` and `/effort` in Claude Code) and waits; you can also go ahead without switching. On a one-off request outside the parts, it doesn't wait: if a lighter model or effort would do, or the request needs a stronger one, it tells you in one line and carries on. It says this once per conversation, except for risky requests, which get the warning every time. Tickets you wrote before plainflow keep their files: a model written inside them counts too. The names carry no version number, so they keep pointing to the newest one. The table behind the choice, with the date it was last checked, is in `skills/plainflow-basics/REFERENCE.md`.

### When the AI stops to ask you

To approve the plan, to approve the parts, when a part suits another model or effort, before publishing, and before anything that can't be undone. Creating accounts, accepting terms, paying and typing passwords are always your steps; the AI prepares everything and guides you.

## Install

plainflow follows the open [Agent Skills](https://agentskills.io) format (`SKILL.md` files) and was built for [Claude Code](https://claude.com/claude-code) first. Install the whole set: the stages rely on each other and on `plainflow-basics`.

Before you start, install Claude Code and sign in to it, following the steps on its page. To open Claude Code in a folder, open a terminal there (see "By hand" below) and type `claude`.

1. Get the files: on the project's GitHub page, choose **Code → Download ZIP** and unzip it (or download a copy with `git clone`).
2. The easiest way: open Claude Code in the unzipped folder and ask *"Install the skills in the skills folder as my personal skills, replacing any older plainflow skills."*
3. Start your own project in a new, empty folder, not in the downloaded one. A copy made with `git clone` holds plainflow's own work files (`plainflow/`), so asking for plainflow there would carry on plainflow's own project.

By hand: open a terminal in the unzipped folder (on macOS, right-click the folder in Finder and choose **New Terminal at Folder**; on Windows, open the folder in File Explorer, type `powershell` in the address bar and press Enter). Then copy every folder inside `skills/` into your personal skills folder:

- macOS or Linux: `mkdir -p ~/.claude/skills && cp -R skills/* ~/.claude/skills/`
- Windows (PowerShell): `New-Item -ItemType Directory -Force $HOME\.claude\skills; Copy-Item -Recurse -Force skills\* $HOME\.claude\skills\`

When you update, the copy replaces the skills with the same names; a skill that a new version renamed or removed stays behind until you delete its folder.

Then open Claude Code in your project's folder and say what you want to make, for example: *"I want to make a site for my bakery. Use plainflow."*

## For contributors

- Skills are written in English; the AI always talks to the person in their language.
- `python3 tools/check_skills.py` (or `python` on Windows) checks every skill against the format rules (name, description, length, links, mentions of other skills and scripts, the model and effort table).
- `python3 -m unittest discover -s tests` runs the tests of the code map and the learnings, on small projects in `tests/fixtures/` whose links are known, and of the model and effort check.
- Save notes follow `type: description`, with the description in the contributor's language.
- The `plainflow/` folder is plainflow's own project kept with plainflow: its status, plan and test diaries.

## Credits and license

MIT license, see [LICENSE](LICENSE). plainflow builds on the work of Matt Pocock, Addy Osmani, Lauren Tan and others; see [CREDITS.md](CREDITS.md).
