# The physics behind the batch cost

An imperfect source and an imperfect detector can leave the same two counts. A split pair produces them directly. A bunched pair can mimic that record if one photon goes missing and the empty detector adds a count. Across many pairs the fluctuations of this background can hide the signal.

| Question | Where to read |
| --- | --- |
| Which states qualify as perfectly indistinguishable? | [Decision problem and theorem](model.md) |
| How do we recognize a bad batch without seeing the internal modes? | [Pair test and reference setting](test.md) |
| Why can a third wiring layout matter? | [Expansion and two-layout obstruction](layouts.md) |
| What happens at a concrete operating point? | [Six ports and 350 batches](six-ports.md) |
| Could an interferometer spanning all batches avoid the penalty? | [Joint measurement lower bound](converse.md) |
| What keeps bunching from defeating that bound? | [Optical count ratios and Poisson entropy](smoothing.md) |
| Which wiring is better for a conclusive flag without background? | [Sharp comparison of pairs and six-ports](random-blocks.md) |
| How much risk remains on ports we keep untouched? | [Sharp hidden-split bound and exceptions](holdout.md) |
| Which ingredients come from earlier results? | [Sources and comparisons](../references/README.md) |

For the short route, follow the example, pair test and lower bound. The layouts and count inequality supply the two main proof steps. The [finite checks](../verification/README.md) cover detector probabilities, small wiring graphs and optical counting statistics.

At unit transmission an extra count alone cannot change a bunched pair into one photon at each port. With zero background a lost photon cannot do so either. When both imperfections are present, fixed positive rates force the batch count to grow linearly with the number of ports at fixed defect and confidence. Each batch itself contains that many photons.
