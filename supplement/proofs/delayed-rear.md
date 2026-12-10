# A strictly entropy-increasing one-sided first-exit cell

In elapsed time start at \((b,0)\), \(b>0\). Fix \(t_*>0\). Open the absorbing line \(x=0\) exactly for \(t_*<t<t_*+\lambda^2\). During the opening all of space is free. Upon closure activate an additional wall at \(x=-d\lambda\) for the **closed** time interval from \(t_*+\lambda^2\) to \(t_*+(1+L)\lambda^2\), with
\[
                          d=2^{-32},\qquad L=256 .
\]
The complement of these closed screen pieces is open; one may take the component of the pole. Switching at finitely many specified instants carries no point mass. A surviving path after the final switch hits the permanent front almost surely. All hits use increasing elapsed time, or equivalently decreasing physical time.

**Theorem.** Use \(f(t)=b(4\pi t^3)^{-1/2}e^{-b^2/(4t)}\) and \(L_\lambda=\int(\sum_i f_i^\lambda\log f_i^\lambda-f\log f)\,dt\) as in [round 17](gate-entropy.md); the two labels are actual distinct wall positions. The true fixed-pole laws satisfy
\[
               \lim_{\lambda\downarrow0}\frac{L_\lambda}{\lambda^2 f(t_*)}
                   = S_d < -1/5 .
\]
Thus this modification has a strict local entropy gain even from one-sided incidence. A single domain with these finitely many vertical wall pieces has exit dimension at most 2. The assertion concerns the sign and size of a potential iterative building block.

## Flux after an unobstructed opening

