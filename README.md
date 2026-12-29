# Photon indistinguishability certification

**How many batches does it take to catch a source whose photons fail to interfere perfectly?** Three fixed ways of pairing the inputs suffice to reach the optimal order, even against a passive interferometer that mixes all the batches at once.

The key is to count **exactly one photon at each output** of a balanced beam splitter. Perfectly matched photons leave together. Loss alone cannot put a photon in the empty port. An extra detector count alone cannot remove a photon from the occupied port. Together they can imitate a split.

## When one batch must give a conclusive answer

At 90% transmission with **no dark counts**, randomly regroup the inputs into six-port Fourier interferometers. An impossible count pattern in any block certifies a defect. For example, seeing photons at 0, 1, 2 and 4 certifies one even when two photons are missing.

The [six-port spectrum in Photon Mismatch Under Loss](https://github.com/GoGoKo699/Photon-Mismatch-Under-Loss/blob/a0550fedbff876de21a6a6c37755a4c9d15f7091/science/sectors.md) gives the response to every symmetry type. The [random wiring proof](science/random-blocks.md) turns it into the following sharp guarantees for arbitrary correlations. Each entry is the **minimum flag probability divided by the nonsymmetric weight**. The source is fixed before the wiring is drawn.

| Number of photons | Random pairs | Random six-ports |
| --- | ---: | ---: |
| Six | 0.486 | **0.562788** |
| Twelve or more, divisible by six | $`0.405 n/(n-1)`$ | $`0.5194125 n/(n-1)`$ |

The hardest six-photon defect cannot be represented by a single orthogonal photon among five matching ones. Once the shuffle spans two or more blocks, one such photon attains the worst case. The proof retains correlations across blocks.

## Can the untested photons be used?

Fix one candidate before a hidden random split. Keep $`m`$ of $`M`$ photons and test the rest in the same six-ports. For $`m\ge6`$ or at least two tested blocks, the [largest probability of passing with a nonsymmetric remainder](science/holdout.md) is exactly $`(m-1)/(M-1)`$. At six kept and six tested the worst case is $`5/11`$. The certificate concerns the joint event, even when the candidate is entangled.

[Multiphoton Distillation Threshold](https://github.com/GoGoKo699/Multiphoton-Distillation-Threshold) combines this guarantee with a preparation bound. At fixed independent private-tag error it takes order $`(m/\delta)^2`$ raw inputs for 90% delivery with joint risk at most $`0\lt\delta\le1/2`$.

## A six-photon example with detector background

Use three beam splitters per batch, 90% transmission and a mean of 0.01 independent Poisson dark counts per output. To distinguish perfect symmetry from a deficit of at least 10%, run **350 batches** and reject on **six or more** exact split records in total.

| Model-based guarantee | Bound |
| --- | --- |
| Rejecting a perfect source | Below 1.2% |
| Missing a defective source | Below 3.4% |
| Launched photons | 2,100 |

See the [wiring table and exact calculation](science/six-ports.md). The numbers are theoretical guarantees for calibrated counters.

## How the cost scales

Each independent batch has one photon in each of $`n`$ inputs. The internal state can have arbitrary correlations. Write $`F`$ for its weight in the fully symmetric subspace. For testing $`F=1`$ against $`F\le1-\varepsilon`$ with both errors at most $`\delta`$, the required number of batches is

```math
T_*=\Theta\!\left[
\left(\frac{1}{\varepsilon}
+\frac{n(1-\eta)d}{\varepsilon^2}\right)
\log\frac{1}{\delta}\right].
```

Here $`\eta`$ is the transmission and $`d`$ is the mean dark count per output. The result holds for $`n\ge2`$, $`1/2\le\eta\le1`$, $`0\le d\le0.1`$, $`0\lt\varepsilon\le1/4`$ and $`0\lt\delta\le1/3`$.

At fixed defect and confidence the batch count stays bounded if either imperfection vanishes. With both present at fixed positive rates, it grows linearly with the batch size. Just two internal modes suffice for the lower bound.

## Read the science

- [Model and theorem](science/model.md) specifies the source, independent loss, number-resolving counters, passive optics and vacuum inputs.
- [Pair test](science/test.md) derives the decision rule. An additional bypass setting removes detector calibration from the decision. Planning the run length still needs noise bounds.
- [Three fixed layouts](science/layouts.md) explains why two fixed pairings can miss a slowly varying defect.
- [Joint lower bound](science/converse.md) and [Poisson count inequality](science/smoothing.md) show how the noise penalty persists when mismatched photons interfere with one another.

The [science guide](science/README.md) and [related work](references/README.md) distinguish this decision problem from estimating the full indistinguishability fidelity.

## Learn and reproduce

Start with the [two-photon tutorial bridge](learning/ANCHOR.md), follow the [30 milestones](learning/MILESTONES.md) or use the [reading guide](llms.txt).

Run the [finite checks](verification/README.md) from the repository root with Python 3.10 or later, NumPy and SciPy.

```sh
python3 verification/verify.py
python3 verification/random_blocks.py
python3 verification/holdout.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
