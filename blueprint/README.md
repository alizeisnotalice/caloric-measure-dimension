# Proof roadmap

Start with the [paper](../paper/paper.pdf). This page is a reading guide, not an additional proof. See the [theorem map](THEOREMS.md) for the corresponding source files and the [reproduction guide](../REPRODUCE.md) for runnable checks.

## Upper bound: a universal gap of 2/3

1. **Survival density and localization.** Section 2 identifies the heat source with the finite exit measure. The first lemma in Section 3 localizes it to a positive-mass compact set where the survival density vanishes and has a quantitative growth bound.
2. **Contact map and entropy budget.** The [contact argument](../supplement/proofs/dimension-independent-gap.md) combines a first-contact covering with a Jacobian estimate. The integrated bound compares the logarithmic gradient energy with the source entropy.
3. **Remove the localization parameters.** Section 3 sends the smoothing scale and then the discarded mass to zero, obtaining a deficit of at least 2/3 from the ambient parabolic dimension $n+2$.

## Lower bound: a fixed-pole example above codimension one

1. **Obtain power contraction for one pair of absorbers.** The [two-point operator](../supplement/proofs/renewal-clock.md) and the [short-spacing calculation](../supplement/proofs/short-spacing.md) supply the strict sign and quantitative margin.
2. **Transfer the estimate to the actual stage hits.** Read the [point-array transfer](../supplement/proofs/uniform-array.md), [compact Cantor transfer](../supplement/proofs/static-cantor-transfer.md), and [older-window correction](../supplement/proofs/ancestral-delays.md) together with the [adapted interpolation estimate](../supplement/proofs/delayed-output-power.md).
3. **Fix a calendar and pass to the limiting exit law.** The [calendar selection](../supplement/proofs/deterministic-screen.md) and [ball estimates](../supplement/proofs/critical-gauge-screen.md) describe the mechanism. Use [Section 4 of the paper](../paper/screen.tex) and [short-spacing](../supplement/proofs/short-spacing.md) for the release's quantitative parameters and constants. Section 4 also lifts the result to every space dimension by adjoining independent Brownian coordinates.

The [supplement index](../supplement/README.md) collects the supporting proofs. Its auxiliary constructions may use different parameters from the manuscript.
