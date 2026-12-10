# Counting late return legs once, in the stationary calendar

Set \(P=320,\ d=2^{-32},\rho=2^{-384},\theta=2^{-58},q=1+\theta\). Use unit-diffusivity Brownian motion. The deterministic calendar below gives, in every \(n\ge1\), a positive submeasure of the actual finite exit law with an all-scale Frostman estimate of exponent \(n+1+1/1400000\). For the supremum one has
\[
 d_{\rm cal,n}\ge n+1-\frac{\log(1-\gamma)}{384\theta\log2},
 \qquad \gamma=\frac{\theta}{16P}.
\]
The change permitting this shorter period is a bound on how much **old** arriving mass enters all later closed phases, independent of their total duration.

### A tail estimate for the two-point return kernel

For a release at one endpoint of the isolated pair, let \(h\le1\) be the time until closure, \(r\) the additional time to the prospective first static hit and \(T(h,r)\) its total time density. For \(r\ge1\), the two ray terms in [R19](gate-train.md) add up to at most \(\sqrt h/(\pi\sqrt r(h+r))\). The pocket contribution at each endpoint is at most \(8d^2/(\pi^3r^2)\), using the killed sine kernel on the mass in the pocket. Therefore
\[
       T(h,r)\le r^{-3/2}/3,\qquad
       \Pr(r\ge P-1)\le 2/(3\sqrt{P-1}).
\]
At any opening the total attempted input density from unit steady pure incidence is at most \(1+e\), where \(e=3/(17P)\). Indeed past releases of density at most 2 add at most \((2/3)\sum_{k\ge1}(kP-1)^{-3/2}\le3/P^{3/2}\le e<1\). Start with finitely many past cohorts and pass to the increasing limit. The same upper bound \(e\) applies to the extra density from older releases during a closed phase, excluding its immediately preceding opening. These bounds use minimum onset spacing only.

Take the stationary clock of [R30](renewal-clock.md), with mean cycle length \(2P\), and write a Palm cycle for a cycle sampled at its opening start. In expectation per Palm cycle, the total **absorbed** mass whose last release was in an opening older than the current one is at most
\[
                                  M_{\rm old}=(1+e)\,2/(3\sqrt{P-1}).
\]
To see this, send each such return leg's mass from its release cycle to its absorption cycle. Outgoing mass per cycle is at most the opening's release mass \(1+e\) times the displayed static tail, since the intervening later opening starts at least \(P\) after the earlier start. The return leg has no further release before its absorption. Stationarity equates the expected sent and received mass per unit time, and dividing by the finite start intensity gives the Palm identity. Equivalently partition the pairs of starts into unit intervals in both variables and translate the outgoing sum to the incoming one by Tonelli. This bounds all older contributions combined even when the receiving cycle has a long exponential excess. Kernels are prospective static returns measured from closure; hits falling inside a later opening are not treated as absorptions.

### Upper bound for the signed entropy of a cycle

Compare the true steady labelled response in its closed phase to the unit pure incident flux and the releases of that unit during the current opening only. The latter two terms form the isolated pulse with its two endpoints left absorbing thereafter. All extra components are nonnegative. The total mass from **extra current** releases over that phase is at most \(e\), because they have input density at most \(e\) during one time unit.

Write \(v_0=2^{-10},L=256,\ell(y)=y\log y\). The actual short range \(r<v_0^2\) satisfies the original \(1/\sqrt r\) bound on each flux: multiply the R19 estimate \(1+(2+4e)/(\pi\sqrt r)+e\) by \(\sqrt r\). On the middle range each actual flux is at most 2048. On \(r\ge1\) even the total is at most \(1+(1+e)/3+e<2\), by the new return kernel integrated over the last opening. Thus the cost of nonnegative increments to \(\ell\) is at most 9 times the increment when \(v_0^2\le r<1\), and at most twice when \(r\ge1\); this one-sided derivative bound holds even from zero.

