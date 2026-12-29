# Finite checks for photon certification

Run the checks from the repository root with Python 3.10 or later, NumPy and SciPy.

```sh
python -m pip install numpy scipy
python verification/verify.py
```

The script uses fixed seeds and exits with an error if a comparison fails. It needs no network access once the dependencies are installed.

## Detector and reference counts

The script convolves independent photon loss with Poisson counts on each port. Removing the common exponential factor lets it use exact rational arithmetic at 121 parameter pairs. It checks three events.

| Input at the detectors | Event | Expected probability |
| --- | --- | --- |
| Two photons together | One count per port | $`b`$ |
| One photon per port | Two counts on one port and zero on the other | $`b`$ |
| One photon per port | One count per port | $`b+\Delta`$ |

With $`q=1-\eta`$, these rates use

```math
b=e^{-2d}(2\eta qd+q^2d^2),\qquad \Delta=e^{-2d}\eta^2.
```

The middle row describes an independent batch sent straight through the device. For four paired test and reference bits the script enumerates all 256 records at each of three illustrative null rates. Given the number of disagreements, their signed sum has the law of a sum of fair signs. Flipping a test zero to one increases the score by one and changes the number of disagreements by exactly one in either direction.

## Two labels and bunching

Condition on the inputs still available to the second internal label. Each available input independently receives a photon with probability $`t`$. All these photons can interfere with each other. The script builds their output law $`P`$ directly with creation operators, summing over occupied subsets. For every output it then evaluates

```math
R_j=\sum_{i\in L}|U_{ji}|^2,\qquad
r_j(k)=(k_j+1)\frac{P(k+e_j)}{P(k)}.
```

The checks cover 16 choices of the available set $`L`$, five outputs and three values of $`t`$. They test both moments and require equality in the second bound for a single available input.

```math
\mathbb{E}_P r_j=tR_j,\qquad
\mathbb{E}_P r_j^2\leq \frac{t^2 R_j^2}{1-t}.
```

A balanced two-port splitter at $`t=1/4`$ supplies a check on photon multiplicity. Dropping $`k_j+1`$ loses exactly $`1/32`$ from the first moment because two photons can leave together.

The same example adds independent Poisson counts of mean $`d=0.07`$ to form $`Y=K+Z`$, with law $`p`$. Direct convolution checks the conditional identity for both outputs at every pair of counts from zero through twelve.

```math
(y_j+1)\frac{p(y+e_j)}{p(y)}
=d+\mathbb{E}[r_j(K)\mid Y=y].
```

For the background law $`Q`$, summing $`p\log(p/Q)-p+Q`$ over this box gives about 0.500474 nats. The sum of the expected terms $`(d+r_j)\log(1+r_j/d)-r_j`$ is about 0.559517. The quadratic bound gives 1.190476. The box sum is a lower bound on the full relative entropy. This numerical comparison alone cannot bound the omitted entropy.

## Why distinct labels behave differently

A separate comparison tests the limited case in which every changed photon has a different label. Independent classical routing then works, and replacing distinct labels by one shared label breaks the equality.

Two batches of two photons enter a five-mode unitary with one vacuum input. At 50 arguments the script compares two evaluations of the count probability generating function, the average of the product of one variable per output raised to its observed count.

1. The optical calculation builds normalized occupation amplitudes by applying creation operators. Photons with a common internal label interfere. Tagged photons have mutually distinct orthogonal labels. Loss acts on the outputs, followed by Poisson background.
2. The simulation sums over the surviving untagged inputs and evaluates their interference by Gram matrix permanents. Each surviving tag and each input background count independently chooses its output according to squared unitary entries. Extra independent Poisson counts supply the missing contribution from the vacuum column.

All four parameter choices must agree to absolute tolerance $`10^{-12}`$. In the first case, giving all tags a shared color changes the result by about $`8.85\times10^{-4}`$ at the most sensitive probe. Omitting the extra background changes it by about $`0.016`$. These two deliberate changes test whether the comparison can detect a modeling error.

## Matching layouts

For four and six photons the script represents swaps by permuting the positions of every ordering of distinct symbols. This regular action includes every permutation symmetry sector. A matching passes when every tested pair is symmetric. The second smallest eigenvalue of the average rejection operator gives the gap for these connected layouts.

| Ports | Uniform menu | Expected gap |
| --- | --- | --- |
| 4 | All three perfect matchings | 1/2 |
| 6 | Three cyclic shifts between two groups of three | 1/3 |
| 6 | The first two shifts, forming a cycle | 1/4 |

On the six-port three-setting example, restricting to a single excitation would give 1/2 and miss the smaller gap. On alternating cycles of 6, 12, 24, 48 and 96 ports a single cosine wave witnesses rejection $`\sin^2(\pi/n)`$ in each of the two settings.

These small instances check the formulas and expose particular failure modes. See the [overview](../README.md) and accompanying proofs for the general sample bounds, graph estimates and two-label argument.

## A decision with certified errors

The [six-port example](../science/six-ports.md) has a second check independent of the floating-point eigensolver. Integer group algebra multiplication certifies the spectral gap. Outward rounding followed by rational binomial sums bounds both error probabilities for 350 batches. Only the printed decimals are rounded.

## Sharp single-batch guarantees

Run `python3 verification/random_blocks.py` with the standard library. The [random-block proof](../science/random-blocks.md) starts from the [six-port coefficients](https://github.com/GoGoKo699/Photon-Mismatch-Under-Loss/blob/a0550fedbff876de21a6a6c37755a4c9d15f7091/science/sectors.md). The script takes those rows as data and checks every shape through eighteen slots by a separate method. It expands a block pass effect into sums over conjugacy classes, concatenates the cycle lists of disjoint permutations and evaluates characters by the Murnaghan–Nakayama rule. This avoids assuming independent block outcomes.

At 90% transmission the six-port minima at six, twelve and eighteen inputs are 140697/250000, 124659/220000 and 373977/680000. Only the first is attained by (4,2). The script also checks the pair benchmark, the comparison operator, the polynomial identities and rational brackets for both crossings. The induction in the proof covers larger sizes.

## Leaving a random group untouched

Run `python3 verification/holdout.py` from the repository root. The [script](holdout.py) reuses the local flag table and characters, then subtracts two averaged effects to isolate the joint risk. It checks all 77 shapes at twelve photons, the four exceptional one-block maxima and the four two-block induction bases for small retained groups. The calculation uses exact fractions. It also checks why using only the minimum local flag rate loses the ordering at twelve. The [induction](../science/holdout.md) supplies the extension to unbounded sizes.
