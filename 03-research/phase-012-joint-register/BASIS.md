# Optimal basis for the full joint record

## Record check

12 December 2026. [Design](DESIGN.md), [four-word inverse](DECODER.md), [ID1–ID4](../phase-009-information-disturbance/COINCIDENCES.md), [causal cost](../phase-005-detector-response/CAPTURE.md), [prior work](bibliography/SIMULATION-REVIEW.md). The new target demands a probability kernel for a complete energy–time law. The earlier Fisher optimizer and the sign optimizer are independent controls.

## JR5 · PROVED · the inverse problem in two real dimensions

Write $G:\mathbb C^2\to L^2(I)$ for the orthonormal gate columns, with implicit zero extension for the background. Use J from [JT1](JOINT-TARGET.md). Let $L=\sqrt\eta G^*J$, $B=\eta G^*P_{\rm occ}G$, where $P_{\rm occ}$ is the occupied half-line projector. Separation of occupied and signal subspaces gives $B+LL^*\le\eta I$. Use a unit readout axis n and $P_\pm=(I\pm n\cdot\sigma)/2$. Under the finite passive model the marginal effects and coincidence satisfy
$$
 U_\pm=\operatorname{tr}(P_\pm B)I+L^*P_\pm L,\quad
 E_{11}=\det(B)I+L^*\operatorname{adj}(B)L .
$$
Subtract the coincidence from each marginal to get the single-only effects, with the fourth determined by normalization. This follows for a pure excitation from the Slater determinant of $B+L\rho L^*$, and extends affinely to mixtures. The affine extension matters even on extrapolated inverse vectors. Substituting a mixed input inside the determinant is erroneous.

Write $p_j=w_j+d_j^t r$ for $j=11,00$ and $p_{10}-p_{01}=n^t(g+K^tr)$, where the last coefficient is read from $\operatorname{tr}[(n\cdot\sigma) B]I+L^*(n\cdot\sigma)L$. Put $z=(d_{11}\times d_{00})/\|d_{11}\times d_{00}\|$ and $l=K^tz$. If the cross product vanishes or $l=0$ no orientation works. Otherwise define $x_i\perp z$ by
$$
 d_j^t x_i={\bf1}_{i=j}-w_j,\qquad j=11,00,
 \quad h_i=g+K^t x_i,\quad \delta_i={\bf1}_{i=10}-{\bf1}_{i=01}.
$$
The system on the indicated plane is nonsingular. For $l^tn\ne0$,
$$
 r_i=x_i+z\,\frac{\delta_i-n^t h_i}{l^t n}. \tag{1}
$$
This follows from the two fixed probabilities, the signed single difference and unit sum. At a perpendicular orientation the fourth direction is lost. In particular $x_{10}=x_{01}=x_s$ and $h_{10}=h_{01}=h_s$.

Choose the counter order so $l^tn>0$ and put $q=n/(l^tn)$. The exact free-basis inverse radius is the minimum on $l^tq=1$ of the maximum of
$$
 \sqrt{\|x_i\|^2+(h_i^t q)^2}\quad(i=11,00),
 \qquad
 \sqrt{\|x_s\|^2+(\|q\|+|h_s^tq|)^2}.
$$
The last expression maximizes over both single signs. Each is convex by a vector norm or monotone composition and the last is coercive. The reciprocal of the minimum gives the visibility. This reduction also applies to experimentally calibrated affine basis families of the same form.

## JR6 · PROVED · an explicit optimizer for every passive plane

For a full-rank passive two-mode family all $h_i$ are orthogonal to l. To verify, change the signal and gate bases by the singular value decomposition so $L=\operatorname{diag}(\sqrt{x},\sqrt{y})$, $x>y>0$, and rephase both to make B real. Rank excludes a zero singular value, equal singular values or a diagonal B, by the independence of the fixed gradients. In these bases the two fixed effects are real. Hence z is the signed y axis. The real part of the off-diagonal entry of any extrapolated signal matrix in the xz plane remains real after L and addition of B. Its output Bloch vector has zero y entry. On the other hand the imaginary input direction maps to the y direction with multiplier $\sqrt{xy}$. This proves the orthogonality in the original coordinates too.

The basis $n=\pm l/\|l\|$ simultaneously attains the three elementary lower bounds on inverse lengths. Thus
$$
 \boxed{\displaystyle V_{\rm plane}^{-1}
   =\max\{\|x_{11}\|,\|x_{00}\|,
      \sqrt{\|x_s\|^2+1/\|l\|^2}\}.}
$$
This conclusion does not require that this be the unique maximizing basis. In detector coordinates the optimum measures along the normal to the two Bloch vectors of B and $LL^*$, equivalently along their nonzero commutator divided by i and normalized up to sign. It maximizes a probability simulation radius. A basis optimized for another purpose need not attain it. A scalar background, a commuting background, or loss of rail rank precludes positive visibility, consistent with [ID1](../phase-009-information-disturbance/COINCIDENCES.md).

