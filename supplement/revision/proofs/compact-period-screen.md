# A deterministic screen with excess 1/240000

Set \(P=320,\ d=2^{-18},\ \rho=2^{-66},\ \theta=2^{-21},\ q=1+\theta,\ \gamma=\theta/(16P)\). The independent stationary proposal clocks and the pole are those of [R42](return-tail-budget.md), with the new parameters. In particular with \(\lambda_j=\rho^{j-1}\) the permanent spatial target is \(C_d=\{-d\sum b_j\lambda_j:b_j\in\{0,1\}\}\). Then
\[
 n+1+\frac1{240000}
  < n+1-\frac{\log(1-\gamma)}{66\theta\log2}
  \ \le d_{\rm cal,n}.
\]
One deterministic finite-time domain carries a positive actual exit submeasure with the all-scale exponent \(n+1+1/240000\).

### Separating the two endpoints at the larger distance

Use \(v_0=2^{-10}, L=256\). On \(v_0^2\le r\le L\) the estimates of [R18](delayed-rear.md) give \(0\le j-j_d\le d/(2\sqrt{\pi r})\) and \(j\ge r^{-1/2}/[3\pi(1+r)]\). Thus \(j_d\ge(1-3(1+L)d)j>10^{-5}\) on the full middle range. The two pocket fluxes are at most \(24d^5/r^3\) each by the killed sine kernel: use \(e^{-u}\le6/u^3\) in \(2\pi h(0)d^{-1}\sum m e^{-m^2\pi^2r/d^2}\). Therefore the integrated discrepancy in the labelled entropy of the base pulse on the middle range is at most
\[
                    13\big(16d+24d^5/v_0^4\big).
\]
The factor 13 bounds the absolute derivative of \(y\log y\) on \([10^{-5},2048]\). The pulse on this range is the isolated current-window input with baseline one. The effect of older and extra releases is accounted for separately.

The separated long-leg kernel is still bounded by \(r^{-3/2}/3\) since \(1/\pi+16d^2/\pi^3<1/3\). All other R42 cycle estimates hold with \(e=3/(17P)\): the current and older increments cost \(20e+4(1+e)/51\) in mean, and the permanent-pair tail correction relative to R18 costs \(48d^5/L^2\). The upper bounds \(1/\sqrt r\) in the short range, 2048 on the middle range, and 2 on \(r\ge1\) follow from the flux comparisons in the checker.

For \(0<r<1\) each true flux is in fact at most \(2/\sqrt r\), since \(1+e+(2+4e)/\pi<2\). The sum of the two Taylor curvature integrals there is at most \(2\cdot16\cdot 2^{7/4}\int_0^1 r^{-7/8}dr<1024\): use \(y^{1+z}(\log y)^2\le1\) for \(y\le1\), and \(16y^{7/4}\) above one, \(0\le z\le1/4\). On \(r\ge1\) each curvature is at most 3 by \(2^{5/4}<3\), \(\log2<1\). The mean cycle length is \(2P\), giving total curvature bound \(1024+12P\). After subtracting \(\theta(1024+12P)/2\), the mean signed power gain per unit \(\theta\) exceeds \(2/15\). One directed rational integration gives lower bound \(66785392817/500000000000\). A separate interval calculation uses 2,240 panels, 40 decimal places, and independently evaluates the elementary arctangents and logarithms; its lower estimate exceeds \(0.1419\). Both use the analytical return bounds above. The stationary intensity, weighted Jensen and midpoint reflection of R30 give the isolated-pair power factor \(1-\theta/(15P)\).

### Three norm errors for the real current-generation hit

