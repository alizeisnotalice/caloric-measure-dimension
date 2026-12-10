# An averaged capacity criterion and a genuine finite-hit obstruction

In the one-dimensional setting of [R47](complement-capacity.md) use the same max metric, positive-time patch, compact contact set \(F\) of mass \(m>0\), cutoff and \(U\) with \(\mu(U)\le2m\). Take the same distance boxes as in [R45](derivative-budget.md). Write \(\mathcal C\) for [R48's compact capacity](connected-obstacles.md). For each sufficiently fine selected box pick its support centre \(b_Q\) as in R47 and put
\[
D_Q=r_Q/\mathcal C(E\cap\overline B(b_Q,r_Q)),\qquad
J_\rho=\sum_Q D_Q\,\mu(B(b_Q,128r_Q)).
\]
Only levels below a fixed patch-dependent threshold are included in \(J_\rho\); the finitely many larger levels have bounded survivor-height cost. If there is an infinite weight with a positive coefficient, take the charge to be infinite. Zero mass terms can be omitted when the capacity is positive; the criterion below uses positive capacities on the selected boxes.

Suppose that for each \(7/3-1/100<s<\overline{\dim}_{H,p}(\mu|_O)\) one can choose an R35 contact compact, cutoff and centres as above with
\(\liminf_{\rho\downarrow0}J_\rho/(m\log(1/\rho))\le A<\infty\), uniformly in \(s\). Then
\[
 \overline{\dim}_{H,p}(\mu|_O)
       \le 7/3-\{48\log[2^{62}(1+A)]\}^{-1}.
\]
Indeed, by the attainment in R48 the stopped potential test in each box gives R47 (3) with its own \(D_Q\). The far integral summed with volume multiplicity at most three costs at most \(2^{42}\cdot3\cdot12\cdot2\) in units of \(m\log(1/\rho)\). Include R45's \(2^{50}\) derivative cost and \(2 J_\rho\) for the near term. On a subsequence realizing the charge bound the normalized sum of \(r_Q(V_Q+U_Q)\) is thus at most \(2^{52}(1+A)\) in the limit. R43's lower estimate is a liminf over *all* smoothing scales and applies on that subsequence. The rest is the algebra in R47. In particular a uniform bound on the scale-wise charge in units of \(\mu(U)\) suffices, with the conversion factor for the number of levels and the local mass. Uniform thickness in R47 remains a separate, directly quantified sufficient hypothesis.

### A compact screen seen by a particle from a fixed pole

Put \(a=7/16\). In elapsed coordinates start with \([0,1]\times[1,2]\). A generation \(k\) rectangle has spatial length \(a^k\) and time length \(a^{2k}\). During branching steps use two corner subintervals of relative length \(a\) in space and four evenly spaced subintervals of relative length \(a^2\) in time, including the first and last, for eight children. At unary steps keep only the lower left child. In block \(j=1,2,\ldots\), perform \(j\) branching steps then \(L_j=\lfloor j/10\rfloor\) unary steps. Let \(K\) be the intersection of the finite closed generations. Distinct level-\(k\) rectangles are at max distance at least \(a^{k-1}/8\) from each other: at the first split the normalized spatial gap is \(1/8\) and the normalized square root of the time gap is \(\sqrt{(1-4a^2)/3}>1/8\).

Give branching digits equal weight, and denote the resulting probability by \(\nu\). At every prefix with \(g\) branching steps and \(b\) unary steps one has \(b\le g/10\). Since \(8^{40}a^{99}>1\), each rectangle has mass \(8^{-g}\le a^{(9/4)(g+b)}\). For \(a^k\le r<a^{k-1}\), select one contact point per level-\(k\) rectangle meeting \(B(z,r)\); disjoint balls of radius \(a^k/32\) about them lie in \(B(z,r+a^k/32)\). Volume comparison by the cubic volume law bounds their count by \((1+32/a)^3<2^{20}\). Therefore \(\nu(B(z,r))\le 2^{20}r^{9/4}\) at every centre, also at large radii.

Take the pole \((0,0)\), closed obstacle \(K\) and the full terminal floor at elapsed time 3. Equivalently use the pole component of \(\{t<3\}\setminus K\). For the reversed heat potential \(P_\nu\), the kernel bound \(W(z)\le1/d(z,0)\) follows by optimizing the Gaussian in the nonzero spatial distance and using its spatial supremum at fixed time. On the shells \(2^{-i-1}\le d<2^{-i}\) the Frostman bound yields \(\|P_\nu\|_\infty\le 1+4\cdot 2^{20}\), since \(\sum_{i\ge0}2^{1-5i/4}<4\). At the pole \(P_\nu(0,0)>1/16\), from \(|x|\le1,\ 1\le t\le2\) in the free heat density. Stop this bounded potential as in R48 strictly after the last source time. Thus
\[
 \mu(K)\ge P_\nu(0,0)/\|P_\nu\|_\infty
             >1/[16(1+4\cdot2^{20})].
\]
Path continuity keeps the particle in the pole component up to its first hit. Every exit occurs by time 3. The support of the exit measure in an open neighbourhood of \(K\) is contained in \(K\); the terminal slice is one time unit away. These are estimates on the true exit distribution. The \(9/4\) exponent established above belongs to the reference measure \(\nu\).

### All points on the screen have many scales of small capacity

If \(k\) is a level reached with \(q\) consecutive unary steps still to come, each level-\(k\) rectangle contains all its surviving descendants in a single rectangle of diameter \(a^{k+q}\). For \(a^k/512\le r\le a^k/256\) and \(z\in K\), the closed ball meets just the parent of \(z\). The expected projected length in R48 on a rectangle of diameter \(l\) is at most \(8l\): bound it by its spatial width plus the expected Brownian range over a time interval of length \(l^2\), using the \(L^2\) maximal inequality \(E\sup_{u\le l^2}|B_u|\le2l\) and diffusivity one. Consequently
\[
       r/\mathcal C(K\cap\overline B(z,r))\ \ge\ a^{-q}/4096 .
\]
Each interval of radii shown contains a dyadic radius; radii can be chosen distinct at successive levels since \(a<1/2\). The first \(\lfloor L_j/2\rfloor\) levels starting at the beginning of each unary block have \(q\ge L_j/2\). Their asymptotic fraction of construction levels is \(1/22\), by summing the arithmetic progressions, and they give positive lower density among dyadic levels since \(\log_2(1/a)\) is fixed. For every fixed inverse-capacity threshold this entire tail of chosen levels eventually exceeds it at every point of \(K\).

Fix any compact \(F\subset K\) charged by the actual exit law, and a cutoff equal to one near \(F\), supported in a neighbourhood of \(K\) away from the terminal floor. At the beginning \(k_j\) of each unary block choose the indicated dyadic length \(r_j\). For each \(z\in F\cap\operatorname{supp}\mu\) translate by \(12r_j\) horizontally to \(w=z+(12r_j,0)\). For large \(j\) this point still lies in the cutoff plateau. The part of \(K\) in the parent of \(z\) has diameter \(a^{k_j+L_j}<r_j\). The other parents are at distance at least \(a^{k_j-1}/8>64r_j\) from \(z\). The terminal floor stays separated. It follows that \(11r_j\le d(w,\operatorname{supp}\mu)\le12r_j\). Whenever \(r_j\) is above the core level, the grid box containing \(w\) is selected by the R44 outer-band rule. Every permitted centre \(b_Q\) of that box lies on \(K\); \(B(b_Q,128r_j)\) contains \(z\) and the small test ball at \(b_Q\) only sees \(K\). Consequently the union of the near balls over these selected boxes covers \(F\cap\operatorname{supp}\mu\). At this level its charge is at least \(\mu(F)a^{-L_j}/4096\).

For **every** small \(\rho\), choose \(j\) with \(r_{j+1}<\rho\le r_j\). The length \(r_{j-1}>2\rho\) is then an outer level. The preceding bound gives
\[
 \frac{J_\rho}{\mu(F)\log(1/\rho)}
 \ \ge\ \frac{a^{-L_{j-1}}}{4096\log(1/r_{j+1})}
 \ \longrightarrow\ \infty .
\]
Indeed \(k_{j+1}=O(j^2)\) and \(L_{j-1}=\lfloor (j-1)/10\rfloor\). Translation and fixed parabolic dilation of the screen preserve the proof: choose dyadic \(r_j\) between the accordingly rescaled endpoints and the finite initial levels can be dropped. Only the plateau near \(F\) is used, so the conclusion persists for a larger cutoff. This disproves a general charge bound even after optimizing the smoothing subsequence at an arbitrary positive compact restriction of a genuine finite first-hit law. The dimension of \(\mu|_K\) is open here. No identification of \(\nu\) with this exit law is used. Physical time reflection gives the example for the other clock direction.
