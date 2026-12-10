# A sharper first-ancestor and inter-pair loss for the fixed-pole screen

Use the elapsed clock of the spacing-50 construction. The new parameters are
\[
 P=50,\quad d=2^{-18},\quad M=44,\quad \rho=2^{-M},\quad
 \theta=7/2^{20},\quad q=1+\theta,\quad \gamma=1907983/10^{14},
 \qquad s=2-\frac{\log(1-\gamma)}{M\theta\log2}.
\]
Then in every space dimension \(n\ge1\)
\[
 n+1+\frac1{10671}<n-1+s\le d_{\rm cal,n}\le n+\frac43.
 \tag{1}
\]
The strict lower bound uses a deterministic screen, the fixed pole \((1,0)\) in one space dimension, and a positive-mass sublaw of actual first exits at elapsed times in \([1/128,6]\). The deadline is 7. The same sublaw retains mass \(>2^{-15}\) in all dimensions. The upper inequality is from the [general-domain contact proof](dimension-independent-gap.md).

## Two coupling estimates

The spatial material is \(C=\{-d\sum_{j\ge1}e_j\lambda_j:e_j\in\{0,1\}\}\) with \(\lambda_j=\rho^{j-1}\). At scale \(j\) a release is a visit during an opening of length \(\lambda_j^2\), after which the particle is free until closure. The independent stationary renewal clocks have minimum onset spacing \(50\lambda_j^2\) and exponential additional wait of mean \(\lambda_j^2\), produced by a Poisson proposal rule with dead time. Conditional on old-clock inputs, the new clock is open with probability \(1/51\), and its residual duration conditional on being open is uniform on \((0,\lambda_j^2)\). A hit during closure is absorbing. See [the original cell and the renewal construction](short-spacing.md).

**Other parents.** Use units of the current scale. The distance between any two sites in different point pairs is at least \(G=2^{M-18}-1\), by the elementary binary separation checked below. Couple the entire point array and the particle seeing just its own pair with the same Brownian path and clock from either point \(x\) of that pair. During an opening both paths run freely; let \(Y\) be their common placement at closure after residual time \(h\le1\). To make their next static attempts differ one must encounter a foreign point before the home pair. If \(|Y-x|<G\), the interval hitting formula bounds this probability by \(|Y-x|/G\), since one would have to reach the corresponding far end of \([x-G,x+G]\) before reaching \(x\). For \(|Y-x|\ge G\) use 1. Thus the unconditional per-release error is at most \(2\sqrt{h/\pi}/G\).

If the isolated static attempt after a closure leads to another release, the delay to the attempt is at least 49. It is bounded above by the free time to the release point, so by reflection the chance of needing another leg is at most \(2/(7\pi)<1/10\), uniformly in the current release. At the first release \(\mathbb E\sqrt h=2/3\); all later legs together have expected count at most \(1/9\). Sum the mismatch risks along the unmodified isolated chain, which dominates the pre-mismatch chain. The full signed difference of the two output measures has \(L^1\) norm at most twice the probability of mismatch. The averaged error for arbitrary input endpoint and time independent of the new clock is consequently bounded by
\[
 \frac{1}{51}\frac{4}{\sqrt\pi\,G}\left(\frac23+\frac19\right)
 < b_1:=\frac{2}{51G}.                                   \tag{2}
\]
There is no cost on a closed start. Integrate over the old adapted inputs to obtain the operator \(L^1\) bound used in the [array argument](uniform-array.md).

**First ancestral correction.** Start at the *actual* previous-stage hit on \(C\) with all older masks absorbing. During the first run test only the new mask \(k\). When it is already closed, this run is immediate and every older mask still absorbs. If it is open, let \(W\) be the time from this start to the first new-mask absorption. For \(l<k\), write \(v=\lambda_k/\lambda_l\). An older proposal occurring during this run has probability \(\mathbb E(1-e^{-W/\lambda_l^2})\), conditional on the initial history and the new open start, because its future Poisson increments are independent of the run. At each release, work in units of \(\lambda_k\). Until the next static attempt the time is at most \(h+H_x(Y)\), where \(x\in C\) is the point of this release. The Laplace transform for hitting \(x\), with generator \(\Delta\), is \(e^{-v|Y-x|}\). Therefore the mean defect of that leg is at most
\[
 h v^2+\mathbb E(1-e^{-v|Y-x|})\le v^2+2v/\sqrt\pi .
\]
The estimate is uniform over release points, histories and residual times \(h\le1\). Strong Markov at successive releases and the geometric \(1/10\) bound imply that this run costs at most \((10/9)(v^2+2v/\sqrt\pi)<3v\), using \(1-\prod a_i\le\sum(1-a_i)\). Multiplying by the initial open probability gives first-step cost \(3\rho^{k-l}/51\). This extra probability is used once, before any conditioning on updated runs.

On each subsequent visited edge \(m\to l\), the original multi-mask stopping argument still bounds the conditional probability by \(65536\rho^{m-l}\). The oldest open index is added on every correction, so the visited indices are strictly decreasing. Summing all chains gives a bound for the \(L^1\) norm of the positive subkernel ending with oldest index \(l\):
\[
 \frac3{51}(1+65536)^{k-l-1}\rho^{k-l}
 = b_0(65537\rho)^{k-l},\qquad b_0=\frac3{51\cdot65537}.
 \tag{3}
\]
The phase-space inputs in this argument need only be measurable with respect to the past proposals in the older clocks. Both powers of the nonnegative input in the interpolation of the positive subkernel have the same adaptedness. [Stopping-time construction](ancestral-delays.md) · [Adapted interpolation](delayed-output-power.md)

