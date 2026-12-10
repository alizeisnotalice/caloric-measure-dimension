# A uniform dimension gap and a supercritical example for caloric exit measure

**Authors:** Yibo Peng · Haotian Tang · Zhihao Zheng (alphabetical by family name)

This research manuscript studies finite Brownian first-exit laws from arbitrary open space-time sets. In every space dimension $n\ge 1$ it gives

$$
 n+1+\frac{1}{4170}<d_{\mathrm{cal},n}\le n+\frac{4}{3}.
$$

Here $d_{\mathrm{cal},n}$ is the supremum of the upper parabolic Hausdorff dimension of the finite first-exit law. The upper bound uses a space-time contact argument. The stronger quantitative lower bound comes from an intermittent Cantor obstacle with a fixed pole and a deterministic deadline. A separate bounded connected example works at every pole in both clocks and answers Badger–Genschaw Question 6.4 negatively in spatial dimensions one and two.

**Read:** [Paper (PDF)](paper/paper.pdf) · [LaTeX source](paper/main.tex) · [Proof roadmap](blueprint/README.md) · [Theorem map](blueprint/THEOREMS.md) · [Reproduction guide](REPRODUCE.md)

For the additional analytic notes and checks, see the [revision supplement](supplement/revision/README.md).

**Lean 4:** [Theorem 3 and supporting lemmas](lean/README.md) are machine-checked. The full caloric exit-measure bounds and the packing construction are not yet formalized.

## Main results

| Paper | Statement |
| --- | --- |
| Theorem 1: universal upper bound | In every space dimension $n \ge 1$, the finite first-exit measure from an arbitrary open space-time set has a full Borel carrier of parabolic Hausdorff dimension at most $n+4/3$. The same bound holds for the adjoint clock. |
| Theorem 2: lower examples | The fixed-pole example gives the explicit excess above. Separately, a bounded connected domain in the Badger–Genschaw class gives a positive excess at every pole in either clock. |
| Theorem 3: contact-map rigidity | Uniqueness within the normalized first-jet, single-opening ansatz. |
| Theorem 4: local time regularity | On open patches with $\\partial_tG\\in L^p_{\\mathrm{loc}}$ for $p>1$, the upper dimension is at most $n+2/W_0(e^2)$. |
| Packing counterexample | One full exit law has upper Hausdorff dimension $n$ and every positive-mass set has packing dimension $n+2$. |

Here dimension is measured in the parabolic metric, not the Euclidean metric. The paper does not determine the optimal dimension.

## Repository guide

| Path | Contents |
| --- | --- |
| [`paper/`](paper/) | Manuscript PDF and TeX sources. |
| [`blueprint/`](blueprint/) | Reading order, proof dependencies, and theorem-to-evidence map. |
| [`supplement/`](supplement/README.md) | Detailed analytic proofs, numerical certificates, and recorded outputs. |
| [`REPRODUCE.md`](REPRODUCE.md) | PDF build and certificate replay instructions, with the scope of each check. |

The complete arguments are in the manuscript and supplement. The Python checks cover specific calculations; the [Lean 4 development](lean/README.md) covers Theorem 3 and selected supporting lemmas.
