# Two temporal openings and signed aperture entropy in one space dimension

Use the notation of [the slope flux estimate](slope-flux.md). Write \(H_x=v_{xx}\), so \(H_x=u+f\), and let \(L=\max(\alpha_0,H_x,-u,B)\). Choose one fixed \(\alpha_0\ge1\) sufficiently large for the three temporal parameters \(c=1/2,1,2\). All constants involving cutoffs below are taken at fixed cutoffs. Define \(Z=\int\psi u\log L\), \(A=\int\psi B=I/2\), and \(H=\int\psi f\log f\). Then
\[
                  -2(H-A)-o_\psi(\ell)\ \le Z\le H-A+o_\psi(\ell).           \tag{1}
\]
This controls a signed logarithmic correlation that need not be small just from the \(L^1\) variation bound in [R36](local-spectral-variation.md).

### The signed area deficit

For \(c>0\) use the map
\[
 P_{\alpha,c}(x,t)=\left(x-p/\alpha,\ t+c\,v/\alpha-c\,p^2/(2\alpha^2)\right),
 \qquad L_c=\max(\alpha_0,H_x,-cu,B).
\]
At every target \((y,b)\) in the cutoff support, take the first \(t\) at which
\(t+c\max_x[v(x,t)/\alpha-|x-y|^2/2]\) reaches \(b\). The comparison with \(x=y\), the spatial maximum and the left time difference at the maximizer give \(B\le\alpha,\ H_x\le\alpha,\ -cu\le\alpha\). The time shift at a contact lies between zero and \(c\sup v/\alpha\). As in [R35](dimension-independent-gap.md) spatial and temporal boundedness confine the required preimages to a fixed larger \(V\), uniformly in smoothing. The row operation in the determinant gives \(J_c=(1+cu/\alpha)(1-H_x/\alpha)\).

Let \(E=1-1_{\{L_c\le\alpha\}}J_c,\ X_\alpha=\int_V\psi E,\ Y_\alpha=\int_V\psi|E|\). On the contact-test set \(-\alpha/c\le u\le H_x\le\alpha\), \(J_c\) is nonnegative and bounded by a constant depending on \(c\). As \(H_x\ge u\), \(J_c\le(1+cu/\alpha)(1-u/\alpha)\le1+|c-1||u|/\alpha\). Off that set \(E=1\). It follows that \(Y_\alpha\le X_\alpha+2|c-1|\int\psi|u|/\alpha\).

Apply the area formula on this test set to cover the target support. Taylor expansion of \(\psi(P_{\alpha,c})\) gives the integrated linear term \(M_c/\alpha\), with \(M_c=\int\psi(H_x-cu)=\int\psi[f+(1-c)u]\). This mass is uniformly bounded since \(\int\psi u=-\int\psi_t v=O_\psi(1)\). The integrated quadratic error costs \(O_\psi(\alpha^{-2})\) by the bounded Jacobian, bounded \(v\), and \(\int_Vp^2=O(1)\). The linear term containing \(E\) costs \(C_\psi\sqrt{Y_\alpha}/\alpha\), by \(|E|^2\le C_c|E|\) and the squared cutoff. Thus
\[
 X_\alpha\le M_c/\alpha+C_\psi\sqrt{Y_\alpha}/\alpha+C_\psi/\alpha^2.
\]
Since \(\int\psi|u|=O_\psi(1+\ell)\) by R36, first solve the resulting square-root inequality for \(Y_\alpha\), then substitute back. The result is
\[
 X_\alpha-M_c/\alpha\le C_\psi\sqrt{1+\ell}\,\alpha^{-3/2}+C_\psi\alpha^{-2}.
\]
The factor growing with \(\ell\) is permissible: the integral error is \(o(\ell)\). No positivity of \(E\) or of the tilted source has been assumed.

