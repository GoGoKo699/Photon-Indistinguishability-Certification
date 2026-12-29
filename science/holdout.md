# Certifying photons left untouched

What does a clean record say about the photons that bypassed every detector?

## One shuffled batch

An arbitrary joint internal state occupies exactly one photon in each of $`M`$ ports. It can be entangled with a reference. **After** the candidate is fixed, permute the ports uniformly in private. Keep $`m\ge2`$ untouched. Send the remaining $`t=M-m`$ through $`t/6\ge1`$ disjoint Fourier blocks in that random order. Count with independent 90% transmission and no dark counts. Use [all forbidden records](random-blocks.md#what-to-flag), including those with four or five counts. Pass if no block flags.

Let $`P_k`$ project onto total symmetry on the indicated slots and $`Q_k=I-P_k`$. For the unnormalized accepted remainder $`\sigma`$ the risk is $`\mathrm{Tr}(Q_m\sigma)`$. This is a **joint probability**. Dividing by the pass probability would answer a different question. The verifier never measures a kept photon.

**Sharp bound.** In every internal dimension at least two, if $`m\ge6`$ or $`t\ge12`$,

```math
\sup_\rho\Pr_\rho(\mathrm{pass\ and\ bad})=\frac{m-1}{M-1}.
```

Thus for $`m\ge6`$ and $`0\lt\delta\lt1`$ the fewest blocks are $`\lceil(m-1)(1-\delta)/(6\delta)\rceil`$. For smaller remainders see the four exceptions below. A single kept photon is always symmetric. Revealing the subset before preparation would allow a bad state there and perfect photons everywhere else.

## What the permutation does

Write $`T_6`$ for the pass effect averaged over the order within one block. The [local spectrum](random-blocks.md#local-input-to-the-proof) gives zero flag on symmetry, standard flag $`u=0.623295`$ on shape (5,1), and minimum nonsymmetric flag $`q=0.562788`$. Write $`s=5u/6=0.5194125`$.

The joint effect $`H_{M,m}`$ is the uniform conjugation average of

```math
Q_m\otimes T_6^{\otimes t/6}.
```

Disjoint effects multiply even when their outcomes are correlated. The average lies in the center of the permutation algebra. On each irreducible shape it acts by the trace of the displayed operator divided by the shape dimension. Arbitrary coherences and reference systems cannot increase its largest eigenvalue. A maximally mixed state on a copy of a maximizing shape gives the same risk for every wiring. Uniform wiring is therefore minimax for this rule.

On the standard shape $`(M-1,1)`$ use the sum-zero vectors of tag positions. Exactly $`m-1`$ contrasts lie within the kept ports. They pass with certainty, and every other orthogonal direction is killed by $`Q_m`$. A normalized difference of two possible positions of one orthogonal photon realizes this shape with two internal levels. A classical mixture of positions also has a symmetric component and gives only $`(m-1)/M`$.

## Six kept, six tested

Under restriction to the two groups, the global standard splits as $`U\oplus V\oplus 1`$, with the local standards $`U,V`$ on kept and tested slots. The extra line compares the group means.

| Shape | Bad keep, symmetric test | Bad keep, standard test | Dimension | Joint risk |
| --- | ---: | ---: | ---: | ---: |
| (11,1) | 5 | 0 | 11 | $`5/11`$ |
| (10,2) | 14 | 25 | 54 | $`62447/144000`$ |
| (10,1,1) | 15 | 25 | 55 | $`195341/440000`$ |

The column with standard test contributes its dimension times $`1-u`$. Thus $`[14+25(1-u)]/54\simeq0.433660`$ is below $`5/11\simeq0.454545`$. Substituting the minimum $`q`$ for $`u`$ gives only an upper bound of about 0.461672 and loses the ordering. If all partial records are ignored, the standard flag actually drops to $`0.9^6`$ and (10,2) beats (11,1).

To derive the entries for any $`m\ge6`$ with one tested block, take the exterior and symmetric squares of the restricted standard. Its exterior square is $`(M-2,1,1)`$. With the tested group trivial, $`\bigwedge^2 U`$ and $`U`$ give $`\binom m2`$ kept-defect dimensions. The mixed term $`U\otimes V`$ adds $`5(m-1)`$. The symmetric square contains the trivial and standard shapes and $`(M-2,2)`$. Removing the first two leaves one fewer kept-defect dimension with trivial test and the same mixed term. Indeed $`\mathrm{Sym}^2 U`$ has dimension $`\binom m2`$ with one trivial line, and the extra $`U`$ cancels the subtracted local standard.

Put $`A=\binom m2+5(m-1)(1-u)`$ and $`D=\binom{M-1}2`$. For $`M=m+6`$,

```math
\frac{A-1}{D-1}\lt\frac AD
=\frac{m-1}{M-1}\left(1-\frac{6(2s-1)}{M-2}\right)
\lt\frac{m-1}{M-1}.
```

## One tested block against all other shapes

Continue with $`M=m+6\ge12`$. Write $`\lambda=(M-j,\mu)`$ with $`j\ge3`$. Let $`r_k`$ denote the normalized trace of $`P_k`$ on this shape. Weaken $`q`$ to $`a=9/16`$. Since $`T_6\le(1-a)I+aP_6`$, the risk is at most

```math
1-a+a r_6-(1-a)r_m .
```

We dropped the nonpositive term $`-a\,\mathrm{Tr}(P_mP_6)/d_\lambda`$, where $`d_\lambda`$ is the dimension. By [branching](random-blocks.md#a-bound-on-symmetric-subgroups), $`r_k`$ counts the fraction of standard tableaux with the first $`k`$ entries in the top row.

**Three boxes below the top.** Put $`D_j=\binom Mj-\binom M{j-1}`$, the two-row dimension. For $`j=3`$, set $`g=d_\mu/d_\lambda`$. We have

```math
r_6=\binom{M-6}{3}g,\qquad r_m=20g,\qquad g\le1/D_3 .
```

Once the first six or the first $`m`$ entries are on top, the remaining top boxes share no column with the lower shape. Choose the lower entries and fill that shape. For the inequality, interleave any lower tableau with the top according to a two-row tableau. Every prefix has at least as many top entries as lower entries, which ensures the column conditions. The coefficient of $`g`$ in the risk bound is positive. Substitute $`1/D_3`$. With $`x=M-12`$, the standard risk minus this upper bound, multiplied by $`D_3`$, is

```math
(13x^2+49x+4)/32\gt0 .
```

**Four or more boxes below the top.** For $`M\ge9`$,

```math
r_6\le\frac{\binom{M-6}{4}}{D_4}
=\frac{(M-6)(M-8)(M-9)}{M(M-1)(M-2)} .
```

For four boxes use the same interleaving. At nine slots the first row is too short. With more than four boxes, removing a corner leaves at least four below the top. The normalized trace is a dimension-weighted average of the smaller traces and the bound increases with $`M`$ by its three factors. At twelve, $`r_m=r_6`$, so the risk is at most $`7/16+(15/275)/8\lt5/11`$. For $`M\ge13`$ drop the negative term in $`r_m`$. With $`y=M-13`$ the standard risk minus the resulting bound, multiplied by $`D_4`$, is

```math
(y+6)(7y^2+69y+38)/32\gt0 .
```

## More blocks and the small exceptions

Expose one tested six first. The remaining permutation is still uniform. If $`H_{M-6,m}\le b Q_{M-6}`$, tensoring with the exposed pass effect and averaging gives

```math
H_{M,m}\le b H_{M,M-6}
\le b\frac{M-7}{M-1}Q_M .
```

All these effects annihilate total symmetry. The factors telescope from $`b=(m-1)/(M-7)`$. For $`m\ge6`$ start from the one-block proof. For $`2\le m\le5`$ start from **two** tested blocks, using the following exact finite calculation.

For a permutation type $`c`$ with $`a_i`$ cycles of length $`i`$ set $`z_c=\prod_i i^{a_i}a_i!`$. The summed coefficients of the pass effect on each class are

```math
w(c)=\frac{1}{z_c}\sum_{\nu\vdash6}d_\nu(1-p_\nu)\chi_\nu(c),
```

by expansion in central idempotents, with the [six-slot flag probabilities](../verification/random_blocks.py). For the kept factor use $`w_K(c)=\mathbf{1}_{c=1^m}-1/z_c`$. Concatenate the cycle lists for the disjoint groups, multiply their weights, and sum against $`\chi_\lambda/d_\lambda`$. This evaluates the normalized trace. The [exact enumeration](../verification/holdout.py) uses rational arithmetic and the Murnaghan–Nakayama rule. With twelve tested slots the maxima over 135, 176, 231 and 297 shapes respectively are $`1/13,2/14,3/15,4/16`$ on the standard shape. With just six tested slots it gives the exceptions below.

| Kept | Maximizing shape with enough levels | Maximum joint risk |
| ---: | --- | ---: |
| 2 | (4,1,1,1,1) | 7343831/35000000 |
| 3 | (3,3,3) | 6841103/21000000 |
| 4 | (5,5) | 8008961/21000000 |
| 5 | (6,5) | 17827089/44000000 |

At fixed internal dimension omit shapes with too many rows. Even two levels suffice to beat the standard value in all four cases.

## From verification to supply

The [private-tag source](https://github.com/GoGoKo699/Multiphoton-Distillation-Threshold/blob/200add3cc802ffa1c3a05547e4008e457cb9ecfe/science/README.md) charges every raw photon, including failed attempts. Its [delivery analysis](https://github.com/GoGoKo699/Multiphoton-Distillation-Threshold/blob/main/science/sampling.md) combines the sharp bound here with a different use of the group test. An honest pass rate of at least 90% forces high symmetric weight on the **tested marginal**. This costs order $`Mt`$ raw inputs under exact occupation, while passing with a symmetric remainder costs order $`M^2`$. Both give order $`(m/\delta)^2`$ at $`0\lt\delta\le1/2`$. This resource statement assumes ideal preparation and storage. The joint risk bound itself needs no source model beyond occupation and the hidden split.

[Science guide](README.md) · [Prior work](../references/README.md) · [Checks](../verification/README.md)
