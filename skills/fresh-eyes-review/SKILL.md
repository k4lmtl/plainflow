---
name: fresh-eyes-review
description: Plainflow stage 9 - a helper who didn't build the work tries to break it and lists problems; the chosen ones are then fixed, each with an alarm. Use in a plainflow project before publishing, after risky work, or when the person asks for a review.
---

# Fresh-eyes review

This is quality rule 3: whoever built it doesn't check it. It runs before publishing and after risky work (`plainflow-basics`, rule 3 says what counts), not after every small change. The builder knows the path they took and stops seeing around it. A fresh helper sees only what is there.

## Steps

1. Load the `plainflow-basics` skill. Gather what the reviewer needs: where the plan is, the golden example, the command that starts the project, and the scope. After one risky part or side job, the scope is only its part file and the saves that built it. Before publishing, it is everything since the last publishing (the first time, the whole project), parts already reviewed included.
2. Start the reviewer with a clean context:
   - with a subagent tool (Agent, Task), run it there;
   - otherwise, write the request below into a file and give the person one line to paste into a new conversation, then ask them to bring the answer back.
   Before publishing on the careful path, run two reviewers side by side: one against the plan, one for safety.
3. The request, filled in:

```
You did not build this project. Trust neither the code nor any claim that it works.
Plan: <path>. Golden example: <example>. Start it with: <command>.
Scope: <the whole project | everything since the last publishing | only this part: its file and saves, and what they may have broken>.
Use the app as a person would and try to break it: empty fields, zero, very long text,
numbers with commas, repeated names, amounts that don't divide evenly, actions in an odd
order, phone size, reloading the page.
Compare it with the plan: what is missing, what is extra, what is wrong.
Check safety: secrets or personal data inside files or saves (`plainflow-basics`, REFERENCE.md, "Searching for secrets"), anything exposed online.
Return a numbered list. For each problem: steps to make it happen, expected, got, and
how serious (blocks use / annoying / cosmetic). Fix nothing.
```

4. Tell the person the problems in plain words, grouped by how serious they are, with your recommendation of which to fix now.
5. For each problem chosen: fix it, add its alarm (quality rule 4, proven by breaking it on purpose), run `check-it-works`, and save (`fix: ...`).
6. When a fixed problem blocked use or carries risk, have a fresh reviewer check only those fixes. Smaller fixes rest on their alarm and the proof from `check-it-works`.

## Done when

No problem that blocks use remains open, and the person knows which smaller ones are left for later (written on the `Open problems` line of `STATUS.md`). If this review ended a side job and `Paused path` holds a path, set `Next step` back to it and clear that line. If it covered one planned part, point `STATUS.md` at the next part (`Stage: build-one-part`) and carry on there.
