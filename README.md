<h1 align="center">plainflow</h1>

<p align="center">
  <strong>From an idea to a working site, app or game, by chatting with Claude.</strong><br>
  You say what you want in your own words. The AI asks, builds, shows you it working and saves every step.
</p>

<p align="center">
  <b>English</b> · <a href="README.pt-BR.md">Português</a>
</p>

<p align="center">
  <img src="docs/img/en/cover.gif" width="768" alt="Example in five steps: a person asks for a site to split trip costs, answers a question by accepting the suggestion, picks one of two drafts, sees the finished screen with the expected result, and answers 'not yet' when asked about publishing">
</p>

<p align="center">
  <sub>An example made for this page. The screens are real; the person's answers were written for it. <a href="docs/en/example.md">See the whole example</a>.</sub>
</p>

<p align="center">
  <a href="#what-you-can-ask">What you can ask</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#install">Install</a> ·
  <a href="#first-use">First use</a> ·
  <a href="#what-has-been-tested">What has been tested</a> ·
  <a href="#common-questions">Common questions</a>
</p>

plainflow is a set of 17 skills (instructions that Claude follows) for people who don't code. They make the AI work in small steps, in plain words and in your language, and stop to ask you only when a decision is yours.

## What you can ask

You don't need to learn the names of the skills. Say what you want, and plainflow chooses how much work it calls for.

| You want | What happens |
| :- | :- |
| **Something new:** a site, an app, a game, a tool | The whole way: questions, drafts, a plan, one part at a time, review and publishing |
| **To continue a project** you already started | It reads what exists, tells you where things stand and carries on from there |
| **One small change,** like a color or a text | Three steps: change it, show you, save it |
| **To fix something broken** | It makes the error happen again, fixes it and leaves a test that warns if it comes back |
| **To go back** to how it was before | It lists the earlier saves in plain words, and you pick one |

[See every stage and what it does](docs/en/stages.md).

## How it works

1. **It understands first.** You get a few questions at a time, each with a suggested answer, so "yes" is often enough.
2. **You see before deciding.** When looks matter, it makes two or three quick drafts for you to compare.
3. **It builds one small part at a time.** You approve the plan and the list of parts before anything is built.
4. **It proves each part works.** You get a picture of the screen, with what was expected and what appeared. Only then does it say "done".
5. **It saves as it goes.** You can go back to any save.

**You stay in charge.** The AI waits for your yes to approve the plan and the parts, before publishing, and before anything that can't be undone. It also waits when a part suits another Claude model, because only you can switch. Creating accounts, paying, accepting terms and typing passwords are always your steps. [The rules it follows](docs/en/rules.md).

## Install

> [!NOTE]
> This repository is still private. For now, these steps work only for GitHub accounts that have access to it.

