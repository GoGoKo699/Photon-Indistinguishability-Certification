# A six-photon test with a finite guarantee

Suppose each input photon reaches the counters with probability 0.9. Dark counts have mean 0.01 per output per batch. The goal is to distinguish a perfectly symmetric source from one with $`F\le0.9`$, allowing arbitrary correlations among the six photons.

**Run 350 independent batches. Reject the source if at least six pairs report exactly one count at each output.** Count all pair successes, including several in one batch. This uses 2,100 launched photons. The false-alarm probability is below 1.2% and the miss probability is below 3.4% under the [stated model](model.md). This is a sufficient budget with calibrated counters.

## Wiring

Choose one row uniformly and independently each time. Each entry gives the two input ports of a balanced beam splitter.

| Layout | First pair | Second pair | Third pair |
| --- | --- | --- | --- |
| A | 1 and 4 | 2 and 5 | 3 and 6 |
| B | 1 and 5 | 2 and 6 | 3 and 4 |
| C | 1 and 6 | 2 and 4 | 3 and 5 |

## An exact six-port gap

Let $`D`$ be the average ideal rejection operator from [the layout proof](layouts.md). For each row the all-pass projector expands into eight permutations with weight one eighth each. Thus $`E=24D`$ equals 24 times the identity minus the sum of the 24 permutations, counting repeated occurrences. In the group algebra it satisfies

```math
\begin{aligned}
P(E)&=0,\\
P(z)&=z(z-8)(z-12)(z-14)\\
&\quad\cdot(z-15)(z-18)(z-20)(z-24).
\end{aligned}
```

This is a reproducible integer certificate. Start a list of 720 coefficients with one at the identity permutation and zero elsewhere. For each root $`a`$, replace every coefficient by $`(24-a)`$ times its old value minus the sum of the old values at its 24 neighbors under those permutations. All 720 entries vanish after the last step. With the factor for 8 omitted the list is nonzero. The [verification routine](../verification/verify.py) implements this recurrence in `six_port_certificate`.

An equality of group algebra elements holds in every representation. Since $`E`$ is self-adjoint, its eigenvalues belong to the listed roots. Connectivity gives precisely the symmetric kernel. The nonzero gap is therefore at least $`8/24=1/3`$, with equality in the regular representation, which can be realized using six distinct internal levels. The lower bound applies even if the actual internal dimension is smaller.

## Turning the gap into errors

In the [pair test](test.md) take $`c=1/3`$ and $`\varepsilon=1/10`$. The null success probability is $`b=0.001801e^{-0.02}`$ per pair. The comparison from the proof replaces one of the three bits per batch by a bit with probability $`b+\Delta/30`$, where $`\Delta=0.81e^{-0.02}`$. The real score stochastically dominates that comparison.

| Source | Distribution used for the bound | Tail |
| --- | --- | --- |
| Perfect | 1,050 trials of probability 0.001766 | At least 6 |
| Defective | 700 trials of probability 0.001765 plus 350 of probability 0.02823 | At most 5 |

The table rounds the null rate up and both alternative rates down. Each row uses independent trials in the comparison distribution. The script brackets the exponential by its alternating Taylor sums of degrees two and three, checks the directions of rounding, then evaluates the binomial tails with rational arithmetic. This gives the bounds above without a normal approximation.
