# When does waiting for the question pay?

## Record check

13 December 2026. [Design and revisions](../03-research/phase-039-training-cost/DESIGN.md#coherence-after-capture), [search](../03-research/phase-039-training-cost/bibliography/), [routes through 039-297](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/), [GMS](SIGN-STORAGE.md), [DT1–5](../03-research/phase-024-delayed-axis/TEMPORAL.md). Reopen 039-296 by solving the dual and constructing the POVM. The purpose is a threshold against every early classical strategy on the **same** calibrated plane C. The alternative carries quantum information until the question. Independent fresh trials, no side path, equal axis and sign probabilities, per-mode efficiency .8 already included. No charge postselection.

## GMV1 · PROVED using DT4 intervals · Sharp early value

Retain DT1's direct coordinates. Reflect the gates and reverse the Y convention for the priced implementation. Write $X=\ell_X,Y=\ell_Y$ for the two Bloch vectors, $c=(c_X+c_Y)/2$ for the empty and double contribution. Their Gram is $\delta I+aa^t$. The one-electron half differences are $(u_i I+\ell_i\cdot\sigma)/2$. An arbitrary early POVM with classical processing reduces to four guesses. Its dual is the least g for which
$$
 g-d\ge\|z-v\|,\qquad (d,v)\in\{\pm(A,P),\pm(B,Q)\},
$$
where $(A,P)=((u_X+u_Y)/2,(X+Y)/2)$ represents ++ and $(B,Q)=((u_Y-u_X)/2,(Y-X)/2)$ represents −+. This follows by majorizing each signed payoff matrix as in DT5. Success equals $(1+c+g)/2$ at dual attainment.

Define $C_0=(\|Q\|^2-\|P\|^2+A^2-B^2)/2$. To saturate both P constraints and positive Q choose z in their plane with
$$
 z\cdot P=gA,\qquad z\cdot Q=gB+C_0,\qquad
 f(g)=g^2+A^2-\|P\|^2-\|z\|^2=0.
$$
Solve the two linear equations by Gram inversion. The [rational checks](../05-meta-and-planning/verify.py) give opposite signs of f at .19249351216 and .19249351217, $g>B>A>0$, $C_0<0$, and $z=rP+sQ$ with $r,s>0,\ r+s<1$ throughout this interval. Thus a root exists. The negative Q squared slack is $-4C_0>0$. The exploratory choice saturating both Q signs and positive P instead failed the omitted constraint (negative squared slack $4C_0$).

For the three active vectors $P,-P,Q$ take probabilities $\lambda=((1-s+r)/2,(1-s-r)/2,s)$ with barycenter z. For each active pair set $n_v=(v-z)/(g-d)$ and normalize weights $w_v\propto\lambda_v(g-d)$ to sum to one. The effects $w_v(I+n_v\cdot\sigma)$ are positive, sum to identity by the barycenter and annihilate their dual slacks. Use the best signs separately in each scalar sector. This attains the bound with no assumption about the number of classical labels. The optimum lies in
$$
 .62021215999 < P_{\rm early} < .62021216001 .
$$
This sharpens GMS6. The early projective count value .61895246 misses the optimum.

## GMV2 · PROVED using DT4 intervals · Optimal dephasing axis and crossing

Assume only phase damping during storage. A fixed lossless two-mode rotation selects a protected unit Bloch direction n before the wait. The one-particle Bloch map is $nn^t+v(I-nn^t)$ with calibrated visibility $0\le v\le1$. This is a mixture of identity and conjugation by $n\cdot\sigma$ with weights $(1\pm v)/2$. Known phase rotation can be undone. Particle number is preserved and the scalar sectors are unchanged. No early flag, error correction or auxiliary memory is allowed. After disclosure diagonalize the requested difference and count both occupations. Its trace norm follows from the two eigenvalues. Thus late success is $(1+c+L(v))/2$, with
$$
 L(v)=\max_n \tfrac12\sum_{i=X,Y}\max\{|u_i|,h_i\},\qquad
 h_i^2=v^2\|\ell_i\|^2+(1-v^2)(n\cdot\ell_i)^2 .
$$
Neither clipped branch can win. Its value is at most $(.069+.268)/2$, whereas $n\parallel X-Y$ gives at least $\|X-Y\|/2>.189$ at every v. Here DT4 gives both lengths below .268 and both offsets below .069. Dropping the clipping is therefore exact.

For $0<t<1$ let $M=XX^t/t+YY^t/(1-t)$. Then
$$
 L(v)=\tfrac12\min_t\sqrt{v^2\operatorname{tr}M+(1-v^2)\lambda_{\max}(M)} .
$$
Indeed $(h_X+h_Y)^2=\min_t(h_X^2/t+h_Y^2/(1-t))$ with endpoint infima if needed. Maximizing the quadratic first gives an upper bound. The minimum of that upper expression is interior by divergence. For $v<1$ the top eigenvalue is simple because $X\cdot Y=a_Xa_Y\ne0$ and X,Y are independent. Differentiating the unit eigenvector equation gives derivative $n^tM'n$ for the top eigenvalue. Stationarity therefore gives $h_X/t=h_Y/(1-t)$ for this very eigenvector, attaining the bound. At unit visibility choose any n. At zero visibility this reduces to the best common projective direction. The function is continuous by compactness and strictly increasing since at least one vector is transverse to any fixed axis.

The sharp crossover $L(v_*)=g$ satisfies
$$
 .16485533<v_*<.16485535 .
$$
At the lower endpoint use the upper formula with $t=.500890615$ and $\lambda_{\max}=(\operatorname{tr}M+\sqrt{(\|X\|^2/t-\|Y\|^2/(1-t))^2+4(X\cdot Y)^2/[t(1-t)]})/2$. At the upper endpoint use $n\parallel X-.99990228Y$ directly. These are post-inspection witnesses. An undamped fixed-point iteration oscillated and was discarded. A bad orientation matters. With n perpendicular to both vectors and $v=.5$, $L_n=.5(\|X\|+\|Y\|)/2<.134$ without clipping, which is valid since both half lengths exceed .069. This loses despite visibility above threshold. The optimum assumes orientation control.

## GMV3 · CONDITIONAL · Electronic timing comparison

For exponential coherence $v=\exp(-\tau/T_2)$ with independently measured $T_2$, the strict advantage requires $\tau/T_2<-\log v_*$ with critical ratio between 1.80268 and 1.80270. Neither the capture window nor the drive pole fixes this ratio in seconds. Rescaling $T_2$ leaves the capture model unchanged. With an illustrative **additional** 100 ps wait and $T_2=450$ ps, $v>.8$. Under pure dephasing a fixed $n\parallel X-.994155Y$ already gives success above .64519 at .8. The optimized value there is below .64520 by $t=.500865$. The same fixed direction retains the lower bound at larger visibility with adapted decoding.

For the [DT7](../03-research/phase-024-delayed-axis/TEMPORAL.md) 100 ps capture and 112 GHz pole, measure single-occupation interference contrast versus hold time, verify both transverse quadratures, population stability, scalar-sector counts, phase, switching latency and isolation. Calibrate the channel on independent preparations including a source-off control. Hold the axis request secret until the storage interval ends. Count switching and residual readout errors within .003 total absolute success discrepancy per arm, beyond the modeled damping. The assumed visibility floor must hold after calibration uncertainty. Preselect .6325 and 70,000 independent launches per arm plus calibration. Both margins exceed .009 after bias, giving one-sided error below $\exp(-140000\cdot .009^2)<.000013$ each. An early excess challenges the model or isolation. A late shortfall challenges the calibrated protocol. These are sufficient counts. Energy relaxation, drift, axis-dependent noise and the cost of rotations remain separate controls. No measured coherence time is claimed.

## GMV4 · PROVED · Spatial counterexample to a universal timing advantage

Return to [GMS2](SIGN-STORAGE.md) with external phase access. Compare before passive compression, granting a general early POVM. Let $e_i,o_i$ be the normalized sum and difference of the two signs on each axis. From the constant inter-axis overlap, the odd vectors are orthonormal and perpendicular to both even vectors. The even vectors need not be orthogonal. Each sign state is
$\alpha e_i\pm\beta o_i$ with $\alpha^2=(1+r^2)/2$, $\beta^2=(1-r^2)/2$ and $r=e^{-\pi}$.

On the four equiprobable sign pairs $(s_X,s_Y)$ take functions valued in the even span, with the uniform mean inner product. Send each $e_i$ to the constant function $e_i$ and each $o_i$ to $s_i e_i$. The zero first moments and zero cross moment preserve the entire Gram matrix, hence this is an isometry. Pull back the four coordinate projections and complete arbitrarily on the unused input complement. Report the coordinate pair before learning i. For either input sign the probability of the correct component is $(\alpha+\beta)^2/2$, saturating the separate optimum. With erasure this is exactly GMS2's two-mode value. The four effects are compatible by construction.

Thus the spatial one-mode loss cannot by itself witness the need to wait. This example exploits constant cross overlaps at a chosen finite step and grants a richer early apparatus than a single passive mode. It leaves the two-mode sufficiency theorem intact. Compare the known compatibility criterion in [DF](../03-research/phase-024-delayed-axis/FOCK.md). No claim about joint sharp canonical values follows.

## Reproduction

The GMV block of fault_and_budget in [verify.py](../05-meta-and-planning/verify.py) takes endpoints from [direct C](../03-research/phase-009-information-disturbance/experiments/plane.txt) columns dx and dy and [DT4](../03-research/phase-024-delayed-axis/experiments/temporal.txt) delta. It uses exact fractional interval arithmetic, integer square roots at 24 decimal places and positive exponential partial sums with geometric tail bounds. No random inputs. The analytic results are conditional on the underlying calibrated model. Priority remains open.

## GMV5 · PROVED · An overlap test for two pure sign pairs

Post-inspection extension of GMV4. Keep equal axis and sign probabilities and no restrictions on the early POVM. For nonidentical pure pairs let $x_j,y_k$ be the unit positive and negative eigenvectors of their respective density differences, with eigenvalues $\pm d_X,\pm d_Y$. The two vectors within each pair are orthogonal. Form the real matrix $R_{jk}=|\langle x_j,y_k\rangle|$, taking moduli **before** the operator norm. Then early and unrestricted late optima agree exactly when
$$
 \|R\|_{\rm op}\le1.
$$

For necessity dilate the joint decision effects by stacking their square roots in four orthogonal cells. Optimality for each binary decision forces the image of $x_j$ entirely into row j and that of $y_k$ into column k by the positive-part equality in GMS1. Write $a_{jk},b_{jk}$ for their respective cell norms. Then $R_{jk}\le a_{jk}b_{jk}$, squared row sums of a and squared column sums of b are one. For nonnegative unit vectors p,q, Cauchy bounds $\sum p_j q_k a_{jk}b_{jk}$ by one. Such vectors suffice by entrywise nonnegativity.

Conversely on each connected component of the positive bipartite support with at least one edge, take nonnegative unit leading singular vectors p,q with singular value $\sigma$. Taking absolute values in the variational formula supplies such maximizers and $Rq=\sigma p,R^tp=\sigma q$ on this component force strict positivity by connectedness. Put $a_{jk}^2=R_{jk}q_k/p_j$ and $b_{jk}^2=R_{jk}p_j/q_k$ on edges and zero elsewhere. The respective squared row and column sums equal $\sigma\le1$. In each cell place two collinear vectors of these norms with the original complex inner product. Add any missing squared norm in private orthogonal directions in the required row or column, including isolated vertices. All four vectors now have the input Gram matrix. The induced isometry and coordinate readout attain both optima. Only the input span matters.

For a nonoptimal decision let E be the sum of the four wrong row or column probabilities on these eigenvectors. Project each dilated vector onto its correct row or column. The new absolute cross matrix has norm at most one by the same argument. The entrywise changes are bounded by $\sqrt{\epsilon_j}+\sqrt{\epsilon'_k}$ by subtracting the two wrong components in sequence. Their Frobenius norm is at most $2\sqrt E$. The early deficit with independent erasure is thus at least
$$
 \frac{\eta\min(d_X,d_Y)}{16}(\|R\|_{\rm op}-1)_+^2 ,
$$
since the exact loss is $\eta(d_X\sum\epsilon_j+d_Y\sum\epsilon'_k)/4$.

## GMV6 · PROVED · Sharp change with Gaussian step

Let $z=h^2/2>0$ for the equal dimensionless translation and kick in GMS2. The eigenvectors are $(e_i\pm o_i)/\sqrt2$ since the density difference is off-diagonal in this basis, with $d_i=\sqrt{1-e^{-4z}}$. Completing the same square as GMS2 gives signed cross overlaps $e^{-z}e^{\pm iz}$ according to the product of signs. Thus the even-even overlap is $\cos z/\cosh z$, the odd-odd overlap is $i\sin z/\sinh z$ and mixed terms vanish. All four entries of R are identical, yielding
$$
 \|R\|_{\rm op}^2=\frac{\cos^2 z}{\cosh^2 z}+\frac{\sin^2 z}{\sinh^2 z}.
$$
On $(0,\pi/2)$ each positive ratio decreases strictly. For the second use $\tan z>z>\tanh z$ in its derivative. The sum tends to two at zero by the Taylor series and is below one at $\pi/2$. For larger z it is bounded above by $1/\sinh^2(\pi/2)<1$. Hence a unique threshold exists. The rational checks bracket it by
$$
 .75385932<z_*<.75385933,\qquad 1.22789194<h_*<1.22789196.
$$
For $0<h<h_*$ the unrestricted early classical decision loses strictly against two passive modes with ideal late decoding by GMV5 and GMS1. At and above the threshold an early four-answer POVM suffices. At zero both signs coincide. This separates early compatibility from the ability to retain the state. At $L=100$ nm the crossover corresponds to about 122.79 nm or $1.22789\hbar/(100\,{\rm nm})$ in the two alternatives. No assertion that this ideal POVM is easy to implement. Finite phase resources and confinement can change the input Gram matrix.

The verifier compares squared expressions using degree-20 Taylor polynomials for the circular and hyperbolic functions, bounding each remainder by $3/21!$ for these arguments below one.
