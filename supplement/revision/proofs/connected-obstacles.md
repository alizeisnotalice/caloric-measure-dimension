# Exit on non-singleton complementary components in one space dimension

For an arbitrary open space-time set in \(1+1\) dimensions let \(E=\Omega^c\), and let \(E_{\rm c}\) be the union of all connected components of \(E\) which contain more than one point. Use the max parabolic metric and the original, finite first-exit subprobability \(\mu\). Then \(E_{\rm c}\) is Borel and the full restricted measure has the bound
\[
   \overline{\dim}_{H,p}(\mu|_{E_{\rm c}})
      \le\frac73-\frac{1}{48\log(2^{63})}<\frac73-\frac1{2100}.           \tag{1}
\]
Allow the empty or zero-mass restriction. In particular this gives a uniform improvement for every open set with connected non-singleton complement. No local connectedness, path connectedness or regularity of the boundary is required. The assertion concerns the original exit measure on these components, even when completely disconnected parts accumulate nearby.

### A Brownian representation for the obstacle test

For a compact \(K\) in the slab \(t_-\le t\le t_+\), let \(\mathcal C(K)\) be the supremum of the masses of positive measures on \(K\) satisfying \(P_\nu(a)=\int W(z-a)d\nu(z)\le1\) everywhere. A point at zero lag contributes zero under our convention. Let \(Y_s=\sqrt2 B_s\) be standard diffusivity-one Brownian displacement. Then
\[
 \mathcal C(K)=\mathbb E\left|\left\{x-Y_{t-t_-}:(x,t)\in K\right\}\right|, \tag{2}
\]
where the outer bars denote spatial Lebesgue measure. All sets projected pathwise are compact. Joint measurability also follows by minimizing the continuous absolute displacement over \(K\), using a countable dense subset. The expectation is finite by boundedness of \(K\) and the Brownian maximal inequality. Either observation endpoint can be moved strictly outside the slab: the additional common random spatial translation preserves length.

Here are both directions with the two clocks kept explicit. Start a **reverse-time** free Brownian motion just after \(t_+\) from spatial Lebesgue measure, and let \(\sigma\) be its finite first-hit distribution on \(K\). Its mass is the integral of the hit probability over all starting positions. Tonelli and translation of each single path identify this with the mean length of the reverse-clock projection. The increments read in the opposite order over the common time interval have the law of Brownian motion, up to a sign and a common spatial translation. Brownian symmetry and translation invariance of length therefore identify the mean with the right side of (2). At any earlier observation time, the density contribution of paths already hit at a strictly later time is \(P_\sigma\) by the strong Markov property. It is dominated by the free density one. This gives the bound at every spatial point by lower semicontinuity, using \(W=0\) at nonpositive lags. One may truncate the initial Lebesgue measure to bounded intervals and take an increasing limit. This proves admissibility and the lower inequality in (2).

Conversely, for any admissible \(\nu\), integrate \(P_\nu(y,t_0)\) over starting positions at time \(t_0<t_-\); this integral equals \(\nu(K)\). Along the **forward-time** process the potential is a bounded martingale before hitting the compact set, localized on interior exhaustions and clipped at a time strictly later than \(t_+\). On no hit it reaches zero, and at any hit its terminal limsup is at most one. Thus \(P_\nu(y,t_0)\le\Pr_{(y,t_0)}(\text{hit }K)\), also for discontinuous potentials at the hit. Integrating yields the other inequality by the forward-clock pathwise projection. These arguments use only finite horizons, and the reverse hitting probabilities actually construct the test measure needed in [R47](complement-capacity.md).

### The capacity of a continuum

For compact connected \(K\), the continuous image in (2) is a closed interval. Its length is at least the absolute difference of the projected coordinates of any two deterministic points of \(K\). If the two points have coordinate differences \(x\) and \(t\), this gives
\[
 \mathcal C(K)\ge\mathbb E|x+\sqrt{2|t|}\,N|
 \ge\max(|x|,2\sqrt{|t|/\pi}),\qquad N\sim\mathcal N(0,1).
\]
The first elementary lower bound is Jensen's inequality, the second follows since the symmetric convex function of \(x\) has its minimum at zero. Hence \(\mathcal C(K)\ge\operatorname{diam}_p K\) in the max metric. In particular any continuum joining the centre of a closed radius-\(r\) ball to its sphere inside the ball yields the R47 test with \(D=1\), with no assumption on the direction of its time span. The coefficient one is attained for a horizontal interval by (2).

### Reduction to closed subobstacles

For a closed connected component \(H\) and \(b\in H\), if \(H\) reaches outside \(\overline B(b,r)\), there is a compact connected subset of \(H\cap\overline B(b,r)\) joining \(b\) to its sphere. For detail, any two points of \(H\) are joined by a finite chain with jumps less than any prescribed \(\epsilon>0\), since the chain-reachable classes are open and closed in \(H\). Stop a chain at the last point before its first exit of the ball. In the compact truncated set \(H\cap\overline B(b,r)\), take the \(\epsilon\)-chain class of \(b\). This is closed; it contains a point within \(\epsilon\) of the sphere in radial distance. Intersect these nested classes for \(\epsilon=2^{-j}\). Compactness gives a point on the sphere. Their intersection is connected: any separation into compact pieces with positive mutual distance would put all sufficiently late classes inside two separated small neighbourhoods, where a sufficiently fine chain cannot join the pieces.

Set \(E_j\) equal to the closure of the union of components of \(E\) of max-diameter at least \(a_j=2^{-j}\), for \(j\ge1\). It lies in \(E\). Every \(b\in E_j\) lies on a continuum in \(E_j\) reaching at least \(a_j/4\) away from \(b\). Indeed approximate \(b\) by points \(b_i\) in the indicated union. Their components reach farther than \(a_j/4\) from \(b_i\) by the triangle inequality. The preceding construction supplies continua in the closed \(a_j/4\) balls. In a common compact box pass to a Hausdorff convergent subsequence (use finite \(1/k\)-nets and diagonal extraction). The limit contains \(b\) and a point at distance \(a_j/4\), is contained in \(E_j\), and is connected since any separation of the limit separates sufficiently close approximating continua. In particular \(\bigcup_j E_j=E_{\rm c}\).

Use the first-exit law \(\mu_j\) for the open complement of \(E_j\) at the original pole. Each boundary ball centred in \(E_j\) of radius \(r<a_j/4\) contains a continuum of diameter at least \(r\) in \(E_j\), by applying the chain construction again. Formula (2) and [R47](complement-capacity.md) give the first bound in (1) on every compactly contained positive-time patch for \(\mu_j\). Countable exhaustion covers all finite exits, since the original interior pole has strictly positive first-exit time and no finite trajectory ends at infinity. On each path whose original first exit lies in \(E_j\), it is also the first hit of \(E_j\) at that same time. Therefore \(\mu|_{E_j}\le\mu_j\), including on unbounded domains where some other paths never hit \(E_j\). Countably many full carriers now give (1). For its rational weakening use \(\log2<25/36\), so \(48\cdot63\log2<2100\). Time reflection is an isometry for the adjoint problem.

This identifies an intrinsic restriction of the original exit measure. The compact reduction of [R8](compact-witness.md) instead deletes obstacles to preserve a chosen submeasure on a different totally disconnected set. The bound (1) still allows the positive excess over two from R46 on other parts of a domain.
