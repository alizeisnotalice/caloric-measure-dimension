# Conditional Rényi entropy of the actual hits in every period

Use the two absorbing positions, elapsed-time process with generator \(\Delta\), period \(P=2^{32}\), separation \(d=2^{-32}\), steady input and finite train from [the renewal estimate](gate-train.md). Write \(I=[kP,(k+1)P)\), \(0\le k<N\), and let \(a_i(s)\) be the true labelled flux at the front or rear. Set \(M=\int_I\sum_i a_i(s)\,ds\). The reference has constant flux one in these units. All logarithms are natural. The following applies separately in every period and for every incident proportion.

**Theorem.** Fix \(\theta=2^{-58}\). Conditional on a hit in \(I\), record its wall and one of the \(K\ge1\) equal time bins of \(I\). The actual probabilities \(\pi_{ij}\) obey
\[
 \sum_{i,j}\pi_{ij}^{1+\theta}\le K^{-\theta}\exp[-\theta/(7P)].
\]
Equivalently the Rényi entropy of order \(1+\theta\) is at least \(\log K+1/(7P)\). For any prescribed finite train inserted at positive elapsed time and scale \(\lambda\) with a fixed interior pole as in the preceding theorem, all its periods and every \(K\) satisfy the same inequality with \(8P\) in the denominator for sufficiently small \(\lambda>0\). This includes a pole on either side and the stated mixture of such poles. The event conditioned on has positive mass.

## Mass and curvature estimates

In a matched steady profile the continuously closed pair contributes its unit baseline on the \(P-1\) units after closure. In addition, the first attempts from the unit baseline in the current opening have total mass one. Their immediately following return to the closed pair has density bounded by \(3r^{-3/2}\) for duration \(r\ge1\) after closure, uniformly in release time and side. Its total mass is one by one-dimensional recurrence after Gaussian release. Every such return with \(r<P-1\) is absorbed in this period. These arrivals are disjoint from the baseline closed-time arrivals. Older releases can add mass. The actual unshifted initial profile dominates the matched initial profile, so positivity of propagation and absorption gives
\[
             M\ge P-\frac{6}{\sqrt{P-1}}>P-\frac1{100}.
\]

For \(0\le z\le1/4\) and \(y\ge0\) let \(H_z(y)=y^{1+z}(\log y)^2\), with value zero at zero. For \(0<y\le1\), \(H_z(y)\le4/e^2<1\). For \(y\ge1\), \(\log y\le4y^{1/4}\) gives \(H_z(y)\le16y^{7/4}\). In the part \(v=\sqrt r<2^{-10}\) following closure, each flux is at most \(1/v\), by the short-time estimate in round 19. Integrating \(16v^{-7/4}\) against \(2v\,dv\) for both walls costs at most 256. Elsewhere each flux is at most 2048, including the opening, where it vanishes. On \([1,2048]\), \(\log y<8\) and \(y^{5/4}<2^{14}\), so each \(H_z\le2^{20}\). For the log bound one can use \(e^{7/10}>2\) by the cubic Taylor polynomial. It follows that
\[
          \int_I\sum_i H_z(a_i)\le 256+2^{21}P\le B,\qquad B=2^{22}P.
\]

The signed ordinary-log integral over \(I\) is at most \(-1/5\): use the per-period estimate before adding the nonnegative upper bound for the final tail in round 19. Taylor's formula for \(y^{1+\theta}\), integrated using the displayed envelope (or its integral remainder and Tonelli), gives
\[
 \int_I\sum_i a_i^{1+\theta}
       \le M-\theta/5+B\theta^2/2 < M-\theta/6 .
\]
This step retains the actual total mass \(M\) of the period.

## Conditional normalization and spatial labels

Put \(A=\int_I\sum_i a_i^{1+\theta}\). Since \(M>P-1/100\),
\[
 \log\frac{P^\theta A}{M^{1+\theta}}
 \le\theta\log(P/M)+\log(1-\theta/(6M))
 \le-\theta\,\frac{M-P+1/6}{M}
 <-\theta/(7P).
\]
The fraction increases with \(M\); at \(P-1/100\) it exceeds \(1/(7P)\). Jensen on each individual wall in a time bin of length \(P/K\) gives \(\pi_{ij}^{1+\theta}\le(P/K)^\theta M^{-(1+\theta)}\int_{\text{bin}}a_i^{1+\theta}\), establishing the claim. No path-history label is included. When \(\sqrt{P/K}<d\), the two walls are separated by more than the spatial bin scale as well.

For the fixed pole, use the scaled survivor profile at the first opening divided by \(\lambda f_b(t_*)\). Its pointwise limit and uniform domination by a constant times the one-sided steady input are proved in round 19. Positivity of the finite sequence of transition and absorption kernels gives almost-everywhere flux convergence and the same domination for every period. The majorant \((1+r^{-1/2})^{1+\theta}\) is locally integrable across every switch. Thus the scaled period mass and power integral both converge, with limit mass strictly positive. Their continuous ratio \(P^\theta A/M^{1+\theta}\) is independent of the scalar normalization of the probability density after forming \(A/M^{1+\theta}\). Its strict limiting bound yields the \(8P\) version simultaneously for all bins and, by finiteness, all the periods. The end time of the train is finite and recurrence thereafter gives almost sure eventual absorption. Time reflection yields the corresponding statement for the opposite sign of physical time.

The estimate quantifies dispersion inside a period. A dimension argument by nesting must still bound changes of the **true period- and wall-conditioned probabilities** under later finer modifications of those same absorbing lines. The within-period estimate alone gives no such stability.
