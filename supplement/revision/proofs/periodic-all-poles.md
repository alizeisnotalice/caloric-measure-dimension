# A computable periodic domain with a supercritical entire exit law at every pole

Use the [R55 parameters](signed-returns.md) and [R58 radius estimates](critical-gauge-screen.md). In elapsed coordinates set
\[
 \rho=2^{-66},\quad d=2^{-18},\quad \theta=2^{-21},\quad
 \gamma=\theta/560,\quad s=2-\frac{\log(1-\gamma)}{66\theta\log2},\qquad
 A=16+6/\theta,\quad k(r)=r^s\log(e/r)^A .
\]
The gauge \(k\) is increasing for sufficiently small radii. In each dimension \(n\ge1\) there is a connected open set, invariant under integer spatial translations, periodic in time with period 16 and symmetric under time reflection, such that for **every** interior pole in **both** time directions the true exit time is finite almost surely and its law is absolutely continuous with respect to Hausdorff measure with small-radius gauge \(r^{n-1}k(r)\). Hence every positive-mass Borel subset of each exit probability has parabolic dimension at least \(s+n-1>n+1+1/26000\).

### An entrance that sees every spatial gap

Let \(C=\{-d\sum_{j\ge1}b_j\rho^{j-1}: b_j\in\{0,1\}\}\). Its \(2^j\) cylinders of diameter \(d\rho^j/(1-\rho)\) give it length zero. It contains zero and lies in the negative closed half-line. Start at time 0 with density
\[
 w(y)=Z^{-1}g_1(y)\min(1,\operatorname{dist}(y,C)^2),\qquad
 g_1(y)=(4\pi)^{-1/2}e^{-y^2/4}.
\]
On \([1,2]\) the multiplier is one and \(g_1>1/12\), so \(Z>1/12\). A first hit of \(C\) from a complementary gap must be at one of its at most two finite ends. Its sublaw for either end is bounded by the unrestricted first hit of that point from distance \(b\). Its time density \(b(4\pi t^3)^{-1/2}e^{-b^2/(4t)}\) is at most \(4/b^2\), by maximizing \(v^{3/2}e^{-v}\) with \(v=b^2/(4t)\). Averaging both ends against \(w\) bounds the permanent-obstacle first-hit time density \(f_0\) by \(8/Z<96\). Its mass is one by recurrence. There is a **single empty prefix** at this stage. The spatial mark within it can be disintegrated over time. Consequently \(E_0=\int f_0^{1+\theta}\le96^\theta<2\). The [one-step transfer](delayed-output-power.md) permits arbitrary marks in both children and a nonnegative parent time density independent of the new clock. The entrance is independent of all clocks. This gives the R55 annealed bound \(E_j\le2(1-\gamma)^j\).

### Selecting one block in both orientations

Use the compact R34 clock lists on \([-\lambda_j^2,7]\), \(\lambda_j=\rho^{j-1}\), with the R55 proposal rate \(1/(4\lambda_j^2)\) and minimum spacing \(101\lambda_j^2\). Write \(\Pi\) for that probability. Define \(U^\leftarrow\) by replacing each onset \(a\) by \(7-\lambda_j^2-a\) and reversing the list order within its level. The stationary list law is invariant under this map. Indeed, the accepted starts form a stationary renewal process with interarrival \(101\lambda_j^2+\operatorname{Exp}(\text{mean }4\lambda_j^2)\) by memorylessness of proposals after each dead time. At a stationary origin the gap across it has length-biased law, the position inside it is uniform, and outside it the gaps are independent with the interarrival law on each side. This description follows by integrating a test function over one interarrival interval of the two-sided renewal sequence and dividing by its mean. Reversal exchanges the two outside sequences and the two offsets in the gap. Translation gives the stated reflection of starts. Independent levels retain their joint law.

