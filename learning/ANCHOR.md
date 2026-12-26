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

Finish with [six ports](../science/six-ports.md). The gap of one third concerns an ideal minus sign in a defective component. The count contrast is smaller because of the detectors. The decision threshold concerns the total number of exact coincidences over all 350 launches. Keeping those three quantities distinct is the key to reading the example.
