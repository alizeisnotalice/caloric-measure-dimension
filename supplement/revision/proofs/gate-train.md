# Uniform interaction estimates for a train of delayed gates

Use the spatial positions \(0,-d\), \(d=2^{-32}\). Let \(P=2^{32}\), \(N\ge1\). Before time zero and after \(NP\) there is just the original front at zero. Inside \([0,NP]\) both screens are absent in each open interval \((nP,nP+1)\), \(0\le n<N\); in each intervening closed phase they both absorb. At time 0 keep the original front; include the finitely many activation endpoints when closing the absorbing sets. Endpoint conventions at isolated space-time points give zero mass. This is a finite modification of one wall. The large period is chosen to give a simple uniform error bound.

**Theorem.** With steady incoming profile \(p x_++(1-p)(-x)_+\), \(0\le p\le1\), the integrated change \(S_N(p)\) of the sum of the labelled fluxes times their logarithms, relative to unmarked unit incidence, is strictly less than \(-N/5\). For any fixed finite \(N\), insert this pattern at a positive elapsed time \(t_*\) and spatial scale \(\lambda\), so the full perturbation lasts \(NP\lambda^2\). The fixed-pole true first-exit signed entropy divided by \(\lambda^2 f_b(t_*)\) tends to \(S_N(1)\) for a pole at \(+b\), and to \(S_N(0)\) for a pole at \(-b\), \(b>0\). The same limit with parameter \(p\) holds for the indicated mixture of those two initial laws. The error in the stationary bound per period is uniform in \(N\); the fixed-pole convergence is for each fixed \(N\).

## Renewal at actual attempts to hit the temporarily open screens

Start temporarily with the matched profile \(p x_++(1-p)(-x-d)_+\), which gives unit total flux split as \(p,1-p\) for the continuously closed pair. First consider pure right incidence. A hit attempt inside an open interval is released at its own contact position \(0\) or \(-d\). Run freely to closure for the remaining time \(h\in(0,1]\). Then run until the next attempt to hit the closed pair. If its time is in a later opening, repeat; otherwise it is a true absorption. There can be at most one release per opening on each path. Conditional on a release side \(i\), let \(K_{ij}(h,r)\,dr\) be the next attempt distribution by side \(j\), at duration \(r\) after closure. All these kernels are nonnegative.

The outer ray on the release side contributes
\[
 b_h(r)=\int_0^\infty g_h(z)\,f_z(r)\,dz=\frac{\sqrt h}{2\pi\sqrt r(h+r)} .
\]
The other ray contributes at most \(b_h(r)\) by Gaussian monotonicity. The pocket distribution at closure is a subprobability. On it the killed sine kernel gives each endpoint flux bounded by
\(2\pi d^{-2}\sum_{m\ge1}m e^{-m^2\pi^2r/d^2}\le 8d^2/(\pi^3r^2)\), using \(e^{-s}\le2/s^2\) and \(\sum m^{-3}<2\). Consequently for \(r\ge1\) the total kernel \(T(h,r)=\sum_jK_{ij}(h,r)\le3r^{-3/2}\). It is independent of \(i\) by reflection about the midpoint. With \(h\) integrated uniformly on \((0,1)\), the ray contributions are exactly \(j,j_d\), and the pocket contributions \(k_F,k_R\) from [round 18](delayed-rear.md), since \(\int_0^1g_h(z)\,dh=H(-z)\) for \(z\ge0\).

The total attempt density at any time inside any opening lies between 1 and \(1+\epsilon\), \(\epsilon=64P^{-3/2}\). To see this, start with the baseline one. If the earlier opening densities are at most 2, the additional attempts come from the immediately preceding release on each path and have total density at most \(2\sum_{k\ge1}3(kP-1)^{-3/2}<54P^{-3/2}\); use \(kP-1\ge kP/2\) and \(\sum k^{-3/2}\le3\). This closes the induction. The right-baseline contribution remains exactly 1. In the closed phase \(r\in(0,P-1)\) the direct contributions from releases in earlier periods (excluding the current opening) are bounded by \(2\sum_{k\ge1}3(kP)^{-3/2}<\epsilon\). These decompositions count each uninterrupted return leg once.

## Signed entropy over a period

Use \(v=\sqrt r,\ v_0=2^{-10},\ L=256\). The short and middle estimates are for the two actual fluxes \(F,R\); no extra label for the number of releases is counted. Write \(\ell(y)=y\log y\). For the matched pure-right source the base current-opening comparison on \(v_0^2\le r\le L\) is the pair \(1+j,j\) with total absolute discrepancy at most
\[
     2d+d/(2v_0)+\epsilon(1+2/v_0).
\]
Indeed the first two terms come from the spatial separation in round 18. The additional current releases have total density at most \(\epsilon\int_0^1 T(h,r)\,dh\le 4\epsilon/(\pi v)\); earlier direct returns contribute at most \(\epsilon\). The baseline rear flux lower bound \(j_d\ge j-d/(2v_0)>1/100000\) on this range and the upper bound \(2048\) permit the same Lipschitz constant 13 for \(\ell\).

