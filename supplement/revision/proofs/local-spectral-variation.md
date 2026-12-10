# Local spectral variation and near equality

Use \(F,\mu,\psi=\phi^2,L,I,H,\ell,\delta\) from [the contact proof](dimension-independent-gap.md) and \(m=\mu(F)>0,\ a=(2-\delta)/2\). The supplied R36 manuscript has SHA-256 980cfa6abbe3618c92a974518d8a39f59d9ba405cdac62ee5c1ce48e6b2c3967. Below all limits in smoothing are **at fixed cutoff**. Infima over cutoffs equal to one near \(F\) are taken subsequently.

At every point let \(u_0=v_t,\ u_i=-\lambda_i(D_x^2 v)\). Each is at least \(-L\) and their sum is \(-f\le0\), hence each is at most \(nL\). For \(\alpha\ge L\) the determinant is \(e^{-f/\alpha}P\) where \(P=\prod g(u_i/\alpha)\), \(g(z)=(1+z)e^{-z}\in[0,1]\) on \(z\ge-1\). In the integrated deficit of R35, retain \(1-P\) in addition to the contribution below \(L\). With \(b=f/\alpha\), the error relative to this extra term is bounded by \(b(1-P)+b^2/2\). Its integral over \(\alpha\ge L\) is \(O_n(f)\). Indeed \(f^2/(2L)\le(n+1)f/2\), and \(1-P\le\sum_i(1-g(u_i/\alpha))\). After substitution, each remaining error divided by \(f\) is bounded by \(\int_0^{|u_i|/L}(1-g(\pm z))dz/z\). For the plus sign use \(\min(z^2/2,1)\). For the minus sign the upper limit is at most 1 and \(1-g(-z)=\int_0^z y e^y dy\le z^2/2+(e-1)z^3/3\). Thus the same localized area and Jensen estimates give
\[
 \int\psi\left[L+\int_L^\infty(1-P)d\alpha\right]\le H+o(\ell).
\]
The integral with one factor in place of the product satisfies \(L+\int_L^\infty[1-g(u/\alpha)]d\alpha=u+Le^{-u/L}\), by differentiation. Write \(N=\max_i|u_i|\). Choosing a largest absolute factor argument gives a lower bound \(N+Le^{-N/L}\), since \(\sinh r\ge r\) for \(r\ge0\). Jensen under the probability proportional to \(\psi L\) gives \(T+Ye^{-T/Y}\le H+o(\ell)\), with \(T=\int\psi N,\ Y=\int\psi L\). This expression increases in each argument and \(Y\ge I/2\). At a fixed cutoff the normalized limsup \(t_\psi=\limsup T/(\ell m)\) satisfies
\[
 t_\psi+a e^{-t_\psi/a}\le\delta+e_\psi,\qquad e_\psi=(n+2)\mu(\bar U\setminus F)/m.
\]
Shrinking \(U\) to \(F\) gives the same inequality without error for \(t(F)=\inf_\psi t_\psi\). A cofinal sequence of cutoffs exists since each admissible cutoff is one on a neighbourhood of \(F\). Keeping the time factor alone and using \(e^{-x}+(e/2)x\ge(e/2)|x|\) for \(x\ge-1\), together with \(\int\psi v_t=O_\psi(1)\), gives \((e/2)\int\psi|v_t|\le H+o(\ell)\).

In one space dimension \(1-J=f/\alpha+(v_t^2+fv_t)/\alpha^2\) on \(\alpha\ge L\), with \(|v_t|\le L\). The integrated mixed term costs at most \(\int\psi f\). Write \(B=|\nabla v|^2/(2v)\). Then
\[
  \int\psi(L+v_t^2/L)\le H+o(\ell),\qquad L\ge B,\qquad \int\psi B=I/2.
\]
Thus \((\int\psi|v_t|)^2\le Y(H+o(\ell)-Y)\). Divide both sides by \((\ell m)^2\). The normalized \(Y\) has lower limit at least \(a\); the limiting upper budget is \(\delta+e_\psi\). For sufficiently small \(e_\psi\), \(a>(\delta+e_\psi)/2\) since \(\delta<1\), so the parabola is decreasing on the required limiting interval. Shrink the cutoffs only after this limit. The result is
\[
 T_t(F)^2\le a(\delta-a)=h-3h^2/4,\quad
 T_t(F)=\inf_\psi\limsup_{\rho\downarrow0}\frac{\int\psi|v_t|}{m\ell},\quad h=\delta-2/3.
\]
A uniform lower bound \(c_0>0\) near the extremum would therefore force \(h\ge(2/3)(1-\sqrt{1-3c_0^2})=c_0^2+3c_0^4/4+O(c_0^6)\).

**Distribution of the equality defects.** For \(0<\eta<1\) weight space-time by \(d\pi_\rho=\psi L\,dx\,dt/Y\). The two nonnegative defects \(1-B/L\) and \((v_t/L)^2\) have summed mean with limsup at most \((3h/2+e_\psi)/a\), by subtracting \(\int\psi B\) from the preceding entropy budget. Consequently the \(\pi_\rho\)-probability that \(1-B/L>\eta\) or \(|v_t|/L>\eta\) has limsup at most \((3h/2+e_\psi)/(a\eta^2)\). Also \(\int |v_{xx}-v_t|/L\,d\pi_\rho=\int\psi f/Y\to0\). This describes near equality under the contact weight. It yields no positive lower bound on \(T_t(F)\) under the exit law.
