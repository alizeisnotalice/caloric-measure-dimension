# Theorem map for the revised draft

| Result | Scope | Proof and checks |
| --- | --- | --- |
| Theorem 1 | Arbitrary open set and either clock: upper Hausdorff dimension at most \(n+4/3\). | [Main article](../paper/main.tex), basic contact-map estimate. |
| Theorem 2(1) | One fixed pole per dimension, \(d_{\mathrm{cal},n}>n+1+1/4170\). | [Lower construction](../paper/screen.tex), [renewal proof and certificate](../supplement/revision/proofs/shorter-renewal.md). |
| Theorem 2(2), Corollary 1 | One bounded connected domain per dimension, every pole and both clocks; negative answer in dimensions one and two to Badger–Genschaw Question 6.4. | [Bounded construction](../paper/extensions.tex), [regularity and first hits](../supplement/revision/proofs/bounded-all-poles.md), [Perron identification](../supplement/revision/proofs/regular-extremizer.md). |
| Theorem 3 | Uniqueness only among normalized first-jet contact maps in the stated ansatz. | [Main article](../paper/main.tex), algebraic calculation. |
| Theorem 4 | Improved upper bound \(n+2/W_0(e^2)\) on patches with \(\partial_tG\in L^p_{\mathrm{loc}}\), \(p>1\). | [Time-regular proof](../paper/time-regular.tex), localized determinant and curvature estimates. |
| Corollary 2 | Upper Hausdorff dimension \(n\) and packing dimension \(n+2\) on every positive-mass set of a single exit law. | [Packing construction](../paper/extensions.tex), [additional notes](../supplement/revision/proofs/packing-extreme-exit.md). |

[Replay the arithmetic](../supplement/revision/README.md). The scripts do not prove the analytic transfer statements.

[Lean coverage and independent replay](../lean/README.md): Theorem 3 is formalized; the other main results have only selected ingredients or no Lean coverage.
