# Periodic absorption on a fractal and the dimension of its reaction limit

Use elapsed time, \(X_t=x+\sqrt2 B_t\). Let \(K\subset\mathbb R^n\) be compact \(d\)-Ahlfors regular, \(\max(0,n-2)<d<n\). Write \(\beta=(n-d)/2\in(0,1)\), \(\sigma=\mathcal H^d|_K\), \(H=\inf\{t\ge0:X_t\in K\}\), \(q_l(y)=\mathbb P_y(H\le l)\), and
\[
 \nu_l(dy)=l^{-\beta}q_l(y)\,dy.
\]
Fix \(0<a<b<L\), \(0<\lambda<\infty\), and a spatial starting point \(x\). Work in the open domain with deadline \(L\) and with \(K\) removed only during the closed intervals
\[
 [t_j,t_j+l],\qquad t_j=a+jP,\quad j\ge1,\quad t_j+l\le b,
 \qquad P=l^\beta/\lambda .
\]
The domain in the question uses \(t_{\rm physical}=-t\) and pole \((x,0)\). In elapsed coordinates its upper time face is \(L\). Its complement is closed. There is no earlier absorber. Denote the unnormalized law of **first** contact in the windows by \(\mu_l\), recording position and elapsed time. All other paths exit at the deadline. Spatial components, if any, outside the pole component do not affect the law.

**Limit theorem.** Every sequence \(l\downarrow0\) has a subsequence on which \(\nu_l\) converges weakly to a \(d\)-regular measure \(\nu\) equivalent to \(\sigma\), and
\[
 \mu_l(g)\longrightarrow
 \mathbb E_x\int_a^b g(X_s,s)\lambda e^{-\lambda(A_s-A_a)}\,dA_s
 \quad (g\text{ bounded continuous}),
 \tag{1}
\]
where \(A\) is Brownian local time on \(K\) with reference measure \(\nu\), normalized by (4) below. The right side is mutually absolutely continuous with \(\sigma(dy)\,ds\) on \(K\times[a,b]\), has positive mass and has exact parabolic dimension \(d+2\). Here and below, equivalence to a regular measure implies exact dimension by differentiation in this doubling metric. Each actual hard-window measure has a full Borel carrier of dimension at most \(D_n+2\), where \(D_n\) is the supremum of the upper dimensions of ordinary harmonic measures. In addition its whole predeadline support has a cover by \(O(r^{-n})\) parabolic balls at the particular radius \(r=\sqrt l\). All constants may depend on the fixed material and experiment.

For a strongly separated homogeneous self-similar \(K\) with common ratio \(\rho\), the limit exists along each specified sequence \(l=l_0\rho^{2k}\), without extracting. Its reference measure is a positive phase-dependent constant times the uniform self-similar probability on \(K\).

## Heat content on one window

Write \(h=\sqrt l\), and restrict to small \(l\). The Brownian maximum inequality gives \(q_l(y)\le C\exp(-c\,\mathrm{dist}(y,K)^2/l)\). If \(R\ge h\), pack \(K\cap B(z,2R)\) at spacing \(h\), using \(O((R/h)^d)\) centers. For a tube of thickness \(u\) with \(h\le u\le R\), packing at spacing \(u\) similarly bounds its volume inside \(B(z,R)\) by \(CR^d u^{n-d}\), uniformly in \(z\). For \(u>R\) use the volume of the ball. Integrating Gaussian distance layers gives
\[
 \nu_l(B(z,R))\le C R^d
 \quad\text{for all }R>0,\qquad
 \sup_z (p_v*\nu_l)(z)\le C v^{-\beta},
 \tag{2}
\]
where \(p_v\) is the free heat kernel. For \(R<h\) use \(l^{-\beta}R^n\le R^d\). The Gaussian tail outside a fixed neighborhood of \(K\) is integrable and tends to zero; the total masses are bounded. The convolution bound follows by dyadic annuli about \(z\).

