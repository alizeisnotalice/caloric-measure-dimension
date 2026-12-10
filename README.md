# A uniform dimension gap and a supercritical example for caloric exit measure

**Authors:** Yibo Peng · Haotian Tang · Zhihao Zheng (alphabetical by family name)

This research manuscript studies finite Brownian first-exit laws from arbitrary open space-time sets. In every space dimension $n\ge 1$ it gives

$$
 n+1+\frac{1}{11655}<d_{\mathrm{cal},n}\le n+\frac{4}{3}.
$$

Here $d_{\mathrm{cal},n}$ is the supremum of the upper parabolic Hausdorff dimension of the finite first-exit law. The upper bound uses a space-time contact argument. The lower bound comes from an intermittent Cantor obstacle with a fixed pole and a deterministic deadline.

**Read:** [Paper (PDF)](paper/paper.pdf) · [LaTeX source](paper/main.tex) · [Proof roadmap](blueprint/README.md) · [Theorem map](blueprint/THEOREMS.md) · [Reproduction guide](REPRODUCE.md)

## Main results

| Paper | Statement |
| --- | --- |
| Theorem 1: universal upper bound | In every space dimension $n \ge 1$, the finite first-exit measure from an arbitrary open space-time set has a full Borel carrier of parabolic Hausdorff dimension at most $n+4/3$. The same bound holds for the adjoint clock. |
| Theorem 2: explicit lower example | In every space dimension $n \ge 1$, a fixed-pole domain with exit by time seven has a first-exit submeasure of mass greater than $2^{-15}$ obeying the paper's small-ball estimate. In particular, $d_{\mathrm{cal},n}>n+1+1/11655$. |

Here dimension is measured in the parabolic metric, not the Euclidean metric. The paper does not determine the optimal dimension.

## Repository guide

| Path | Contents |
| --- | --- |
| [`paper/`](paper/) | Manuscript PDF and TeX sources. |
| [`blueprint/`](blueprint/) | Reading order, proof dependencies, and theorem-to-evidence map. |
| [`supplement/`](supplement/README.md) | Detailed analytic proofs, numerical certificates, and recorded outputs. |
| [`REPRODUCE.md`](REPRODUCE.md) | PDF build and certificate replay instructions, with the scope of each check. |

The proof is presented in the manuscript and supplement. The Python checks cover specific calculations; this repository does not contain a Lean formalization.