Use gate units and unit incident flux. Before opening the live spatial profile on the real line is \(x_+\). Opening for one unit of time leaves at closure the free profile \(H(x)=\int_0^\infty y g(x-y)\,dy\), \(g(z)=e^{-z^2/4}/\sqrt{4\pi}\). Since \(H(z)-H(-z)=z\), the right cloud contributes exactly \(1+j(r)\) at the original front for all durations \(r>0\) after closure, where, writing \(h(z)=H(-z)\) for \(z\ge0\),
\[
 j(r)=\int_0^\infty h(z)\frac{z e^{-z^2/(4r)}}{\sqrt{4\pi}r^{3/2}}\,dz
     =\frac{r^{-1/2}-\arctan(r^{-1/2})}{\pi}.
\]
Indeed \(h(0)=1/\sqrt\pi\), \(h'(z)=-\operatorname{erfc}(z/2)/2\). Integrate by parts against the spatial derivative of the Gaussian; \(\int_0^\infty g_r(z)\operatorname{erfc}(z/2)\,dz=\arctan(1/\sqrt r)/\pi\), by polar coordinates in the positive quadrant after Gaussian scaling. In the absence of an auxiliary wall the same \(j\) is the return flux from the entire left cloud. It integrates to the mass \(\int_0^\infty h(z)dz=1/2\).

For \(0<r<L\), the open interval \(0<z<d\), \(z=-x\), delivers nonnegative endpoint fluxes \(k_F,k_R\) from initial \(h(z)\); the outer left ray delivers \(j_d(r)\) defined by replacing \(h(z)\) with \(h(z+d)\) in the formula for \(j\). The total front and rear densities are
\[
            F(r)=1+j(r)+k_F(r),\qquad R(r)=j_d(r)+k_R(r).
\]
For \(r>L\) there is only one combined front density \(1+j(r)+l(r)\) with \(0\le l(r)\le j(r)\): paths removed by the auxiliary screen are deleted from the original left-cloud first hits of zero after \(L\). During the unobstructed unit interval the exit flux is zero. Thus \(S_d\) is the integral after closure of the wall densities times their logarithms; the uniform flat reference has integrand \(1\log1=0\). The total post-closure excess over the unit front flux has mass 1, by recurrence and rerouting exactly the unit of original front arrivals from the opening. This describes first hits, including all surviving particles in the pocket at closure.

## Reproducible upper bound for the signed integral

Let \(v=\sqrt r,\ v_0=2^{-10}\), and \(P(u)=u\log u\). Both interval fluxes are bounded by \(1/(\pi v)\), by comparison with first hits on the relevant half-line from density at most \(h(0)\). Also \(j_d\le j\le1/(\pi v)\). For \(v<v_0\) both wall densities are at most \(1/v\), hence their combined positive contribution integrates to at most \(4v_0(1+\log(1/v_0))\).

For \(v_0\le v\le16\), each interval flux is at most \(d\). To verify this, differentiate the Dirichlet sine kernel on \((0,d)\), use the initial bound \(h(0)\), and bound the absolute sum by \(2\pi h(0)d^{-1}\sum_{n\ge1}n e^{-n^2\pi^2r/d^2}\). The inequality \(e^{-s}\le6/s^3\), \(\sum_{n\ge1}n^{-5}<2\), and \(24d^4<v_0^6\) suffice. Further, \(0\le j-j_d\le d/(2\sqrt{\pi}v)\) by \(|h'|\le1/2\). From \(x-\arctan x=\int_0^x u^2/(1+u^2)\,du\) one obtains \(j(256)\ge (1/16)^3/[3\pi(1+1/256)]\). All flux arguments for this comparison lie in \([1/100000,2048]\), where \(|P'|\le13\). Thus replacing \(P(F)+P(R)\) by \(\psi(j)=P(1+j)+P(j)\) costs at most \(13L(2d+d/(2v_0))\) in the integral.

On the tail \(r>L\), \(j(r)\le1/(3\pi r^{3/2})\) by the same integral formula. The combined density yields at most \(4j(r)\) in the signed integral there, since \(\log(1+2j)\le2j\) and \(2j\le1\). Hence the tail costs at most \(8/(3\pi\sqrt L)\).

To bound the remaining middle integral, divide each dyadic \(v\)-band between \(v_0\) and 16 into 64 equal bins. The function \(j(v^2)\) decreases and \(\psi\) is convex, so the maximum of its endpoint values bounds the entire integrand. Multiply by the exact difference of squared bin endpoints. The [rational script](../computation/delayed-gate.py) bounds arctangents by the alternating series after reducing to \([0,1/2]\), encloses \(\pi\) by Machin's identity, and bounds each logarithm by the series for \(2\operatorname{arctanh}((u-1)/(u+1))\) after dyadic reduction to \(1\le u\le2\). Each tail bound and outward rounding is explicit. The resulting four upper bounds sum to at most
\[
                   -224629669307/10^{12}<-1/5 .
\]
This certificate already uses a nonzero spatial separation and finite activation duration.

## Fixed-pole transfer with the entropy sign in both directions

Couple to the flat first-hit process. The only arrivals affected are the baseline front hits inside the open gate; any other trajectory hits the original wall before it can encounter the auxiliary wall. Upon such a hit at \(s\in(0,1)\) in cell time, release the path and apply the strong Markov property. As in round 17, the incoming density in normalized units is \(w_\lambda(s)=f(t_*+\lambda^2s)/f(t_*)\to1\) uniformly. All post-closure *surplus* and rear density measures from these rerouted paths are trapped between \(\inf w_\lambda\) and \(\sup w_\lambda\) times their unit-cell counterparts. The unaffected baseline after closure stays on the front.

For detail set \(g_\lambda(r)=f(t_*+\lambda^2(1+r))/f(t_*)\). In the entropy relative to the local reference \(f(t)\), use \(\Phi(v)=v\log v-v+1\) and conservation of the rerouted mass. The normalized opening term is \(\int_0^1 w_\lambda(s)\Phi(0)\,ds\to1\). The front term is \(\int g_\lambda\Phi(1+e_\lambda/g_\lambda)\) for the rerouted surplus \(e_\lambda\); the rear signed term is \(\int R_\lambda(\log(R_\lambda/g_\lambda)-1)\), supported on \(0<r<L\). On compact \(r\)-ranges \(g_\lambda\) is uniformly bounded above and away from zero for small \(\lambda\). At zero the bounds \(O(1+r^{-1/2})\) on densities give an integrable entropy envelope. Beyond \(L\) the surplus is \(O(r^{-3/2})\) uniformly, while \(g_\lambda(r)\ge c_{b,t_*}(1+r)^{-3/2}\) for \(\lambda\le1\). The front term there is bounded by a constant times the surplus. Dominated convergence gives the stationary integral, since in the limit the compensating linear terms sum to zero.

The correction from relative to ordinary logs tends to zero after normalization. A rerouted path's cell time is dominated by \(1\) plus a first-passage time to zero starting at the absolute position at closure. From a release at the front inside the gate this position has a centered Gaussian law of variance at most 2. The reflection bound yields a uniform \(O(r^{-1/2})\) probability tail for the dominant time; adding the auxiliary can only shorten it. Consequently \(\log(1+r)\) is integrable uniformly, and bounds the relevant \(\log f(t_*+\lambda^2r)\) up to fixed constants. The input and output logs converge to \(\log f(t_*)\), as in round 17. This proves the stated fixed-pole limit.
