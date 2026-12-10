# A strict upper gap from the capacity of the complement in one space dimension

Work in increasing elapsed time with diffusivity one. Write \(d=\max(|x-y|,\sqrt{|t-s|})\), \(E=\Omega^c\), \(\mu\) for the finite-exit subprobability, \(S=\operatorname{supp}\mu\), and \(O\) for an open patch compactly inside the positive-time slab away from the pole \(p\). The free heat kernel \(W\) takes value zero at nonpositive lags. Suppose that for every \(b\in S\cap O\) and all sufficiently small \(r\) there is a probability \(\nu\) on \(E\cap\overline B(b,r)\) with
\[
   P_\nu(a)=\int W(z-a)\,d\nu(z)\le D/r\qquad\text{for all }a .
\]
On each compact subpatch one positive threshold for \(r\) must work for every centre there. This asks for a lower bound \(r/D\) on the capacity defined by this time-directed kernel. The potential is allowed to jump on the obstacle. Then
\[
                \overline{\dim}_{H,p}(\mu|_O)
                    \le \frac73-\frac1{48\log(2^{62}(1+D))}.                \tag{1}
\]
We assume \(\mu(O)>0\); the zero measure needs no carrier estimate. No bounds on ratios of exit masses in balls are assumed.

### Testing the smooth far part at the obstacle

Use \(G(w)=W(w-p)-\int W(w-a)d\mu(a)\ge0\) of [R35](dimension-independent-gap.md). For fixed \(b,r\) write \(\mu_{\rm near}=\mu|_{B(b,128r)}\), \(\mu_{\rm far}=\mu-\mu_{\rm near}\), and \(H(w)=W(w-p)-\int W(w-a)d\mu_{\rm far}(a)\). Thus \(0\le G\le H\) there and \(H\) is smooth near \(b\). We claim
\[
                         \int H\,d\nu\le (D/r)\mu(B(b,128r)).               \tag{2}
\]
Indeed \(P_\nu\) is bounded, backward caloric off \(\operatorname{supp}\nu\), and is identically zero later than all its source times. Stop it on interior compact exhaustions of the actual domain and clip at a deterministic time above the last source time. The process stopped in each exhaustion is a bounded martingale. In the limit a finite exit outside the near ball is separated from \(\operatorname{supp}\nu\) so the terminal values converge to \(P_\nu(Z_\tau)\). For an exit in the near ball their limsup is at most \(D/r\), including when exit and first contact with the test support coincide. At the deadline with no earlier exit they converge to zero. Brownian paths are bounded up to that deadline, so stopping times increase to the desired stopped time even in an unbounded domain. Reverse Fatou for bounded variables gives \(P_\nu(p)\le \int P_\nu\,d\mu_{\rm far}+(D/r)\mu(B(b,128r))\). Apply Tonelli to obtain (2). This argument handles a test measure on a single horizontal slice; setting \(G=0\) on that slice pointwise would fail in general.

### Converting (2) to the height budget

