# A strict one-dimensional upper gap on a locally regular patch of the exit law

Let \(\mu\) be the real finite first-exit law from an interior pole in one space dimension. Let \(S=\operatorname{supp}\mu\) and let \(O\) be an open set in a bounded positive elapsed-time slab away from the pole, with \(\mu(O)>0\). Suppose constants \(0<c\le C\), \(r_*>0\) satisfy, in the max parabolic metric,
\[
        c r^s\le\mu(B(z,r))\le C r^s\quad
          (z\in S\cap O,\quad 0<r<r_*,\ B(z,r)\subset O).
\]
Then
\[
                     s\le\frac73-\frac1{48\log(2^{90} C/c)}.                 \tag{1}
\]
The condition concerns the full exit measure in this patch. It imposes no regularity on the boundary outside the patch. A regularity statement for an arbitrary restriction to a Borel subset would give less control over extra sources nearby.

The upper growth and positive mass on a compact subpatch give lower dimension at least \(s\) there, so R35 implies \(s\le7/3\). If \(s\le7/3-1/100\), (1) already holds since \(48\log(2^{90})>100\). In the remaining case fix an intermediate exponent \(7/3-1/100<s'<s\) and put \(h=7/3-s'>0\). We apply [R40](tilted-time-contact.md) and [R43](curvature-boxes.md) at \(s'\) while using the actual exponent \(s\) for packing. All fixed-compact neighbourhoods below have closure in \(O\).

### Uniform contact control and the differentiated heat kernel

Write \(G=W-W*\mu\) in elapsed coordinates with the free term based at the pole. On each smaller patch the convolution is continuous: a near kernel integral is bounded by a constant times \(C r^{s-1}\) at support centres by geometric summation. For a centre outside \(S\), every nonempty centred ball of radius \(l\) has mass at most \(C(2l)^s\) on a smaller patch. This gives the same uniform control and the rest of the integral is continuous by separation. For every compact subpatch, stopping the potential of the exit measure restricted to it as in [R35](dimension-independent-gap.md) yields \(\int G\,d\mu=0\) on it. Nonnegativity and continuity give \(G=0\) on \(S\cap O\).

For all \(z\in S\) in a fixed compact subpatch and all sufficiently small \(R\),
\[
             \sup_{B(z,R)}G\le 2^{16} K C R^{s-1},\qquad K=2^{20}.          \tag{2}
\]
Here the smallness threshold can depend on the patch and on \(C\); the multiplier cannot. Details of the constants follow. The free kernel and its spatial derivatives of orders \(i=0,1,2,3\) have absolute values at most \(K d^{-1-i}\) at max distance \(d\) from their pole; the time derivative equals the second spatial derivative off the pole. Indeed with \(a=|x|/(2\sqrt t)\) the differentiated Gaussian polynomial after scaling is bounded by \(4(1+a)^3\); multiplying the appropriate distance power costs at most \((1+2a)^4\). The resulting \(64(1+a)^7e^{-a^2}\) is less than \(K\) using \(a^8e^{-a^2}\le4!\) for \(a\ge1\), and directly for \(a\le1\).

Repeat the Taylor bound in R35 at a zero \(z\). At \(z\) the inner kernel integral through radius \(4R\) and \(R\) times its first spatial derivative integral in absolute value cost at most \(2^{10} K C R^{s-1}\) in sum: dyadic inward annuli give ratios \(2^{-(s-1)}\le1/2\), \(2^{-(s-2)}<7/8\). The nonnegative inner potential at the evaluation point is subtracted and can be discarded. On outer annuli \([l,2l]\), \(l\ge4R\), the evaluation segment stays at least \(l/2\) away. Taylor in space at fixed time followed by a time increment costs at most \(4\cdot8 K R^2 l^{-3}\) times the annular mass. Use \(C(2l)^s\le8Cl^s\) up to a fixed patch radius and the ratio \(2^{s-3}<3/4\). Exterior sources and the free term contribute a uniform \(O(R^2)\) after subtracting the constant and spatial linear term. This remainder is absorbed by \(KC R^{s-1}\) at small \(R\). Nonnegativity tested at \(z\pm(R/2,0)\) forces the linear coefficient to vanish as in R35. This proves (2).

Choose a fixed smooth parabolic mollifier of product form. In each coordinate convolve four copies of the uniform density on \([-1/8,1/8]\) and a smooth probability density supported in \((-1/2,1/2)\). Its one-coordinate derivatives through order \(i=3\) have \(L^1\) norm at most \(8^i\) since each differentiated interval density has variation 8. Write \(v=G*\Phi_\rho+\rho^4\) as before. Choose positive-mass compact \(F\subset S\cap O\), \(m=\mu(F)\), and \(U\) a compactly contained open neighbourhood with \(\mu(U)\le2m\). Fix a squared cutoff compactly inside \(U\), one near \(F\). The full mass Frostman and contact hypotheses for R40 apply on \(F\) for \(s'\). R40's tail lower bound on any such cutoff follows by taking smaller cutoffs with arbitrarily small leakage before using monotonicity.

### Summing the derivative-controlled boxes

Take dyadic spatial lengths \(r\le r_0\) with temporal lengths \(r^2\), down to \(r_J\in[\rho,2\rho)\). On each level above this last one use all grid boxes meeting the cutoff support at a point of distance between \(8r\) and \(16r\) from \(S\). The core level \(r_J\) takes distances below \(16r_J\). Endpoints of bands may be included. The remaining part at positive distance from the source can be covered with finitely many boxes of fixed size and bounded derivatives uniformly in smoothing. Take \(r_0\) sufficiently small depending on the fixed patch. All associated balls below lie in \(U\).

For every selected box of length \(r\) the R43 derivative bounds hold with \(M=1,\ A_Q=2^{60} C r^{s-1}\). For the value of \(v\) use (2) on the sampling points, which are within \(20r\) of a support point. On the core differentiate the mollifier. The sum of its needed unit-scale derivative norms plus one is at most \(1+8+64+512<2^{10}\); scaling from \(\rho\) to \(r<2\rho\) costs at most 8. On an outer box even after mollification its sampling points are at least \(6r\) from \(S\). For such a point \(y\), bound the differentiated potentials by annuli starting at \(l=4r\). The source mass in \(B(y,2l)\) is at most \(C(2l+20r)^s\le 7^3 C l^s\) up to the fixed patch radius. The kernel estimates give \(K7^3C\sum l^{s-3}\) for each spatial second or time derivative, and \(K7^3C\sum l^{s-4}\) for the spatial third derivative. Each sum is bounded by four times the corresponding power of \(r\). The exterior term is bounded independently of \(r\); it and the positive floor \(\rho^4\) fit the stated amplitude at sufficiently small \(r\). These estimates also cover grid points just outside the cutoff support.

Associate to each selected box a point \(z_Q\in S\) within \(17r\) of it. Each \(B(z_Q,r)\subset U\) has mass at least \(cr^s\); at one scale these balls overlap at most \(2^{18}\) times. Indeed if \(y\) belongs to the ball then the box is within max distance \(20r\) of \(y\), and there are at most \(44(2\cdot21^2+4)\) such grid boxes. Therefore at each level \(\sum A_Q r\le2^{78}(C/c)\mu(U)\). There are at most \(O(1)+\log(1/\rho)/\log2\) levels. The finite fixed-size part costs \(O(1)\). In total,
\[
        \limsup_{\rho\downarrow0}\frac{\sum A_Q r_Q}{m\log(1/\rho)}
                                      \le 2^{80}C/c.
\]
Apply (2) of R43, for which \(1+12M^{3/2}=13\). It gives \(\exp(1/(48h))\le 156 e^{1/2}2^{80} C/c <2^{90}C/c\). Let \(s'\uparrow s\), giving (1), including exclusion of \(s=7/3\). The quantitative constants are deliberately loose and can be reproduced with the [integer budget](../computation/regular-contact.py).