## JR7 · PROVED · a simultaneous raw sign requirement

For the fixed incident y direction of JT1 write $c_0=|d_{11,y}|+|d_{00,y}|$, $u=-d_{11}-d_{00}$ and $\ell=K^t e_y$. By summing absolute differences for the four raw words,
$$
 2p_{\rm sign}(n)-1=c_0+\max(|u_y|,|\ell^t n|).
$$
This is the best equal-prior accuracy **before** the stochastic decoder. One can keep both the raw word and the reported record without measuring twice. For a floor $p_0$, if $b=2p_0-1-c_0>|u_y|$ impose $|\ell^t n|\ge b$. Empty caps give infeasibility. In the q formulation solve the two convex problems with $\pm\ell^t q\ge b\|q\|$, keeping the smaller feasible inverse radius. If no full rank axis exists but an admissible basis does, the maximum is zero.

For the C hardware a single facet gives a tight certificate. By counter exchange use $\hat e^t n\ge c=b/\|\ell\|$ with $\hat e=\ell/\|\ell\|$. For any vector t the support on this spherical cap is $\|t\|$ if its unit direction is feasible, otherwise
$$
 c\,t^t\hat e+\sqrt{1-c^2}\,\|(I-\hat e\hat e^t)t\| .
$$
This follows by maximizing in the perpendicular plane for each axial coordinate. Use zero at $t=0$. The computed support of $h_{11}$ is negative. If both supports at $t=\pm l+k h_{11}$ are nonpositive, then $|l^t n|\le-k h_{11}^t n$ throughout the cap. Equation (1) yields
$$
 V(n)\le k/\sqrt{1+k^2\|x_{11}\|^2}.
$$
No local search over the remaining facets is needed for an upper bound. A lower bound must check every facet and the actual sign score of an admissible basis.

## JR8 · NUMERICAL · fixed C, no change of pulses

[Interval program](checks/visibility.py) and [receipt](experiments/visibility.txt). The 160 sine pairs and enclosure kernel come from [009](../phase-009-information-disturbance/checks/plane.py). Use the direct-coordinate convention before conjugate reflection. Reflect both rotated columns to reproduce the cheaper 005 control. This conjugates the qubit effect matrices. Accordingly change the sign of each inverse y coordinate when programming the reflected physical decoder. The radius and optimal raw sign accuracy are unchanged. Both controls fit 112 GHz, with reflected command RMS below 1.993 by [005 pricing](../phase-005-detector-response/experiments/price.txt). Counter rotations are constant unitary changes of the two couplings and leave the joint pole price unchanged.

| C setting | Raw sign success | Full-law visibility |
|---|---:|---:|
| Original | 0.66762300186 | 0.00428592067 |
| Reserve | 0.66719745916 | 0.00806530670 |
| Previous Fisher edge | 0.66680153702 | 0.00952116223 |
| Rim | 0.66680153702 | 0.00952837246 |
| Normal | 0.56800587023 | 0.04293799739 |

The unrestricted normal achieves a radius in $(0.0429379973872869203,0.0429379973872869204)$. The fixed vectors have lengths about 23.2894, 3.5090 and 5.4728 for 11, 00 and each single respectively. A first off-cap diagnostic omitted the fixed single-sum branch and would have reported 0.54596 at Normal. The corrected value uses all words. This error did not enter the cap, where the variable branch dominates.

Use $p_0$ in $[0.66680153702458453,0.66680153702458455]$, the mean of the [two G7 successes](../phase-004-global-modes/experiments/certificate.txt). The cap cosine is about 0.993852234493. Outward support bounds at the reported upper k are both negative, with $k<0.009772016737857$. The exact rational direction normalized from $(63746879334,-1105309877585,9938522345395)$ yields a raw score above 0.66680153702458667. The computed sharp **plane** visibility with this floor satisfies
$$
 0.00952837245926367 < V_{C,p_0} < 0.00952837245927093 .
$$
The root search proposed the upper k. The two final inequalities certify it independently. The first trial applying the inverse residual tolerance directly to the interval rim failed due to dependency width. The inward rational orientation above passes with residual upper bounds below $10^{-18}$. Its tiny sign margin is unsuitable for certifying hardware retention. Reserve gives a less fragile tradeoff. The [control test](ELECTRON-TEST.md) uses a different pulse pair with no sign constraint.

For an axis n away from the south pole use the first gate-basis column $(\sqrt{(1+n_z)/2},(n_x+i n_y)/\sqrt{2(1+n_z)})^t$ and the conjugate orthogonal complement. At the south pole exchange the two original columns. This fixes a reproducible phase convention. The [direct control](INDEPENDENT.md) uses time-domain rather than spectral integration.
