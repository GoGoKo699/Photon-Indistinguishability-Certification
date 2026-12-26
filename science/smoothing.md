# What Poisson counts can hide

Send identical photons through an isometry $`U`$ of spatial modes. Each input in $`L`$ independently contains one photon with probability $`0\lt t\lt1`$ and is empty otherwise. All other inputs are vacuum. Let $`K`$ be the full output pattern. For independent background $`Z`$ with independent Poisson coordinates of mean $`d\gt0`$, we prove

```math
D(P_{K+Z}\Vert P_Z)
\le \frac{t^2}{d(1-t)}\sum_j R_j^2
\le \frac{|L|t^2}{d(1-t)},
```

where $`R_j=\sum_{i\in L}|U_{ji}|^2`$. Each row mass is at most one by isometry, and summing row masses gives $`|L|`$. The [converse](converse.md) applies this inequality to red photons conditional on the blue survivors.

## Removing one photon

Write $`p(k)=\Pr(K=k)`$, and let $`e_j`$ add one count at port $`j`$. The quantity we need is

```math
r_j(k)=(k_j+1)\frac{p(k+e_j)}{p(k)}
\quad\text{when }p(k)\gt0 .
```

The factor $`k_j+1`$ counts the photons that could be removed from a bunched output. We first show that a positive numerator implies a positive denominator, and that

```math
\mathbb E r_j(K)^2\le\frac{t^2}{1-t}R_j^2 .
```

Index columns of the many-photon isometry $`V`$ by subsets $`X\subseteq L`$. Column $`X`$ is the normalized outgoing state for one photon at each input in $`X`$. Its row $`v_k`$ at output $`k`$ vanishes outside columns of cardinality $`s=\sum_j k_j`$. Each subset of that size has probability $`w_s=t^s(1-t)^{|L|-s}`$, so $`p(k)=w_s\|v_k\|^2`$.

Fix output $`j`$ and set $`u_i=U_{ji}`$. Define the matrix $`B`$ on subsets by $`B_{X,X\cup\{i\}}=u_i`$ for $`i\notin X`$, with other entries zero. Annihilating one outgoing photon gives

```math
\sqrt{k_j+1}\ v_{k+e_j}=v_k B .
```

Indeed each occupied input contributes its amplitude $`u_i`$ and leaves the column for that input removed. The square root comes from normalized number states. In particular a zero row stays zero under this upward shift. We may set $`r_j=0`$ on zero-probability patterns.

Put $`A=BB^\dagger`$. Taking squared norms and using the ratio of the weights gives

```math
r_j(k)=\frac{t}{1-t}
\frac{v_k A v_k^\dagger}{\|v_k\|^2}.
```

At the largest input size the numerator vanishes. By Cauchy–Schwarz the squared quotient is at most $`v_k A^2 v_k^\dagger/\|v_k\|^2`$. The columns of $`V`$ are orthonormal within each size. Multiplication by $`p(k)`$ and summation now yield

```math
\mathbb E r_j(K)^2\le
\left(\frac{t}{1-t}\right)^2
\sum_X w_{|X|}\|A e_X\|^2 ,
```

where $`e_X`$ is a subset basis vector.

The diagonal entry at $`X`$ is $`a_X=\sum_{i\notin X,\ i\in L}|u_i|^2`$. Every off-diagonal entry from this column replaces one occupied input by one vacant input. Different replacements give different subsets and their squared magnitudes sum to $`a_X(R_j-a_X)`$. Hence

```math
\|A e_X\|^2=a_X^2+a_X(R_j-a_X)=a_X R_j .
```

Averaging $`a_X`$ gives $`(1-t)R_j`$, proving the moment bound. One possible input attains equality. In particular dropping the denominator $`1-t`$ would fail even without multiphoton interference.

## Add the background

Let $`\mu=P_Z`$, $`Y=K+Z`$ and $`f(y)=\Pr(Y=y)/\mu(y)`$. In a record with one extra count at $`j`$, that count can come from the signal or the background. Splitting $`y_j+1`$ accordingly in the convolution gives

```math
\begin{aligned}
(y_j+1)\Pr(Y=y+e_j)
&=d\Pr(Y=y)\\
&\quad+\sum_k p(k)r_j(k)\mu(y-k).
\end{aligned}
```

Take negative arguments of $`\mu`$ to have mass zero. The support property proved above justifies the signal term. Dividing by $`\Pr(Y=y)`$ gives

```math
d\left(\frac{f(y+e_j)}{f(y)}-1\right)
=\mathbb E[r_j(K)\mid Y=y] .
```

The product Poisson entropy inequality below and conditional Jensen imply

```math
\begin{aligned}
D(P_Y\Vert\mu)
&\le d\sum_j\mathbb E_\mu
\frac{(f(y+e_j)-f(y))^2}{f(y)}\\
&\le \frac1d\sum_j\mathbb E r_j(K)^2 .
\end{aligned}
```

This proves the claim. The support condition matters. An always-present single photon at a deterministic output would have zero forward ratio on its support but would change the observed distribution.

## Entropy inequality used above

This is a quadratic consequence of the modified logarithmic Sobolev inequality for Poisson measures. See the [source notes](../references/README.md). Here is a derivation for the functions needed here.

Let $`Z_s`$ be a vector of independent Poisson processes at time $`s`$, each of rate $`d`$. Write $`h_s(y)=\mathbb E f(y+Z_{1-s}')`$ for an independent increment and $`H(s)=\mathbb E[h_s(Z_s)\log h_s(Z_s)]`$. The density $`f`$ is a finite sum of products of falling factorials divided by powers of $`d`$, by expanding the convolution. It is bounded below by the probability of the empty input. Polynomial growth and finite Poisson moments justify differentiating the sums.

For $`\Delta_j h(y)=h(y+e_j)-h(y)`$ the Poisson generator is $`d\sum_j\Delta_j`$, and $`\partial_s h_s=-d\sum_j\Delta_j h_s`$. Applying both derivatives to $`H`$ gives

```math
H'(s)=d\sum_j\mathbb E\,
\Phi(h_s(Z_s+e_j),h_s(Z_s)),
```

where $`\Phi(a,b)=a\log(a/b)-a+b`$. This is jointly convex as the perspective of $`u\log u-u+1`$. Averaging the independent increment inside $`\Phi`$ costs at most its average outside. Consequently

```math
H'(s)\le d\sum_j\mathbb E_\mu\,
\Phi(f(y+e_j),f(y)).
```

Use $`\log u\le u-1`$ to bound $`\Phi(a,b)\le(a-b)^2/b`$ and integrate from zero to one. Since $`H(0)=0`$ and $`H(1)=D(P_Y\Vert\mu)`$, this gives the inequality used in the proof.

For a tighter numerical check, the conditional identity shows that the forward differences here are nonnegative. For fixed second argument the function in the entropy inequality has second derivative equal to the reciprocal of its first argument. Taylor expansion from equal arguments therefore permits a factor of one half in the quadratic bound for this signal. The [finite calculations](../verification/README.md) use that refinement.
