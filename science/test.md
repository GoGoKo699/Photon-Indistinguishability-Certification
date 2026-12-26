# Count exactly one photon at each output

Pair the inputs, send each pair through a balanced beam splitter and count both outputs. Ignore any idle input. Score one point only for the exact record $`(1,1)`$. Both detectors simply clicking would give a different test. With perfect transmission a bunched pair and a dark count in its empty port can give $`(2,1)`$, which our rule discards.

## From a pair to a whole batch

For input creation operators the beam splitter sends $`a^\dagger`$ to $`(c^\dagger+d^\dagger)/\sqrt 2`$ and $`b^\dagger`$ to $`(c^\dagger-d^\dagger)/\sqrt 2`$, with internal labels unchanged. In this paragraph the letters denote optical modes. Expanding a two-photon input gives opposite signs for the two assignments to distinct outputs. Their squared norm is the expectation of the antisymmetric projector $`Q_e=(I-S_e)/2`$, with $`S_e`$ the pair swap. The two bunched outcomes each have effect $`(I-Q_e)/2`$.

Across disjoint pairs the joint effects are products. One can first draw a possibly highly correlated vector of swap signs by the joint projective measurement, then generate detector records independently conditional on that vector. Let $`K`$ count minus signs and $`m=\lfloor n/2\rfloor`$. We need a matching distribution satisfying

```math
\Pr(K\ge1)\ge c(1-F)
```

for an absolute positive constant. [Three fixed layouts](layouts.md) suffice. A uniformly random maximal pairing gives the convenient alternative $`c=1/8`$ by the following argument.

Draw a uniform permutation and write it as a product of two involutions. On each cycle numbered modulo its length, the maps $`i\mapsto-i`$ and $`i\mapsto1-i`$ compose to a one-step rotation. Conjugate both by the same independent random relabeling. The product stays uniform. Extend each involution's transpositions to a maximal matching by pairing its unused vertices uniformly. Each resulting matching is uniform by symmetry.

For a pure state $`\psi`$, possibly a purification, averaging the squared change under the product gives $`2(1-F)`$. By the triangle inequality and unitarity this is at most twice the sum of the two mean squared changes under the factors separately. Each factor changes the sign precisely for odd parity of its constituent minus outcomes. Its mean squared change is therefore at most four times the probability of any minus in the extended matching. This gives $`2(1-F)\le16\Pr(K\ge1)`$. Only one random matching is measured per batch.

## From an ideal sign to a noisy bit

Return to the [detector notation](model.md), with loss probability $`q=1-\eta`$ and Poisson mean $`d`$. If the ideal pair bunches, there are two ways to score. One photon survives and the empty port receives a dark count, or both photons are lost and each port receives one dark count. For a split pair, each output can independently supply its one count by survival or by replacement. Thus

```math
\begin{aligned}
b&=\Pr(1,1\mid +)=e^{-2d}(2\eta qd+q^2d^2),\\
\Pr(1,1\mid -)&=e^{-2d}(\eta+qd)^2=b+\Delta,\\
\Delta&=e^{-2d}\eta^2.
\end{aligned}
```

Over the stated parameter range $`b\le 3qd`$ and $`\Delta\ge e^{-1/5}/4`$. These are probabilities per launched pair. There is no conditioning on detecting all the photons.

## Calibrated decision

Use independent layouts and fresh detector randomness. Write $`s=c\varepsilon\Delta`$. Under the null the sum of the bits in a batch is binomial with parameters $`m,b`$. Under any alternative, couple every bit with a baseline Bernoulli of parameter $`b`$ using the same uniform random variable for its threshold.

When there is a minus sign, keep the increased threshold on just the first such pair and reset all other thresholds to baseline. Independently thin the event that an increase is kept down to probability $`c\varepsilon`$. This is a comparison for the proof. The apparatus never needs the true signs or the thinning probability. Exchangeability of the baseline bits makes the resulting sum equal in law to the sum of $`m-1`$ baseline bits and one independent Bernoulli of parameter $`b+s`$. The real sum is at least as large in the coupling.

In $`B`$ batches reject if the score exceeds $`B(mb+s/2)`$. The null variance is at most $`Bmb`$. The comparison sum has mean $`B(mb+s)`$ and variance at most $`B(mb+s)`$. Chebyshev bounds both errors by $`1/16`$ as soon as

```math
B\ge64\left(\frac1s+\frac{mb}{s^2}\right).
```

A highly defective source can have a large variance. The bound uses the smaller comparison experiment only for the lower tail.

## Decision with a reference setting

For each test batch use a second independent batch with the beam splitters bypassed. Group the ports into the same pairs and score a reference bit for $`(2,0)`$ or $`(0,2)`$. The two input occupations are exactly one each, regardless of the internal state. This reference bit has probability

```math
2(qe^{-d})e^{-d}(\eta d+qd^2/2)=b.
```

All reference bits are independent. This identity needs stable and equal detector parameters across ports and settings.

Let $`S`$ be the sum of test bits minus reference bits across the $`B`$ pairs of batches, and $`V`$ the number of disagreeing bits. **Reject when** $`S\gt 3\sqrt V`$. Under the null, conditional on the disagreement positions the signs are independent and fair. The conditional upper tail is at most $`e^{-9/2}`$ by the bounded-sign tail inequality, with no rejection if $`V=0`$.

Under the alternative start with coupled baseline values $`S_0,V_0`$. Each additional test success raises the score by one and changes the number of disagreements by one in either direction. If $`A`$ is the number of additional successes, then

```math
S=S_0+A,\qquad V\le V_0+A.
```

By the first-minus comparison $`A`$ dominates a binomial with parameters $`B,s`$. Let $`M=Bmb`$. Under the baseline $`\mathbb E V_0=\mathrm{Var}(S_0)\le 2M`$. Except on an event of probability at most $`1/16+e^{-Bs/8}`$, Markov, Chebyshev and the binomial lower-tail bound give simultaneously

```math
V_0\le64M,\quad |S_0|\le8\sqrt M,\quad A\ge Bs/2 .
```

For $`M=0`$ the first two hold identically. Taking $`B\ge 16384(1/s+mb/s^2)`$ gives $`A\ge64\sqrt M`$ and $`A\ge8192`$. Thus $`A-8\sqrt M\gt24\sqrt M+3\sqrt A\ge3\sqrt V`$. The miss probability is below $`1/8`$. This sufficient constant is intentionally loose.

## Confidence and cost

Use an odd number of independent repetitions and return their majority decision. If each error is at most $`1/8`$, Hoeffding gives error at most $`\exp(-9r/32)`$ after $`r`$ repetitions. Choose the smallest odd integer at least $`(32/9)\log(1/\delta)`$. The budget is $`rB`$ batches with calibration or $`2rB`$ with the bypass control. Both give the [stated order](model.md). The control rule itself uses neither detector parameter. A preset budget must still be large enough for the actual noise.

Each test batch uses $`m`$ balanced beam splitters in parallel after routing and at most $`n`$ number-resolving channels. Scores can be accumulated as the counts arrive. Preselecting the three layouts avoids drawing and implementing an arbitrary permutation on every trial. Costs of finding the wiring, path loss beyond the stipulated uniform model and detector saturation are outside the sample bound.
