# A one-space-dimensional first-exit measure of parabolic dimension strictly above two

Use elapsed time \(u=-t\), pole \((1,0)\), diffusivity one, and the distance \(d_*(z,w)=\max(|x-y|,\sqrt{|u-v|})\). It is equivalent to the distance in the question. Put
\[
 d=2^{-32},\quad P=2^{32},\quad \rho=2^{-384},\quad \lambda_j=\rho^{j-1},\quad
 \theta=2^{-58},\quad q=1+\theta,\quad\gamma=2^{-98},\quad
 \xi=\varepsilon=2^{-51},\quad s=2+\varepsilon.
\]
Let \(C=\{-d\sum_{i\ge1}b_i\lambda_i:b_i\in\{0,1\}\}\). At level \(j\) use an independent two-sided rate \(1/(P\lambda_j^2)\) Poisson proposal process. Accept a proposal if at least \(P\lambda_j^2\) has passed since the last acceptance; initialize from any past proposal gap longer than that duration. Each accepted start opens a time interval of length \(\lambda_j^2\). Let \(F_j\) consist of all times outside the open intervals of levels 1 through \(j\), \(F=\bigcap_j F_j\). The absorbing set is \(C\times F\). Write \(\tau_j,\tau\) for the successive first hits and \(Z_j,Z\) for their positions in space and elapsed time. The closed targets decrease. From the pole, the times increase to the finite true first hit for every schedule satisfying the onset separation, by path continuity and the anchored hitting estimate in [the delay proof](ancestral-delays.md).

**Theorem.** For almost every sequence of clocks, every positive-mass Borel subset of the exit law has dimension at least \(s\). In particular there is an open domain with a positive first-exit submeasure with a uniform ball bound of order \(s\). A [deterministic clock construction](deterministic-screen.md) also gives the latter assertion using a terminal floor. For every space dimension \(n\ge1\) one has \(d_{\rm cal,n}\ge n+1+2^{-51}\).

## Sampling the finite-stage ball at its own exit

Conditional on the clocks let \(\mu_j\) be the exit distribution. Its label \(e\) is the first \(j\) spatial digits, and \(f_{j,e}\) is its time density at that label. The [corrected power inequality](delayed-output-power.md) gives
\[
 E_j=\mathbb E\sum_e\int f_{j,e}^q\le(1-\gamma)^j E_0.
\]
Here \(E_0\le4\): first arrival at \(C\) from 1 is at zero, its time density \(f(u)=e^{-1/(4u)}/\sqrt{4\pi u^3}\) integrates to one and is bounded by 4 (maximize \(v^{3/2}e^{-v}\)). This is a bound on powers of the conditional law.

Set \(R=R_j=\lambda_j^{1-\xi}\). Use half-open boxes of width \(R\) in space and height \(R^2\) in elapsed time. At most \(8d^{-1}R/\lambda_j\) spatial labels meet a given box. Points from different prefixes have separation at least \(d\lambda_j/2\), by taking the first differing digit and bounding the remaining geometric tail. Choose one point of each intersecting group in the spatial interval and pack them. For \(p_Q=\mu_j(Q)\), restricting each label density to the spatial slice of \(Q\), Hölder on labels and time gives
\[
 \sum_Q p_Q^q\le (8d^{-1}R/\lambda_j)^\theta R^{2\theta}\sum_e\int f_{j,e}^q .
\]
When a group straddles spatial bins, its nonnegative split densities have sum \(f_{j,e}\) and sum of powers at most \(f_{j,e}^q\). A ball of radius \(4R\) centered in a box lies in boxes with offsets of absolute value at most 5 and 17. Subadditivity at exponent \(\theta<1\), and \(\sum_Q p_Q p_{Q+h}^\theta\le\sum_Q p_Q^q\) by discrete Hölder, yield
\[
 \int\mu_j(B_*(z,4R))^\theta\,d\mu_j(z)\le385\sum_Q p_Q^q .
\]
These estimates work for closed balls and for a restriction to exits before any fixed time. After division by \(R^{s\theta}\), the annealed bound is at most
\[
  2^{52}(1-\gamma)^j\lambda_j^{-\theta[\xi+\varepsilon(1-\xi)]}
       \ \le\ 2^{52}(1-\gamma/4)^{j-1}.                                      \tag{1}
\]
Indeed \(384\theta(\xi+\varepsilon)=3\gamma/8\), \(\log 2<1\), and \(e^{-\gamma/2}\le1-\gamma/4\). These strict margins are checked in the [rational certificate](../computation/supercritical-exit.py).

## Passing to the same particle in the limiting domain

Under the joint law, (1), Markov's inequality and Borel–Cantelli imply that eventually \(\mu_j(B_*(Z_j,3R_j))\le R_j^s\). The delay estimate gives \(d_*(Z_j,Z)\le R_j\) eventually for almost every particle and environment. By Fubini fix any environment of this full-measure set. Let \(G_N\) be the particle event that both conditions hold for every \(j\ge N\). The increasing union has probability one. Let \(\sigma_N\) be the law of \(Z\) restricted to \(G_N\). For the limiting point \(z\) of a path in \(G_N\), with its own stage point \(z_j\), all paths counted in \(\sigma_N(B_*(z,R_j))\) have stage points in \(B_*(z_j,3R_j)\). Hence \(\sigma_N(B_*(z,R_j))\le R_j^s\) for \(j\ge N\). A ball at an arbitrary centre meeting the image of \(G_N\) fits inside the ball of twice its radius about one image point. For intermediate radii \(R_{j+1}<2r\le R_j\) use \(R_j\le2\rho^{-(1-\xi)}r\); for \(2r>R_N\) use total mass at most one. This proves a single-finite-constant bound \(\sigma_N(B_*(w,r))\le C_N r^s\) at every centre and radius. It also avoids needing the image of \(G_N\) to be Borel: the restriction and pushforward define finite Borel measures directly. The mass distribution principle and \(\sigma_N\uparrow\mu\) prove the theorem in one space dimension.

## Positive mass at a finite time and free spatial coordinates

For any schedule, the free particle reaches the anchor zero by time 1 with probability \({\rm erfc}(1/2)>1/4\) (integrate the Gaussian from 0 to \(1/2\) to bound \({\rm erf}(1/2)\le1/\sqrt\pi\)). Thereafter the scale-one trial from the delay proof has chance at least \(2^{-12}\) to encounter a simultaneous active time at that anchor within five time units. Any earlier absorption also counts. Consequently \(\Pr(\tau\le6)>2^{-14}\), including when a terminal floor is placed at 7. The obstacle is closed in physical coordinates after time reflection. Use the component of its open complement containing the pole: before the first hit the continuous trajectory lies in that component, and at the first hit it leaves it.

Use this one-dimensional domain times \(\mathbb R^{n-1}\) with pole \((1,0,\dots,0;0)\). Lift a nonzero Frostman submeasure of the planar exit law on times \(u\ge a>0\), restricting to such a set with positive mass by \(\tau>0\) a.s. At a base exit \((x,-u)\), the other coordinates have independent Gaussian law with density bounded by \((4\pi a)^{-(n-1)/2}\); this follows by conditioning only on the first-coordinate path. Integrating these conditional laws against the submeasure gives a nonzero measure dominated by the actual product-domain exit law. A parabolic ball of radius \(r\) has base projection inside a radius-\(r\) ball and free-coordinate section of volume at most \((2r)^{n-1}\). Its mass is bounded by a constant times \(r^{s+n-1}\). This supplies the asserted lower bound for all \(n\), also for the time-reflected adjoint.