Integrate in \(\alpha\) at fixed smoothing after subtracting \(M_c/\alpha\). Above \(L_c\) the exact quadratic remainder is \(cuH_x/\alpha^2\); below \(L_c\) the deficit is one. The integrated mixed term \(cuf/L_c\) costs \(O_c(f)\) since \(-L_c/c\le u\le L_c\). Also \(L_c\le\max(1,c)L\), so \(\int\psi f\log L_c\le H+o(\ell)\) by R35's Jensen bound. Consequently
\[
  \int\psi\left(L_c+\frac{cu^2}{L_c}\right)
       \le H+(1-c)\int\psi u\log L_c+o_\psi(\ell).                           \tag{2}
\]
For \(c=2\) the set on which \(L_c>L\) has \(u<0,\ L_c=-2u\). The extra term on the right after replacing \(\log L_c\) by \(\log L\) is at most \(|u|\log2\) there; \(2u^2/L_c=|u|\) pays for it. For \(c=1/2\), the set on which \(L_c<L\) has \(L=-u\) and \(L_c\ge L/2\); the cost is at most \(|u|\log(2)/2\), covered by \(u^2/(2L_c)\ge |u|/2\). Dropping the remaining quadratic terms and using \(L_c\ge B\) proves (1).

### Negative spatial curvature at near equality

With \(g(y)=\log(1+y)+2y/(1+y)\), set \(D=g(L)-g(B)\ge0\), \(a=(2-\delta)/2,\ d=\delta-a,\ h=\delta-2/3\). At every fixed cutoff one has
\[
 \liminf_{\rho\downarrow0}
  \frac{\int\psi(-H_x)D}{m\ell}
       \ \ge\ 2-2\delta-d-2e_\psi .
                                                                            \tag{3}
\]
In fact the primitive in R39 gives \(\int\psi H_x g(B)=I+o_\psi(\ell)\). As \(|u|\le L\), the difference \(g(L)-\log L-2\) is bounded in absolute value by \(3/L\). Thus \(\int\psi u g(L)=Z+O_\psi(1)\). Jensen gives \(\int\psi f g(L)\le H+o_\psi(\ell)\). Subtract these using \(H_x=u+f\) and (1) to get \(\int\psi(-H_x)D\ge I+A-2H-o_\psi(\ell)\). The R35 bounds give (3). In particular the positive lower rate cannot be accounted for solely by negative \(u\) cancelling \(f\) on the source.

For \(0<h\le1/100\), put \(K=1/(12h)\). Then
\[
 \inf_\psi\liminf_{\rho\downarrow0}
 \frac{\int\psi(-v_{xx})_+\,[g(L)-g(B)-K]_+}{m\ell}
 \ \ge\ \frac5{12}-\frac72h\ >\ \frac13.                                  \tag{4}
\]
Here \(L\) may be defined with a common fixed floor on a common bounded positive-time slab surrounding \(F\); increases by fixed constants in this floor have no effect on (3) or (4), since changes occur at bounded jet size. For \(B\ge L/2\), \(g'(z)=(3+z)/(1+z)^2\le3/(1+z)\) gives \(D\le6(L-B)/L\). For \(B<L/2\), \(\min(D,K)\le2K(L-B)/L\). Also \((-H_x)_+\le(-u)_+\le L\). R36 gives \(\limsup\int\psi(L-B)/(m\ell)\le d+e_\psi\). In (3) replace \(-H_x\) by its positive part, then subtract the capped cost at most \(\max(6,2K)(d+e_\psi)\). Here \(d=3h/2\) and \(2Kd=1/4\). First take the scale limits with cutoffs supported in \(U\), and only then shrink \(U\) to \(F\). Since the tail integral is nonnegative, the conclusion extends to any larger admissible cutoff, giving the stated infimum.

Whenever the integrand of (4) is positive, \(v_{xx}<0\) and \((1+L)/(1+B)>\exp(K-2)\). On this set \(H_x<0\) forces \(u<0\), so for large \(D\) the aperture is set by \(-u\) (up to the fixed floor). The bound concerns a logarithmically weighted excess. It allows the unweighted negative-curvature mass on those sets to be small. A dimension improvement would follow, for example, by proving uniform integrability of this negative-curvature logarithmic excess under normalization by \(m\ell\) across a near-extremal family. No such integrability is assumed here.
