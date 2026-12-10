# Phase contraction for a true array at fixed separation, independently of its cardinality

Let \(P=2^{32}, d=2^{-32}, \theta=2^{-58}, q=1+\theta,\kappa=\theta/(6P)\). In spatial gate units (physical scale \(\lambda=1\)) place pairs \(\{x_j-d,x_j\}\) at finitely many sites; assume distinct \(x_j\)'s differ by at least \(4D\), with \(D\ge2^{160}\). All endpoints open simultaneously for one unit per period, with one common uniform phase. Inject arbitrary nonnegative time densities \(f_{j,-},f_{j,+}\in L^1\cap L^q\) at the continuously closed pair's two endpoints, independently of that phase, and write \(f_j=f_{j,-}+f_{j,+}\). An arrival in an opening runs until the actual next absorption in the *whole* array. Denote the resulting exit densities at its endpoints by \(Tf\), using \(f\) also for the two-index input vector when an operator acts on it. Then
\[
    \mathbb E_\phi\sum_e\int (Tf)_e^q
         \ \le\ (1-\kappa/2)\sum_j\int f_j^q .
\]
There is no dependence on the number of pairs, their maximum separation, or the temporal variation of the inputs. At physical scale \(\lambda>0\), the separation hypothesis is \(4D\lambda\). For an exterior or gap pole one may stop first on the continuously closed array, giving actual first-attempt inputs and, by strong Markov, the true periodically gated first exit. All exits are a.s. finite: every free leg to the static array is finite, and the chance of requiring another release is at most the isolated-pair probability of remaining alive at the next opening, \(<1/100\).

## Uniform kernel estimates in both indices

Let \(K_{ij}(h,r)\) be the density at endpoint \(j\) of the next static-array attempt from an opening release at endpoint \(i\), with \(0<h\le1\) units of free time to closure and then \(r>0\) units until the attempt. Both the maximum row sum and the maximum column sum of this nonnegative matrix are at most
\[
          16 h^{-1/2}r^{-1/2},\qquad 256\sqrt h\,r^{-3/2}.
\]
Here is a direct proof. Put \(g_h(y)=e^{-y^2/(4h)}/\sqrt{4\pi h}\) and \(\delta(y)=\operatorname{dist}(y,\{x_j-d,x_j\}_j)\). The endpoints are the union of two 1-separated families. On each, monotonicity and an integral comparison on the two rays give \(\sum g_{2h}(y-x)\le1+2g_{2h}(0)\). Thus the closure profile from one unit at *every* endpoint satisfies
\[
          \sum_i g_h(y-i)\le 8 h^{-1/2}\exp(-\delta(y)^2/(8h)).
\]
In this formula the index \(i\) denotes its actual endpoint coordinate. The short-time column bound follows by comparison to first hits on the single target line from a profile bounded by \(8h^{-1/2}\), whose integral kernel over the starting location equals \(2/\sqrt{\pi r}\). For the short-time row bound sum the same single-line upper bounds over target coordinates. After translating each target to zero the Gaussian sum over its relative positions obeys the same supremum bound \(8h^{-1/2}\).

For the long-time bound, survival to \(r/2\) from \(y\) is at most \(\delta(y)/\sqrt r\) by the reflection formula at a nearest line. From any surviving location the density at a single endpoint after a further \(r/2\) is at most \(2/r\), by maximizing the free line first-passage density over initial distance. Only the two ends of the containing gap can then be hit. Therefore the total density at time \(r\) is at most \(4\delta(y)r^{-3/2}\). For a single release the mean of \(\delta(y)\) is at most \(\sqrt{2h}\), giving the row bound. For a single **target** integrate \(2\delta(y)r^{-3/2}\) against the displayed closure profile just in the two adjacent gaps. Each finite gap contributes at most \(2\int_0^\infty u e^{-u^2/(8h)}du=8h\) before the prefactor, and a ray contributes at most \(4h\). This gives the stated 256 bound.

