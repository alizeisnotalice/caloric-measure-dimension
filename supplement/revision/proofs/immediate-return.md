# A discounted maximum principle for the exceptional set of immediate return

In increasing elapsed time \(Z_u=(x+\sqrt2 B_u,t+u)\), call a point of a closed set \(K\) an immediate-return point if \(\sigma_K^+=\inf\{u>0:Z_u\in K\}=0\) almost surely when starting there. The infimum of the empty set is infinity. For every closed \(K\subset\mathbb R^{n+1}\), the set of its finite points failing this condition has parabolic Hausdorff dimension at most \(n\). This is sharp: every point of a compact spatial disk contained in a single time slice fails the condition, and the disk has parabolic dimension \(n\). It is the exceptional set of *strictly positive-time* returns that is bounded here.

**Compact reduction and descriptive class.** For compact \(K\), write \(h_K(z)=\mathbb E_z e^{-\sigma_K^+}\), with value zero for the exponential at infinity. This function is lower semicontinuous. Indeed let \(v_a(y)\) be the bounded Borel discounted hit payoff for an inclusive hit of \(K\) starting at the absolute time \(a\). Borel measurability follows by testing compact path segments against the distance to the closed set. For rational \(a>t\) set
\[
 h_a(x,t)=e^{-(a-t)}\int g_{a-t}(y-x)v_a(y)\,dy,
 \qquad g_b(y)=(4\pi b)^{-n/2}e^{-|y|^2/(4b)}.
\]
This is continuous for \(t<a\) by \(L^1\)-continuity of the Gaussian and extends as a lower semicontinuous function by zero for \(t\ge a\). It is exactly the payoff for seeking a hit only from time \(a\) onwards. Letting rational \(a\) decrease to \(t\), the allowed hit-time infima decrease to \(\sigma_K^+\) for each continuous path. Therefore \(h_K=\sup_{a\in\mathbb Q}h_a\). The bad set is the union of the compact sets \(B_m=K\cap\{h_K\le1-1/m\}\). For unbounded closed obstacles use compact truncations on a countable cover by interiors of bounded closed boxes. Immediate return is local by continuity of the path at its initial point.

**A compact bad piece cannot carry a continuous heat potential.** If \(\dim_{H,p}B_m>n\), take a probability \(\nu\) on it with \(\nu(B(z,r))\le Cr^s\) for some \(s>n\) by Frostman's lemma on the parabolic metric. Write \(W(w-z)\) for \(g_{w_t-z_t}(w_x-z_x)\) at strictly positive lags and zero otherwise. The discounted future potential
\[
              V(z)=\int e^{-(w_t-z_t)}W(w-z)\,d\nu(w)
\]
uses only strictly later source times. It is bounded and continuous: on a ball of radius \(r\) the positive-lag kernel is bounded on each shell by \(C_n d_p(w,z)^{-n}\), so the near integral is \(O(r^{s-n})\) uniformly in \(z\). The separated kernel is continuous, including across zero lag off the spatial diagonal. The potential is positive at earlier observation times and vanishes after the last source time. Off \(B_m\) it solves \((\partial_t+\Delta_x-1)V=0\). This follows by differentiating the separated Gaussian there; for the time derivative note the sign from the spatial source lying in the future.

For an inclusive first hit \(\sigma\) of \(B_m\), bounded stopped Itô on compact exhaustions, clipped at an absolute time beyond \(B_m\), gives
\[
                  V(z)=\mathbb E_z[e^{-\sigma} V(Z_\sigma);\sigma<\infty].
\]
This also holds on \(B_m\) since the inclusive hit there is zero. Continuity handles the boundary limit, and on no hit the final potential is zero. Thus \(0<V(z)\le M=\max_{B_m}V\) at earlier starts, and \(V\le M\) everywhere. Choose \(z_*\in B_m\) attaining \(M>0\). From \(z_*\), ignore contacts up to a deterministic delay \(\epsilon>0\) and then apply the inclusive identity by the Markov property. Writing \(\sigma_\epsilon=\inf\{u\ge\epsilon:Z_u\in B_m\}\), this yields
\[
 \mathbb E_{z_*}[e^{-\epsilon}V(Z_\epsilon)]\le M\mathbb E_{z_*} e^{-\sigma_\epsilon}.
\]
The left side tends to \(M\) by bounded continuity. The right side tends to \(Mh_{B_m}(z_*)\). Hence \(h_{B_m}(z_*)=1\), impossible since \(h_{B_m}\le h_K\le1-1/m\) on \(B_m\). This proves the assertion without a claim of polarity at the borderline dimension \(n\). The same proof forbids on an individual \(B_m\) any nonzero finite positive measure with bounded continuous discounted potential. For instance, ball growth \(Cr^n(\log(e/r))^{-1-\eta}\) at small radii, \(\eta>0\), is already excluded by summing the shells.

**Connection to the heat Dirichlet problem.** At an immediate-return point \(z=(x,t)\), for any \(\delta>0\) the probability from \(z\) of a free hit within absolute times \([t+b,t+\delta]\) increases to one as \(b\downarrow0\). From a nearby starting position and time the unrestricted spatial density at \(t+b\) converges in \(L^1\) to the Gaussian from \(z\). Its subsequent hit kernel on this fixed interval is the same bounded function for all starts. Therefore the probability of a hit in that interval approaches the one from \(z\). Earlier genuine exits only shorten the delay. First choose \(b\), then let interior starts tend to \(z\); finally send \(\delta\) to zero. Brownian spatial maximal bounds give convergence of the first-exit location to \(z\) in probability. This implies the required boundary limits for bounded continuous data when the Brownian law represents caloric measure, in particular on the bounded domains of the regularization construction. It also holds on any component whose obstacle contains the local test set. All directions correspond to elapsed time; physical heat time is obtained by reflection.
