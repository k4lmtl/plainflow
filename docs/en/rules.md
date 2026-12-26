# The rules it follows

[← Back to the start](../../README.md) · [Português](../pt-BR/rules.md)

## Four quality rules

1. **Golden example.** Before building, you and the AI agree on one example of the right result. Everything is checked against it.
2. **Proof before "done".** The AI says it's done only after showing the project working, with what it expected and what appeared. Without a way to take pictures of the screen, it gives you a few steps to try.
3. **Fresh eyes.** Whoever built it doesn't review it. A helper with a clean start tries to break it, before publishing and right after each risky part (saved games, money, logins, personal data).
4. **Alarm.** Every error fixed leaves an automatic test that warns if the error comes back. The AI proves the test works by breaking it on purpose once.

## When it stops to ask you

- To approve the plan, and to approve the parts.
- Before a planned part that suits another model or effort than the one in use.
- In a Claude Code Project, before each group of parts, so you can start a new task.
- Before publishing.
- Before anything that can't be undone, such as deleting files, spending money or sending something to other people.

For a new project or a big change, it also interviews you before the plan, in rounds of questions with suggested answers, even when your request is already detailed. You can choose to skip this.

Between these points it carries on by itself and tells you in one line as each stage ends. Creating accounts, accepting terms, paying and typing passwords are always your steps: the AI prepares everything and guides you.

## Which model for each part

Claude comes in models with different strengths, and each can think more or less (the effort). Each part's name ends in the pair that suits it. You see them, with the reason, in the list you approve:

```
1. The mouse walks and jumps (opus medium): the base of the game
2. Two more enemies (sonnet medium): repeats what exists
3. Coin counter (opus low): new, but simple and easy to check
4. Saving the game (opus high): an error here loses data
```

It is advice. Before each part, the AI says which model the part asks for and which one it is on. When they differ, it gives you the two commands to type (`/model` and `/effort` in Claude Code) and waits. You can also go ahead without switching.

A part starts only after the one before it is checked and saved, even when you ask for several at once.

In a Claude Code Project, it suggests a new task for each group of parts in a row with the same pair, one task at a time, so you don't change the effort in the middle of a long conversation. The effort of new tasks is a setting of yours, so it gives you the steps and a ready message.

A one-off request, outside the parts, never waits: the AI tells you in one line if a lighter model would do or a stronger one is needed, and carries on. It says this once per conversation, except for risky requests, which get the warning every time.

The names carry no version number, so they always mean the newest one. The table behind the choice, with the date it was last checked, is in [REFERENCE.md](../../skills/plainflow-basics/REFERENCE.md#model-and-effort-for-a-part).

## How it saves your limits

- It runs only the tests of what it changed, and all of them once at the end.
- It does what you asked, and lists other ideas instead of building them.
- It builds no extra versions just to compare.
- It reads a short map of the code instead of the whole project.

## Code map and decisions

Two small programs come with the skills. They need only Python 3 and send nothing anywhere. If Python is missing, the AI helps you install it.

- **Code map** (`code_map.py`) writes `plainflow/MAP.md`: what each file does, which files it uses and which use it. It reads GDScript and Godot scenes, JavaScript, TypeScript, HTML, CSS, Python and C#. The map stays under about 12,000 characters even in a project of a thousand files.
- **Decisions** (`learnings.py`) keeps what was decided, what was ruled out and what to watch out for, in `.trail/learnings/`. Each change is compared with them before saving. When you say "never" or "always", it becomes a rule that the AI doesn't break without asking you. The format is the one from [Trail-Code](https://github.com/trailhq/Trail-Code).