**Before you start,** you need [Claude Code](https://claude.com/claude-code), signed in to your account, and [git](https://git-scm.com/downloads), which it uses to download plainflow.

Open Claude Code in the terminal and paste this line:

```text
/plugin install plainflow --marketplace k4lmtl/plainflow
```

To check, type `/plainflow`: the skills appear in the list.

<details>
<summary><strong>On claude.ai</strong></summary>
<br>

This saves plainflow to your account, so it also reaches Claude Code when you use the same account there.

1. Open the [Plugins](https://claude.ai/customize/plugins) page.
2. Choose **Add > Add marketplace**.
3. Type `k4lmtl/plainflow`. While the repository is private, Claude asks you to connect your GitHub account.
4. Pick **plainflow** from the list and add it.

These steps follow Claude's own instructions, but they haven't been tried with plainflow yet. To build a project, use Claude Code: it works directly in your project's folder.

</details>

<details>
<summary><strong>Without git, or in the desktop app</strong></summary>
<br>

1. On this page, open the green **Code** button, choose **Download ZIP** and unzip it.
2. Open Claude Code in the unzipped folder and ask: *"Install the skills in the skills folder as my personal skills, replacing any older plainflow skills."*

</details>

Already have an older plainflow, or want to update or remove it? See [Installation in detail](docs/en/install.md).

## First use

1. Create a new, empty folder for your project and open Claude Code in it.
2. Say what you want, and add "Use plainflow":

```text
I want to make a site for my bakery.
Use plainflow.
```

The first reply names the folder it will work in, tells you the path in two sentences and brings the first questions. Not sure about one? Accept the suggestion, or ask for a simpler explanation.

More requests to copy:

```text
I already started a game in this folder
and want to continue it. Use plainflow.
```

```text
Make the menu button bigger.
```

```text
I didn't understand.
Explain it more simply.
```

```text
Show me the earlier saves.
I want to go back to one of them.
```

> [!TIP]
> When a conversation gets long, the AI offers a summary and one line to paste into a new one. Accept it: a fresh conversation with a good summary works better than a very long one.

## What has been tested

plainflow is new. This table shows what has really been used so far.

| Part | Already used | Not yet |
| :- | :- | :- |
| Starting from an idea | the example on this page, from the first question to two finished parts, with the person's answers written for it | a new project by someone who doesn't code, from start to finish |
| Continuing a project | a real game, already under way, in Claude Code: building, proving and saving worked | other kinds of project |
| Waiting before a part that suits another model | seen working in that game, after a reminder | without a reminder, in a real project |
| Review by a fresh helper | on plainflow itself | on a site or an app |
| Publishing and what comes after | nothing yet | a real project going through these stages |
| Installing | in Claude Code, on Linux | the one-line install on Windows and macOS; claude.ai |

**What it doesn't do:** it doesn't replace a specialist where a mistake is serious, such as payments, health or other people's data. There it adds a second, safety-focused review, and you should still have someone qualified look.

## Common questions

<details>
<summary><strong>Do I need to know how to code?</strong></summary>
<br>

No. The AI does the technical part and summarizes it in plain words. Your part is to answer questions, choose, approve, and do the steps that only you can do, such as creating an account.

</details>

<details>
<summary><strong>How much does it cost?</strong></summary>
<br>

plainflow is free. It runs in Claude, so it uses your own Claude account and its limits. To spend less, it suggests a lighter model for simple parts and doesn't repeat tests that already passed.

</details>

<details>
<summary><strong>Does anything go online without me knowing?</strong></summary>
<br>

No. It suggests a private copy of your project on GitHub, as a backup, and you can say no. Publishing for other people always waits for your yes, after it tells you who will see it, what it costs and how to take it down.

</details>

<details>
<summary><strong>Which language does it speak?</strong></summary>
<br>

Yours. The skills are written in English, but the AI answers in the language you write in. The plain-words dictionary is ready in English and Portuguese; in other languages, the AI translates it.

</details>

<details>
<summary><strong>Where do my project's files go?</strong></summary>
<br>

In your project's folder. plainflow adds a folder called `plainflow/` with the plan, the parts and where the work stands, so any new conversation can carry on. [See what it creates](docs/en/stages.md#what-it-creates-in-your-project).

</details>

<details>
<summary><strong>Does it work in other AI tools?</strong></summary>
<br>

The skills use the open [Agent Skills](https://agentskills.io) format, which other tools also read. plainflow was made for Claude Code and has only been used in Claude.

</details>

## Going further

- [The whole example, step by step](docs/en/example.md)
- [Every stage, and what it creates in your project](docs/en/stages.md)
- [The rules it follows, and which model for each part](docs/en/rules.md)
- [Installation in detail](docs/en/install.md)
- [Working on plainflow itself](docs/en/develop.md)

## Credits and license

plainflow builds on ideas from Matt Pocock, Addy Osmani, Lauren Tan and others. [CREDITS.md](CREDITS.md) says what came from each one. It is under the [MIT license](LICENSE): you can use it, change it and share it, as long as copies keep the notice.