For either orientation let \(G_w=\sum_j j^4(A_j+B_j)\) be exactly the weighted cost of R58 with reference start \(w\), observation deadline 7, and \(R_j=j^{16}\lambda_j\). The initial point is shared between successive stages in \(B_j\); independent reference particles have independent initial points in the moments in \(A_j\). R58 gives
\[
 \mathbb E_\Pi A_j\le 2^{11}j^{-6},\qquad
 \mathbb E_\Pi B_j\le 3j^{-6}.
\]
Indeed \(2\cdot385(8/d)^\theta<2^{11}\) and the delay bound is uniform at the first stage-\(j\) contact. For \(G(U)=G_w(U)+G_w(U^\leftarrow)\) the mean is below \(4(2^{11}+3)<2^{14}\) and the integral tail after \(J\) is at most \(2(2^{11}+3)/J\).

Apply the [R34 dyadic cell selection](deterministic-screen.md) with this \(G\) and budget \(2^{14}\), using the fixed precision and tie rule there. It gives computable lists with \(G\le2^{14}+1\). For the new entrance, approximate the distance to \(C\) using finite digit sets with Hausdorff error \(d\rho^j/(1-\rho)\). Each path integral with start law \(w\) is a Gaussian-start integral weighted by its continuous computable multiplier divided by \(Z\). The same Gaussian integral without a path gives \(Z\), with the uniform lower bound above. For a fixed number of paths their product weight is bounded by \(12\) to that power. Gaussian tails, polygonal tubes and integral certificates from R34 therefore apply after adjoining the initial Gaussian variables. At time 0 the initial point misses \(C\) almost surely. At each later fixed switching time the free position also has a density. This proves continuity in finite lists including at the ends of the slab. The reverse-list map is continuous and computable. The stated tail bound also bounds the integral tail on each cell, so the strict positive-mass child searches terminate.

Let \(F_U\subset[0,7]\) be the compact times outside every open window. For either orientation let \(\mu_w\) be the reference law of first hitting its obstacle \(C\times F\) strictly before 7. Since \(\sum_j(A_j+B_j)<\infty\) for the selected orientation, almost every pre-7 hit belongs to some event \(H_N\) on which at every \(j\ge N\) the stage mass in the \(3R_j\)-ball about its stage hit is at most \(j^A R_j^s\) and successive clipped stage locations are within \(R_j/4\). The stage mass is the pre-deadline sublaw \(\nu_j\). The two R58 first-moment exception bounds and Borel–Cantelli show that the increasing union of the \(H_N\) exhausts the pre-7 hit event up to particle probability zero. Each finite stage hit then occurs before 7. The closed nested targets, path continuity and \(\sum_{i\ge j}R_i/4\le R_j\) give the same endpoint comparison. The pushforward restriction \(\sigma_N\) to pre-7 hits in \(H_N\) satisfies
\[
 \sigma_N(B(z,r))\le C_N k(r)\quad(0<r\le1),\qquad \sigma_N\uparrow\mu_w,
 \qquad C_N=\max((2/\rho)^s,(2/R_N)^s)\quad(N\ge2).
\]
Indeed all retained hits in the \(R_j\)-ball about one retained endpoint have stage points within \(3R_j\) of that endpoint's stage point. For \(R_{j+1}<2r\le R_j\) use \(R_j<2r/\rho\) and \(j\le\log(e/r)\), and for \(2r>R_N\) use total mass one. Covering a Hausdorff-null set by balls proves \(\mu_w\ll\mathcal H^{k}_p\) for the entire pre-7 law.

### From block entrances to every interior pole

In increasing time put obstacles in blocks \([16m,16m+7]\) with time set \(16m+F_U\) and \([16m+8,16m+15]\) with time set \(16m+15-F_U\), \(m\in\mathbb Z\), always with spatial set \(C\). The two intervening open time intervals of length one are free. The obstacle union is closed by local finiteness. In its open complement any point can move in a small ball to a spatial coordinate outside \(C\), travel on that vertical line to the same free time slice, and move within the slice. This proves path connectedness. Reflection \(u\mapsto15-u\) preserves the domain.

