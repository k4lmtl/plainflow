---
name: check-it-works
description: Plainflow stage 7 - proves a part works by using it as the person would, with screenshots, against the golden example. Use in a plainflow project after building or fixing anything and before saying it is done or fixed.
---

# Check it works

This is quality rule 2, proof before "done". The person can't read code, but they can trust a screenshot of their own app doing the right thing.

## Steps

1. Load the `plainflow-basics` skill. Read the part's proof and checklist, and the golden example.
2. Start the project the way the person will (the command in `STATUS.md`, or opening the page). A project with no screen is used the way it will be used, and its output is the screenshot.
3. Use it as a person would: click, type, go through the part's whole flow. Include the golden example, and one or two odd cases (empty, very long, wrong input, a number with a comma). If the plan mentions phones, check at phone size too. For a tiny change, checking the changed thing is enough.
4. Take screenshots at the key moments and look at them yourself before showing anything.
5. Send the person one message with the screenshots and, next to each one, its line: "Expected: ... / Appeared: ...". A screenshot without that line is not a proof yet.
6. Any difference means the part isn't done. Go back to `build-one-part`, fix, and check again.

## Without screenshots

Send the person three to five numbered steps to try, with what they should see after each. Ask for a screenshot or a short description, and wait. Their answer is the proof.

## Excuses that don't count as proof

| Excuse | Reality |
|---|---|
| "The automatic tests pass" | Tests check what someone thought of. The screen shows what the person gets. |
| "It built without errors" | Preparing the files says nothing about whether the right thing happens. |
| "It's a tiny change" | Tiny changes break pages too. Proof takes a minute. |
| "I checked it in my head" | Only what appeared on screen counts. |

## Done when

Every item on the part's checklist has a screenshot (or the person's answer) showing the expected result, and the person has seen them. Proofs of parts built one after another can reach the person together, at the end of the run or at the next stop point, but each part is still checked and saved before the next starts; until then, none of those parts is called done to the person.
