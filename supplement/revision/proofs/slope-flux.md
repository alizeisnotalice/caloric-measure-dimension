# Signed time flux at superlinear first contacts in one space dimension

In the elapsed-clock normalization of [R35](dimension-independent-gap.md), fix \(2<s<\overline{\dim}_{H,p}\mu,\ \delta=3-s,\ b=s-2=1-\delta,\ m=\mu(F)>0\). Use the compact contact set of that proof. At fixed cutoff \(0\le\psi=\phi^2\le1\) supported strictly inside \(U\), equal to one near \(F\), write \(e_\psi=3\mu(\bar U\setminus F)/m\). Let \(v=G*\Phi_\rho+\rho^4,\ f=\mu*\Phi_\rho,\ u=v_t,\ p=v_x,\ B=p^2/(2v),\ \ell=\log(1/\rho)\), and \(H=\int\psi f\log f\). In these coordinates \(p_x=u+f\). The parabolic contact estimate gives \(\int_V p^2=O_V(1)\) on compactly contained slabs, \(I=2\int\psi B=O_\psi(1+\ell)\), \(\liminf I/(m\ell)\ge2-\delta\) and \(\limsup H/(m\ell)\le\delta+e_\psi\).

**Logarithmically weighted flux.** Put \(g(z)=\log(1+z)+2z/(1+z)\) for \(z\ge0\). Then
\[
 \int\psi u\,g(B)\ \ge\ I-H-o_\psi(\ell),
 \qquad \liminf_{\rho\downarrow0}\frac{\int\psi u\,g(B)}{m\ell}
       \ge 2(s-2)-e_\psi .
\]
In particular the leading lower bound after shrinking cutoffs is strictly positive at every genuine supercritical exponent. The weighting and sign are part of the conclusion.

Indeed \(\partial_x B=(p/v)(p_x-B)\), so the exact spatial primitive is
\[
 \partial_x[p\log(1+B)]=g(B)p_x-2B^2/(1+B).
\]
Its cutoff integral has error \(O_\psi(1+\sqrt\ell)\). For the terms containing \(|p|\log(1+p^2)\), use the local \(L^2\) estimate. For the remaining \(|\psi_xp|\log^-(v)\), use \(|\psi_x|\le C_\phi\sqrt\psi\), Cauchy–Schwarz with \(I\), and bounded \(\sqrt v\log^-(v)\) on the slab. The elementary bound \(0\le2B-2B^2/(1+B)\le2\) costs \(O_\psi(1)\). Finally \(M=\int\psi f\in[m,1]\) for small \(\rho\); Jensen on \(\psi f/M\) gives
\[
 \int\psi f g(B)\le H+M\log(\int\psi(1+B)/M)+2M=H+o_\psi(\ell).
\]
Inserting \(p_x=f+u\) proves the result. The spatial use of gradient logarithms is related to [Colbrook–Sadeghi, Lemma 2.2](https://arxiv.org/html/2612.11001v1#S2). The multiplier here is a function of \(p^2/(2v)\) and retains the signed time derivative.

**Two disjoint slope ranges at low survivor density.** For any fixed \(0<\lambda<\kappa<s-2\), set \(A=\rho^\kappa,\ D=\rho^\lambda\). Let \(0\le\zeta(v)\le1\) be one for \(0\le v\le D\) and zero for \(v\ge 2D\), smooth with \(|\zeta'|\le C/D\). At the same fixed cutoff,
\[
 \int_{\{|p|\le A\}}\psi\zeta(v)\,u\le-m+o_\psi(1),\qquad
 \int_{\{|p|>A\}}\psi\zeta(v)\,u\ge m-o_\psi(1).
\]
To see that the smoothed sources from \(F\) are in the first range, at any sampled point \(w=z+\operatorname{supp}\Phi_\rho,\ z\in F\), use \(G\le C\rho^{s-1}\) throughout its convolution box. Differentiation on the mollifier costs \(C/\rho\), giving \(|p(w)|\le C\rho^{s-2}\) and \(v(w)\le C\rho^{s-1}+\rho^4\). All these source samples contribute full mass \(m\) for small \(\rho\). The integral of \(p_x\) with the first range indicator is controlled by the primitive \(\operatorname{clip}(p,-A,A)\), whose derivative agrees almost everywhere with \(1_{\{|p|\le A\}}p_x\), also on the two level sets where \(p_x=0\) almost everywhere. Integration by parts against \(\psi\zeta(v)\) costs \(O_\psi(A+A/D)=o(1)\) using the local \(L^1\) bound on \(p\). The integrated time flux over both slope ranges is \(O_\psi(D)\) since a primitive of \(\zeta\) from zero is bounded by \(2D\). This proves both inequalities. Different threshold pairs select overlapping regions; adding these estimates over many thresholds would require a further overlap bound.
