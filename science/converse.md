# Why joint passive optics cannot beat the rate

Consider a block of $`N`$ photons, possibly from many batches. The receiver can mix them all and retain every count. We will bound the relative entropy between its records for two sources. The harder source uses only two orthogonal internal states, called blue and red. All red photons can interfere with each other.

## Two sources suffice

Under the null every photon is blue. Under the alternative each is independently red with probability $`x=4\varepsilon/n`$. Even the event of exactly one red photon in a batch is enough to meet the [defect promise](model.md). Each placement then has symmetric weight $`1/n`$, by projecting onto the normalized sum of the placements. Thus

```math
\begin{aligned}
1-F &\ge (n-1)x(1-x)^{n-1}\\
&\ge 4\varepsilon(1-1/n)^n\ge\varepsilon .
\end{aligned}
```

Here $`x\le 1/n`$ and $`(1-1/n)^n`$ increases from $`1/4`$ (differentiate its log for real $`n\ge2`$).

With no red photon in the entire budget the two experiments coincide. A test with both errors at most $`\delta`$ must satisfy

```math
(1-x)^{nT}(1-\delta)\le\delta .
```

Since $`-\log(1-x)\le 2x`$, this forces $`T\ge\log((1-\delta)/\delta)/(8\varepsilon)`$. This bound includes lossless or background-free operation.

## Reveal the blue survivors

Now suppose $`q=1-\eta\gt 0`$ and $`d\gt 0`$. Uniform loss can move before a passive network. In its vacuum beam splitter dilation the same spatial unitary acts on the environment ports, which disappear on taking the partial trace. With one photon per input, the surviving inputs therefore form a classical random subset.

Give the observer the set $`G`$ of surviving blue inputs. Its indicators have probabilities $`\eta`$ under the null and $`\eta(1-x)`$ under the alternative. The relative entropy of alternative to null for this set is at most $`N\eta x^2/q`$, by bounding Bernoulli divergence by chi-square.

Given $`G`$, the remaining inputs $`L`$ are empty under the null. Under the alternative each independently holds a surviving red photon with probability

```math
t=\frac{\eta x}{q+\eta x},\qquad
\mathbb E_1 |L|=N(q+\eta x).
```

Let $`K`$ count the red outputs and $`Z`$ the independent Poisson background. Give the observer $`Y=K+Z`$ along with $`G`$. These data simulate the real record. Conditional on $`G`$, generate the blue interference pattern for that input set and add it to $`Y`$. Orthogonal species live in separate Fock factors, so this addition retains all interference within each species. The simulation uses the same rule under both hypotheses. Revealing the red locations would break this argument.

## The cost of the hidden red photons

The [count inequality](smoothing.md) proves for every passive isometry that

```math
D(P_{Y\mid G}\Vert P_Z)\le
\frac{|L|t^2}{d(1-t)} .
```

Here the first law is under the alternative, and $`D`$ is relative entropy in nats. The essential feature is quadratic dependence on a small occupancy, even when many red photons bunch. Taking the alternative expectation gives

```math
\mathbb E_1 D(P_{Y\mid G}\Vert P_Z)
\le \frac{N\eta^2 x^2}{qd}.
```

By the chain rule for $`(G,Y)`$ and data processing, the block record costs at most

```math
N x^2\left(\frac{\eta}{q}+
\frac{\eta^2}{qd}\right).
```

The bound is uniform over network size and wiring. Conditional on the past, each fresh block obeys it with its realized size. Random decisions use the same kernel given either history. Summing the conditional divergences costs at most the expression above with $`N=nT`$, since the total number of photons is bounded on every path. A stopped experiment can be padded with deterministic empty records.

## Convert information to batches

Data processing to the reject bit forces divergence at least

```math
(1-2\delta)\log\frac{1-\delta}{\delta},
```

by monotonicity of binary divergence when the rejection probabilities are at least $`1-\delta`$ and at most $`\delta`$, respectively. For $`\delta\le1/3`$ this is at least a positive constant times $`\log(1/\delta)`$. Substituting $`x=4\varepsilon/n`$ gives

```math
T=\Omega\!\left(
\frac{nqd}{\varepsilon^2}\log\frac1\delta
\right).
```

The larger of this and the no-red bound is at least half their sum. Together with the [pair test](test.md) this proves the claimed order. The witness is a product of identical mixed single-photon states. The bound therefore remains valid with that promise. It makes no assertion for a promise of pure product inputs or detectors that resolve the internal modes.
