# Dimension shifts for a free spatial coordinate and a static time cylinder

Write \(h_m\) for the supremum of the upper Euclidean Hausdorff dimensions of finite elliptic Brownian exit laws from open subsets of \(\mathbb R^m\). Write \(d_n=d_{\mathrm{cal},n}\) and \(\Delta_n=n+2-d_n\). All statements refer to nonzero finite-exit laws, with or without their scalar normalization.

**Conclusions.** For any \(n,k\ge1\),
\[
 d_{n+k}\ge d_n+k,\qquad \Delta_{n+k}\le\Delta_n,\qquad
 d_{n+k}\ge h_n+2+k .
\]
In particular for \(m\ge3\), \(d_m\ge m-1+h_3>m+1\), where the last strict inequality uses the three-dimensional Wolff example. A proof of \(d_2\le3\) would imply \(d_1=2\); a strict excess in one spatial dimension would propagate to all higher dimensions with at least the same additive excess. The two shifts hold as equalities for every individual product domain described below.

## Adding free spatial directions to a time-dependent domain

From any pole in \(\Omega\) use elapsed time \(u\) and append \(k\) independent coordinates \(y_0+\sqrt2W_u\). In the open product domain (reordering space and time) the first exit time is pathwise unchanged, even if it is infinite. Given the original finite exit location and its clock \(u>0\), the additional coordinates have the strictly positive Gaussian density \(g_u^{(k)}(y-y_0)\). Thus the joint finite law has exactly the null sets of \(\mu\otimes dy\) on finite space-time. It follows that its upper dimension is \(\overline{\dim}_{H,p}\mu+k\).

Here is the dimension argument, also for the next section. The extra Lebesgue factor assigns a ball of radius \(r\) mass \(O(r^b)\), and a fixed bounded box in that factor is covered by \(O(r^{-b})\) such balls. In this section \(b=k\); for time under the square-root metric \(b=2\). The upper bound follows by covering a full base carrier ball by ball and exhausting bounded boxes. For any \(0<s<\overline{\dim}_H\mu\) extract a positive \(s\)-Frostman submeasure by the disjoint-ball heavy-point argument in [round 8](compact-witness.md). Its product with Lebesgue measure on a bounded box is \((s+b)\)-Frostman and charges every full-measure carrier in full. If the base dimension is zero, the same lower bound uses the trivial mass bound of exponent zero. Thus equivalence of null sets suffices for the exact dimension shift.

## Joint place and elapsed time of spatial exit

Let \(U\) be a connected open subset of \(\mathbb R^m\), \(p\in U\), and \(\eta_p\) the joint finite-exit law of the spatial Brownian place and its positive exit time. Its place marginal is \(\omega_p\). We show directly
\[
                  \eta_p(dz,dt)\ \sim\ \omega_p(dz)\,dt
                   \quad\text{on }\partial U\times(0,\infty).
\]
The killed transition density \(p_U(a,p,x)\) is strictly positive at all internal positions for \(a>0\). For example propagate through a finite overlapping chain of balls in \(U\) with positive Dirichlet kernels using prescribed positive subdivisions of \(a\). No boundary regularity is used. At time \(a\), the part with exit strictly after \(a\) is the translation by \(+a\) of the mixture \(\int p_U(a,p,x)\eta_x\,dx\), by the Markov property. In particular the joint laws from any two interior starting points have the same null sets on \(\{t>a\}\); exhaustion over \(a\downarrow0\) gives equivalence on the full finite law. The mixture is therefore equivalent to \(\eta_p\), so for every \(a>0\) its translate \(\eta_p^{+a}\) is equivalent to \(\eta_p|_{\{t>a\}}\).

Now \(\Lambda=\int_0^\infty e^{-a}\eta_p^{+a}\,da\) is equivalent to \(\eta_p\). In one direction this follows for every shift, and in the other use a sequence of good shifts decreasing to zero. At a time \(t>0\), the spatial kernel in the Fubini representation of \(\Lambda\) with respect to \(dt\) is \(\int_{0<u<t} e^{u-t}\eta_p(dz,du)\). It has precisely the null sets of \(\omega_p\). Indeed if \(A\) has zero exit mass before \(t\), shift equivalence gives zero mass on \(A\times(h,h+t)\) for every \(h>0\); a countable collection of overlapping translates covers all strictly positive times. The reverse implication follows by restriction. This proves the product equivalence even for unbounded \(U\), including the possibility of escape to infinity. For a disconnected open set use the component of the pole. Physical time is the reflection and translation of elapsed time, so the exact caloric dimension of the infinite time cylinder is \(\overline{\dim}_{H}\omega_p+2\).

The bounded-cylinder dimension identity is also Lemma 6.1 of [Badger and Genschaw](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-badger-genschaw-FINAL.pdf#page=31). For a positive strict three-dimensional elliptic excess one may use [Lewis, Verchota and Vogel](https://msp.org/pjm/2005/218-1/pjm-v218-n1-p08-p.pdf). The spatial product and the direct joint-law proof explain why the excess propagates from a single three-dimensional example.