At each fixed time \(b\in(0,7)\) inside a block, the surviving reference spatial law \(\xi_b\) dominates on each component interval \(I\) of \(\mathbb R\setminus C\) the density
\[
 y\longmapsto\int_I w(x)p_I(b,x,y)\,dx,\qquad y\in I .
\]
Paths remaining in \(I\) avoid the screen, and the Dirichlet heat kernel on an interval or ray is strictly positive in its interior. Thus Lebesgue measure is absolutely continuous with respect to \(\xi_b\) on the whole line since \(C\) is null. For a reference-null Borel target in this block, by the Markov property the probability of first contact with the screen at that target after \(b\) and before 7 vanishes \(\xi_b\)-almost everywhere in the surviving state.

Start at any interior pole and any time. At each deterministic time strictly after launch the surviving spatial sublaw is dominated by the free Gaussian law and hence is absolutely continuous with respect to \(\xi_b\) when the time is interior to the block. An interior-block hit after launch has a rational block time strictly between the later of launch and block start and the hit. The countable union of the preceding comparisons shows that every reference-null target in that block has zero genuine exit mass. Hits at block ends have probability zero by the free density at every positive elapsed time and the null length of \(C\). The pole is interior at launch. Translation, reflection and the countably many blocks give \(\mathcal H_p^k\)-absolute continuity of the entire finite-exit law.

### Periodizing in space and an exponential stopping bound

Translate this screen by every integer in space and use their union as obstacle. Its spatial section at absorbing times is now \(S=C+\mathbb Z\), a locally finite union of null compact sets. The preceding path-connectedness proof applies with \(S\), and the period 16 and time symmetry persist. A pole in the new domain belongs to each individual screen complement. On the event that the first hit of the union lands in the \(i\)-th screen it is also the first hit of that individual screen by the same free path. Every finite hit belongs to some screen since the union is locally finite and closed. Countable subadditivity therefore transfers absolute continuity with respect to \(\mathcal H^k_p\) to the finite-exit law of the union for every pole. This comparison needs no separation of the first-hit events in probability.

From any launch time choose the first block start at or after launch, at most 8 units later. From the free position there take a nearest integer anchor, at distance at most \(1/2\). The chance to reach it in the next unit is at least \(\operatorname{erfc}(1/4)\ge 1-1/(2\sqrt\pi)>1/2\) by reflection. At that anchor time the [R31 temporal thickness and hitting estimate](ancestral-delays.md) at scale one gives probability at least \(2^{-12}\) of a hit in the next five units. Its entire window lies inside the chosen seven-unit block; separation is required only for that block, whose lists can be extended outside it by omitting further openings. The estimate is valid for both block orientations. On the resulting free-path event there is a true hit no later than this tested one. Thus from any pole the chance of capture within 14 units is at least \(2^{-13}\). Markov at the deterministic trial times gives
\[
 \mathbb P(\tau>14k)\le(1-2^{-13})^k,\qquad \mathbb E\tau\le14\cdot 2^{13}=114688.
\]
There is no terminal floor. For the explicit pole \((1/2,0)\), the first block starts at launch in increasing time, so \(\mathbb P(\tau\le6)\ge2^{-13}\). It lies outside \(S\), since \(C\) has diameter \(d/(1-\rho)<1/2\). Reflection and conversion \(u=-t\) give both heat directions.

In dimension \(n>1\) take the product with \(n-1\) free spatial coordinates. At each base hit their conditional law has a Lebesgue density by independence and positive elapsed time. For any single translated screen on each block the lifted law is therefore absolutely continuous with respect to \(\mu_w\otimes\mathcal L^{n-1}\), with coordinates reordered and block times translated as appropriate. Each \(\sigma_N\otimes\mathcal L^{n-1}\) has ball mass at most \(2^{n-1} C_N r^{n-1}k(r)\) by projection and spatial section volume. Restrict the free coordinates first to bounded boxes and exhaust them, then take the increasing limit over \(N\) and apply the same countable first-hit comparison for all the spatial translates. Equivalence of the max and sum metrics preserves these gauge null sets by bounded doubling at small radii. For every \(v<s+n-1\) the gauge is \(O(r^v)\), proving the dimension assertion.
