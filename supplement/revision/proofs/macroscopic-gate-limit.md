# A power contraction on a fixed interval of nonvanishing exit mass

Run Brownian motion with spatial generator \(\Delta\) and increasing elapsed time. Let \(0<A<B<\infty\), \(P=2^{32}, d=2^{-32},\theta=2^{-58},q=1+\theta\). For each \(N\ge1\) take \(\lambda=\sqrt{(B-A)/(NP)}\). The wall at zero is permanent outside \([A,B]\). In each of the \(N\) periods it opens for its first \(\lambda^2\) time units; for the rest of the period both zero and \(-d\lambda\) absorb. Take the closed screen pieces at switching instants. The pole at time zero has spatial position \(b>0\), or \(-b<0\); mixtures of fixed poles on the two sides are also allowed. Let \(f_+,f_-\) be the respective contributions to the originally flat exit-time density \(f=f_++f_-\). For one pole \(f(t)=|b|(4\pi t^3)^{-1/2}\exp(-b^2/(4t))\). Denote the modified physical wall densities by \(F_{i,N}\), \(i=0,1\); only the front is present outside the train.

**Theorem.** The mass in \([A,B]\) tends to \(\int_A^B f(t)dt>0\) and the unmarked time measure there converges weakly to \(f(t)dt\). There is a function \(J_q(v_+,v_-)\) defined by two periodic flux profiles below, for which
\[
 \lim_{N\to\infty}\int_A^B\sum_i F_{i,N}(t)^qdt
 =\int_A^B J_q(f_+(t),f_-(t))dt
 \le (1-\theta/(6P))\int_A^B f(t)^qdt.
\]
After \(B\) the surviving front density converges to \(f\) in \(L^1\) and \(L^q\). Before \(A\) the density is exactly \(f\). Thus the whole signed change of the labelled integrated \(q\)-power has limsup at most \(-\theta/(6P)\int_A^B f^q\). Each first exit is finite almost surely by recurrence after \(B\). Reflection converts the construction to the heat clock of decreasing physical time.

## Summable history in a periodic train

In gate units consider first incidence on a continuously closed pair at \(0,-d\) from the outer right or outer left ray. After such an attempt, a hit in a closed phase is final; for an attempt in an open phase run freely until closure and continue with the true pair-hit kernel of [round 19](gate-train.md). If this hits during another opening, repeat. One release misses absorption before the next opening with probability at most \(6/\sqrt{P-1}<1/100\), by the bound \(3r^{-3/2}\) on its next return density at \(r\ge1\). The free closed-pair hit after a release is a.s. finite. Thus absorption in an infinite future train is a.s. finite as well, by strong Markov after each successive release.

Let \(h_{\ell,i}^{\pm}(s)\), \(0\le s<P\), be the resulting exit density on wall \(i\) in output period \(\ell\ge0\), from unit density of original input attempts on the single phase interval \([0,P)\) on side \(\pm\). Direct hits on the closed portion are included. The kernels are positive linear maps of the incident phase density. Periodic translation makes their response in any later period depend only on the number of periods elapsed. In particular, constant incidence from the beginning of the train yields the partial sums \(\sum_{\ell=0}^k h_{\ell}^{\pm}\) in period \(k\), with the same distribution there regardless of the number of future periods.

These sums are the matched steady-source fluxes of rounds 19–20 (initial spatial profile \(x_+\) for the right or its left reflection about \(-d/2\)). They increase to \(a^\pm=\sum_{\ell\ge0}h_\ell^\pm\). Each component vanishes during the opening and is bounded in the closed phase by \(C(1+r^{-1/2})\), where \(r=s-1\); the constant is independent of \(k\) by round 19. Consequently the tails go to zero in \(L^u([0,P])\) for every \(1\le u<2\), by dominated convergence. The mass identity for the infinite train and Tonelli give \(\int_0^P\sum_i a_i^\pm=P\), because the total mass of the single input cohort is \(P\). For matched steady inputs the period Taylor bound of [round 20](gate-power.md) applies directly: the proof used the pure matched estimates before allowing the extra nonnegative error for initial displacement. For pure left it also follows by reflection. Hence
\[
    \int_0^P\sum_i(a_i^\pm)^q\,ds\le P-\theta/6 .
\]
Convexity now gives the asserted upper estimate for
\[
 J_q(v_+,v_-)=P^{-1}\int_0^P\sum_i(v_+a_i^+(s)+v_-a_i^-(s))^q\,ds .
\]

## Variable input from a fixed pole

For a right pole, the original first-hit density on the closed pair is exactly \(f_+\) on the front. Initially match a left pole by translating both that pole and its prior reference wall by \(-d\lambda\), giving the baseline density \(f_-\) on the rear. During the train both inputs evolve under the same two-wall rule. Use phase coordinates \(t=t_k+\lambda^2s,\ t_k=A+kP\lambda^2\); densities in this paragraph are per **physical time**, pulled back by composition, without the Jacobian. Brownian scaling then makes the response to an incident density on an opening the same positive operator as in gate units.

