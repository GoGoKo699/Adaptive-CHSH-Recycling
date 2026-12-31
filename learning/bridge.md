# From Schmidt coefficients to a surviving Bell pair

The educational source is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/),
Cambridge University Press, 2018. Section numbers and page numbers below follow the
author's [standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

## Where to start

- [§6.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) (p. 324) introduces local
  operations and classical communication. Here messages are restricted to the intervals
  between tests.
- [§6.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) (p. 339) treats transformations
  of pure entanglement. Its majorization condition is used after the answers.
- [§6.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) (p. 371) gives the setting
  of nonclassical correlations for separated laboratories.

## From the textbook to the experiment

The pair in a complete branch has at most two nonzero Schmidt coefficients. For amplitudes
proportional to $`1,t`$, concurrence is $`2t/(1+t^2)`$. A local filter changes the determinant
of the coefficient matrix, while normalization divides by the probability of that branch.
The [construction](../science/filters.md) bounds this ratio even when both outcomes
are rare. It then uses deterministic local conversion once classical messages are permitted
again.

## Worked example

Suppose the secret test occurs uniformly in one of three rounds. If the first round
was a win, its likelihood under the special law divided by the ordinary law is $`r=(1+1/\sqrt2)/(2\cdot 3/4)`$.
Each of the two future dates still has likelihood ratio one. Therefore the second round
is special with probability $`1/(2+r)`$ given that public history. A laboratory that
already knows the secret date instead assigns probability zero or one. This is exactly
where the [two guarantees](../science/histories.md) separate.

[Learning map](README.md) · [Full argument](../science/histories.md) · [Earlier work](../references/README.md)
