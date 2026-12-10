# A single rectangular opening decreases the entropy of one-sided first incidence

Work in elapsed time with spatial generator \(\Delta\). The reference front wall is at \(x=0\), and a pole \((b,0)\) has \(b>0\). In the perturbed domain the front opens for \(t_*<t<t_*+\lambda^2\), with \(t_*>0\), while a rear wall at \(-a\lambda\), \(a>0\), absorbs at all times. Take the open set \(x>-a\lambda\) minus the closed front portions, and take its component of the pole. The opening connects the pocket to the pole's side. The switching instants have no point mass on a wall, and hitting the spatial rear level is a.s. finite. Use the unconditioned first-exit law.

Let \(f(t)=b(4\pi t^3)^{-1/2}e^{-b^2/(4t)}\), the flat first-passage density, and \(f_F^\lambda,f_R^\lambda\) the two true first-hit densities. Define the signed integral
\[
 L_\lambda=\int_0^\infty\!\big(f_F^\lambda\log f_F^\lambda+
                 f_R^\lambda\log f_R^\lambda-f\log f\big)\,dt,\qquad 0\log0=0 .
\]
For the exit time together with its wall label, the differential entropy change is \(-L_\lambda\). A change of time units cancels from the difference since the total masses agree.

**Theorem.** For every fixed \(a,b,t_*>0\),
\[
 \liminf_{\lambda\downarrow0}\frac{L_\lambda}{\lambda^2 f(t_*)}
     >\frac1{100}\min\{(2a/3)^2,1\}.
\]
The sign holds across the entire range of aspect ratios. It excludes an entropy increase from inserting this single small rectangular opening in a flat one-sided incidence law. It does not prescribe the effect of infinitely many interacting openings.

## Unit gate with stationary incoming flux

In gate units translate the rear wall to \(0\), the front to \(a\), and the opening to \(0<t<1\). Unit baseline flux at the front is equivalent on opening to the incoming spatial profile \((x-a)_+\) on \(x>0\). Indeed integrating the reflected right-ray first-passage kernel against this profile gives identically one. Among these original arrivals only those first reaching the front in the opening are rerouted. Starting from that first arrival, the conditional hitting kernel is the two-screen kernel by the strong Markov property. Thus every formula here is a redistribution of one finite unit of arrivals, even though the auxiliary steady profile has infinite total mass.

Write \(g(z)=e^{-z^2/4}/\sqrt{4\pi}\) and \(H(z)=\int_0^\infty y g(z-y)\,dy\). The flux on the rear during the opening is \(p(t)=\operatorname{erfc}(a/(2\sqrt t))\), by convolving unit incoming arrivals with the first-passage density to distance \(a\). At closure the live profile by reflection is
\[
 U(x)=H(x-a)-H(-x-a),\quad 0\le U(x)\le x .
\]
The upper bound also follows by comparison with the stationary positive harmonic profile \(x\) killed at 0. After closure, at time \(r>0\) from the switch, let \(j(r)\) be the rear flux from \(U\) in the pocket \((0,a)\), and \(1+e(r)\) the total front flux. The surplus \(e\) is nonnegative, since the ray profile \(U(a+z)=z+H(-z)-H(-z-2a)\) is at least \(z\); pocket hits of the front add further mass. Recurrence, or conservation of the rerouted unit, gives \(\int_0^\infty(e+j)=\int_0^1(1-p)\).

Put \(\Phi(v)=v\log v-v+1\), with \(\Phi(0)=1\). The signed entropy integral of the cell therefore equals
\[
 S(a)=P(a)+\int_0^\infty\Phi(1+e(r))\,dr-N(a),\quad
 P(a)=\int_0^1\Phi(p(t))\,dt,\quad N(a)=\int_0^\infty j(r)(1-\log j(r))\,dr .
\]
All integrals converge. The interval flux at either endpoint is \(O_a(r^{-1/2})\) at zero by half-line comparison and is exponentially decaying at infinity by the Dirichlet series. The ray surplus is the convolution of the integrable profile \(H(-z)-H(-z-2a)\), with finite first moment, against the first-passage kernel. It too is \(O_a(r^{-1/2})\) at zero and \(O_a(r^{-3/2})\) at infinity. The nonnegative front contribution can be dropped for the lower bound.

### Two bounds on rear flux entropy

Since \(U(x)\le x\), positivity of the interval hitting kernel bounds \(j(r)\) by the rear flux from initial profile \(x\). This is at most 1 by comparison with the full killed half-line and equals \(2\sum_{n\ge1}(-1)^{n+1}e^{-n^2\pi^2r/a^2}\) by the sine series. The alternating bound gives \(j(r)\le\min(1,2e^{-\pi^2r/a^2})\). The function \(v(1-\log v)\) increases on \([0,1]\). Integrating the envelope on its two pieces yields
\[
             N(a)\le a^2(\log2+2)/\pi^2 .
\]

