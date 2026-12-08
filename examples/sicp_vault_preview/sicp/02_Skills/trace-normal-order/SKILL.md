---
name: trace-normal-order
description: Trace how normal-order is defined and applied across separate source passages.
---
## R — Source Evidence
> This alternative “fully expand and then reduce” evaluation method is known as normal-order evaluation , in contrast to the “evaluate the arguments and then apply” method that the interpreter actually uses, which is called applicative-order evaluation .
> — `book://sicp/ch1/sec1.1.5/p96`

> Lisp uses applicative-order evaluation, partly because of the additional efficiency obtained from avoiding multiple evaluations of expressions such as those illustrated with (+ 5 1) and (* 5 2) above and, more significantly, because normal-order evaluation becomes much more complicated to deal with when we leave the realm of procedures that can be modeled by substitution.
> — `book://sicp/ch1/sec1.1.5/p97`
## I — Mechanism

Compare the exact source explanation of normal-order with its use in a second passage. Keep the author's stated rule separate from what the later example demonstrates, then limit the conclusion to the evidence shared by both passages.

## A1 — Author's Application

The text develops normal-order through explanation and examples; use those passages as paired evidence.

## A2 — Activation Triggers

- A question asks how normal-order works
- A later example uses normal-order and needs its explanation

## E — Executable Steps & Done Criteria

1. Find a passage that names or defines normal-order.
2. Record its source URI and exact sentence.
3. Find a distinct passage that applies normal-order.
4. Compare the two passages and state only the supported mechanism.

Done when: each step's output can be checked against the stated source evidence.

## B — Boundaries & Blind Spots

- Do not generalize beyond the cited passages.
- Do not substitute external definitions for the author's wording.