For the lower bound, for any \(z\in K\) and \(y\in B(z,h/4)\), there is a uniform positive probability of hitting \(K\cap\overline B(z,h)\) by time \(l\). Here is a second moment proof. Smooth \(\sigma|_{K\cap\overline B(z,h/2)}\) at radius \(\eta<h/8\) by a nonnegative unit mollifier supported in the ball; call its density \(f_\eta\). Its measure still has upper growth \(CR^d\), including \(R<\eta\). For \(Y=\int_0^l f_\eta(X_s)ds\), integrating from \(l/2\) to \(l\) gives \(\mathbb E_y Y\ge c h^{d+2-n}\), and
\(\mathbb E_y Y^2\le 2\mathbb E_y Y\,\sup_w\int_0^l P_s f_\eta(w)ds\le C h^{d+2-n}\mathbb E_yY\) by (2)'s convolution argument. The second moment bound and continuity of the path on \([0,l]\) yield the claim on sending \(\eta\) to zero. Pack disjoint such entrance balls in \(B(z,R)\), \(z\in K\), \(C h\le R\le\mathrm{diam}\,K\). Their number is at least \(c(R/h)^d\) by regularity. Hence \(\nu_l(B(z,R))\ge cR^d\). Tightness, slightly smaller/larger test balls, and the Gaussian tail now give all the assertions about subsequential limits.

