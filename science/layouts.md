# Why three fixed pairings suffice

With two wiring layouts, each port has at most two neighbors. A slowly varying excitation can travel around the resulting path or cycle with scarcely any change under a tested swap. A third neighbor allows an expander graph. The key step is to turn expansion into a lower bound on seeing **at least one** coincidence in a single layout.

Start with the [source and measurement model](model.md). The [matching test](test.md) allows a fresh random pairing. Here the device stores a small menu once, before the unknown source is chosen. Each batch uses one layout. A layout is a matching on the same labeled ports, possibly with idle ports. Relabeling the inputs changes the layout if it changes the pairs.

## Statement

For every $`n\ge 2`$ there are three fixed matchings, each with $`\lfloor n/2\rfloor`$ pairs, such that a uniform independent choice gives

```math
\Pr(K\ge 1)\ge c(1-F),\qquad
c=\frac{\lambda}{12(32+\lambda)}.
```

Here $`K`$ counts antisymmetric pair outcomes and $`F`$ is the weight of the fully symmetric internal subspace. Write $`\kappa=3-2\sqrt{2}`$. A common choice for all sizes is $`\lambda=\kappa/(16+4\kappa)`$. For even sizes one may take $`\lambda=\kappa`$. Layouts may repeat for small sizes. These are conservative guarantees.

With ideal detectors and independent batches of the same state, reject on the first coincidence. A symmetric source passes with certainty. If $`1-F\ge\varepsilon\gt 0`$, the chance of passing all $`B`$ trials is at most

```math
(1-c\varepsilon)^B \le e^{-Bc\varepsilon}.
```

Thus for fixed defect and error tolerance the required batch count stays bounded as the number of photons grows. For **any two fixed layouts**, this is impossible even with arbitrary decisions based on the full noiseless pair records. The converse needs only two orthogonal internal levels.

## From a graph to a detection probability

Let $`M_1,M_2,M_3`$ be the three matchings and $`G`$ their multigraph union. Count repeated edges with multiplicity. Its unnormalized Laplacian has energy $`\sum_{ij\in E(G)}|x_i-x_j|^2`$. Suppose its second eigenvalue is at least $`\lambda\gt 0`$. For the swap $`S_e`$ on edge $`e`$ put

```math
Q_e=(I-S_e)/2,\qquad H=\sum_{e\in E(G)}Q_e.
```

