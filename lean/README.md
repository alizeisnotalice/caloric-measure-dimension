# Caloric measure: Lean 4 formalization

This directory formalizes the **contact-map rigidity theorem (Theorem 3)** of the revised manuscript, and selected ingredients of the other results. It does not formalize the full first-exit dimension theorems.

| Paper result | Lean coverage |
| --- | --- |
| Theorem 1 (all open sets) | Contact Jacobian block identity and the final scalar entropy-to-deficit implication. Localization at contact points, area-formula and measure-dimension passage are not formalized. |
| Theorem 2(1) and 2(2) | Both strict scalar excess inequalities, with separate constants \(1/4170\) and \(1/26000\). Neither Brownian construction or exit-law transfer is formalized. |
| Theorem 3 | Full rigidity conclusion in the stated normalized first-jet ansatz. The assumptions on the trace coefficient and spatial cancellation are expressed by evaluations of the actual Fréchet derivative. The formulation works in any real inner-product space and in particular in every finite Euclidean dimension. |
| Theorem 4 | Determinant factor envelope, aperture tangent, unique tangent parameter, positive Lambert root equation and final conditional scalar inequality. The localized \(L^p\) time-regularity argument is not formalized. |
| Corollaries 1 and 2 | Not formalized. |

## Reproduce

In this directory, using the pinned Lean 4.36.0 toolchain:

    lake exe cache get
    ./replay.sh

The script builds all project modules, checks the independently transcribed Theorem 3 statement in [Audit.lean](Audit.lean), rejects nonstandard axiom dependencies on the 12 named declarations, and replays each compiled module with Lean's checker. Only propext, Classical.choice and Quot.sound are allowed. No generated object files are checked in.

The result is checked relative to the stated real-analysis and contact-jet assumptions, not a formalization of the complete preprint.