The certificate \(B_{18}=-224629669307/10^{12}\) of [R18](delayed-rear.md) includes the short bound for the true flux and the uniform upper integral for the isolated middle range. That middle range is always present since \(P-1>L\). Its positive tail estimate also covers truncating a longer closed phase at the next opening: for the permanent pair use \(2j(r)+48d^5/r^3\) as the surplus in the merged tail from the unit pulse, as in R19. The additional integrated cost is at most \(48d^5/L^2\). Throughout the opening the actual flux is zero. In \(v_0^2\le r<1\) the mass increase is at most \(2e\) (old density \(\le e\) and extra current mass \(\le e\)). For \(r\ge1\) its mean is at most \(e+M_{\rm old}\). Consequently the mean signed entropy per Palm cycle is at most
\[
                     B_{18}+48d^5/L^2+20e+2M_{\rm old}
                       \ \le\ -67562816199/(5\cdot10^{11}).
\]
The last rational enclosure uses \(\sqrt{P-1}>17\). The mean Taylor curvature integral is at most \((2^{22}+20)P\): use the \(1/\sqrt r\) envelope near zero and the bound 2048 for the rest of the first \(P\) units; the excess duration has mean \(P\) and both fluxes are below 2. Taylor's inequality therefore gives mean power gain \(>2\theta/15\) per cycle. At intensity \(1/(2P)\) the power factor for the isolated pair is \(1-\theta/(15P)\). This uses conservation of eventual absorption and the stationary kernel Jensen argument of R30; the midpoint reflection covers arbitrary input proportions.

### Checks for the actual multilevel exit law

After free release the probability of avoiding its starting point up to the next opening is at most \(2/(\pi\sqrt{P-1})<1/20\), by conditioning on the Gaussian displacement at closure and the ray reflection formula. It bounds the probability of another release in the isolated, point-array and compact-group cases. Thus the mean number of releases is at most \(20/19\). This suffices for the point-array mismatch estimate \(2(20/19)(8/D^2+2/D)\le22/D\) for \(D\ge1\), and for eventual capture. The coarse compact-kernel long-tail constant 1024 is only needed in R29 as an alternative proof of capture; its *opening-density* induction here uses \(2\cdot512\sum(kP-1)^{-3/2}<1\), which holds by \((P/(P-1))^{3/2}<3/2\). The spatial \(L^1\) error coefficient \(2048(2+d^{-1})/P\) is still \(<2^{45}\). For the point \(3/2\)-moment, integrate the R28 envelope \(2+64/\sqrt r\) over the first \(P-1\) closed units and use \(r\ge P-1\) thereafter. The normalized mean is bounded by \(2[3+512\cdot 6/(P-1)^{3/4}]<4096\). The compact \(H^{3/2}\) estimate of R30 is still \(<2^{30}\), since its integrable short power is \(r^{-27/32}\). Interpolation gives the same point and compact errors \(2^{-120},2^{-200}\).

The time-thickness retention inequality \(b-3(b/P+2)\ge b/2\) for \(b=2^{768}\) keeps the R31 anchor probability \(2^{-12}\) and Laplace coefficient \(2^{16}\). A chain edge spanning \(a\) generations costs \(4096\rho^a\) since \(2^{16}/\sqrt P<4096\). Summation over chains costs at most \((4097\rho)^a\). The summed Laplace coefficient is below 512. R32's strong delayed norm for a list remains \(2^{100}(\lambda_l/\lambda_k)^4\) since \(3/(2P)<1\). For \(\alpha=3/q-2\) one has \(\alpha-4(1-\alpha)>27/32\), so the relative norm corrections sum to at most \(2^7 w/(1-w)<2^{-300}\) with \(w=4097\cdot2^{-324}\). Adding the three norm errors to the concave root of the isolated-pair factor gives at most
\[
             1-\theta/(15qP)+2^{-120}+2^{-200}+2^{-300}<1-\gamma .
\]
Raising to \(q\) preserves the genuine power loss. The fixed input is the adapted time and spatial mark distribution at the preceding true exit, as in [R32](delayed-output-power.md).

Finally use the [R41 transfer](shorter-clock.md) with this \(\gamma\), \(\varepsilon=1/1400000,\ \xi=\varepsilon/1024\). The scale cost is below \(99\gamma/100\), and both geometric selection costs sum to less than \(2^{160}\). These substitutions in the dyadic rule of [R34](deterministic-screen.md) specify the new deterministic calendar. From \((1,0)\) every path exits by elapsed time 7 and capture by 6 has probability \(>2^{-14}\). Its increasing path restrictions exhaust that event and provide positive all-scale Frostman submeasures. The proof for every strict exponent below the logarithmic supremum bound, the product lift, the time reflection and the spatial clipping in the BG class all use the R41 argument. In particular \(5(1+\rho^2)<320\) still suffices for R38's exceptional-set covering. The [checker](../computation/return-tail-budget.py) and [its output](../computation/return-tail-budget-output.txt) give the directed rational margins.