In the tail \(L\le r<P-1\), the total density equals \(1+E\), with
\[
      E\le(1+\epsilon)(2j(r)+48d^5/r^3)+\epsilon <1.
\]
Here the sine-kernel bound from round 18 applies separately to the two uniformly averaged pocket fluxes. Since merging the labels only increases \(\sum\ell\), the tail integral is at most \((1+\epsilon)(8/(3\pi\sqrt L)+48d^5/L^2)+2\epsilon P\). The same matched bounds hold for pure left incidence by reflection, and for a convex mixture by convexity of the sum.

For the prescribed unshifted input, the initial discrepancy on the left is a nonnegative density at most \(d\) everywhere. At every closure this part of the survivor density is still at most \(d\), by free heat propagation and killing. Each endpoint then receives extra density at most \(2d/(\sqrt\pi v)\) by full-line first hits of that endpoint. In the short range \(v<v_0\) each full flux stays below \(1/v\), since it is at most \(1+2/(\pi v)+4\epsilon/(\pi v)+\epsilon+2d/(\sqrt\pi v)\). This pointwise inequality holds for either pure matched source and therefore for the mixture with the indicated correction. The short signed cost is the same \(4v_0(1+\log(1/v_0))\) as in round 18. For \(v\ge v_0\) each full flux stays below 2048; hence the positive increase in \(\ell\) is at most 9 times the additional mass even when the starting density vanishes. Integrated over the period this costs at most \(72d\sqrt P\).

During the opening there are no hits. Adding the bounds above to the round-18 rational upper bound \(B_{18}\) costs at most the following per period:
\[
        13 L\epsilon(1+2/v_0)+
        \epsilon\,8/(3\pi\sqrt L)+(1+\epsilon)48d^5/L^2+
        2\epsilon P+72d\sqrt P .
\]
The bound covers both pure sides and arbitrary proportions, and includes the full portion between the marked return burst and the next opening.

## End of the train and fixed-pole scaling

After \(NP\) the only flux is at the original front. Removing all auxiliary walls from the construction can only increase the submeasure on hits after \(NP\), since a path surviving the real train has the identical first hit in the domain with only the front gates. For that latter domain the renewal bound applies with total kernel \(2b_h(r)\le3r^{-3/2}\); the initial total reference flux at zero is exactly one, for either side or mixture. The final flux is at most \(1+E_*\) with \(E_*\le\epsilon\) pointwise and \(\int E_*\le\sum_{k=1}^N12/\sqrt{kP-1}\) by the return tail from each opening. Even if the true flux is less than 1, its signed contribution is at most \(2E_*\). Thus the final cost is at most \(36N/\sqrt P\). The [exact check](../computation/gate-train.py) sums the margins and gives \(S_N(p)<-N/5\).

For the fixed-pole limit, orient the initial side as positive for this paragraph. At the start of the first opening the flat survivor density is \(u(x)=1_{x>0}(g_{t_*}(x-b)-g_{t_*}(x+b))\). Its inward slope is \(f_b(t_*)>0\). The rescaled profile \(u(\lambda x)/(\lambda f_b(t_*))\) tends pointwise to \(x_+\) and is dominated by \(C x_+\) by the bounded first spatial derivative. Reflect for left incidence. Through a fixed finite sequence of phases the true fluxes are positive-kernel integrals of this initial density. Free Gaussian propagation, killed-interval/ray propagation and the preceding bounds give pointwise convergence almost everywhere and domination by the steady flux times a fixed constant. Over compact scaled time ranges the signed entropies relative to the scaled reference \(g_\lambda(s)=f_b(t_*+\lambda^2s)/f_b(t_*)\) converge, since the birth singularities are \(O(1+r^{-1/2})\) and \(g_\lambda\) stays bounded above and below there.

For the infinite tail, couple the perturbed and continuously closed front laws pathwise. At scaled time \(NP\), discrepancy of the surviving profiles has uniformly bounded total mass and absolute first spatial moment (in gate units, with incident density normalization). Indeed disagreeing paths have either a reference first hit in an opening or a true rear hit inside the train. The former events have uniformly bounded scaled mass from \(g_\lambda\); the latter do also by the compact-time kernel comparison. From the corresponding stopping instant the free spatial position at the end of the train has expected absolute value at most \(d+C\sqrt{NP}\). The first moment of the total variation of the profile difference is bounded by these stopped free-path estimates. Propagating on the two rays yields flux difference at duration \(s\ge1\) after the last switch bounded by \(C_N s^{-3/2}\), by the spatial first-passage kernel. Since \(g_\lambda\ge c_N(1+s)^{-3/2}\) for \(\lambda\le1\), the relative entropy integrand on the tail is dominated by a constant times the absolute difference (use \(\Phi(v)\le C|v-1|\) on bounded \(v\)-ranges, including zero). The correction to ordinary logs after subtracting \(\log f_b(t_*)\) is dominated by \(C_N(1+\log(1+s))s^{-3/2}\) there and tends to zero. Linear compensating mass terms cancel: on the differing paths both exit times are a.s. finite and their mass is finite, also for steady incidence by the same two-event argument. Thus the normalized fixed-pole integrals have the asserted limits. In particular this proves accumulation for any prescribed finite number of gates at the same scale. It does not transfer a positive submeasure to infinitely many nested spatial scales.
