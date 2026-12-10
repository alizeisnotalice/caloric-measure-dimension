# Separating survivor height from the derivative budget for arbitrary exits

Continue in one space dimension in the positive-time localized setting of [R40](tilted-time-contact.md), with compact contact set \(F\), mass \(m>0\), cutoff \(\psi\), and smooth \(v=G*\Phi_\rho+\rho^4\) from [R44](regular-contact.md). Choose the support of \(\psi\) compactly inside \(U\) with \(\mu(U)\le2m\). No lower ball mass bound or upper support dimension is imposed. Set \(\ell=\log(1/\rho)\).

Use the dyadic boxes of R44 by distance to \(S=\operatorname{supp}\mu\), down to the core radius \(r_J\in[\rho,2\rho)\). For each box \(Q\) of length \(r\) put
\[
 V_Q=\sup_Q v,\qquad
 U_Q=r^2(\|v_t\|_{\infty,Q}+\|v_{xx}\|_{\infty,Q})+r^3\|v_{xxx}\|_{\infty,Q}.
\]
Use finitely many additional boxes for the remaining region a fixed distance from the support. They may be chosen a positive distance from the source independently of \(\rho\). Zero \(U_Q\) gives zero curvature. Then, even for arbitrary rough domains,
\[
                 \limsup_{\rho\downarrow0}\frac{\sum_Q r U_Q}{m\ell}
                                      \le 2^{50}.                            \tag{1}
\]
In contrast, the term \(V_Q\) in the corresponding sum can be large as the example of [R43](curvature-boxes.md) indicates.

**Proof of the sum estimate.** Write \(W_\rho=W*\Phi_\rho\). Each of its heat-order \(i=2\) derivatives (time, or spatial second) and its spatial derivative of order \(i=3\) is bounded by \(2^{28}/(\rho+d)^{1+i}\), \(d\) the max parabolic distance to the pole. For \(d\ge2\rho\) use the derivative bounds \(2^{20}d^{-1-i}\) of R44 and \((d+\rho)/(d-\rho)\le3\). For \(d<2\rho\) differentiate the mollifier: the integral of the free kernel over the sampled lags is at most \(5\rho^2\). The product mollifier used in R44 has unit-scale derivative suprema at most \(16\cdot8^3\), by leaving one undifferentiated uniform interval density in each one-dimensional convolution. This gives the stated bound with \((d+\rho)/\rho\le3\).

If \(x,x'\in Q\) and \(a\in S\), then \((r+d(x,a))/(\rho+d(x',a))\le4\). On outer boxes \(d(x',a)\ge7r\); on core boxes \(r<2\rho\). Thus
\[
 r U_Q\le O_\psi(|Q|)+2^{37}\int_Q\int_U(r+d(x,a))^{-3}d\mu(a)\,dx .
\]
Here \(x\) denotes a space-time point and \(dx\) full space-time volume. The smooth pole term and sources outside \(U\) contribute the first term, taking all small boxes within a fixed positive distance of \(U^c\). For the third derivative use \(r/(r+d)\le1\). The finitely many coarse terms are uniformly bounded at positive distance from the source or admit the same estimate. For a given \(x\) in an outer box, \(7r\le d(x,S)\le17r\), hence at most two outer lengths occur at that point, plus possibly the core. Grid faces are Lebesgue null. Replace \(r\) by \(\rho\) on the right and sum with multiplicity at most three for the selected dyadic boxes. Since a ball of radius \(l\) has volume \(4l^3\), integrating the last kernel on a fixed bounded patch in \(x\) gives at most \(12\ell+O_\psi(1)\), uniformly in \(a\in U\) (integrate first for \(d<\rho\), then in spherical layers). This proves (1). This summation counts the volumes of the boxes at all distances together.

**A necessary concentration on nearly constant survivor profiles.** Suppose \(0<h=7/3-s\le1/10000\) for an exponent admitted by R40, and \(K=1/(12h)\). Let \(\mathcal H_\rho\) be the union of boxes with \(U_Q>0,\ V_Q>e^{K/2}U_Q\) containing a point with \(v_{xx}<0,\ D>K,\ L>\alpha_0\), where \(D=g(L)-g(B)\) as in R40. Then
\[
 \liminf_{\rho\downarrow0}
 \frac{\int_{\mathcal H_\rho}\psi(-v_{xx})_+(D-K)_+}{m\ell}\ \ge\ \tfrac16 .
                                                                            \tag{2}
\]
On each box in this union the relative oscillation satisfies
\[
                    (\sup_Q v-\inf_Q v)/V_Q \le 9 e^{-K/2}.                \tag{3}
\]

For (2), repeat the partition proof of the R43 box lemma without identifying value and derivative scales. On \(D>k\ge K,\ v_{xx}<0,\ L>\alpha_0\) the slope has absolute value at most \(2\sqrt{V_Q U_Q}\, e^{-(k-2)/2}/r\). The low-curvature cost is \(\eta U_Qr\) and the high-curvature cost is at most \(12 U_Q r (V_Q/U_Q)^{1/2}e^{-(k-2)/2}/\eta\). For \(V_Q/U_Q\le e^{K/2}\) choose \(\eta=(V_Q/U_Q)^{1/4}e^{-(k-2)/4}<1\), since \(K>4\). Integrating in \(k\) gives cost at most \(52e^{1/2-K/8}U_Qr\). By (1) the normalized sum of these costs has limsup \(<1/6\) for \(h\le1/10000\). The aperture-floor part is bounded independently of \(\rho\) as in R43. Subtract from the lower bound \(>1/3\) of R40. All weighted contributions outside the displayed union are accounted for by these small-ratio or floor terms.

For (3) choose a contributing point \(z=(x_0,t_0)\) in the box. At time \(t_0\), Taylor's formula and the slope bound show that the oscillation from \(z\) to any spatial point is at most \(2\sqrt{V_Q U_Q}\,e^{1-K/2}+U_Q/2\). Following in time costs at most \(r^2\|v_t\|_\infty\). More precisely the two Taylor remainder costs together are at most \(U_Q\) by its definition. Directly comparing arbitrary two spatial positions at time \(t_0\) gives oscillation at most \(r|v_x(z)|+r^2\|v_{xx}\|_\infty\) by the mean value theorem. Following from both times to \(t_0\) costs at most \(2r^2\|v_t\|_\infty\). Thus the relative oscillation is at most \(2e^{1-K/2}\sqrt{U_Q/V_Q}+2U_Q/V_Q<9e^{-K/2}\). This gives a condition for general domains: the large log-curvature contribution can persist only with very small relative changes in survivor height over boxes at their actual distance to the exit support (or at the terminal smoothing scale). Bounds on the absolute derivatives alone cannot exclude it. The [constant checks](../computation/derivative-budget.py) use exact integer arithmetic.