The edge swaps of a connected graph generate all permutations. Hence the kernel of $`H`$ is exactly the symmetric subspace, with projector $`\Pi`$. The [interchange-process theorem of Caputo, Liggett and Richthammer, Theorem 1.1](https://arxiv.org/abs/0906.1238) gives

```math
H\ge\gamma(I-\Pi),\qquad \gamma=\lambda/2.
```

Indeed the positive interchange Laplacian in the regular representation is the sum of $`I-S_e`$ over edges. Its gap equals the graph gap. The regular representation contains every irreducible permutation representation, so the same lower bound applies on every nontrivial component of the internal tensor space. The factor of two comes from the normalization of $`Q_e`$. This argument allows arbitrary multiplicities and arbitrary correlations among the photons.

That inequality controls the mean number of coincidences. A rare event with many simultaneous coincidences could in principle account for a large mean. We need the pass projectors of entire matchings,

```math
P_r=\prod_{e\in M_r}(I-Q_e),\qquad
D=\frac13\sum_{r=1}^{3}(I-P_r).
```

The products within each matching commute. The observed probability is $`\mathrm{Tr}(\rho D)`$. We give the projection argument explicitly for the full symmetric subspace, following the detectability and union-bound method of [Zhu, Li and Chen, Sec. 4.3](https://arxiv.org/abs/2206.15292).

Take a unit vector $`\psi`$ orthogonal to that subspace. **Only in the proof**, apply all local pass projectors, ordered by layout. List their edge occurrences as $`e_1,\ldots,e_N`$. Set $`\psi_0=\psi`$ and

```math
\psi_j=(I-Q_{e_j})\psi_{j-1},\qquad
d_j=\|\psi_j-\psi_{j-1}\|.
```

Orthogonality of each projection gives the total squared norm loss

```math
L=\sum_j d_j^2=1-\|\psi_N\|^2.
```

Immediately after step $`i`$ the corresponding defect vanishes. Any later disjoint projection contracts its norm by commutation. Each later incident projection can increase it by at most the norm of that step's change. Thus

```math
\|Q_{e_i}\psi_N\|\le
\sum_{\substack{j\gt i\\ e_j\cap e_i\ne\varnothing}}d_j .
```

An edge meets at most four other occurrences, two per endpoint outside its own matching. Cauchy–Schwarz costs a factor of four, and each squared change is counted at most four times. Every pass projector preserves the orthogonal complement of the symmetric subspace. Therefore

```math
\gamma(1-L)\le\langle\psi_N,H\psi_N\rangle
=\sum_i\|Q_{e_i}\psi_N\|^2\le 16L.
```

To relate the loss to the actual one-layout trial, write $`\phi_0=\psi`$ and $`\phi_r=P_r\phi_{r-1}`$. Then $`\phi_3=\psi_N`$. The changes $`u_r=\phi_{r-1}-\phi_r`$ lie in the range of $`I-P_r`$ and obey $`\sum_r\|u_r\|^2=L`$. Telescoping and taking real parts gives

```math
\begin{aligned}
L/2 &\le 1-\sqrt{1-L}\\
&\le \mathrm{Re}\langle\psi,\psi-\phi_3\rangle\\
&=\sum_r\mathrm{Re}\langle(I-P_r)\psi,u_r\rangle\\
&\le \sqrt{3\langle\psi,D\psi\rangle L}.
\end{aligned}
```

Consequently $`\langle\psi,D\psi\rangle\ge L/12\ge\gamma/[12(16+\gamma)]`$. Since $`D`$ annihilates the symmetric subspace, this proves $`D\ge c(I-\Pi)`$, including for states with coherence between the two subspaces.

## Choosing the layouts at every size

**Even sizes.** [Marcus, Srivastava and Spielman, Theorem 1.1](https://arxiv.org/abs/1505.08010) guarantee three perfect matchings across an equal bipartition whose union has second largest adjacency eigenvalue at most $`2\sqrt{2}`$. Degree three gives Laplacian gap at least $`\kappa`$. For two vertices simply repeat the only pair. Parallel edges in different layouts pose no difficulty. This is an existence result for the wiring. A proposed menu can be checked offline by computing the graph gap. The batch bound makes no claim about the cost of finding optimal wiring.

**Odd sizes.** For three vertices use the three edges of a triangle separately. For odd $`n\ge 5`$ take the even construction on $`n-3`$ vertices. Replace a single occurrence $`ab`$ of color 1 by a path $`a,x,y,z,b`$ with new vertices $`x,y,z`$. Give the four successive edges colors 1, 2, 3, 1. No color repeats at a vertex. Each matching gains one edge and leaves exactly one port idle.

For a scalar function on the enlarged graph, subtract its mean over the old vertices. Let $`V`$ be the sum of squared centered values on old vertices, $`E`$ the new graph energy and $`E_p`$ the energy on the path. The removed edge costs at most $`4E_p`$ by Cauchy–Schwarz. Hence $`\kappa V\le E-E_p+4E_p\le 4E`$. Write the centered values as $`f_v`$. Bounding $`x,z`$ from their nearer endpoints gives

```math
|f_x|^2+|f_z|^2
\le 2(|f_a|^2+|f_b|^2)+2E_p.
```

For $`y`$ use the two-edge path from each endpoint and average the bounds, obtaining $`|f_y|^2\le |f_a|^2+|f_b|^2+2E_p`$. The sum of squared deviations from the overall mean can only be smaller than or equal to the value at the chosen center. It is at most

```math
4V+4E_p\le (16/\kappa+4)E.
```

This proves the claimed odd-size gap by the variational principle.

## Why two layouts fail

Let $`|j\rangle`$ have one internal excitation at port $`j`$ and the other photons in the same orthogonal level. A unit vector $`|v\rangle=\sum_j v_j|j\rangle`$ with $`\sum_j v_j=0`$ has zero symmetric weight. On this span, a swap interchanges two coefficients, so

```math
\langle v|Q_{ij}|v\rangle=|v_i-v_j|^2/2.
```

If the union is disconnected, take the coefficients constant on components with zero overall sum. Both layouts then see zero coincidences with certainty.

For two vertices any antisymmetric pair gives a rejection probability at most one, sufficient for the bound below. For three or more vertices a connected union of two matchings is a path or cycle. Order the vertices along it, indexing from zero, and choose $`v_j=e^{2\pi i j/n}/\sqrt n`$. Every tested edge has the same difference magnitude, including the closing edge of a cycle. In either layout the union bound gives

```math
\Pr_v(K\ge 1)
\le \frac12\sum_{ij\in E(G)}|v_i-v_j|^2
\le 2\sin^2(\pi/n)\le 2\pi^2/n^2.
```

For a symmetric state $`\rho_0`$ take the fresh-batch alternative $`\rho_1=(1-\varepsilon)\rho_0+\varepsilon|v\rangle\langle v|`$ with $`0\lt\varepsilon\le1`$. Its symmetric weight is exactly $`1-\varepsilon`$. Couple the two experiments with identical layout choices and decision randomness until the first coincidence. On the all-pass branch the pair records coincide. If the bunched output ports are also recorded, each passing beam splitter has a fair output direction independent of the internal state, so these directions can be coupled as well.

In $`B`$ batches the transcript distributions have total variation distance at most $`2\pi^2 B\varepsilon/n^2`$, even if the choice between the two fixed layouts uses earlier outcomes. If both error probabilities are at most $`\delta\lt 1/2`$, their distance must be at least $`1-2\delta`$. Hence

```math
B\ge \frac{(1-2\delta)n^2}{2\pi^2\varepsilon}.
```

The hard source depends on the fixed menu and works for either choice in it. A fresh random relabeling over many possible pairings lies outside this two-layout restriction.