Use the boxes of [R45](derivative-budget.md) and its smooth \(v=G*\Phi_\rho+\rho^4\). Shrink the cutoff neighbourhood \(U\Subset O\) about a positive-mass compact contact set \(F\) so that \(\mu(U)\le2m,\ m=\mu(F)\); the cutoff support is compactly inside \(U\). Every selected small box \(Q\) of spatial length \(r\) has a support point \(b\) at distance at most \(17r\) from the box. Choose it using the distance band or the core in R45. Any convolution sample \(w\) from a point of the box is within \(19r\) of \(b\); thus for every \(z\in\operatorname{supp}\nu\), \(d(w,z)\le20r\). Reflect both coordinates to \(w'=2z-w\). It is enough that \(H(w')\ge0\); there is no requirement that the reflected point be accessible along a Brownian trajectory. First move both endpoint values to the common time \(z_t\) at their own spatial coordinates, costing at most \(2|w_t-z_t|\|H_t\|_\infty\). Then apply symmetric spatial Taylor at that fixed time. This gives
\[
       G(w)\le H(w)+H(w')\le 2H(z)+
             (20r)^2\big(\|H_{xx}\|_\infty+2\|H_t\|_\infty\big),
\]
using a \(42r\)-neighbourhood of \(b\) for the derivatives. The unknown linear slope cancels exactly.

The outer kernel derivatives of order two are bounded by \(2^{20}d^{-3}\) from [R44](regular-contact.md). At the evaluation points, for \(a\notin B(b,128r)\) and \(y\in Q\), the distance to \(a\) is at least \((r+d(y,a))/4\) by the triangle inequality. The free pole and sources outside \(U\) have bounded derivatives when the mesh is sufficiently fine. Average over \(z\) using (2), take the convolution and supremum, and pay the smoothing floor. For \(V_Q=\sup_Q v\), this proves
\[
 rV_Q \le 2D\mu(B(b,128r))+O_{\psi,U}(|Q|)
       +2^{42}\int_Q\int_U(r+d(y,a))^{-3}\,d\mu(a)\,dy .                  \tag{3}
\]
In fact \(20^2\cdot3\cdot4^3\cdot2^{20}<2^{42}\). Also \(r\rho^4\le r^3=|Q|\) at the small radii in use.

At each fixed level the balls \(B(b,128r)\) have multiplicity at most \(2^{24}\), by counting the grid boxes within \(150r\) of a given point. All these balls lie in \(U\) after a fixed upper cutoff on the mesh radii, chosen before the smoothing limit. The bounded number of coarser levels contributes \(O_{\psi,U}(1)\) to the height budget since \(G\) is bounded on the slab. Sum the last term of (3) over **all** levels together. The R45 boxes have volume multiplicity at most three, \(r\ge\rho\) and
\(\int_{d(y,a)\le R}(\rho+d(y,a))^{-3}dy\le12\log(1/\rho)+O_R(1)\). Source points outside \(U\) have already been separated. The number of levels in the first term is \(\log(1/\rho)/\log2+O(1)\). Hence adding R45's unconditional derivative sum for \(U_Q\) gives
\[
       \limsup_{\rho\downarrow0}\frac{\sum_Q r(V_Q+U_Q)}{m\log(1/\rho)}
                                            \le 2^{52}(1+D).
\]
Take \(A_Q=V_Q+U_Q,\ M=1\) in [R43](curvature-boxes.md). For every supercritical exponent \(s<\overline{\dim}(\mu|_O)\) with \(0<h=7/3-s\le1/100\), choose \(F\Subset O\) as in R35; the local restriction agrees with the full measure on sufficiently small balls there. R43 forces \(\exp(1/(48h))\le 156 e^{1/2}2^{52}(1+D)<2^{62}(1+D)\). Let \(s\) increase to the local upper dimension. The case of upper dimension \(\le7/3-1/100\) already satisfies (1).

### Explicit geometric tests

* If each indicated complement portion contains a parabolic max ball of radius \(\kappa r\), normalized volume on that ball has \(P_\nu\le1/(2\kappa r)\): its volume is \(4(\kappa r)^3\), its time span \(2(\kappa r)^2\) and the spatial integral of the heat kernel is at most one. Thus \(D=1/(2\kappa)\) works.
* More generally a probability on that portion with \(\nu(B(a,l))\le A(l/r)^{1+\eta}\) at all centres for \(l\le r,\ \eta>0\), gives \(D=2^{20}[1+2A/(1-2^{-\eta})]\) by summing dyadic shells and bounding the far part by \(2^{20}/r\).
* If the time projection contains an interval of length \(c r^2\), take uniform time measure and at each time choose the leftmost point of the compact section (a Borel choice by compactness). The spatial heat supremum is \(1/\sqrt{4\pi(t-s)}\). Its integral on any interval of length \(c r^2\) is at most \(\sqrt{c}r/\sqrt\pi\), so \(D=1/\sqrt{\pi c}\) works.

The argument does not assume every rough complement is thick. It localizes the extra input to one capacity test per relevant box. Parabolic Frostman tests for caloric measure also appear in [Badger–Genschaw, Lemma 5.1](https://arxiv.org/pdf/2108.12340#page=22); (2) and the reflected Taylor comparison here are used to estimate survivor height. The [arithmetic checker](../computation/complement-capacity.py) verifies the universal constants.
