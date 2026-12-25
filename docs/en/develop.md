# Working on plainflow itself

[← Back to the start](../../README.md) · [Português](../pt-BR/develop.md)

## How the repository is organized

| Folder | What it holds |
| :- | :- |
| `skills/` | the 17 skills, one folder each, with a `SKILL.md` |
| `skills/plainflow-basics/` | the shared rules, the dictionary and the two programs |
| `.claude-plugin/` | what lets Claude install the set as a plugin |
| `docs/` | these pages, in English and Portuguese, and their images |
| `examples/` | the project built for the [example](example.md) |
| `tools/`, `tests/` | the checks |

## Before you send a change

```bash
python3 tools/check_skills.py
python3 -m unittest discover -s tests
claude plugin validate .
```

On Windows, use `python` instead of `python3`.

- `check_skills.py` checks every skill against the format rules: name, description, length, links, mentions of other skills, and the model table. It also guards the instructions that fixed an error found in real use.
- The tests cover the code map, the decisions, the model advice and these pages (links, images and the match between the two languages).

## Conventions

- Skills are written in English. The AI always talks to the person in their language.
- The pages exist in English and Portuguese. Change both together.
- Save notes follow `type: description`, with the description in your language.
- Anything the pages say plainflow does must be in a skill. Anything they say was tested must have been tested.
