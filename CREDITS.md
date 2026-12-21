# Credits

plainflow stands on other people's work. Its text was written for plainflow, but many of its ideas, and some structures, come from the projects below. Ideas have no owner; the licenses below cover the structures we adapted.

## Main sources

| Source | License | What plainflow took |
|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills), Matt Pocock | MIT | Interviewing in rounds with a recommended answer and a design tree (`grilling`); the project dictionary kept in the project (`grill-with-docs`, `domain-modeling`); writing the plan from the conversation (`to-spec`); complete parts that work end to end (`to-tickets`); throwaway drafts (`prototype`); passing the baton to a new conversation (`handoff`); re-explaining in Simplified Technical English (`wait-what`); reproducing an error before theorizing (`diagnosing-bugs`); looking back to improve the way of working (`retro`); a guide over the other skills (`ask-matt`); and the rules for writing skills (`writing-for-agents`) |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills), Addy Osmani | MIT | The full lifecycle from idea to launch (`using-agent-skills`); saves as small, frequent save points (`git-workflow-and-versioning`); tables of excuses for skipping a step; the checklist and the way back before publishing (`shipping-and-launch`); fresh-context doubt on decisions that matter (`doubt-driven-development`); documenting decisions with their reasons (`documentation-and-adrs`) |
| Lauren Tan, talk "All Code Is Slop (Except Mine)", and a Portuguese video based on it | - | The four quality rules: golden example, proof before "done", fresh eyes, alarm |
| Rob Shocks, video "Pocock vs Pstack vs Osmani" | - | Sizing the process to the risk of the request |
| [obra/superpowers](https://github.com/obra/superpowers), [garrytan/gstack](https://github.com/garrytan/gstack) | MIT | Checking in a real browser; saving at the end of each cycle |
| [trailhq/Trail-Code](https://github.com/trailhq/Trail-Code) | MIT | The learnings format (`.trail/learnings/`, one Markdown file per decision with Decided / Tried and ruled out / Watch out, `touches:` and the "always follow" mark), checking a change against the learnings before saving, and a code map that records who uses what. plainflow's `code_map.py` and `learnings.py` were written for plainflow, in Python, without Trail-Code's code |
| [claude-for-dummies](https://github.com/tombensim/claude-for-dummies) | not stated | Inspiration only: never skip a stage, never guess which stage you are in |
| [Anthropic skill best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) and [agentskills.io](https://agentskills.io) | - | The SKILL.md format and its limits |
| [Conventional Commits](https://www.conventionalcommits.org) | CC BY 3.0 | The `type: description` shape of save notes |

## License notices

### mattpocock/skills

```
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### addyosmani/agent-skills

```
MIT License

Copyright (c) 2025 Addy Osmani

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### trailhq/Trail-Code

```
MIT License

Copyright (c) 2026 Context Graph Engine contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
