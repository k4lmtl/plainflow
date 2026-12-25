# Installation in detail

[← Back to the start](../../README.md) · [Português](../pt-BR/install.md)

The short way is on the [home page](../../README.md#install). This page covers the other ways, updating, removing and what to do when something goes wrong.

> [!IMPORTANT]
> Use only one way. If you copied the skills by hand before and now install the plugin, you end up with two of each. Delete the old copies first: the folders with plainflow's skills inside `.claude/skills`, in your user folder. You can ask Claude Code: *"Delete the plainflow skills from my personal skills folder, and nothing else."*

## In Claude Code, in two commands

The one-line install needs Claude Code 2.1.275 or newer. In an older one, use these, one at a time:

```text
/plugin marketplace add k4lmtl/plainflow
```

```text
/plugin install plainflow@plainflow
```

If it asks where to install, choose the option for you, in every project.

## From the terminal

The same, without opening a conversation:

```bash
claude plugin install plainflow --marketplace k4lmtl/plainflow
```

## By hand, from the ZIP

This way needs no git, and it also works in the Claude desktop app, in the **Code** tab.

1. On the repository page, choose **Code > Download ZIP** and unzip it.
2. Open Claude Code in the unzipped folder and ask: *"Install the skills in the skills folder as my personal skills, replacing any older plainflow skills."*

Or copy them yourself. Open a terminal in the unzipped folder (on macOS, right-click the folder in Finder and choose **New Terminal at Folder**; on Windows, open the folder in File Explorer, type `powershell` in the address bar and press Enter) and run:

macOS or Linux:

```bash
mkdir -p ~/.claude/skills && cp -R skills/* ~/.claude/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force $HOME\.claude\skills
Copy-Item -Recurse -Force skills\* $HOME\.claude\skills\
```

Copy the whole set: the stages rely on each other and on `plainflow-basics`.

## On claude.ai

On the [Plugins](https://claude.ai/customize/plugins) page, use **Add > Add marketplace** and type `k4lmtl/plainflow`, or **Add > Upload plugin** with the ZIP from the repository page, without unzipping it. The marketplace way has been tried once, on the web. The ZIP upload hasn't been tried yet.

## Checking that it worked

Open a new conversation in Claude Code and type `/plainflow`. The list shows the 17 skills. Then, in a new, empty folder, ask for something and add "Use plainflow". The first reply names the folder and brings numbered questions, each with a suggested answer.

## Updating

- **Plugin in Claude Code,** in the terminal, and then open a new conversation:

```bash
claude plugin marketplace update plainflow
claude plugin update plainflow@plainflow
```

- **claude.ai:** update the marketplace you added, `k4lmtl/plainflow`, with **Check for updates**. That option belongs to the marketplace, not to the plugin. Then open a new conversation. To skip this step in the future, you can turn on **Sync automatically** for the marketplace.
- **By hand:** repeat the copy. A skill that a new version renamed or removed stays behind until you delete its folder.

## Removing

- **Plugin in Claude Code:** `claude plugin uninstall plainflow@plainflow`, in the terminal.
- **claude.ai:** open the plugin on the Plugins page and choose **Remove**.
- **By hand:** delete plainflow's folders from `.claude/skills`, in your user folder.

Your projects are not touched.

## When something goes wrong

| What you see | What to do |
| :- | :- |
| Claude Code can't download the repository | Check that git is installed and that the name is `k4lmtl/plainflow`. If it still fails, use the ZIP. |
| `/plainflow` shows nothing | Open a new conversation, or type `/reload-plugins`. |
| claude.ai still has the old version after you remove the plugin and add it again | claude.ai keeps its own copy of the marketplace. Update the marketplace, as explained in [Updating](#updating). |
| Each skill appears twice | You have the plugin and the copies made by hand. Delete one of them, as explained at the top. |
| The AI doesn't follow the stages | Say it in the request: "Use plainflow". |
| It resumes plainflow's own project | You opened Claude Code in a copy of this repository. Start your project in a new, empty folder. |
