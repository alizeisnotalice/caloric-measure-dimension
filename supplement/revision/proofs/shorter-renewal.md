# Shorter spacing for the genuine binary screen

Use Brownian generator \(\Delta\), increasing elapsed time, and natural logarithms. The opening duration is one at unit scale. The two walls are at \(0,-d\), where \(d=2^{-18}\). The independent levels use the same [binary material and proposal clocks](first-ancestor-loss.md) as Round 87, with new minimum spacing \(P=26\) and rate-one proposals in unit time. Successive accepted onsets are separated by \(P+\operatorname{Exp}(1)\). Let \(M=43\), \(\rho=2^{-M}\), \(q=1+\theta\) with \(\theta=5/2^{19}\), and \(\gamma=68171701/10^{15}\). The resulting power exponent is
\[
s=2-\frac{\log(1-\gamma)}{M\theta\log 2}>2+\frac1{4170}.
\]
The fixed-pole construction of R87 with these parameters, followed by independent free coordinates, gives \(d_{\rm cal,n}>n+1+1/4170\) with retained marked mass \(>2^{-15}\).

## Palm-averaged signed entropy

Consider the actual isolated response to unit steady arrival at the right wall. Closed-time input absorbs immediately there. During an opening a visit releases the particle to evolve freely until closure. A subsequent first static attempt releases it again exactly when that attempt lies in another opening. Construct the stationary response by increasing finite past cohorts.

