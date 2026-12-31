# How long can one pair keep passing a Bell test?

Alice and Bob start with one maximally entangled qubit pair and otherwise local apparatus.
Shared classical randomness is free. Each round supplies fresh independent uniform bits
$`x,y`$. Each laboratory returns a fresh sign. Communication is allowed between rounds
only, including before the first questions. There are no replacement quantum resources,
no discarded trials and no communication during a round. We allow arbitrary local instruments,
ancillary systems and classical feedback.

For a history $`h`$ before the next questions define

```math
S(h)=\sum_{x,y=0}^1(-1)^{xy}\mathbb E[AB\mid x,y,h].
```

Require $`S(h)\ge2+\epsilon`$ in every round and at every positive-probability history
of the specified kind. For continuous records impose the bound almost surely. This is
a guarantee on the conditional distribution. A single observed win cannot certify it.

* **Public history** includes all earlier questions and answers. Internal random seeds
  and preparation records stay hidden.
* **Complete history** includes all earlier classical records in both laboratories,
  shared random choices and the local instrument branches, including any preliminary classical
  choice of the next strategy. Condition before the fresh questions. Extra local quantum
  systems may be kept coherently. Discarded local environments can instead be retained
  locally, so conditional states can be taken pure on two larger laboratories. There is
  no unrecorded shared random seed in a complete history.

As $`\epsilon\downarrow0`$ the largest admissible lengths satisfy

```math
\begin{aligned}
K_{\rm public}&=\Theta(1/\epsilon),\\
K_{\rm complete}&=\Theta(\log(1/\epsilon)).
\end{aligned}
```

The history distinction matters because the public requirement can be met by spending
the pair only once on each run. The [complete-history construction](filters.md) actually
reuses it after each pair of answers.

## A public record that cannot reveal the scheduled test

Choose one secret round uniformly out of $`K`$. Use optimal CHSH measurements on the
untouched pair in that round, giving $`S=2\sqrt2`$. In all other rounds use fresh shared
randomness to choose a uniformly random deterministic strategy that loses on exactly
one question pair. Each question pair then wins with probability $`3/4`$, and both output
pairs of a given parity are equally likely by a common sign flip. This full-support
local law has score two.

For each past history divide its likelihood under each possible scheduled time by the
likelihood under the all-local law. For future or current scheduled times the ratio
is one. For a past scheduled time it is the likelihood ratio of a single trial. Each
local answer pair has probability at least $`1/8`$, so the ratio is at most eight. Thus
at every public history the conditional probability of the current round being special
is at least $`1/(8K)`$. Its score is at least $`2+(2\sqrt2-2)/(8K)`$. No round is removed
from the score.

## An entanglement budget

We include the [one-pair determinant argument](../references/related-work.md) to specify
which records enter the converse. Conditional on a complete history the pure state has
Schmidt rank at most two. Write $`C=2|\det M|`$ for its concurrence, using the normalized
coefficient matrix $`M`$ on its two local supports, padded if necessary. Local branch
maps can have larger outputs. On a two-dimensional input their determinant magnitude
means the square root of the determinant of their Gram matrix.

For a question the binary observable is $`bI+s\,u\cdot\sigma`$ with $`s\ge0`$ and $`|b|+s\le1`$.
In the score alone it is a mixture of a projective observable of weight $`s`$ and deterministic
answers. Expanding the four settings independently, any term with a deterministic setting
is local in this two-setting test, since that party's two observables can be measured
jointly. On the sharp term the CHSH score is at most $`2\sqrt{1+C^2}`$. Indeed the correlation
matrix in Schmidt coordinates has singular values $`1,C,C`$. Decomposing the sum and
difference of Bob's unit vectors along orthogonal axes and applying Cauchy–Schwarz yields
that bound. With $`a=s_{A0}s_{A1}`$ and $`b'=s_{B0}s_{B1}`$,

```math
\begin{aligned}
S(h)-2&\le ab'\big(2\sqrt{1+C^2}-2\big)\\
&\le ab'(2\sqrt2-2)C .
\end{aligned}
```

Use the physical instrument for the remaining entanglement. A branch of probability
$`q`$ and local maps $`A,B`$ leaves concurrence $`C|\det A||\det B|/q`$, by matrix multiplication
on its support. For a fixed setting the sum of magnitudes of the local determinants
is bounded by

```math
R=\sqrt{\det E_+}+\sqrt{\det E_-}\le\sqrt{1-s^2}.
```

Here $`E_\pm`$ are the binary effects. Refinement can only lower this sum by superadditivity
of the square root of the determinant on positive two-by-two matrices, obtained by diagonalizing
one relative to the other and applying the arithmetic-geometric mean inequality. The
last inequality follows by concavity of $`\sqrt{z^2-s^2}`$ at $`z=1\pm b`$. Between-round
local operations similarly cannot increase mean concurrence. Averaging the independent
questions and using concavity once more gives

```math
\begin{aligned}
\mathbb E[C_{\rm next}\mid h]
&\le C\sqrt{(1-a)(1-b')}\\
&\le C(1-ab').
\end{aligned}
```

It follows by averaging the score bound and telescoping over complete histories that
the sum of unconditional excesses is at most $`2\sqrt2-2`$. The public requirement implies
the same per-round lower bound unconditionally, proving $`K_{\rm public}\le(2\sqrt2-2)/\epsilon`$.

## A stricter cost when every complete branch must continue

If one side has $`s_0+s_1\le1`$, both settings can be implemented by one parent. Randomly
choose which sharp measurement to carry out with probabilities $`s_0,s_1`$ and with
the residual probability do nothing. For a setting not measured output a biased classical
sign with mean $`b_x/(1-s_x)`$ when the denominator is positive. This is valid by positivity.
Joint measurability rules out any CHSH excess. Thus on **each side** a violating history
has a setting of strength greater than $`1/2`$.

For the joint occurrence of these two settings the mean next concurrence is at most
$`3C/4`$. Even averaging all four question pairs gives at most $`(15/16)C`$, because
the other three cannot increase the mean. At every complete history in the last round
the score bound requires $`\epsilon\le 2\sqrt{1+C^2}-2\le C^2`$. Taking expectations
gives $`\sqrt\epsilon\le(15/16)^{K-1}`$. This proves the logarithmic upper bound. Conditioning
only on public histories would fail to guarantee a violation on the actual complete
branches.

[Matching filters](filters.md) · [Finite checks](../verification/check.py)