For a homogeneous system with \(N\rho^d=1\), let \(S_i\) be its similarities and \(T\eta=N^{-1}\sum_i(S_i)_\#\eta\). Counting independently the hits on individual first-generation pieces incurs a positive overcount \(\Delta_l=T\nu_{l/\rho^2}-\nu_l\). Its mass is \(O(e^{-c/l})\). Indeed, after a first hit on one piece the probability of reaching a different one in time \(l\) is \(O(e^{-c/l})\) by their fixed positive gap. Integrate the union bound over the finitely many ordered pairs, using (2) and the bounded mass of each rescaled heat content. Thus the masses on \(l_0\rho^{2k}\) decrease to some \(c_0>0\); their differences are summable. For every fixed word length \(m\), \(\nu_{l_k}\) differs in total variation from \(T^m\nu_{l_{k-m}}\) by a quantity tending to zero. Iteration of the affine contractions maps the normalized tight family, with uniformly bounded first moments, within \(O(\rho^m)\) in Wasserstein distance of the invariant probability. Let first \(k\to\infty\), then \(m\to\infty\). This proves the phase assertion.

## A local time and its marks

Hereafter take \(\nu_l\Rightarrow\nu\). To construct \(A\), approximate \(\nu\) by the smooth densities \(f_e=p_e*\nu\). Bound (2) holds for these approximations as well. Ordered-time integration and the Markov property give
\[
 \sup_y\mathbb E_y\Big(\int_0^u f_e(X_s)\,ds\Big)^m
 \le \frac{m!\,[C\Gamma(1-\beta)u^{1-\beta}]^m}
            {\Gamma(1+m(1-\beta))} .
 \tag{3}
\]
Indeed the simplex integrand is bounded by \(C^m\prod_{i=1}^m(s_i-s_{i-1})^{-\beta}\), \(s_0=0\); repeated beta integration evaluates it. For fixed \(u\), the integrals are Cauchy in \(L^2\). In the mixed second moments restrict first to time increments exceeding \(\delta\), where heat kernels are bounded and continuous and the space measures converge weakly. On the omitted part use the integrable simplex bound, uniform in the smoothing. The resulting mixed moments have a common limit. The same argument works for bounded continuous spatial/time marks. On rational times the unmarked limits are increasing. Fatou and (3) for increments give a continuous increasing version \(A_s\) by taking \(m(1-\beta)>1\). Monotonicity and finite time grids then give uniform convergence in probability of the cumulative integrals on any bounded time interval. For a continuous mark, integration against the resulting Stieltjes measure along the same continuous path is legitimate by this convergence, bounded continuous truncation, and (3). In particular
\[
 \mathbb E_x\int g(X_s,s)\,dA_s
 =\int g(y,s)p_s(x,y)\nu(dy)\,ds
 \tag{4}
\]
on every positive bounded time band, and the ordered joint moments of \(dA\) are the iterated heat kernels with an insertion of \(\nu\) at each time. These identities follow first away from the time diagonals by weak convergence, then globally by (3). Monotone approximation extends (4) to nonnegative Borel marks.

## From actual first hits to the limit

Let \(I_j\) be the indicator that the free path visits \(K\) during pulse \(j\). For a bounded continuous mark at the earliest hit, expand \(I_j\prod_{k<j}(1-I_k)\) by finite inclusion-exclusion, with the marked hit in pulse \(j\). Ordered products of \(m\) pulse indicators, including any mark of absolute value at most 1 on the last pulse, have expected absolute value bounded by
\[
 (C l^\beta)^m \prod_{i=1}^m ((j_i-j_{i-1})P)^{-\beta},
 \quad 0=j_0<j_1<\cdots<j_m .
 \tag{5}
\]
Use the Markov property at each pulse end and (2) for the ensuing heat transition to the next start. Its duration is at least half the start spacing once \(l/P<1/2\). The initial transition of duration \(a+j_1P\) obeys the same bound. Sum over the ordered indices; for gaps \(k\ge1\), \(P(kP)^{-\beta}\le\int_{(k-1)P}^{kP}v^{-\beta}dv\). The degree-\(m\) sum is bounded by
\[
 \frac{(C\lambda\Gamma(1-\beta)(b-a)^{1-\beta})^m}
 {\Gamma(1+m(1-\beta))}.
 \tag{6}
\]
This is summable in \(m\) for every fixed \(\lambda\). The integral comparison uses independent gap coordinates with sum at most \(b-a\). It also bounds the contribution from any gap at most \(\delta\) by a quantity tending to zero with \(\delta\), at every fixed \(m\).

On the remaining simplex the single-window bridge is the finite measure
\(l^{-\beta}dy\,\mathbb P_y(H\le l,\ X_H\in du,\ X_l\in dz)\).
It tends weakly to \(\nu(dy)\delta_y(du)\delta_y(dz)\). Its first marginal is \(\nu_l\). On a fixed bounded initial region the mass with displacement \(>\eta\) is \(O(l^{-\beta}e^{-c\eta^2/l})\); outside a large ball use the heat-content tail. The true marked time is within \(l\) of the pulse start. With gaps bounded below the intervening heat kernels and continuous last mark therefore converge in the products of bridge measures. This convergence is uniform on compact sets of gap parameters, by boundedness and equicontinuity there, using tightness for the spatial tails. Now sum the Riemann sums, \(l^\beta=\lambda P\). Ordered degree \(m\) converges to the ordered \(m\)-fold moment of \(\lambda dA\) on \([a,b]\), with the last factor marked. The omitted time strips vanish by (5). Summing signs by (6), continuity of \(A\) gives the series of \(\lambda e^{-\lambda(A_s-A_a)}dA_s\), proving (1). In particular, losses caused by all previous pulses are included. Since \(A_b<\infty\) almost surely, the exponential factor is strictly positive on the whole band. Equation (4) and positivity of \(p_s(x,y)\) give the stated equivalence and positive mass.

## The spatial and temporal scales

For any given \(l\), contact at a deterministic pulse endpoint has probability zero since \(K\) has zero volume. On the interior of a pulse, choose a rational time strictly between its start and the contact. The next spatial hit lands on a common full Borel harmonic carrier for the components of \(\mathbb R^n\setminus K\), of dimension at most \(D_n\). Such a carrier exists by countability of components and mutual absolute continuity of harmonic measures within each. Its product with a bounded time interval has dimension at most \(D_n+2\), by refining each spatial ball of radius \(u\) into \(O(u^{-2})\) time slots. The argument is valid under the original Brownian probability and includes paths surviving earlier windows. The deadline has dimension \(n\). At \(r=\sqrt l\), each entire pulse needs \(O(r^{-d})\) balls, and the number of pulses is \(O(r^{-2\beta})\), so the exponent of the cover is \(d+2\beta=n\).

For an explicit example in every \(n\ge3\), use all \(2^n\) corner copies of the unit cube of ratio \(\rho=2^{-1-1/(4n)}<1/2\). The dust satisfies strong separation and has \(d=4n^2/(4n+1)>n-1/4\). Set \(a=1,b=2,L=3,x=0,\lambda=l_0=1\), \(l=\rho^{2k}\). The pole is interior even if its spatial coordinate belongs to the material. Every experiment has finite stopping time bounded by 3. The predeadline limit has dimension \(d+2>n+7/4\), above the project's all-domain upper bound \(n+4/3\). It consequently cannot be a first-exit law on any one open domain. The missing step for the high-dimensional comparison is to realize a gain above \(D_n+2\) on a positive-mass part through *all* the resolving scales of a single hard screen.

For context, fast switching on a reflecting boundary also produces a partially absorbing boundary in a different model. The argument here treats whole-space Brownian motion crossing a compact material while it is inactive and proves convergence of its space-time first-contact marks. [Lawley and Keener, SIAM J. Applied Mathematics](https://doi.org/10.1137/15M1015182) · [Badger and Genschaw, cylinder comparison and Question 6.4](https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-badger-genschaw-FINAL.pdf#page=32) · [Project general-domain upper bound](dimension-independent-gap.md) · [Original tool provenance](../references/legacy.md)