Write \(m=\int j\). The interval hitting probability and its first time moment for exit at 0 from \(x\) are \(h(x)=1-x/a\) and \(w(x)=x(a-x)(2a-x)/(6a)\). The latter solves \(w''=-h,\ w(0)=w(a)=0\); stopped occupation of \(h\) equals the marked time moment by the Markov property. Thus \(w/h\le a^2/6\). By \(U(x)\le H(x-a)\),
\[
 m=\int_0^a(1-x/a)U(x)\,dx\le B/a,\qquad
 B=\int_0^\infty z H(-z)\,dz=\tfrac16\int_0^\infty v^3 g(v)\,dv=2/(3\sqrt\pi).
\]
Comparing \(j/m\) with the exponential probability density of mean \(a^2/6\) by nonnegative relative entropy gives \(N(a)\le m[2+\log(a^2/(6m))]\). For \(a\ge3/2\), \(B/a<a^2/6\), so the right side is increasing throughout the relevant mass range. Substituting \(B/a\) and maximizing over \(a>0\) gives
\[
 N(a)\le \frac{B}{a}\big[2+\log(a^3/(6B))\big]
       \le (2/(\pi e))^{1/3}<5/8\qquad(a\ge3/2).
\]
For \(a\le3/2\), the first bound gives \(N(a)<(2a/3)^2(5/8)\). The rational checks use \(\pi>25/8,\ \log2<7/10,\ e>8/3\).

### One reference integral controls all widths

\(P(a)\) increases with \(a\), and \(P(a)/a^2\) decreases with \(a\) by changing variables \(t=a^2 v\). The rational certificate proves
\[
      P(3/2)\ \ge\ 1018797/1600000\ >\ 5/8+1/100 .
\]
Here is a standalone prescription. Take the lower right-end sum on 64 equal bins; the integrand decreases in time. At bin \(i=1,\ldots,64\), round \(\min(2,6/\sqrt i)\) down to a multiple \(x\) of \(10^{-4}\) using an integer square root. Bound \(\delta=\operatorname{erf}(6/\sqrt i)\) below by the odd Taylor integral through \(k=25\),
\[
 (1128/1000)\sum_{k=0}^{25}\frac{(-1)^k x^{2k+1}}{(2k+1)k!},
\]
and round down to \(10^{-4}\). The Taylor remainder of \(e^{-s}\) has the required sign for every \(s\ge0\); \(1128/1000<2/\sqrt{\pi}\). All evaluated polynomials are positive, as checked with integers. Sum the positive terms \(\delta^k/[k(k-1)]\) for \(2\le k\le128\) at the lower rounded value; the full series is \(\Phi(1-\delta)\). Round each sum down to \(10^{-6}\) and average. Monotonicity now gives \(S(a)>\min(1,(2a/3)^2)/100\).

## Passage to a fixed pole

For a baseline path first hitting the front outside the opening, its perturbed exit agrees on the same path. On a baseline hit in the opening at \(t_*+\lambda^2s\), use the strong Markov property there and Brownian scaling. The post-arrival transition kernel, in cell coordinates, is exactly the unit-gate kernel. The incoming unit density on \(0<s<1\) is now weighted by \(w_\lambda(s)=f(t_*+\lambda^2s)/f(t_*)\), which tends uniformly to 1. Thus the rerouted output densities, divided by \(f(t_*)\), are bounded above and below by the supremum and infimum of \(w_\lambda\) times their stationary counterparts \(p,j,e\), respectively. This is a setwise comparison by positivity of the transition kernel, and includes all paths already inside the pocket at closure.

First compute the signed integral with all logarithms on the two exits taken relative to \(f(t)\); the baseline then contributes zero. At each time in the gate add and subtract \(f_R^\lambda-f\); after the gate add and subtract the front surplus and rear mass. Conservation gives the three terms in the stationary decomposition, with reference density \(f(t)\) and the appropriate physical-time Jacobian. After division by \(\lambda^2 f(t_*)\), the opening term tends to \(P(a)\) by bounded convergence. Fatou bounds the nonnegative front term below by its stationary limit. For the rear subtraction, the scaled term at fixed \(r\) tends to \(j(r)(1-\log j(r))\). Its positive part has an integrable upper envelope: \(f(t)/f(t_*)\) is uniformly bounded, the scaled rear density is at most \(2j(r)\) at small \(\lambda\), and \(j(r)\le\min(1,2e^{-\pi^2r/a^2})\). For example \(v(1-\log(v/M))_+\le C_M\sqrt v\) on bounded \(v\)-ranges for any fixed \(M\ge\sup f/f(t_*)\). Reverse Fatou therefore gives a limsup at most \(N(a)\).

Finally the difference between this reference-density integral and \(L_\lambda\) is, up to sign, the change in the integral of \(\log f(t)\) over the rerouted paths. After the same normalization it tends to zero: a path arriving first at \(s\in[0,1]\) has final cell time at most \(s+H_a\), where \(H_a\) is its free first-passage duration to the rear. For \(0<\lambda\le1\), \(|\log f(t_*+\lambda^2v)|\le C_{b,t_*}(1+\log(1+v))\) for \(v\ge0\). The first-passage tail is \(O_a(u^{-1/2})\), so this is an integrable bound and the input and output logs converge to the same value. These estimates also give finite entropy integrals at fixed scale by the flux bounds above and the baseline tail \(O(t^{-3/2})\). This proves the asserted liminf for the true fixed-pole first-exit law.
