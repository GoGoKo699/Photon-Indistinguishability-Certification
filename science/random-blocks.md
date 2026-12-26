# A sharp comparison of random six-ports and random pairs

At 90% transmission with **no dark counts**, six-port Fourier blocks beat balanced pairs for every positive multiple of six. The hardest defect changes when a second six-port is added.

Use the [one-batch model](model.md) with one photon per input and at least two internal levels. Fix the internal state before drawing a uniform permutation of the inputs. Apply identical passive blocks, then count every spatial output with independent transmission $`\eta`$. No auxiliary photons, internal measurements or loss flags are needed. Write

```math
G=\inf_{\rho:\,F\lt1}\frac{\Pr_\rho(\mathrm{flag})}{1-F}.
```

The probability averages over the wiring as well as the optical measurement. Both receivers below have zero false alarms. The table gives their exact guarantees at $`\eta=0.9`$.

| Receiver | Six photons | Two or more blocks of six |
| --- | --- | --- |
| Random balanced pairs | 0.486 | $`0.405\,n/(n-1)`$ |
| Random Fourier blocks of six | 0.562788 | $`0.5194125\,n/(n-1)`$ |

These are optimal guarantees over distributions of input wirings for the respective blocks. The comparison leaves other passive networks open. The [example with detector background](six-ports.md) uses a different decision rule.

## What to flag

For pairs, flag a coincidence in any balanced splitter. For a Fourier block use ports 0 through 5 and matrix entries $`e^{2\pi i j k/6}/\sqrt{6}`$. Write the observed labels with repetitions, ignoring order. A translate adds the same offset modulo six to all labels.

- **Six counts.** Flag a nonzero sum modulo six or a translate of 001245 or 001335.
- **Five counts.** Append the unique label making the sum zero modulo six. Flag if the completed record is a translate of either exceptional word above.
- **Four counts.** Flag a translate of 0124.
- **Fewer counts.** Always pass.

