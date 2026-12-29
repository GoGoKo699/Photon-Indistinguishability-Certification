# From a missing coincidence to a source test

Start with Malte C. Tichy, [*Interference of Identical Particles from Entanglement to Boson-Sampling*](https://arxiv.org/abs/1312.4266v2), version 2, 8 May 2014. Two short readings supply the optics. The [milestone map](MILESTONES.md) connects them to the statistical argument.

## One splitter, two histories

Read [Section 2.2, especially the calculation on page 8](https://arxiv.org/pdf/1312.4266v2#page=8). The splitter acts on the spatial mode and leaves the temporal wave packet alone. For one photon in each input, getting one photon at each output has two paths. Either both photons transmit or both reflect. At a balanced splitter the amplitudes have opposite signs.

Suppose the packets are pure and normalized, with inner product $`z`$. The unresolved split probability is

```math
p_{\rm split}=\frac{1-|z|^2}{2}.
```

The cross term has two overlaps, one per packet. When $`z=0`$ it vanishes. When the packets agree the split disappears. The [pair test](../science/test.md) replaces the product-state quantity $`|z|^2`$ by a swap expectation. This works even when the pair is entangled with the rest of the batch. The rest of the batch can correlate different pair outcomes.

Try the internal state proportional to $`|01\rangle-|10\rangle`$. Swapping the slots reverses its sign. The two photons always split in an ideal experiment. A model using only product packet overlaps could never predict probability one.

## Why three counts can be less alarming than two

A perfect pair has bunched on the left. Suppose a counter on the right adds a count. With both photons still present the record is $`(2,1)`$. If one photon is lost the record becomes $`(1,1)`$. Only the second record imitates a clean split.

There is a useful reversal. Bypass the splitter so the input to the counters is $`(1,1)`$. Ask instead for either $`(2,0)`$ or $`(0,2)`$. To first order, one original photon must be lost and the other port must acquire a dark count. The exact calculation in the [reference setting](../science/test.md#decision-with-a-reference-setting) shows that the probabilities agree even when both photons are lost. The source supplies its own reference because the input occupations are known.

## From assignments to a lower bound

Read [Sections 3.1 and 3.2](https://arxiv.org/pdf/1312.4266v2#page=13). Follow one output pattern through the two assignment rules in Sections 3.2.1 and 3.2.2. Distinguishable histories can leave separate internal records. Identical photons require the amplitudes for a given pattern to be summed before squaring.

| Tutorial object | Here | Why it matters |
| --- | --- | --- |
| Temporal wave packet | Arbitrary internal slot | Detectors ignore that slot. |
| Mode transformation | $`U_{ji}`$, input column $`i`$ to output row $`j`$ | A vacuum extension gives an isometry. |
| Bosonic transition amplitude | Entry of $`V`$ in the count proof | Its column starts from a subset of surviving inputs. |
| Normalized output occupation | $`k_j`$ | Removing a photon from $`k_j+1`$ has amplitude $`\sqrt{k_j+1}`$. |

Imagine a nearly perfect blue source with a small chance that each photon is red. The colors name two orthogonal internal modes. Blue and red counts add, but red photons still interfere with one another. Independently routing each red photon would lose bunching.

The [lower bound](../science/converse.md) grants a stronger observer the list of blue survivors. On the remaining inputs red occupations are independent before mixing. Their output counts can be correlated. The [count inequality](../science/smoothing.md) removes one photon from each possible output and bounds the resulting ratios. A Poisson entropy inequality converts that optical calculation into a limit on distinguishing two probability laws. These statistical steps and the wiring theorem are developed separately from the tutorial.

For counters with background, finish with [six ports](../science/six-ports.md). The gap of one third concerns an ideal minus sign in a defective component. The count contrast is smaller because of the detectors. The decision threshold concerns the total number of exact coincidences over all 350 launches. Keeping those three quantities distinct is the key to reading the example.

## What changes when a single record must be conclusive?

Set the dark-count rate to zero and keep 90% transmission. Read [Tichy §3.7.1](https://arxiv.org/pdf/1312.4266v2#page=23) for the phase acquired by a cyclic shift of the inputs. In a six-port Fourier array, a complete record from a symmetric source must have port labels summing to zero modulo six. Even some records with that sum cancel. For example, the five observed labels 0, 0, 1, 2, 4 would require a missing 5. The completed record has zero amplitude. The [six-port calculation](https://github.com/GoGoKo699/Photon-Mismatch-Under-Loss/blob/a0550fedbff876de21a6a6c37755a4c9d15f7091/science/sectors.md) uses all such exclusions and computes the response for each symmetry type.

Now place two arrays side by side. Imagine each array receives six equal packets, blue on the left and red on the right. Neither array can flag, although the whole input has a symmetry deficit. Fix the source first and then shuffle all twelve inputs. This can move a color difference inside an array, where interference reveals it.

For a fixed split, write $`A`$ and $`D`$ for the two flag effects on disjoint sets of slots. The probability of at least one flag is

```math
\langle A\rangle+\langle D\rangle-\langle AD\rangle.
```

The last term keeps the correlations. In the [random-block proof](../science/random-blocks.md), averaging the wiring lets us evaluate this expression one symmetry type at a time. Follow one orthogonal tag through twelve inputs. Its position has eleven independent contrasts, five within each array and one between the arrays. The latter is invisible to this split. The fraction $`10/11`$ explains why the standard sector gives a different response from a single six-port array. The remaining step is to show that no other nonsymmetric sector does worse at twelve, even though a different sector is weakest at six.

## Send one group around the detector

Tichy Section 3.7.1 derives a suppression law for an ideal Fourier multiport. Loss means that a partial record may have several possible completions. The [full rule](../science/random-blocks.md#what-to-flag) only flags records with no bright completion.

Now keep the left six untouched. Of the eleven contrasts above, the five inside the left group make that group nonsymmetric while the right group passes with certainty. The five inside the right group and the one between groups leave the left group symmetric. After the random split this gives $`5/11`$ on the standard sector. The [retained-state calculation](../science/holdout.md) explains why the standard response matters even for a state with two boxes below the first row.
