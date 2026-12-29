# What changes when the detectors add counts?

## The closest certification results

[Robbio, Oszmaniec, Cerf, Galvão and Novo](https://arxiv.org/pdf/2609.37620) identify the symmetric weight with indistinguishability fidelity. Their Protocol 2 and Theorem 3 estimate that weight for arbitrary correlated inputs by sampling permutations and measuring them with Fourier interferometers. Their single Fourier arrangement gives two-sided bounds under a separability condition. In the ideal near-perfect regime the inverse-defect sample scaling is already known. Their outlook raises loss, dark counts and a smaller set of configurations.

We keep the symmetric weight and study a narrower decision task. Under the [detector model](../science/model.md), even joint passive interrogation pays a cost proportional to the number of ports times the loss probability times the mean background, divided by the squared defect. The [two-label proof](../science/converse.md) allows all photons of the less frequent species to interfere. The [three-layout test](../science/layouts.md) matches the order for correlated sources. This result does not supply a direct estimator at every fidelity.

[Stanisic and Turner](https://arxiv.org/abs/1806.01236) study unambiguous optical discrimination including a single distinguishable photon. [Sanz et al.](https://arxiv.org/pdf/2601.10289) use Fourier suppression to estimate the weight of the fully indistinguishable component in a partition model (Eq. 1). A particular partition with one orthogonal photon has zero such component but symmetric weight one divided by the batch size. [Seron et al.](https://arxiv.org/abs/2212.09643) develop validation with binned output counts. Those tasks have different promises or performance criteria.

[Photon Mismatch Under Loss](https://github.com/GoGoKo699/Photon-Mismatch-Under-Loss/tree/430266c4a0c33bd968ce1e3e441d0f8698b25c38) optimizes a single trial for one uniformly placed orthogonal photon, with unobserved loss and zero or vanishing false-alarm probability. We use the same commutation of uniform loss through passive optics. A nonzero background and loss give every count pattern positive probability under the null. A strict zero-false-alarm rule then has zero power. Repeated trials with controlled errors require a different bound.

[Photon Distillation Yield Limits](https://github.com/GoGoKo699/Photon-Distillation-Yield-Limits/tree/fe017c578b3f9451195a5acf9d18090539e9a2ae) shares a common-mode impurity model. Its output is a heralded surviving photon. [Photonic Cycle Phase Cost](https://github.com/GoGoKo699/Photonic-Cycle-Phase-Cost/tree/c7acf68ee5ca7040dae024cbd5bb9898a6395233) distinguishes two pure-state overlap cycles with identical proper subsets. In this project a surviving pair can already carry evidence.

## Mathematical ingredients

- [Bernstein](https://arxiv.org/abs/1606.09588) studies random involutions. For even sizes the all-pass operator for a random perfect matching expands into that walk with swap retention probability one half. The [test](../science/test.md) uses a direct two-involution estimate.
- [Zhu, Li and Chen](https://arxiv.org/pdf/2206.15292) develop matching tests for frustration-free Hamiltonians. Their Section 4.3 motivates the projection argument. We give the argument for the whole symmetric ground space. The [interchange gap](https://arxiv.org/abs/0906.1238) and [existence of expanding unions of matchings](https://arxiv.org/abs/1505.08010) are imported theorems, both numbered 1.1 in their respective papers.
- [Wu](https://doi.org/10.1007/PL00008749) gives the modified logarithmic Sobolev inequality for Poisson point processes. See also [Aryan, López-Rivera and Shenfeld, Theorem 1.1](https://arxiv.org/pdf/2410.06117). We include the finite-coordinate argument in the [count inequality](../science/smoothing.md). The optical step bounds the second moment of the count ratio by compressing a photon annihilation operator to inputs with at most one photon per port.

The [bibliography](sources.bib) records sources by role in the argument. These comparisons concern the cited models and versions. They do not establish an exhaustive priority claim.

## From one tag to all symmetry types

The [six-port spectrum](https://github.com/GoGoKo699/Photon-Mismatch-Under-Loss/blob/a0550fedbff876de21a6a6c37755a4c9d15f7091/science/sectors.md) supplies the count rule and the local coefficients for the [random-block theorem](../science/random-blocks.md). The earlier single-tag rate fixes only the standard representation. The new comparison bounds every other sector after averaging the joint pass operator. The proof uses Young branching and Pieri’s rule for the symmetric group. See Bruce E. Sagan, *The Symmetric Group*, second edition, Chapters 2 and 4, for the representation theory. The character calculation in the checks evaluates the same operator through conjugacy classes.

## Testing only part of the batch

[Zhu and Hayashi](https://arxiv.org/abs/1909.01943) analyze adversarial verification of a pure target with a randomly retained register. [Wu and colleagues, page 2](https://arxiv.org/pdf/2012.03784#page=2) use a joint pass-and-error effect on multiple retained registers for a specified tensor power. The [hidden-split question](../science/holdout.md) instead targets the entire symmetric subspace of the surviving photons. Its exact risk depends on the optical response in each permutation sector. The whole-batch estimator of Robbio and colleagues consumes the batch.

The [adaptive private-tag protocol](https://github.com/GoGoKo699/Multiphoton-Distillation-Threshold/blob/200add3cc802ffa1c3a05547e4008e457cb9ecfe/science/protocol.md) prepares occupied ports. Our one-batch certificate allows a correlated state there, regardless of preparation method. The companion [resource proof](https://github.com/GoGoKo699/Multiphoton-Distillation-Threshold/blob/main/science/sampling.md) uses the source model to charge the raw cost of offering such a batch.
