# A shorter refractory period in the genuine first-exit example

Use the elapsed-time pole \(x=1,u=0\), spatial Cantor set, and independent stationary renewal calendars of [R30](renewal-clock.md). Change the refractory period in gate units to \(P=2^{26}\). Keep \(d=2^{-32},\rho=2^{-384},\lambda_j=\rho^{j-1},\theta=2^{-58},q=1+\theta\). Then
\[
 d_{\rm cal,n}\ \ge\ n+1+\frac{-\log(1-\gamma)}{384\theta\log 2}
 \ >\ n+1+2^{-38},\qquad \gamma=\theta/(15P).
\]
In a single deterministic time-clipped domain a positive exit submeasure is Frostman of order \(n+1+2^{-38}\). The logarithmic endpoint follows by taking the supremum of strict exponents. The [rational checker](../computation/shorter-clock.py) recomputes the primitive one-cell upper integral.

**Renewal cycles.** With \(e=64/P^{3/2}\), the three flux comparisons checked in the code give the [R19](gate-train.md) envelopes \(1/\sqrt r,2048,1\) on the short, middle and tail ranges respectively (the last bounds the surplus). Summing its five error terms and the positive terminal cost \(36/\sqrt P\) gives \(-203678964487/10^{12}<-1/5\) as an upper bound. On a renewal cycle the first \(P\) time units use only the lower bound \(kP\) on the distance to the \(k\)-th previous opening. The remaining length has conditional mean \(P\), excess entropy density at most \(2e\), and Taylor curvature density at most 20. The first \(P\) units have curvature at most \(2^{22}P\) by [R20](gate-power.md). Thus the mean signed power gain per cycle in units of \(\theta\) is at least
\[
 \tfrac15-2eP-\tfrac{\theta}{2}(2^{22}+20)P>1/7.
\]
The intensity \(1/(2P)\), conservation, midpoint reflection and stationary weighted Jensen in R30 give the pure-pair and mixed-input power factor \(1-\theta/(14P)\).

**Spatial and temporal replacements.** The local static kernels of [R28](uniform-array.md) and [R29](static-cantor-transfer.md) are independent of \(P\). Earlier windows contribute less than one extra attempt per group since \(2\cdot512\cdot3\cdot3<P^{3/2}\). Both \(6/\sqrt{P-1}<1/100\) and \(1024/\sqrt{P-1}<1\) hold. The point envelope \(2+64/\sqrt r\) has mean \(3/2\)-power below 4096 (integrate the singular term for \(r<P\) and bound it by \( (P-1)^{-3/4}\) afterwards); the compact envelope has mean \(3/2\)-power below \(2^{30}\) by the stationary cycle calculation of R30. The averaged total-variation coefficient for spatial displacement is at most \(2048(2+d^{-1})/P<2^{45}\) times the hull radius. All spatial separations and within-group covering numbers persist. Interpolation costs less than \(2^{-120}+2^{-200}\) in the joint \(q\)-norm relative to the parent input.

In [R31](ancestral-delays.md), at least half the \(b=2^{768}\) subintervals can be retained since \(3(b/P+2)\le b/2\). The anchor capture probability \(2^{-12}\) and Laplace coefficient \(2^{16}\) follow with the same proof. A slower-clock test from \(m\) to \(l<m\) now has probability at most \(8\rho^{m-l}\) as \(2^{16}/\sqrt P=8\). Summing decreasing chains with distance \(a\) gives \(8\cdot9^{a-1}\rho^a\). The summed Laplace coefficient stays below 512 by \(9\sqrt\rho<1/2\). In [R32](delayed-output-power.md) the deterministic strong bound for a list depends on this anchor bound and the spatial geometry, hence is still \(2^{100}(\lambda_l/\lambda_k)^4\). The newest-window residual has subprobability density \(1/(2P)\) on \((0,1)\), with integral against \(1+h^{-1/2}\) below one. For \(\alpha=3/q-2>15/16\) the summed corrected norm error is at most \(2^7u/(1-u)<2^{-245}\) with \(u=9\,2^{-264}\).
Adding all three norm errors directly to the isolated-pair bound gives genuine norm factor at most
\[
 1-\frac{\theta}{14qP}+2^{-120}+2^{-200}+2^{-245}<1-\gamma .
\]
Raising to \(q\) decreases it. This calculation uses the adapted marks produced by the true previous-stage contact, as in R32.

**Dimension and deterministic selection.** In [R33](supercritical-exit.md) use box radii \(R_j=\lambda_j^{1-\xi}\). For every positive \(\varepsilon\) below the logarithmic excess in the theorem, choose \(0<\xi<1/2\) with
\[
 384\log(2)\theta[\xi+\varepsilon(1-\xi)]<-\log(1-\gamma).
\]
This makes the ball-cost series summable; the delay bound is summable for every fixed \(\xi>0\). Apply R33's same-particle Frostman argument and intersect the probability-one sets for a countable sequence of exponents tending to the endpoint. A positive part exits by time 6 even if all paths are stopped at time 7. The independent spatial-coordinate lift from R33 adds \(n-1\) dimensions.

For a specific deterministic domain take \(\varepsilon=2^{-38},\ \xi=\varepsilon/1024\). The left side of the last inequality is \(<99\gamma/100\), using \(\log2<7/10\). The mean of R34's cost \(A_j\) is at most \(2^{52}(1-\gamma/256)^{j-1}\), by \(e^{-\gamma/100}\le1-\gamma/200\). For its clipped displacement \(B_j\) the preceding Laplace estimate gives mean at most \(2^{14}(1-\xi)^{j-1}\). Their total is \(<2^{160}\). Apply the dyadic selection rule in [R34](deterministic-screen.md) with its budget \(2^{153}\) replaced by \(2^{160}\), using the new \(P,\xi,s=2+\varepsilon\). These geometric series supply the effective truncation bound. This specifies a new calendar. In physical coordinates with pole \((1,0)\) and floor \(t=-7\) every path exits by 7; capture by 6 has probability \(>2^{-14}\). The increasing Frostman path restrictions exhaust that event. Time reflection gives the adjoint example. Spatial truncation and the exceptional-set estimate in [R38](screen-essential-boundary.md) use the same anchor bound and \(5(1+\rho^2)<P\), so its BG-class consequences in dimensions one and two also apply at this improved exponent.
