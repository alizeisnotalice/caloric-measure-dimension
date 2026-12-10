# Theorem-to-evidence map

The theorem numbers below follow the [manuscript in this repository](../paper/paper.pdf). The scripts check only the calculations listed in the last column.

| Paper item | Analytical proof | Computation and scope |
| --- | --- | --- |
| Theorem 1: upper carrier dimension at most $n+4/3$ for every $n\ge1$, including the adjoint clock | [Paper, §§2–3](../paper/main.tex); [contact map and integrated deficit](../supplement/proofs/dimension-independent-gap.md). | [Contact Jacobian](../supplement/computation/contact-jacobian.py) checks 72 exact determinant and trace examples. The general identity, area-formula argument and limiting steps are in the text. |
| Theorem 2: fixed-pole lower example with exit by time 7; submeasure mass $>2^{-15}$ and small-ball exponent $n-1+s_\star$ up to the stated logarithmic factor | [Paper, §4](../paper/screen.tex); [release parameters, transfer and mass bounds](../supplement/proofs/short-spacing.md). | [Short-spacing certificate](../supplement/computation/short-spacing.py) checks the directed quadrature and explicit numerical margins, including $s_\star>2+1/11655$. The passage from the stages to the limiting Brownian exit law is an analytical proof. |
| Half-space benchmark and two-sided inequality for $d_{\mathrm{cal},n}$ | [Paper, §5](../paper/screen.tex). The half-space benchmark uses the reflection principle and Gaussian density; the two-sided inequality combines the two theorems. | No additional script required for these deductions. |
