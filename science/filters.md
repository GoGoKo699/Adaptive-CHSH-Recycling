# Weak tests that survive every answer

To meet the [complete-history requirement](histories.md), begin a round with the pure state

```math
|\psi_t\rangle=\frac{|00\rangle+t|11\rangle}{\sqrt{1+t^2}},
\qquad 0\lt t\le1/10.
```

The initial Bell pair can be converted deterministically to the case $`t=1/10`$ by local
operations and classical communication. In a round, label one answer rare and assign
it sign $`-1`$. Use the rare effects

```math
\begin{aligned}
E_x&=\eta |e_x\rangle\langle e_x|+\alpha t^2 I,\\
F_y&=\eta |f_y\rangle\langle f_y|+\alpha t^2 I
\end{aligned}
```

with $`\eta=9/10`$, $`\alpha=1/100`$, $`e_0=f_0=|1\rangle`$, and

```math
e_1=\frac{|1\rangle+\sqrt t|0\rangle}{\sqrt{1+t}},
\qquad
f_1=\frac{|1\rangle-\sqrt t|0\rangle}{\sqrt{1+t}} .
```

Use the positive square roots of the effects and their complements as the physical maps.
Both outcomes have full rank. The small isotropic term prevents a rare click from projecting
the state to a product.

## Score

Let $`p_{xy}`$ denote the joint rare probability, and $`a_0,b_0`$ the rare marginals
on question zero. Expanding the signs gives

```math
(S-2)/4=p_{00}+p_{01}+p_{10}-p_{11}-a_0-b_0 .
```

Before adding the isotropic terms and the factor $`\eta`$, the four joint projective
probabilities are $`t^2/(1+t^2)`$ times $`1,1/(1+t),1/(1+t),0`$ respectively. The zero
comes from exact amplitude cancellation. The projective marginals are $`t^2/(1+t^2)`$
for question zero and $`t/(1+t^2)`$ for question one. Therefore

```math
\begin{aligned}
\frac{S-2}{4t^2}&\ge
\frac{\eta^2}{1+t^2}\left(1+\frac2{1+t}\right)\\
&\quad -2\eta\alpha t-\alpha^2t^2-2(\eta+\alpha)\\
&\gt \frac14 .
\end{aligned}
```

The final bound follows by using $`t=1/10`$ on the right. Each complete pre-round history
consequently has excess at least $`t^2`$.

## Remaining entanglement

A rare map has determinant magnitude at least $`0.09t`$, and a common map has determinant
magnitude at least $`0.3`$, from the two eigenvalues of its effect. Every rare marginal
is at most $`t`$. Every double rare probability is at most $`t^2`$, by the projective
probabilities and the extra terms $`2\eta\alpha t^3+\alpha^2t^4`$. For any questions
and answers, the product of the two determinant magnitudes divided by the actual branch
probability thus exceeds $`1/128`$. This includes the double rare outcomes.

The remaining concurrence is at least $`C(t)/128`$ with $`C(t)=2t/(1+t^2)`$. Since $`C(t/256)\le C(t)/128`$,
after exchanging the records the parties can deterministically dilute **each** pure
branch to $`|\psi_{t/256}\rangle`$. For two Schmidt coefficients this follows from [pure-state majorization](../references/related-work.md).
Explicitly, write the source squared Schmidt vector as a convex mixture of the target
vector and its reversal. Alice uses diagonal filters whose squared entries are the corresponding
weighted target entries divided by the source entries. Their effects sum to the identity.
After her message both parties swap labels on the reversed branch.

Using $`t_j=256^{1-j}/10`$ in round $`j`$ gives at least $`1+\lfloor \log(1/(100\epsilon))/(2\log256)\rfloor`$
rounds for $`\epsilon\le1/100`$. These constants are conservative. No step assumes that
a low-probability branch may be dropped.

[Histories and converse](histories.md) · [Numerical checks](../verification/check.py)