Freeze either input function \(v=f_\pm\) at \(t_k\). For an integer \(L\ge1\), the norm of the difference between the corresponding true period density and \(v(t_k)\sum_{\ell=0}^k h_\ell^\pm\) in \(L^q(ds)\) is bounded by
\[
 \omega_v((L+1)(B-A)/N)\,\|a^\pm\|_q
       +2\|v\|_\infty\left\|\sum_{\ell\ge L}h_\ell^\pm\right\|_q .
\]
Here the functions \(v\) and their continuity moduli refer to the fixed compact interval \([A,B]\), and the norm sums over the two wall labels. Positivity bounds each input error by its supremum times the corresponding unit-cohort response. The recent cohorts use uniform continuity and the old cohorts use the integrable history tail. The bound tends to zero uniformly in \(k\) by first choosing \(L\), then \(N\). Replacing the partial profile with \(a^\pm\) has uniformly small extra norm for \(k\ge L\); the first \(L\) periods carry total time \(L(B-A)/N\). All period norms are uniformly bounded. The norm inequality for powers on bounded \(L^q\) sets, multiplication by \(\lambda^2\), and a Riemann sum now give the equality with the integral of \(J_q\). The analogous \(L^1\) calculation with a continuous time test and the phase mass identity gives the weak convergence.

For the original left pole the flat survivor profile \(u_A\) on the left at time \(A\), extended by zero on the right, is a difference of reflected Gaussians. It is globally Lipschitz, belongs to \(W^{1,1}(\mathbb R)\), and vanishes on the wall. Translating by \(d\lambda\) costs \(O(\lambda)\) in \(L^1\) and \(L^\infty\). Positivity and subprobability of true absorption control the \(L^1\) difference of the two subsequent wall densities by \(O(\lambda)\). To bound its higher powers, propagate the absolute initial error through all switches. The live density remains at most \(C\lambda\) by heat evolution and killing. At duration \(\lambda^2r\) after each closure its free first-hit density on either endpoint is at most \(2C/\sqrt{\pi r}\), by the half-line formula integrated on both sides. Hence the signed error is bounded uniformly in physical \(L^{3/2}([A,B])\), since \(N\lambda^2=(B-A)/P\). Interpolation between \(L^1\) and \(L^{3/2}\) gives convergence to zero in \(L^q\). This proves both interval claims for the actual unshifted pole.

## Removing the train

For a matched side, couple with its continuously closed original side wall up to \(B\). A baseline path which has not reached that wall by \(B\) never saw either screen during the train. Any additional survivor at \(B\) comes from a release in one of the \(N\) windows. Count by its last release. The attempt density per physical time in an opening is bounded by \(2\max_{[A,B]} f\) for either matched contribution with its corresponding amplitude, by positivity and the steady renewal bound. The probability of no next attempted hit by \(B\) from a release \(j\) periods from the end is at most \(6/\sqrt{jP-1}\), integrating the return tail from the last closure. The mass of the additional survivors is therefore at most
\[
 12\|f\|_\infty\lambda^2\sum_{j=1}^N(jP-1)^{-1/2}=O(N^{-1/2})
\]
for a pure side, and the same order holds for finite mixtures. For the left input, translate its matched baseline survivor at \(B\) back to the true flat wall; this costs \(O(\lambda)\) in \(L^1\) by the same reflected Gaussian estimate. The initial matching error at \(A\) also costs \(O(\lambda)\) in survivor mass norm at \(B\). Thus the true and flat survivor measures at \(B\) differ by \(O(N^{-1/2})\) in total variation norm. Both evolve from then on towards the same permanent front, so the \(L^1\) flux difference after \(B\) obeys the same bound.

To upgrade the tail convergence, the true front exit submeasure after \(B\) is dominated by the domain with the same openings but no rear screen. Its density is the flat reference plus returns from the last release. For that front-only process, the two-ray next-attempt kernel is bounded by \(3r^{-3/2}\) at \(r\ge1\); attempts in the windows have bounded density by the same renewal argument. Summing over past windows at any \(t\ge B\) gives a bounded surplus independently of \(N\) since \(\sum_{j\ge1}(jP-1)^{-3/2}<\infty\). The flat reference is bounded there. A uniform \(L^\infty\) bound and the proved \(L^1\) convergence imply the stated \(L^q\) convergence on the infinite tail.

The theorem assigns a strictly negative change to the full positive-mass interval for a flat starting wall, with the true time distribution recovered macroscopically. Its periodic response is deterministic. Transfer with a scale ratio bounded independently of depth in a single evolving domain is still required for a strict Hausdorff dimension excess.
