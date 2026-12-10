# Exponential curvature tails on a box and a failure of global packing

In one space dimension use the positive smoothed survivor \(v\) of [R35](dimension-independent-gap.md), \(p=v_x,\ u=v_t,\ H_x=v_{xx},\ B=p^2/(2v)\). Set \(g(y)=\log(1+y)+2y/(1+y)\), \(L=\max(\alpha_0,B,H_x,-u)\), \(D=g(L)-g(B)\), \(\alpha_0\ge1\). The following estimate on one box is deterministic; the global lower estimate by which we test it is the genuine-exit result of [R40](tilted-time-contact.md).

**Box lemma.** Let \(Q=I\times J\), with \(|I|=r, |J|=r^2\). Suppose on \(Q\)
\[
 0<v\le A,\qquad |u|+|H_x|\le MA/r^2,\qquad |v_{xxx}|\le MA/r^3,\quad M\ge1.
\]
For \(K\ge2\),
\[
 \int_{Q\cap\{L>\alpha_0\}}(-H_x)_+(D-K)_+
           \le 4(1+12M^{3/2}) A r\, e^{-(K-2)/4}.                       \tag{1}
\]
Only three spatial derivatives and the first time derivative are used.

Fix a height \(k\ge K\). On the part with \(H_x<0,\ D>k,\ L>\alpha_0\), one has \(L=-u>1\) and \((1+L)/(1+B)>e^{k-2}\). Thus \(|p|\le 2\sqrt M(A/r)e^{-(k-2)/2}=b\). Choose \(0<\eta\le1\). Where \(-H_x\le\eta A/r^2\) its integral on \(Q\) is at most \(\eta A r\). On each time slice partition \(I\) into \(\lceil 2M/\eta\rceil\le3M/\eta\) equal subintervals. If one contains a point with \(-H_x>\eta A/r^2\), the third derivative bound gives \(-H_x\ge\eta A/(2r^2)\) throughout it. On that interval \(p\) decreases; the integral of \(-H_x\) where \(|p|\le b\) is at most \(2b\), by change of variables. Multiply by the number of subintervals and \(|J|\). Setting \(\eta=e^{-(k-2)/4}\) bounds the total level-set integral by \((1+12M^{3/2})A r e^{-(k-2)/4}\). Layer cake in \(k\) gives (1).

**What a successful cover must control.** For a positive-mass compact contact set \(F\) of R40, let \(m=\mu(F)\), \(h=3-s-2/3\in(0,1/100]\), \(K=1/(12h)\). Fix an admissible cutoff equal to one near \(F\). Suppose for each \(\rho\) its support can be covered, up to a Lebesgue null set, by boxes with the displayed hypotheses, a common \(M\), and their own \(r_Q,A_Q\). On the omitted aperture-floor set \(H_x=u+f\ge u\) implies \((-H_x)_+\le\alpha_0\); there \(D\le g(\alpha_0)\). Its contribution divided by \(m\log(1/\rho)\) tends to zero at the fixed cutoff. R40 (4) and (1) imply
\[
 \liminf_{\rho\downarrow0}\frac{\sum_Q A_Qr_Q}{m\log(1/\rho)}
                \ \ge\ \frac{\exp[(1/(12h)-2)/4]}{12(1+12M^{3/2})}.       \tag{2}
\]
All limits are at fixed cutoff. A universal upper bound on the left, with common \(M\) along a near-extremal sequence, would separate its dimension from \(7/3\). Estimate (2) identifies what has to grow exponentially. It does not establish that upper bound.

**An obstruction even if only the support of the exit measure is used.** In increasing elapsed time start at \((0,0)\), with a terminal floor at 2. In each block \(j\ge1\) put \(r_j=2^{-4j-4}\) and take \(2^j\) deterministic times
\[
             t_{jk}=2-2^{-j}+8kr_j^2,\qquad 0\le k<2^j .
\]
They belong to \([2-2^{-j},2-2^{-j-1})\), since \(8\,2^jr_j^2<2^{-j-1}\). At each of these times partition \([-1,1]\) into cells of length \(r_j\), and absorb on the closed central interval of relative length \(2^{-4j-12}\) of every cell. The relative complement in \(\{t<2\}\) of these screens is open by local finiteness; take the component of the pole. All exits are at deterministic time slices, and all paths exit by 2. The free Gaussian has density at most one on these times, so the total pre-floor kill probability is bounded by
\[
                \sum_{j\ge1}2^j\,2\,2^{-4j-12}=1/14336 .
\]
Every tiny interval belongs to the support of the genuine exit law: there are finitely many earlier screens, a nonzero surviving mass, and a strictly positive wait without killing until the given time. Gaussian propagation gives strictly positive incoming density everywhere. The same reasoning starting at the pole applies to the first slice. At any time in \([1,2]\) before checking a screen, including the floor, the surviving mass in \([-1,1]\) exceeds \(1/8\): the free density there exceeds \(e^{-1/4}/\sqrt{8\pi}>1/10\), and all earlier losses together are bounded as above. In particular \(F=[-1,1]\times\{2\}\) has positive exit mass. The actual exit law is absolutely continuous on countably many horizontal slices and has upper parabolic dimension exactly one.

Consider the natural geometric sum on the mesh of size \(r\): for each mesh box \(Q\) meeting the support use amplitude \(\sup_{Q^*}G\), where \(G\) is the survivor density and \(Q^*\) additionally includes one adjacent box width on either side in space and one box duration on either side in time. At \(r=r_j\) each of the boxes with a spatial cell as base and lower time face \(t_{jk}\) meets the support. They are distinct for different \(k\). In a common slice just before \(t_{jk}\), summing their amplitudes times \(r_j\) dominates the mass of the survivor in \([-1,1]\), hence exceeds \(1/8\). Therefore even the core boxes at this single scale give a sum greater than \(2^j/8\); dividing by \(\log(1/r_j)=(4j+4)\log2\) is unbounded. Every fixed neighbourhood of \(F\) contains all those boxes for sufficiently large \(j\). The example thus rules out a generally logarithmic bound for this particular geometric sum near an arbitrary positive-mass compact set. To use (2) one needs a cover sensitive to the smoothed derivatives or to superlinear contact on the near-extremal component. The example makes no claim about components of dimension above two.

For numerical margins see the [exact checker](../computation/curvature-boxes.py).
