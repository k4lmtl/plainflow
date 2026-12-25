# Every stage, and what it creates

[← Back to the start](../../README.md) · [Português](../pt-BR/stages.md)

You don't call these by name. The guide, `plainflow`, picks the ones your request needs and runs them in order.

## How much work each request takes

| Path | When | What runs |
| :- | :- | :- |
| tiny | one small change in a project that works | build, check, save |
| quick | something visual, or a trial to look at | drafts, build, check, save |
| small | one new feature in a project that works | one short round of questions, build, check, save; a review when there is risk |
| full | a new project, or a big or fuzzy feature | every stage below |
| careful | money, personal data, logins, other people, or anything that can't be undone | every stage, with a second reviewer who looks only at safety |

In doubt, it starts with the smaller path and steps up when a risk shows.

## The stages

| Stage | Skill | What happens |
| :- | :- | :- |
| Start | `plainflow` | Checks which tools the AI has, sizes the work and leads the stages |
| Existing project | `know-the-project` | Reads what is there and continues from the right stage |
| 1 | `understand-the-idea` | Questions in rounds, each with a suggested answer; a dictionary of your project's words; an example of the right result |
| 2 | `see-before-deciding` | Two or three quick drafts to choose by looking (optional) |
| 3 | `write-the-plan` | A short plan, approved by you |
| 4 | `split-into-parts` | Small parts that each work on their own, approved by you |
| 5 | `prepare-the-base` | The folder, the tools, the first save and, if you want it, a private online copy |
| 6 | `build-one-part` | One part at a time |
| 7 | `check-it-works` | Proof with a picture of the screen: what was expected, what appeared |
| 8 | `save-progress` | Small saves, and how to go back to any of them |
| 9 | `fresh-eyes-review` | A helper who didn't build it tries to break it |
| 10 | `publish-online` | Online, only after your yes |
| 11 | `write-the-docs` | The project's front page and the important decisions |
| 12 | `look-after-it` | Fixes errors for good and learns from each session |
| Any time | `pass-the-baton` | A summary to continue in a new conversation |
| Any time | `explain-again` | The same thing, simpler |
| Always | `plainflow-basics` | The [rules](rules.md) every stage follows, and the plain-words dictionary |

## What it creates in your project

Everything stays in your project's folder.

| File | What it holds |
| :- | :- |
| `plainflow/STATUS.md` | where the work stands and what comes next |
| `plainflow/PLAN.md` | the plan, with the example of the right result |
| `plainflow/GLOSSARY.md` | the words of your project |
| `plainflow/parts/` | one file per part, with its proof |
| `plainflow/MAP.md` | a map of the code, so the AI doesn't reread everything |
| `.trail/learnings/` | the decisions, and why each one was made |

You don't need to open them, but you can: they are written in your language. See the ones from [the example](../../examples/conta-da-viagem/plainflow).
