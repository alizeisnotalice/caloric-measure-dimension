# One effective calendar at the logarithmic stage exponent, with explicit retained mass

Use the genuine hierarchy of [R55](signed-returns.md), including \(P=101\), post-dead-time exponential mean 4, \(\rho=2^{-66}\), \(\lambda_j=\rho^{j-1}\), \(\theta=2^{-21}\), \(\gamma=\theta/560\), and \(d=2^{-18}\). Put
\[
    s=2-\frac{\log(1-\gamma)}{66\theta\log2},\qquad
    A=16+6/\theta,\qquad R_j=j^{16}\lambda_j,\qquad N=256 .
\]
We specify one deterministic calendar on \([0,7]\) with a submeasure \(\sigma\) of its actual pre-floor first arrivals satisfying
\[
 \sigma(\mathbb R^2)>2^{-15},\qquad
 \sigma(B(w,r))\le C\,r^s[\log(e/r)]^A\quad(0<r\le1),\qquad
 C=\max\{(2/\rho)^s,(2/R_N)^s\}.
\]
The balls use the smaller max metric, so the bounds also hold for the sum metric. In particular this *one calendar* has upper dimension at least the real number \(s>2+1/26000\). The positive submeasure has a uniform pure-power bound at each strict exponent below \(s\). The logarithmic correction displayed at \(s\) is part of the estimate.

**Effective costs at polynomially enlarged radii.** On the compact calendar space and pole \((1,0)\) of R34 use its continuous functions \(0\le\psi,\chi\le1\), where \(\psi(u)=1\) on \([0,3]\), zero for \(u\ge4\), and \(\chi(u)=1\) for \(u\ge1/4\), zero for \(u\le1/8\). Write \(W_j\) for the clipped stage hit and \(\nu_j\) for the sublaw of its genuine pre-floor hits. Put
\[
 A_j=j^{-A\theta}R_j^{-s\theta}
       \int\left[\int\psi(d_*(z,w)/R_j)\,d\nu_j(w)\right]^\theta d\nu_j(z),
 \qquad B_j=\mathbb E_B\chi(d_*(W_j,W_{j+1})/R_j).
\]
The time-density power bound \(E_j\le4(1-\gamma)^j\) is for actual stage hits without the floor; their restriction before time 7 agrees with \(\nu_j\). The deterministic spatial label count and time-bin Hölder estimate in [R33](supercritical-exit.md) hold at any \(R\ge\lambda_j\). They give a factor \(385(8/d)^\theta (R/\lambda_j)^\theta R^{2\theta}\) for the integral without the normalization. In particular \(4\cdot385(8/d)^\theta<2^{12}\). Since \(\lambda_j^{(s-2)\theta}=(1-\gamma)^{j-1}\) exactly,
\[
           \mathbb E_{\Pi} A_j
          \le 2^{12} j^{-A\theta+16[1-(s-2)]\theta}
          \le 2^{12} j^{-6}.
\]
No strict dimension slack is spent in this estimate.

For \(B_j\) use \(H_j=j^{12}\lambda_j/16\) and the ancestor Laplace defect \(512\sqrt{\lambda_{j+1}/H_j}\) from R54–55. A delay above \(H_j^2\) has chance at most twice this defect. On smaller delays, including when the second hit is clipped, temporal displacement has square root \(\le H_j\le R_j/16\). The chance of spatial displacement above \(R_j/8\) is at most \(8H_j^2/(R_j/8)^2=2j^{-8}\) by the Brownian maximal inequality after the genuine first stage contact. If both are clipped the displacement is zero. Therefore \(\mathbb E_{\Pi}B_j\le4096\sqrt\rho\,j^{-6}+2j^{-8}<3j^{-6}\).

Choose the R34 dyadic calendar with the new cost \(G=\sum_{j\ge1}j^4(A_j+B_j)\) and budget \(2^{14}\). The cost has mean below \(2(2^{12}+3)<2^{14}\); its expected tail beyond \(J\) is bounded by \((2^{12}+3)/J\). The finite-stage summands are continuous by the coupled switching-time argument there. The polynomial radii, powers, and the logarithm defining \(s\) are computable to arbitrary absolute precision; finite clock searches use the reset probability \(e^{-101/4}\). Thus R34's strict integral test and all its Brownian tube and count-polynomial certificates apply, with this explicit tail in place of the two geometric tails. The selected calendar has \(G\le2^{14}+1\).

**Same-path positive component with a fixed start index.** Under that calendar, by Markov's inequality the probability of a pre-floor sample with \(\nu_j(B(W_j,3R_j))>j^A R_j^s\) is at most \(A_j\). The probability of \(d_*(W_j,W_{j+1})\ge R_j/4\) is at most \(B_j\). The union of these exceptions at all \(j\ge N\) has probability at most \((2^{14}+1)/N^4<2^{-16}\). True capture by time 6 has probability \(>2^{-14}\). Keep such captures outside the exceptional union. The pushforward \(\sigma\) of the retained paths has mass \(>2^{-15}\) and is dominated by the true finite-exit law.

Since \(R_{j+1}/R_j\le2^{16}\rho<1/2\), on every retained path the sum of the stage displacements from \(j\) onwards is less than \(R_j\). The clipped stopping points converge to the genuine clipped intersection target by path continuity and closed nested targets. For a retained endpoint \(z\), take its own stage point \(z_j\). All retained paths ending in \(B(z,R_j)\) have their stage points in \(B(z_j,3R_j)\); all these stage hits are before the floor because the final hit is by 6. Consequently \(\sigma(B(z,R_j))\le j^A R_j^s\). For any centre whose radius-\(r\) ball meets the image of the retained event, contain it in the doubled ball about a retained point. If \(R_{j+1}<2r\le R_j,\ j\ge N\), then \(R_j<2r/\rho\) and \(j\le\log(e/r)\): use \(R_j\le(2^{16}\rho)^{j-1}\) and \(50\log2>1\). Larger \(r\) cost only total mass one and the factor \((2/R_N)^s\). This proves the claimed gauge estimate. For any \(s'<s\) the factor \(r^{s-s'}(\log(e/r))^A\) is bounded on \((0,1]\); taking \(s'\uparrow s\) gives the dimension assertion.

The fixed pole, increasing elapsed clock, deterministic deadline and reflection are as before. Since \(\tau>0\) a.s., one positive restriction of this measure has time separated from zero, so \(n-1\) independent free Gaussian coordinates give the analogous logarithmic gauge of exponent \(s+n-1\) on a positive component in every dimension, without asserting the planar mass lower bound for that restriction.