* In gate units the distance between distinct parent sites is at least \((d/\rho)(1-\rho/(1-\rho))>4\cdot2^{45}\). In the [point-array coupling](uniform-array.md) take \(D=2^{45}\). The R42 release bound \(20/19\) still yields total variation at most \(22/D<2^{-40}\), and the strong difference norm is at most \(8192\). With \(\alpha=3/q-2>255/256\) the \(q\)-norm error is below \(2^{-39}\).
* The within-child hull radius is at most \(d\rho/(1-\rho)<2^{-83}\). Its covering bound is \(4v^{-1/8}\) down to every radius \(v\le1\), since the binary tail scales by \(2^{-66}\). The static one-leg comparison of [R29](static-cantor-transfer.md) uses this hull radius in the Gaussian band and endpoint-alignment bounds. The R42 averaged variation coefficient \(2048(2+d^{-1})/P\) is below \(2^{21}\). Thus the error is below \(2^{-62}\) in \(L^1\), and below \(2^{-61}\) in \(L^q\) by interpolation with the \(2^{31}\) strong norm. The long row/column bounds use the same minimum spacing of one in each endpoint family, the short return bound uses the stated cover, and the long compact column bound needs only \(256+128d\rho/(1-\rho)<512\). The ordered pair gap exceeds twice the hull diameter.
* With \(b=\rho^{-2}=2^{132}\), the anchor still has at least \(b/2\) retained children, and \(\log_b(b/2)>3/4\). The R31 capture probability remains \(2^{-12}\). The summed delay Laplace coefficient is below 512 since \(4097\sqrt\rho<1/2\). In the strong delayed estimate R32, the long-distance group count follows from \(2(4R/d)^{1/66}<64R^{1/8}\) for \(R\ge1\); the Gaussian and return estimates thereafter use this bound and the within-group cover. The strong norm for a list is still \(2^{100}(\lambda_l/\lambda_k)^4\). By R42's ancestor bound and R32 interpolation, the summed errors cost at most \(2w/(1-w)<2^{-49}\) with \(w=4097\cdot2^{-64}\), since \(66[\alpha-4(1-\alpha)]>64\) and \(100(1-\alpha)<1\).

Apply these three comparisons to the mark disintegration at the genuine preceding-stage contact. The errors in the joint \(q\)-norm sum to less than \(\theta/(15qP)-\gamma\), so the true averaged power has fractional loss at least \(\gamma\) per level. The [exact checker and independent integral](../computation/compact-period-screen.py) verify every new comparison.

### Finite stopping and quantitative lower dimension

Use [R33](supercritical-exit.md) with \(\varepsilon=1/240000,\ \xi=\varepsilon/1024\). The packing factor \(8d^{-1}\) decreases relative to R33 and its absolute prefactor \(2^{52}\) still suffices. The time and label ball cost per generation is \(66\log(2)\theta[\xi+\varepsilon(1-\xi)]<99\gamma/100\). The terminally clipped displacement from R34 has cost at most \(2^{14}\lambda_j^{\xi/4}\le2^{14}(1-\xi)^{j-1}\), using \(66\log2/4>2\). The total expected selection cost stays below \(2^{160}\).

Use these parameters and budget in the [R34 dyadic selection rule](deterministic-screen.md), giving one deterministic calendar on elapsed time \([0,7]\). Remove \(C_d\) at times outside the union of its selected windows and take the pole component above the physical time floor \(t=-7\). The pole \((1,0)\) is interior, all paths exit by 7, and the anchor estimate after first reaching zero gives \(\Pr(\tau\le6)>2^{-14}\). The nested path restrictions for R33's limiting ball comparison exhaust that early event, so at least one positive submeasure is Frostman at all radii. The clock along the Brownian particle decreases in physical time. Reflection covers the adjoint. Extra independent spatial coordinates add \(n-1\) powers on a positive restriction of times separated from zero. Taking a countable sequence of strict exponents below \(-\log(1-\gamma)/(66\theta\log2)\) in the almost-sure calendar argument proves the larger supremum bound. The bounded BG-class example in [R38](screen-essential-boundary.md) also works with this calendar. Its exceptional planar set now has dimension at most \(2/66=1/33<1\), since \(5(1+\rho^2)<P\).