Flag the batch if any block flags. The [local support and spectrum calculation](https://github.com/GoGoKo699/Photon-Mismatch-Under-Loss/blob/a0550fedbff876de21a6a6c37755a4c9d15f7091/science/sectors.md) gives 394, 54 and 6 forbidden records at sizes six, five and four. Every other record of a physically possible size has positive symmetric probability. Indeed a detected word can come from any bright full word containing it, by independent losses. For a globally symmetric input every permutation in every block acts as the identity. The block count laws therefore multiply on this subspace, even for entangled symmetric inputs. All joint records that pass have positive symmetric probability at attainable sizes. No zero-false-alarm rule can flag more of those records.

## Local input to the proof

Averaging the flag effect over the input order makes it central in the permutation algebra. Its eigenvalue on the irreducible representation indexed by a partition $`\lambda`$ of six is

```math
p_\lambda=\eta^4
\big[c_4(1-\eta)^2+c_5\eta(1-\eta)+c_6\eta^2\big].
```

The coefficients already count the choices of surviving photons. The symmetric sector gives zero. These three rows of the local calculation suffice.

| Shape | $`c_4`$ | $`c_5`$ | $`c_6`$ |
| --- | --- | --- | --- |
| (5,1) | 4/5 | 22/15 | 1 |
| (4,2) | 10/9 | 50/27 | 68/81 |
| (2,2,2) | 8/5 | 14/5 | 4/5 |

Every omitted nonsymmetric row dominates the (4,2) row coefficient by coefficient. A shape occurs precisely when its number of rows fits the internal dimension. At 90% transmission the minimum is on (4,2). Four, five and six counts contribute 0.00729, 0.10935 and 0.446148 respectively. Requiring six counts alone would lose to pairs even on this shape. The standard shape (5,1) instead gives $`u=p_{(5,1)}=0.623295`$.

## Why a whole batch has a spectral guarantee

For fixed disjoint groups with independently randomized internal wirings let $`A,D`$ be their averaged flag effects, extended by the identity off their own slots. Their union has effect

```math
I-(I-A)(I-D)=A+D-AD.
```

This follows by multiplying the **pass operators** on disjoint systems. The flag probabilities on a general state need not be independent. The expression increases in either effect with the other held fixed. A uniform global permutation is equivalent to a uniform split followed by independent uniform orders within the groups.

Averaging over the split gives a central operator. Its eigenvalue on each shape is the trace of the fixed-split effect on that representation divided by its dimension $`d_\lambda`$, since conjugation preserves trace. The symmetric eigenvalue is zero. The ratio defining $`G`$ is a convex combination of the remaining eigenvalues, with weights given by the corresponding state populations divided by $`1-F`$. Its infimum is their minimum. Conversely, a maximally mixed state on one copy of a minimizing representation gives the same probability for every wiring. This proves optimality over wiring distributions.

**An attainable upper bound.** The standard representation $`(n-1,1)`$ consists of sum-zero vectors on the inputs. For a fixed split into sixes it decomposes into five independent contrasts per block and $`n/6-1`$ block-constant contrasts. Only the block containing a within-block contrast can flag it. All block-constant contrasts pass. Thus the averaged standard eigenvalue is

```math
u\,\frac{5n}{6(n-1)}.
```

One photon in an orthogonal internal state and all others identical realize this ratio. The span of the possible tag positions splits into the uniform vector and the standard representation. A fixed position has $`F=1/n`$ and flag probability $`5u/6`$. At six this example misses the true minimum. At twelve and beyond it attains it.

## A bound on symmetric subgroups

Write $`P_k`$ for the projector onto symmetry on a specified set of $`k`$ inputs, and $`r_k`$ for its normalized trace on the shape in question. For $`n\ge4`$, $`2\le k\le n`$, excluding the trivial and standard shapes,

```math
r_k\le\frac{(n-k)(n-k-1)}{n(n-3)}.
```

By the symmetric group branching rule the invariant dimension counts standard tableaux with the first $`k`$ entries in the top row. For $`(n-2,2)`$ and $`(n-2,1,1)`$ it is $`\binom{n-k}{2}`$, by choosing the two entries below that row. The dimensions are $`n(n-3)/2`$ and $`(n-1)(n-2)/2`$. Every other eligible shape branches only to shapes outside the trivial and standard representations. Its normalized trace is a dimension-weighted average after removing one box. Induct from $`n=k`$ or $`n=4`$ where the remaining sign representation has no invariants. The bound increases with $`n`$ since for $`n\ge k+1`$ it factors as

```math
(1-k/n)\big(1-(k-2)/(n-3)\big).
```

## Balanced pairs

A [balanced splitter](test.md) detects the antisymmetric component with probability $`q=\eta^2`$. Set $`s=q/2`$. The standard representation gives $`s n/(n-1)`$ by the same contrast count. To see this is sharp for even $`n\ge6`$, first induct on even sizes for a lower bound $`s`$ off symmetry, starting at two.

Split off one pair. The union dominates $`s(I-P_{n-2})+(1-s)q(I-P_2)`$ by monotonicity, using the induction hypothesis on the remainder. On every shape other than the trivial and standard ones the normalized trace is at least

```math
s\left(1-\frac{2}{n(n-3)}\right)+(1-s)q\frac{2}{n}.
```

At four this is at least $`s`$. For $`n\ge6`$ and positive transmission it exceeds $`s n/(n-1)`$ because

```math
4(1-s)\ge2\gt\frac{n}{n-1}+\frac{2}{n-3}.
```

## A short proof at 90% transmission

Set $`s=5u/6=0.5194125`$ and $`q=0.562788`$. At six the minimum is $`q\gt s`$. Assume the remaining blocks detect at least $`s`$ times their nonsymmetric projector. The union with the first six inputs dominates

```math
s(I-P_{n-6})+(1-s)q(I-P_6).
```

Indeed, after replacing the remainder effect by its lower bound, the complement of that bound is at least $`(1-s)I`$. On any shape except the trivial and standard ones, the subgroup bounds give normalized trace at least

```math
s+\frac{(1-s)q(10n-42)-30s}{n(n-3)}
\gt s\frac{n}{n-1}.
```

For the last inequality, $`(1-s)q(10n-42)\gt s(n+28)`$ at twelve and the left slope is larger. Also $`n(n-3)/(n-1)\lt n-2`$. The standard eigenvalue is exactly $`sn/(n-1)`$, proving the induction for all multiples of six with at least twelve inputs.

## Six-port blocks at every transmission

Define a comparison effect $`B`$ on six slots with eigenvalues zero on the trivial shape, one on the standard shape and $`b=4/5`$ elsewhere. The local coefficients give a flag effect at least $`uB`$. On simultaneous eigenvectors of the disjoint copies of $`B`$ with eigenvalues $`b_i`$, the function

```math
1-\prod_i(1-u b_i)
```

vanishes at zero and is concave on the unit interval. Its second derivative is a sum of nonpositive terms. Thus the physical union dominates $`u`$ times the union for $`B`$. It suffices to prove the latter union has minimum nonsymmetric eigenvalue $`5n/[6(n-1)]`$ for $`n\ge12`$. The standard shape attains that value.

For the split into six and the remainder write $`v`$ for the normalized trace of $`P_6 P_{n-6}`$. By the Pieri rule the permutation representation on six-element sets contains exactly the shapes $`(n-j,j)`$ for $`0\le j\le6`$, each once. Hence the dimension fixed by both groups is one on these shapes and zero otherwise, so $`v=1/d_\lambda`$ or zero.

### Two blocks

For $`n=12`$ the target is $`10/11`$. Write $`\lambda=(12-j,\mu)`$ with $`j`$ boxes below the first row. If $`3\le j\le6`$, fixing the first six entries on top leaves $`\binom{6}{j}d_\mu`$ tableaux. The remaining top boxes and the lower boxes share no columns. Also

```math
d_\lambda\ge d_\mu d_{(12-j,j)}.
```

Indeed, interleave an ordered lower tableau with the top row according to a two-row tableau. Every prefix then has at least as many top entries as lower entries, which suffices for the column conditions. The four two-row dimensions are 154, 275, 297 and 132. Thus $`r_6\le20/154`$ and $`v\le1/132`$. Both vanish if $`j\gt6`$. Replacing each local effect by $`b(I-P_6)`$ gives the lower bound

```math
2b(1-r_6)-b^2(1-2r_6+v)
\ge\frac{10}{11}+\frac{26}{5775}.
```

For $`j=2`$ retain the standard components. The global standard restricts to one trivial line and two local standards of dimension five. Its symmetric square contains the trivial, standard and (10,2) once each. Its exterior square is (10,1,1). Expanding the squares of the restricted sum gives the following dimensions.

| Shape | At least one local standard | One other nonsymmetric factor | Both trivial |
| --- | --- | --- | --- |
| (10,2) | 35 | 18 | 1 |
| (10,1,1) | 35 | 20 | 0 |

The 35 dimensions comprise two local standards and their tensor product. The other nonsymmetric factors are two copies of dimension nine or ten, from the local symmetric or exterior squares respectively. The bounds $`(35+18b)/54`$ and $`(35+20b)/55`$ both exceed $`10/11`$.

### Three or more blocks

For $`n\ge18`$ the remainder detects at least $`a=5(n-6)/[6(n-7)]`$ times its nonsymmetric projector by induction. Combining with the first block and retaining the overlap term gives normalized trace at least

```math
a[1-(1-b)r_{n-6}-bv]+b(1-a)(1-r_6).
```

Away from the trivial and standard shapes, $`v\le2/[n(n-3)]`$. Indeed the two-row dimension for $`j=2`$ is $`n(n-3)/2`$. For $`3\le j\le6`$ it satisfies

```math
\binom{n}{j}\frac{n-2j+1}{n-j+1}
\ge\binom{n}{3}\frac{n-11}{n-2}
\ge\frac{n(n-3)}2.
```

Substitute the bounds for $`v,r_6,r_{n-6}`$. With $`x=n-18`$ the excess above the standard eigenvalue is at least

```math
\frac{2(10x^3+358x^2+4054x+14511)}
{15n(n-7)(n-3)(n-1)}\gt0.
```

This closes the induction. All inequalities are on operators or their representation traces, so arbitrary correlations between blocks are included.

## Where the advantage starts

For multiples of six with at least twelve inputs, comparing the two standard eigenvalues reduces to $`5u\gt3\eta^2`$. The strict win starts above the unique root in the unit interval of

```math
5\eta^4-2\eta^3+12\eta^2-9=0,
\qquad \eta\simeq0.8114270233.
```

At six the only candidate minima are the three displayed local rows. Their successive differences, divided by $`\eta^4/405`$ at positive transmission, are

```math
95\eta^2+96\eta-126,\qquad
2(101\eta^2+6\eta-99).
```

The minimum moves from (5,1) to (4,2) near 0.75236, then to (2,2,2) near 0.96079 if three internal levels are available. The strict win at six starts above the unique unit-interval root of

```math
40\eta^4-150\eta^3+450\eta^2-243=0,
\qquad \eta\simeq0.8295831062.
```

Indeed the (5,1) and (4,2) responses divided by $`\eta^2`$ are strictly increasing for positive transmission by differentiation. The (2,2,2) ratio is $`2\eta^2(4-\eta-\eta^2)/5`$, above 0.6 throughout [0.96,1]. At zero transmission both tests have zero power.

The [exact checks](../verification/random_blocks.py) take the local coefficients as input and recompute global spectra by character convolution, independently of the inductive inequalities.