Consider the periodic response to unit input at every endpoint, and, separately, the response to unit input at only one endpoint with its density summed over *all* outputs. In both cases the relevant attempted densities in openings are at most 2 (respectively per endpoint and in total). Induct forward from finitely many past cohorts and then pass monotonically to the infinite past: earlier openings contribute at most \(2\cdot256\sum_{k\ge1}(kP-1)^{-3/2}<1\). The column estimate applies to the first system, the row estimate to the second. In a closed phase at duration \(r\) from closure the actual responses are at most
\[
                       H(r)=2+64/\sqrt r .
\]
Indeed the current opening contributes at most \(\int_0^1 2\cdot16 h^{-1/2}r^{-1/2}dh\), older openings contribute less than 1, and the constant direct density is at most 1. The isolated operator \(T_0\), in which particles see only their own pair, satisfies both bounds by the same argument on its disjoint blocks.

## Relative power error, followed by the contraction

For \(p=3/2\), give the output product of phase probability, time Lebesgue measure and endpoint counting measure. Give the input time Lebesgue and endpoint counting measure. Both \(T\) and \(T_0\) have operator norm at most 4096 from \(L^p\) to this output \(L^p\). For detail, let \(A_i\) be the steady per-output response from all unit inputs on the infinite past. Jensen for the response kernel bounds \((Tf)_i^p\) by \(A_i^{p-1}(T|f|^p)_i\), also for absolute values of signed inputs. After integrating the output and averaging the phase, the coefficient of a unit of \(|f_e(s)|^p\) is independent of \(s\). Fold one period of input at \(e\) onto all output phases as in [round 27](phase-averaging.md). The summed folded response has density bounded by \(H\), as does each \(A_i\). Thus the coefficient is at most \(P^{-1}\int_0^{P-1}H(r)^pdr<4096\); for example use \(H^p\le2(2^p+64^p r^{-3/4})\). This even bounds the \(p\)-th power of the norm. The loose norm bound 4096 suffices.

Couple a release with its isolated-parent path. Starting at either endpoint, the probability of reaching distance \(D\) before the next attempt is at most \(8/D^2+2/D\): use the Brownian maximal inequality before closure and the interval hitting formula to return to that endpoint afterwards, as in [round 25](array-replacement.md). The expected number of isolated releases is at most \(100/99\). An encounter with another pair before isolated absorption requires leaving one such neighbourhood. For each input endpoint, phase and time, the total variation norm of the difference between the two output probabilities is therefore at most \(22/D\). This yields \(\|T-T_0\|_{1\to1}\le22/D\) on the same measure spaces. By interpolation,
\[
 \|T-T_0\|_{q\to q}\le (22/D)^\alpha8192^{1-\alpha},
 \qquad \alpha=\frac{1/q-2/3}{1-2/3}>15/16 .
\]
This is an ordinary interpolation inequality between linear operators with a probability variable only on the target. Alternatively use the positive kernel of differing coupled outputs (the sum of both marginal contributions on mismatch): its \(L^1\) norm has the same estimate, its \(L^p\) norm is bounded by that of \(T+T_0\), and Hölder on its kernel proves the interpolated bound by factorizing the input into powers. The [rational budget](../computation/uniform-array-output.txt) gives error less than \(\kappa/(4q)\).

Round 27 gives the norm bound \((1-\kappa)^{1/q}(\sum_j\int f_j^q)^{1/q}\) for \(T_0\). For the error use \(\sum_e\int f_e^q\le\sum_j\int f_j^q\). Concavity gives \((1-\kappa)^{1/q}\le1-\kappa/q\); after adding the error the norm factor is at most \(1-3\kappa/(4q)\le1-\kappa/2\), since \(q<3/2\). Raising to \(q\) only improves it. This proves the assertion. The reference inputs in this theorem are first attempts to a static array of pairs. A previously intermittent ancestor has a different input and can switch off during a rerouted path; that change of clock is not covered here.
