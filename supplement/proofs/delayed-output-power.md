# Uniform power contraction for corrected, genuine multilevel first hits

Use the fixed spatial Cantor obstacle \(C\), independent stationary proposal clocks, and notation of rounds 29–31 with \(\rho=2^{-384}\). Stage \(k\) records time and spatial prefix of length \(k\) of the true first contact satisfying all masks \(1,\dots,k\). Write \(E_k\) for the expectation over the environments of the sum of the time integrals of the \(q\)-th powers of these **conditional** time densities. At stage zero there is one label and the pole at distance one has ordinary line first-hit density. Then
\[
             E_k\le (1-\gamma)E_{k-1},\qquad
             \gamma=\theta/(256P),\quad\theta=2^{-58},\quad q=1+\theta.
\]
The expectations concern powers of the quenched measures: particles in the same environment see the same clock realizations.

## A deliberately coarse strong bound for a list of nearby scales

Scale \(\lambda_k\) to one; put \(L=\lambda_l/\lambda_k\ge1\) for the list \(l,\ldots,k\). Densities and time integration rescale by the same norm conversion on both sides of every operator inequality. Write \(U_e\) for a fine spatial group (a length-\(k\) prefix) and \(\delta(y)=\operatorname{dist}(y,C)\) in these units. Use \(a=1/8\). We use the following two counting bounds.

* In each \(U_e\) at most \(4v^{-a}\) radius-\(v\) intervals suffice for \(v\le1\), with centres in the group, by round 29.
* Choose any one point from each represented group. An interval of radius \(R\ge1\) contains at most \(64R^a\) chosen points. If \(i\) is the first varying digit among those points, the interval length is at least \(d\lambda_i/(2\lambda_k)\) by digit separation. The number is at most \(2^{k-i+1}\le2(4R/d)^{1/384}<64R^a\). A singleton satisfies the same bound. In particular for \(\Delta\ge1\), the sum of \(\exp(-|x-y|^2/(K\Delta))\) over chosen points is at most \(2^{12}\Delta^{a/2}\) for \(K\le256\). Use shells of width \(16\sqrt\Delta\) and \(\sum_{n\ge0}(n+1)e^{-n^2}\le4\). For \(0<\Delta\le1\) the sum of \(g_\Delta(y-x)\) is at most \(4/\sqrt\Delta\) by the two separated endpoint families. All estimates survive averaging the chosen point in each group.

Keep a deterministic realization of the list. Denote by \(p(s,x;t,y)\) the density for survival, for particles injected on \(C\) while the newest gate is open. It is bounded by the free Gaussian. With \(\Delta=t-s\ge1\) it also obeys
\[
 p(s,x;t,y)\le 2^{30}L^2(1+\delta(y))^{3/4}\Delta^{-5/4}
                     e^{-|x-y|^2/(16\Delta)},\qquad x\in C.
 \tag{1}
\]
Split the interval into three equal parts. Integrate survival on the first third from \(x\) and on the last third backwards from \(y\); the middle density is at most \(\Delta^{-1/2}\). Round 31 bounds these survival probabilities by \(2^{18}L/\sqrt\Delta\) and \(2^{18}(L+\delta(y))/\sqrt\Delta\), respectively. The backward integral is the ordinary forward kernel with reversed clocks: reverse the Gaussian bridge between the endpoints and the event of avoiding the closed obstacle. This also follows by integrating the three consecutive transition kernels. The bounds hold for the needed density versions at deterministic times, allowing endpoint checks at \(C\), a spatial Lebesgue null set. Take the \(3/4\) power of this product bound times the \(1/4\) power of the free bound, and use \(L\ge1\).

Consider arbitrary nonnegative densities of injections during newest openings, one time density per fine group, with arbitrary spatial disintegrations there. The delayed list operator \(S_l\) runs to the first hit satisfying masks \(l,\ldots,k\). For unit input per group at every allowed time, its surviving spatial density at any deterministic time \(b\), before checking the spatial null set at that instant, is bounded by
\[
                         u_b(y)\le 2^{48}L^2(1+\delta(y))^{3/4}.
\tag{2}
\]
Indeed integrate the free column bound \(4/\sqrt\Delta\) from 0 to 1 for young cohorts; for the rest integrate (1) summed over input groups. The time integral is at most \(\int_1^\infty \Delta^{-5/4+a/2}d\Delta=16/3\). No stationarity of the injection marks or of these deterministic bounds is required.

In a simultaneous absorbing interval let \(b\) be the preceding end of the union of openings and write \(v=\min(1,t-b)\). Each constituent opening has length at least one in the current units. Distinct ends of the merged intervals are therefore at least one apart (isolated coincidences may be ignored). There is a finite preceding end almost surely in the stationary clocks; endpoint times have zero mass, since closure positions from an earlier injection have Gaussian-dominated densities. The relevant static exit density from \(y\) to group \(U\) over a duration \(v\) is bounded by \(4v^{-1}\exp(-\operatorname{dist}(y,U)^2/(8v))\), by the two endpoints of the containing gap. Apply (2) at \(t-v\); there are no further injections or openings until \(t\). The row weight, meaning the output per group from unit input at all groups, is bounded by
\[
                         A_e(t)\le 2^{60}L^2 v^{-9/16}.
\tag{3}
\]
For the Gaussian integral, use \((1+D)^{3/4}\le4e^{D^2/(16v)}\) for \(v\le1\), \(D\ge0\) (maximize \((1+D)e^{-D^2/16}\)), with \(D=\operatorname{dist}(y,U)\ge\delta(y)\). A radius-\(\sqrt v\) cover then bounds \(e^{-D^2/(16v)}\) by twice a sum of \(e^{-|y-c|^2/(32v)}\). Each integrates to at most \(11\sqrt v\). This proves (3) using at most \(4v^{-a/2}\) centres.