For a release with residual free time \(h\in(0,1]\), the same-side ray density at age \(r>0\) after closure is
\[
b_h(r)=\frac{\sqrt h}{2\pi\sqrt r(h+r)}.
\]
The opposite ray has density \(b'_h(r)\le b_h(r)\), with the Gaussian displaced by \(d\). Each endpoint of the gap of length \(d\) has pocket density at most \(8d^2/(\pi^3r^2)\), by the killed sine kernel in R18. These are kernels of first static attempts. Their restriction to receiving closed times gives actual absorption.

Define
\[
 S_\pm(r)=\sum_{k=1}^{12}(r+kP)^{-3/2}
       +\frac{2}{P\sqrt{r+c_\pm P}},\qquad c_-=13,\quad c_+=12.
\]
These give lower and upper bounds on the full infinite sum by decreasing-function integral estimates. At any opening, the \(k\)-th preceding closure occurred at least \(kP-1\) earlier. Since
\(\int_0^1 2b_h(r)\,dh\le 2r^{-3/2}/(3\pi)\), the actual total release density \(a(h)\) in every opening satisfies \(1\le a(h)\le A=(1-\eta)^{-1}\), where
\[
 \eta=\frac{2S_+(-1)}{3\pi}+\frac{16d^2}{\pi^3}
       \left((P-1)^{-2}+[P(P-1)]^{-1}\right).
\]
The upper bound follows by induction on finite past cohorts and passage to the monotone limit. The lower bound is the unit direct incidence. The checker gives \(A<1.01\).

Define
\[
 j(r)=\int_0^1 b_h(r)\,dh
 =\frac{r^{-1/2}-\arctan(r^{-1/2})}{\pi},
 \qquad \Psi(u)=(1+u)\log(1+u)+u\log u .
\]
At a closed-phase age \(r\), compare both returns from each actual release with the density \(b_h\), using the release's actual time and weight. The symmetric proxy fluxes are \((1+J,J)\), with \(J\) summing the current and previous cohorts.

Let \(kP+D_k\) be the time since the \(k\)-th preceding closure. Under the cycle-start Palm law, \(D_k\ge0\), \(\mathbb E D_k=k\). This uses the mean-one backward waits and holds independently of how the releases depend on the clock. Define
\[
 L(r)=j(r)+\frac{1-1/P}{3\pi}S_-(r),\qquad
 U(r)=A\left[j(r)+\frac{S_+(r)}{3\pi}\right].
\]
From \(j(r)=\pi^{-1}\int_0^{1/\sqrt r}w^2/(1+w^2)\,dw\) and \(1\le a(h)\le A\) one obtains
\[
 j(r)\le J(r)\le U(r),\qquad
 J(r)\ge L(r)-Z(r),\qquad
 Z(r)=\sum_{k\ge1}[j(r+kP)-j(r+kP+D_k)].
\]
Indeed \(r+kP\ge P\), so the zero-delay returns admit the lower factor \(1/(1+1/t)\ge1-1/P\). The exact derivative \(j'(t)=-1/[2\pi t^{3/2}(1+t)]\) gives
\[
 \mathbb E Z(r)\le\sum_{k\ge1}\frac{k}{2\pi(r+kP)^{5/2}}
       \le\frac{17}{12\pi P^{5/2}}.
\]
The last bound uses \(\zeta(3/2)<17/6\), obtained by counting the first four terms and integrating the tail from 4.

The derivative of the convex function \(\Psi\) is \(2+\log(u(1+u))\). Put \(B(r)=[-2-\log(j(r)(1+j(r)))]_+\). If \(J<L\), integrate the derivative from \(J\) to \(L\) and use \(J\ge j\). When \(L\le J\le U\), use convexity. Thus
\[
 \mathbb E\Psi(J(r))\le
 \max(\Psi(L(r)),\Psi(U(r)))+
 B(r)\frac{17}{12\pi P^{5/2}}.
 \tag{1}
\]
Ages \(0<r<P-1\) are within every closed phase. Both \(L,U\) decrease in \(r\); \(B\) increases. Use \(r=v^2\), \(2^{-18}\le v\le5\), and dyadic panels in \(v\). On each panel the maximum of the four endpoint values of \(\Psi(L),\Psi(U)\) bounds the integrand, and the right endpoint bounds \(B\). The exact increment of \(v^2\) is the quadrature weight.

### True-label charges and long phases

For a release of residual duration \(h\), the integrated difference \(b_h-b'_h\) is the Gaussian probability of placement in the gap of length \(d\), at most \(d/\sqrt{4\pi h}\). The pocket return kernel has exactly the same mass. The full absolute difference of both label kernels from the symmetric proxy is therefore at most \(d/\sqrt{\pi h}\). Integrate \(a(h)\le A\), then transport this charge from source to receiving cycles. The Palm mean two-label error is at most \(2Ad/\sqrt\pi\), even before restricting to observed closed ages.

Each actual label flux at \(r\le1\) is at most \(1+A\eta+2A/(\pi\sqrt r)\). For the last term, integrate the Gaussian upper density at closure against the two half-line hitting kernels. All earlier cohorts are bounded by \(A\eta\). Thus flux is at most \(2/\sqrt r\) at these ages, and at most \(1/\sqrt r\) for \(\sqrt r\le v_{\min}=2^{-18}\). For \(r\ge1\) the ray and pocket bounds give flux at most 2. The proxy obeys the same upper bounds. To lower bound both actual and proxy labels for \(v_{\min}^2\le r\le25\), use residual \(h\in[1/2,1]\) and exterior ray positions at distances \(z\in[0,\min(1,\sqrt r)]\). There \(g_h(z+d)>1/12\) and the first-passage density is at least \(z/(8r^{3/2})\). This gives \(\min(1,r)/(384r^{3/2})>10^{-5}\). Since the upper flux is \(2^{19}\), the absolute derivative of \(u\log u\) is below 15 on this range. The charge for replacing proxy by actual label entropy here is \(30Ad/\sqrt\pi\), and ages \(r<v_{\min}^2\) cost at most \(4v_{\min}(1+18\log2)\).

For all \(r\ge P-1=25\), the actual signed entropy is nonpositive. Write \(h_0(z)=\int_0^1 g_h(z)\,dh\) and \(j_d(r)=\int_0^\infty h_0(z+d)f_z(r)\,dz\), where \(f_z\) is the usual line first-passage density. Then
\[
 \int_0^\infty z[h_0(z)-h_0(z+d)]\,dz\le d\int_0^\infty h_0(z)\,dz=d/2.
\]
This gives \(j-j_d\le d r^{-3/2}/(4\sqrt\pi)\); since \(j(r)\ge r^{-3/2}/(6\pi)\) for \(r\ge1\), it implies \(j_d\ge(1-3d)j\). The pocket upper density per label is no greater than \(6d^2j(r)\) there. Apply these estimates at every contributing closure. For the actual front and rear densities \(F,R\),
\[
 F-1\le\frac{A(1+6d^2)}{1-3d}R\le\frac32 R,\qquad
 R\le\frac{A(1+6d^2)}{3\pi}\left(\frac1{125}+\frac{2}{5P}\right)<\frac1{16}.
\]
Since \(\log(1+y)\le y\) and \((3/2)(1+3/32)<\log16\), the sum \(F\log F+R\log R\) is nonpositive. This covers the unbounded excess closed phase extending beyond 25.

The directed checker gives proxy entropy upper bound \(-0.2183138117\ldots\), and jitter, near-origin and spatial charges \(<0.012080021,\ 0.000205638,\ 0.000064848\), respectively. Hence the Palm mean signed entropy is strictly below \(-205/1000\). For \(0\le z\le1/4\), \(u^{1+z}(\log u)^2\le16u^{7/4}\) for \(u\ge1\), and is at most 1 for \(u\le1\). With \(u\le2/\sqrt r\) at \(r<1\), this costs at most 1024 on the first closed unit for both labels. For \(r\ge1\), \(u\le2\) gives an integrand sum at most 6. Therefore the power Taylor coefficient per mean cycle is bounded below by
\[
 g=\frac{205}{1000}-\frac{\theta}{2}(1024+6\cdot27).
\]
The two-label total mean absorption is one per unit time, by stationary transport and eventual absorption. Midpoint reflection and [weighted Jensen with stationary transport](renewal-clock.md) then give isolated norm at most \(1-g\theta/(27q)\) for arbitrary inputs independent of the new clock.

## Long columns for compact groups

The [point-array](uniform-array.md) and [compact-array](static-cantor-transfer.md) short kernel estimates depend on the two separated families and the within-group cover, without a condition on \(P\). We replace the long-column estimate. For one fine target group \(U_i\), restrict closure positions to the interval \(I\) comprising its spatial hull and the two adjacent gaps. Any complementary interval accessible to a first hit in \(U_i\) is included there. An unbounded gap at a spatially extreme group has no farther groups on its unbounded side.

At a start \(y\) let \(\delta(y)\) be the distance to the full static target. The probability of surviving until \(r/2\) is bounded by \(\delta(y)/\sqrt r\), by reflection at a nearest gap end. From any surviving position, there are at most two possible ends for the first hit, each with density over the further \(r/2\) at most \(2/(r\sqrt{2\pi e})<1/(2r)\). Thus the total density at age \(r\) is at most \(\delta(y)r^{-3/2}\).

Place one arbitrary unit release in each fine group. The target parent and its immediate neighboring parents contain at most six sources. Any chosen release point \(x\) belongs to the static obstacle, so its closure position \(Y\) satisfies \(\mathbb E\delta(Y)\le\sqrt{2h}\). For all other parents, rank them on each side by increasing distance from \(I\). The \(j\)-th remote parent has distance at least \(jG\) from \(I\), where \(G\) is the minimum spacing between different parent groups. This follows from spatial order and the fact that a finite endpoint of \(I\) belongs to one of the three neighboring parents. For any release point \(x\) in such a remote parent,
\[
 \mathbb E[\delta(Y)\mathbf1_I(Y)]
 \le \int_{|z|\ge jG}|z|g_h(z)\,dz
 =2\sqrt{h/\pi}\,e^{-j^2G^2/(4h)} .
\]
At most two groups per parent and two sides give the long-column bound
\[
 \left(6\sqrt2+\frac8{\sqrt\pi}\sum_{j\ge1}e^{-4j^2}\right)
 \sqrt h\,r^{-3/2}<10\sqrt h\,r^{-3/2},
 \qquad G\ge4,\quad h\le1 .
\]
The bound holds pointwise for each choice of mark in its compact group, so it admits arbitrary measurable distributions of those marks. The long row costs \(\sqrt{2h}\,r^{-3/2}\) by the same nearest-release estimate. The earlier-cohort renewal induction at 2 closes because the opening integral of \(10\sqrt h\) is \(20/3\), and \(2(20/3)(17/6)<25^{3/2}\).

The short-output point and compact envelopes are then \(2+64/\sqrt r\) and \(2^{16}(1+r^{-9/16})\), using the original R61 short bounds and this renewal cap. Mean closed-phase \(r^{-u}\) is at most \(1+1/[27(1-u)]\). The weighted \(L^{3/2}\) argument retains comparison norms \(2^{14},2^{32}\). The compact label/time coupling of R29 works per static attempt and keeps its original numerical coefficient, with the new phase occupancy.

## True first hits at all depths

After a release the next opening is at least 25 units after closure, so the probability of another release is at most \(2/(5\pi)<1/7\). For an input independent of the new clock, the first open start has probability \(1/27\) with uniform residual time. Conditioned on it, the entire chain has expected sum of \(\sqrt h\) at most \(2/3+1/6=5/6\). Counting both signed marginals, R87's closure gambler's-ruin estimate gives point-array \(L^1\) error at most \(2/(27G)\) with \(G=2^{M-18}-1\). For the first ancestor edge the ideal single-mask Laplace estimate is still \(<3\lambda_k/\lambda_l\) because the expected number of legs is at most \(7/6\). Thus R87's chain sum holds with \(b_0=3/(27\cdot65537)\); the later correction budgets are unchanged.

The exact checker uses \(\alpha=3/q-2\), \(c=101/100\), \(z=c65537\rho\), and the compact error \(b_2=2048(2+1/d)d\rho/[P(1-\rho)]\). It verifies
\[
 \frac{g\theta}{27q}
 -\left(c[b_1+b_2]+c^2b_0\frac{z}{1-z}\right)>\gamma,\qquad
 43\theta\log2<4170\gamma.
\]
Together with the R87 true stopping-time interpolation, this gives all-level contraction of actual powers by \(1-\gamma\). The [joint-time thickness](ancestral-delays.md) and [spatial counting conditions](delayed-output-power.md) are checked for the new \(P,M\).

At the fixed pole \((1,0)\), use the [deterministic calendar selection](deterministic-screen.md) and the [logarithmic gauge construction](critical-gauge-screen.md) with the updated cost, \(A_0=16+6/\theta,\ R_j=j^{16}\rho^{j-1}\), and \(N=256\). An empty proposal bin of length 50 resets the spacing-26 clock with probability \(e^{-50}\). All clock errors used in selection are controlled by the same computable tail \((2^{12}+3)/J\). In the notation of the gauge proof the cost is at most \(2^{14}+1\), \(R_{256}=2^{-10837}\) and \((43-16)\log2>1\). The anchor trial after free arrival at 0 gives mass \(>2^{-14}\) by time 6. A deterministic floor stops every remaining path at elapsed time 7. Removing arrivals before \(1/128\) and the bad events beyond level 256 retains mass greater than \(2^{-14}-2^{-31}-(2^{14}+1)/256^4>2^{-15}\). The closed nested targets and continuity identify the selected limit with the genuine finite first hit.

On this submeasure the bound is \(C r^s(\log(e/r))^{A_0}\) for \(0<r\le1\), \(C=\max((2/\rho)^s,(2/R_{256})^s)\). Appending \(n-1\) independent coordinates multiplies the ball estimate by \((8r)^{n-1}\) and retains all the mass because the kept hit times lie in \([1/128,6]\). For \(\Delta=s-2-1/4170>0\), the pure-power constant is at most \(\max(1,8^{n-1}C e^\Delta(A_0/(e\Delta))^{A_0})\). Under physical heat time \(t=-u\) this gives the stated pole and a floor at \(-7\); reflection gives the adjoint law.

## Reproduction

The [certificate](../computation/shorter-renewal.py) computes the signed entropy twice. The first evaluation uses mpmath directed intervals. The second uses rational arctangent and logarithm series with Machin's identity and integer square-root bounds. Both use convexity and monotonicity to enclose the entire integral, including its singular endpoint. The final inequalities use rational arithmetic. The [general upper bound](dimension-independent-gap.md) and [static-cylinder comparison](gating-extremal-carriers.md) do not depend on these computations.