## A reproducible parameter budget

The signed integral for one isolated cell, including repeated openings, is the same as in the spacing-50 calculation. Its curvature cost is at most \(\theta(1024+6\cdot51)/2\). Hence the old *two independently evaluated* integral certificates at \(\theta_0=2^{-17}\) imply a valid signed gain coefficient at the new power of
\[
 g=\frac{149656482627}{10^{12}}+665(\theta_0-\theta).
\]
Its single-cell norm factor is at most \(1-g\theta/(51q)\). The compact group costs \(b_2=(2048/50)(2+1/d)d\rho/(1-\rho)\) in \(L^1\). The strong \(3/2\) norms for the point and compact comparisons are bounded by \(2^{14},2^{32}\); the list subkernels have strong norm \(2^{100}\rho^{-4(k-l)}\) by the same Gaussian estimates as in the spacing-50 proof. Those estimates require the binary group count exponent \(1/M<1/8\) and the temporal packing and geometric-series checks in the attached script. In particular the all-finer run still has square-root Laplace coefficient \(<512\), using \(65537\sqrt\rho<1/2\).

Put \(\alpha=3/q-2,\ c=101/100,\ z=c\,65537\rho\). The point and compact interpolated errors cost at most \(c(b_1+b_2)\), because \(b_1>2^{-40}\), \(b_2>2^{-44}\) and \(\max(14+40,32+44)(1-\alpha)<1/100\). By (3) the list error is bounded by \(2^{100(1-\alpha)} b_0^\alpha w/(1-w)\), \(w=65537^\alpha\rho^{5\alpha-4}\). Now \(w\le z\), \(b_0^\alpha\le c b_0\), \(2^{100(1-\alpha)}\le c\). These use \(b_0>2^{-21}\), \(5M(1-\alpha)<1/100\), and \(2^u\le1+u\) on \([0,1]\). Thus the total norm error is bounded by the rational number
\[
 E=c(b_1+b_2)+c^2 b_0\frac{z}{1-z}
 <\frac{593}{10^{12}} .
\]
The certificate uses the exact expression for \(E\) in the final strict tests
\[
 g\theta/(51q)-E>\gamma,\qquad 44\theta\log2<10671\gamma .
\]
The directed upper bound on \(\log2\) comes from the original rational series implementation. The genuine time/label \(q\)-power thus contracts at every level by at least a factor \(1-\gamma\): the uncorrected output is dominated by the one-mask law; add positive correction subkernels in the \(q\)-norm, then raise to \(q\). The sum of the input powers on the two fine labels is bounded by the power of the actual parent input. This proves the exponent in (1).

## Fixed pole, deterministic selection, mass and all radii

During \([0,7]\) the closed screen absorbs at points of \(C\) when all masks are closed. The deterministic calendar is the dyadic selection of the [finite-stage cost construction](deterministic-screen.md) with the [logarithmic gauge](critical-gauge-screen.md), using the new parameters, \(A=16+6/\theta,\ R_j=j^{16}\rho^{j-1}\) and \(N=256\). Its cost is at most \(2^{14}+1\). Indeed \(\lambda_j^{(s-2)\theta}=(1-\gamma)^{j-1}\), \(4\cdot385(8/d)^\theta<2^{12}\), and the expected displacement cost is at most \(4096\sqrt\rho\,j^{-6}+2j^{-8}<3j^{-6}\). Its effective tail beyond \(J\) is at most \((2^{12}+3)/J\). The calendar test uses the same empty-bin reset probability \(e^{-50}\). Here \(R_N=2^{-11092}\), \(R_{j+1}/R_j\le2^{16}\rho\) and \((M-16)\log 2>1\). These checks justify interpolation between consecutive radii in the gauge proof. The spatial boundary of an opening has zero fixed-time hit probability. Closed nested approximations and path continuity give the first hit of the chosen infinite screen on the same trajectory.

Free first passage to zero by time 1 has probability \(>1/4\) from \((1,0)\). The anchor trial gives probability \(>2^{-14}\) of capture by 6. The exceptions beyond \(N\) cost at most \((2^{14}+1)/256^4\), and absorption before \(1/128\) costs at most \(2^{-31}\) by reflection. The retained positive submeasure \(\sigma\) before the floor has mass \(>2^{-15}\). For \(0<r\le1\) its ball estimate in the max metric, hence in the sum metric, is \(C r^s(\log(e/r))^A\) with \(C=\max((2/\rho)^s,(2/R_N)^s)\). On appending \(n-1\) independent coordinates, the density of each at any retained time is at most \(4\), so the ball bound is multiplied by \((8r)^{n-1}\) with the same mass. Put \(\Delta=s-2-1/10671>0\). A pure-power Frostman constant for (1)'s displayed rational exponent is
\(\max\{1,8^{n-1} C e^\Delta (A/(e\Delta))^A\}\), by maximizing \(u^Ae^{-\Delta u}\). Reversing physical time gives the adjoint convention. No conditioning is needed since the deadline is finite on every path.

The improved strict inequality also permits the bounded regular-class transfer of the earlier construction: with these parameters its exceptional boundary carrier has dimension at most \(n-1+2/44<n\). This refines the quantitative lower bound over codimension one. For \(n\ge3\), comparing with \(D_n+2\) still requires a gain over the full spatial harmonic supremum. [Regular-class transfer](bounded-all-poles.md) · [Exact budget](../computation/first-ancestor-loss.py)
