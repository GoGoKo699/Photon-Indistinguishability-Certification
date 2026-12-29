# From a photon pair to a certification limit

The first 13 milestones assemble the optical and statistical model. The next 17 follow the test, its six-port application and the proof that joint passive measurements cannot improve its order. Section numbers refer to [Tichy’s tutorial](https://arxiv.org/pdf/1312.4266v2). The [bridge](ANCHOR.md) translates its optical conventions.

## Background and preliminaries

### M01 · What does a photon carry?

Separate each input port from the unresolved wave packet. Give every internal tensor slot a physical meaning.

Starting point · [Decision model](../science/model.md) · Tichy §2.2

### M02 · Why can two histories cancel?

Add amplitudes for two assignments to split outputs and track the beam splitter sign.

Builds on M01 · [Pair test](../science/test.md) · Tichy §2.2

### M03 · What changes for orthogonal labels?

Explain why the two assignments leave different internal records. Recover a one-half split probability.

Builds on M02 · [Pair test](../science/test.md) · Tichy §2.2

### M04 · How do photons share a port?

Normalize the two-photon state and identify the square root that appears on removal.

Builds on M02 · [Count inequality](../science/smoothing.md) · Tichy §3.2

### M05 · What does a many-port device preserve?

Connect orthonormal input columns, row mass at most one and the role of vacuum inputs.

Builds on M01, M04 · [Count inequality](../science/smoothing.md) · Tichy §3.1

### M06 · Which photons can interfere?

Combine amplitudes within a species and add counts across orthogonal species. Set up the two-color experiment.

Builds on M03, M05 · [Joint bound](../science/converse.md) · Tichy §3.2

### M07 · What is a swap sign?

Interpret symmetry and antisymmetry as orthogonal outcomes on two internal slots. With zero background, explain why a split detects the antisymmetric outcome only if both photons survive.

Builds on M02, M03 · [Pair test](../science/test.md) · Tichy §2.2

### M08 · How do swaps define the target?

Use permutation averaging to project onto symmetric vectors. Distinguish support there from a permutation-invariant mixture. Project a single tag at a specified site onto its equal superposition over all sites and recover symmetric weight $`1/n`$.

Builds on M07 · [Decision model](../science/model.md) · Tichy §3.2

### M09 · Which correlations are allowed?

Contrast arbitrary dependence inside one batch with independence between launches. Explain why a test can be repeated.

Builds on M08 · [Decision model](../science/model.md)

### M10 · What can a counter change?

Decompose a recorded number into a binomial survivor count and independent Poisson additions.

Builds on M04 · [Pair test](../science/test.md)

### M11 · What does a decision cost?

Connect the two error probabilities to a budget of launched batches, including controls.

Builds on M09, M10 · [Decision model](../science/model.md)

### M12 · How does a simulation bound information?

Use data processing and conditional relative entropy to compare a hidden record with the visible counts.

Builds on M06, M11 · [Joint bound](../science/converse.md)

### M13 · What is the complete experiment?

Trace a photon from source through a spatial unitary, loss and counting to the decision. Identify all resources available in the lower bound.

Builds on M05, M08, M12 · [Decision model](../science/model.md) · Tichy §3.1

## Narrative and innovation

### M14 · Why keep only exact coincidences?

Derive the two error paths for a bunched pair and explain why a dark count alone is harmless at unit transmission.

Builds on M07, M10, M13 · [Pair test](../science/test.md) · Tichy §2.2

### M15 · What survives correlated inputs?

Condition on the joint swap signs and identify precisely which randomness remains independent. For two disjoint arrays, compare the expectation of the product of flag effects with the product of their expectations.

Builds on M09, M14 · [Pair test](../science/test.md) · [Two arrays](ANCHOR.md#what-changes-when-a-single-record-must-be-conclusive)

### M16 · Why can a random pairing work?

Factor a permutation into two involutions and bound its action by the probability of any minus sign. In the zero-background setting, fix the input before drawing a uniform wiring. Explain how averaging the resulting flag operator makes it scalar on each permutation symmetry type.

Builds on M08, M15 · [Pair test](../science/test.md) · [Random wiring](../science/random-blocks.md)

### M17 · What does the third layout add?

Translate a wiring graph into an exchange operator and identify the imported spectral-gap theorem.

Builds on M08, M15 · [Fixed layouts](../science/layouts.md)

### M18 · Why is mean energy insufficient?

Follow the projection losses to relate the graph gap to the probability of rejection in a whole layout.

Builds on M17 · [Fixed layouts](../science/layouts.md)

### M19 · What hides from two layouts?

Construct a slowly varying excitation on a path or cycle. Connect edge differences to transcript indistinguishability.

Builds on M17, M18 · [Fixed layouts](../science/layouts.md)

### M20 · Which score bounds the miss rate?

Retain one possible extra success per batch in a coupled comparison and explain why its lower tail controls the physical score.

Builds on M15, M16, M18 · [Pair test](../science/test.md)

### M21 · Can the source be its own reference?

Use the bypass to reproduce the false-alarm probability. Explain why directions of disagreement are fair under the null.

Builds on M10, M20 · [Pair test](../science/test.md)

### M22 · How does confidence affect cost?

Connect background fluctuations and rare defects to the two terms of the batch count. Amplify confidence by majority.

Builds on M11, M20, M21 · [Pair test](../science/test.md)

### M23 · How does this work at six ports?

Connect a polynomial on permutations to a certified gap and compute the two binomial tails with outward rounding. Then switch off the background and use one Fourier array. Check why the five labels 0, 0, 1, 2, 4 give a conclusive flag. Compare the minimum response per unit symmetry deficit, $`0.562788`$, with the random-pair value $`0.486`$ at 90% transmission.

Builds on M16, M18, M20, M22 · [Six ports with background](../science/six-ports.md) · [Fourier blocks](../science/random-blocks.md) · Tichy §3.7.1

### M24 · Which source challenges every device?

Show how independent weak admixtures of just one orthogonal mode create the required symmetry deficit.

Builds on M06, M08, M13 · [Joint bound](../science/converse.md)

### M25 · What may a stronger observer see?

Reveal only blue survivors. Derive the conditional red occupancy and cost of the revealed information.

Builds on M12, M24 · [Joint bound](../science/converse.md)

### M26 · How does one remove a red photon?

Relate a bunched output to input sets with one fewer photon. Explain why a positive successor needs a positive predecessor.

Builds on M04, M05, M25 · [Count inequality](../science/smoothing.md) · Tichy §3.2

### M27 · Why does the second moment stay small?

Count exchanges in the subset basis. Recover the one-input equality and the role of the squared row masses.

Builds on M26 · [Count inequality](../science/smoothing.md)

### M28 · How does the background hide information?

Turn the forward count ratio into a conditional expectation. Use Poisson entropy and Jensen to control the entire record.

Builds on M12, M26, M27 · [Count inequality](../science/smoothing.md)

### M29 · Can joint processing evade the bound?

Sum conditional divergences over blocks and pass to the final bit. Use the no-red event on the noise boundary.

Builds on M24, M25, M28 · [Joint bound](../science/converse.md)

### M30 · When does a larger batch cost more?

Combine the test and converse. Locate the crossover, explain both limiting cases and separate testing from general fidelity estimation.

Return to a single launch without background. At twelve inputs, count ten within-array contrasts among eleven independent tag contrasts. Multiply $`0.623295`$ by $`10/11`$. Trace how the symmetrizer bound controls every other nonsymmetric sector. Explain why a comparison of two wiring schemes leaves the best possible passive receiver open.

Now leave one array untouched. Count only the five contrasts inside it. Use the [hidden-split proof](../science/holdout.md) to compare the two-box sectors and explain why exposing one more tested block multiplies the bound.

Builds on M19, M22, M23, M29 · [Decision model](../science/model.md) · [Correlated blocks](../science/random-blocks.md)