We also need a weighted column bound. Inject a single particle at time \(s\), at any \(x\in C\), while the newest gate has residual open duration \(h\in(0,1]\). Under the fixed list let \(t\) be its eventual absorption. Then
\[
             \mathbb E[v(t)^{-9/32}\mid s,x,\text{clocks}]
                    \le 2^{60}L^2(1+h^{-1/2}).
\tag{4}
\]
The contribution from \(v=1\) is at most one. For each union end \(b>s\), integrate for \(0<r=t-b<1\) only up to the next opening. If \(\Delta=b-s<1\) this is the only such end, \(\Delta\ge h\). The survivor at \(b\) is bounded by \(g_\Delta(\cdot-x)\); the short total static flux bound of round 29 gives \(2^{12}\Delta^{-1/2}r^{-9/16}\). For \(\Delta\ge1\) use (1) in the same integral. The resulting total static density is bounded by
\[
                     2^{54}L^2 \Delta^{-5/4+a/2}r^{-9/16}.
\]
For detail use \(\exp(-\delta^2/(8r))\) in the static two-endpoint bound for total density, absorbing the polynomial in (1) as above. Sum the resulting cover Gaussians \(e^{-|y-c|^2/(32r)}\) over all groups. Their products with the Gaussian of (1) integrate over \(y\) to at most \(11\sqrt r\, e^{-|x-c|^2/(48\Delta)}\) per centre, by Gaussian convolution and \(r\le\Delta\). Use the spatial counting bound with one center index per group, at most \(4r^{-a/2}\) indices. The factors \(4\cdot4\cdot2\cdot11\cdot4\cdot2^{12}\) are below \(2^{24}\). With this bound the separated sum over \(\Delta\ge1\) costs at most \(1+16/3\), and the weighted integral \(\int_0^1r^{-27/32}dr=32/5\). Their product is less than 64. Including the short end and \(v=1\) fits (4), since the long product is less than 41. This estimate applies to the whole time range even if some clocks do not ring again for a long time.

Take \(p=3/2\). For a fixed disintegration of the inputs, the positive operator and weighted Jensen give \((S_l g)_e^p\le A_e^{p-1}(S_l g^p)_e\), where the input is cut to newest-open times. The same domination holds for subkernels. Integrating and using (3)–(4) bounds the coefficient of \(g(s)^p\) by \(2^{90}L^3(1+h^{-1/2})\) there. Average over the newest clock: an input at a specified \(s\) independent of that clock sees residual \(h\in(0,1)\) with subprobability density \(1/(2P)\) by stationarity and window intensity. The bound is uniform in other schedules and marks. Thus as an operator from input functions of the older environments to annealed output on all environments,
\[
                    \|S_l(1_{\mathrm{new\ open}}g)\|_p
                              \le 2^{100}L^4\|g\|_p .
\tag{5}
\]
All norms sum over fine input or output groups as appropriate and integrate over time. The displayed estimate is deliberately loose. It uses a polynomial in the ratio to the oldest scale tested, not a factor exponential in the total number of older clocks.

## Interpolation on paths classified by the oldest correction

Apply the one-step procedure of round 31 from a real previous-stage contact. Disintegrate its time law into fine labels and actual positions in each label. Inputs and disintegrations can be taken adapted to the older proposals, independently of the new clock: the conditional probability of an exit in any past time interval depends only on the environment up to its end. More explicitly, use left time differences of the conditional exit measures for a countable generating algebra of spatial intervals, pass to Lebesgue derivatives, then disintegrate the resulting finite spatial kernel. This gives past-measurable versions at Lebesgue-almost every time wherever the old time density is nonzero. Inductively these densities exist, starting with the line first-hit density. The input is supported on times when all old masks absorb. For each fixed such mark kernel consider any nonnegative past-measurable time inputs on its support; raising the inputs to positive powers preserves these conditions.

Let \(R_l\), \(l<k\), be the positive subkernel of outputs whose oldest tested index is \(l\). It requires the newest opening at the starting time. On this event its output is a submeasure of the list \(l,\ldots,k\) output as proved in round 31. Bound (5) applies with \(L=\rho^{-(k-l)}\). Its annealed \(L^1\) norm is at most \((3\rho)^{k-l}\) on these adapted inputs, by the conditional chain bound. For \(\alpha=(1/q-1/p)/(1-1/p)>15/16\), factor \(g=(g^q)^\alpha(g^{q/p})^{1-\alpha}\). Hölder first on the kernel (disintegrated over the output measure) and then in the time-label-environment norm gives
\[
 \|R_l g\|_q\le
       (2^{100})^{1-\alpha}
       \bigl(3^\alpha \rho^{\alpha-4(1-\alpha)}\bigr)^{k-l}\|g\|_q.
\]
This interpolation uses only admissible powers of the actual adapted input, with no assumption of independence between that input and old clock histories. The sum of the norm factors over all \(l<k\) is less than \(2^{-245}\) for \(\rho=2^{-384}\).

The uncorrected subkernel is bounded by the new single-clock output. Conditional on the old environment, round 30 applies to its input with arbitrary incoming marks in either child of each parent and bounds the power by \((1-\theta/(64P))\) times the **parent** input power. For all the errors the sum of individual fine-label input powers is bounded by that same parent input power. The triangle inequality in the joint \(q\)-norm, concavity of the \(q\)-th root, and \(2^{-245}<\theta/(256qP)\) give at most \(1-\gamma\) in power. Endpoints in the clock schedule for a fixed realization cannot create time atoms from delayed cohorts, by the static null-space-section argument above; immediate outputs preserve absolute continuity of the initial time law. The subkernels partition the actual first hit by the ancestral stopping construction. This finishes the induction.
