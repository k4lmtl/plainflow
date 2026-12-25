# The whole example, step by step

[← Back to the start](../../README.md) · [Português](../pt-BR/example.md)

This example was made for this page on December 25, 2026. Claude followed the plainflow skills in a new folder, and the person's answers were written for the example. The screens, the files and the tests are real, and they are all in [examples/conta-da-viagem](../../examples/conta-da-viagem). The project's own files are in Portuguese, the language of the request, and the messages below are shortened and translated.

## 1. The request

> I want a site to split trip costs with my friends. One of them only speaks English. Use plainflow.

It is a new project, so plainflow takes the whole way: understand and plan; build part by part, checking and saving each one; then review and publish.

## 2. The questions

Each question comes with a suggested answer, and "yes" accepts it.

> ❓ **Q1 - Who it's for:** Who will use it, and where?
>
> ➡ Friends, on their phones, at the end of the trip.
>
> ❓ **Q2 - How it splits:** Does everyone pay the same share?
>
> ➡ Yes, equal shares. Different shares stay for later.
>
> ❓ **Q3 - Example of the right result:** Ana paid 300, Beto paid 120, Caio paid nothing. Caio sends Ana 140 and Beto sends Ana 20. Is this right?
>
> ➡ Yes.

The last one is the **golden example**: a case with a known result. Everything built later is checked against it.

## 3. Two drafts to choose from

<img src="../img/en/drafts.png" width="620" alt="Draft A shows a table with what each person paid, their share and the balance. Draft B, highlighted, shows two cards: Caio sends Ana 140, Beto sends Ana 20">

The person chose B. The choice and the reason were written down, so no later conversation undoes it by accident: the table showed the numbers but didn't say who does what.

## 4. The plan and the parts

The plan fits on [one page](../../examples/conta-da-viagem/plainflow/PLAN.md). Then came the parts, to approve before building:

```
1. Who pays whom (opus medium)
   The heart of the site.
   Proof: the golden example, on a phone
2. Copy the summary (opus low)
   New, but simple.
   Proof: the copied text
```

The words in parentheses are the [suggested model and effort](rules.md#which-model-for-each-part).

## 5. Part 1, with its proof

<img src="../img/en/proof-1.png" width="330" alt="Phone screen of the finished site. Ana paid 300, Beto 120, Caio 0. Below, the cards say Caio sends Ana 140 and Beto sends Ana 20">

| Expected | Appeared |
| :- | :- |
| Caio sends Ana 140 | Caio sends Ana 140 |
| Beto sends Ana 20 | Beto sends Ana 20 |

It also tried odd cases: a very long name, an empty name, an amount with a comma, and 100 split by 3, which has to add up to the last cent.

> Saved: shows who pays whom. You can ask me to go back to this point at any time.

## 6. Part 2, with its proof

<img src="../img/en/proof-2.png" width="330" alt="The same screen after pressing the copy button, which now says Copied">

The text that was copied, ready to paste in the group:

```text
Caio sends Ana: 140
Beto sends Ana: 20
```

> Saved: copies the summary to send to the group.

## 7. Where it stopped

The example ends here, with the site working and every step saved. The next stages would be the review by a fresh helper and publishing, which waits for the person's yes. They were not run in this example.

To try the site, [download the repository](install.md#by-hand-from-the-zip) and open `examples/conta-da-viagem/index.html`. It opens in Portuguese or English, following your browser.
