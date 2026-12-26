# What the detector has to decide

A source emits one photon into each of $`n\ge 2`$ spatial inputs. The wave packet, polarization and other unresolved degrees of freedom form an internal space. Writing one tensor factor for each input identifies a batch with a density matrix $`\rho`$ on the internal tensor power. This description already accounts for bosonic statistics. The input modes distinguish the tensor slots.

For a permutation $`\pi`$ let $`S_\pi`$ permute those slots. Our target is

```math
\Pi=\frac{1}{n!}\sum_{\pi\in S_n} S_\pi,\qquad
F=\mathrm{Tr}(\rho\Pi).
```

Averaging twice has the same effect as averaging once and taking inverses preserves the average. Thus $`\Pi`$ projects onto the vectors fixed by every permutation. A state with $`F=1`$ gives the same spatial statistics as perfectly matched photons in a single batch. In the expansion over assignments of inputs to outputs, every cross term acquires an internal factor $`\mathrm{Tr}(\rho S_\pi)`$, which then equals one. The symmetric state can be entangled. Invariance of the density matrix under conjugation alone is weaker. For example, the density matrix of an antisymmetric pair is invariant but has $`F=0`$.

## Decision and resources

| Case | Promise | Required decision |
| --- | --- | --- |
| Perfect | $`F=1`$ | Accept |
| Defective | $`F\le 1-\varepsilon`$ | Reject |

For each promise the probability of error must be at most $`\delta`$. The source emits independent copies of the same batch. A budget of $`T`$ uses $`nT`$ launched photons, including controls and runs with missing counts. Within a batch the state is arbitrary. We make no guarantee inside the interval between the promises.

The receiver may store whole batches and apply a common passive spatial unitary to any block of fresh batches and vacuum inputs. It acts identically on every internal mode. Each output photon survives independently with probability $`\eta`$. Each spatial output reports the surviving number plus an independent Poisson count of mean $`d`$. All ports and gates have the same parameters. The receiver sees neither the internal labels nor the losses. There is no other light or access to lost modes. A block ends in complete counting. Future blocks and decisions may use all earlier records and private randomness. This includes one interferometer mixing all batches. Optical feedback during a block and retained optical outputs between blocks are outside the model.

## Batch complexity

Let $`q=1-\eta`$. For $`0\lt\varepsilon\le 1/4`$, $`0\lt\delta\le 1/3`$, $`1/2\le\eta\le1`$ and $`0\le d\le 1/10`$, the minimum worst-case budget satisfies

```math
T_*=\Theta\!\left[
\left(\frac{1}{\varepsilon}+
\frac{nqd}{\varepsilon^2}\right)
\log\frac{1}{\delta}\right].
```

The constants are absolute. The result holds in every internal dimension at least two. A one-dimensional input has no alternative. The [lower bound](converse.md) even allows the receiver to know both detector parameters. The [test](test.md) can instead learn the background with a control setting. Its fixed-budget decision rule needs no calibration, although choosing a sufficient budget in advance requires values or bounds on the noise.

The crossover is $`nqd`$ of order $`\varepsilon`$. The two terms are comparable there. This statement concerns testing a perfect source against a specified defect. Estimating $`F`$ for arbitrary intermediate states is a different task.
