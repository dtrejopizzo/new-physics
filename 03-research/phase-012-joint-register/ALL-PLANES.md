# Bounds over all admissible pulse pairs

## Record check

12 December 2026. [Protocol with amendments](DESIGN.md), [simulation radius](DECODER.md), [basis calculation](BASIS.md), [aperture compression](JOINT-TARGET.md), [price and compactness](../phase-005-detector-response/THRESHOLDS.md) and [simulation review](bibliography/SIMULATION-REVIEW.md). Phase 005 fixed a binary loss and 009 restricted its numerical optimization to a fixed plane. Here a rare word can control the whole joint law. A finite sine search alone cannot bound unmeasured modes.

## JR9 · PROVED · eliminate the occupied coherence

Use the SVD coordinates of JR6 and let
$$
 L=\operatorname{diag}(\sqrt{x},\sqrt{y}),\quad
 B=\begin{pmatrix}a&c\\c&b\end{pmatrix},\quad d=x-y>0,\quad x>y>0,\quad c>0 .
$$
These coordinates are for an upper bound with no orientation constraint. If any of the three strict conditions fails there is no positive visibility by JR6. The joint contraction gives
$$
 a,b\ge0,\quad x+a,y+b\le\eta,\quad
 c^2\le U=\min\{ab,(\eta-x-a)(\eta-y-b)\}.
$$
For the inverse vector producing word 00 put $p=0$, for word 11 put $p=1$. Both one-counter means equal p, so the extrapolated total mean is $2p$. The coincidence is p. Writing the signal coordinates as $(X_p,Y_p,Z_p)$ in the SVD basis and using the affine formulas of JR5 gives
$$
 2p=a+b+\tfrac12(x+y+dZ_p),\quad
 p=ab-c^2+\tfrac12[bx(1+Z_p)+ay(1-Z_p)]-c\sqrt{xy}\,X_p .
$$
These equations use only the fixed rows. Solving them gives
$$
 Z_p=\frac{4p-2a-2b-x-y}{d},\qquad
 X_p=-\frac{M_p+c^2}{c\sqrt{xy}},
$$
$$
 M_0=b^2+y(b-a)\frac{x+a+b}{d},\qquad
 M_1=(1-b)^2+y(a-b)\frac{2-x-a-b}{d}.
$$
Consequently $V^{-2}\ge Z_p^2+X_p^2$ for either p. Since $Z_1-Z_0=4/d$, a putative visibility $V\ge v>0$ needs $d\ge2v$. A positive lower bound $M_p\ge m>0$ gives
$$
 X_p^2\ge\frac{(m+h)^2}{h xy},\quad h=\min(m,U),
$$
by minimizing $m^2/t+2m+t$ over $0<t\le U$. For $m\le0$ use only the Z constraint. Allowing the two p values to choose different minimizing coherences relaxes the bound safely.

## JR10 · PROVED · restrictions from the infinite aperture

The two eigenvalues of $L^*L$ are bounded by those of $\eta J^*J$, since $GG^*\le I$. From [JT4](JOINT-TARGET.md) use $X_*=0.779$, $Y_*=0.118$ as upper bounds respectively. Indeed $0.97375 I-J^*J$ is positive definite by the two leading minors. Test $(1,20)^t/\sqrt{401}$ on the Gram for the smaller eigenvalue. Its cross term is negative, requiring the lower bound on the **absolute** off-diagonal entry when bounding the Rayleigh quotient from above.

Let $f_2$ be the weaker output mode in the SVD and let $\Pi$ project onto $\operatorname{ran}J$. Write $r=\|\Pi f_2\|^2$. The two-column Gram $G^*\Pi G=L(\eta J^*J)^{-1}L^*$ in output coordinates is bounded above by I and below by
$$
 Q=\operatorname{diag}(\sqrt x,\sqrt y)U_0
 \operatorname{diag}(1/X_*,1/Y_*)U_0^*
 \operatorname{diag}(\sqrt x,\sqrt y)
$$
where $U_0$ is the relative input unitary. Put $s=|(U_0)_{12}|^2$. Expanding $\det(I-Q)\ge0$ gives $(X_*-x)(Y_*-y)\ge (X_*-Y_*)d s$. Substituting the bound into $r\ge Q_{22}$ gives
$$
 1-r\le \frac{x(X_*-y)(Y_*-y)}{X_*Y_*d}=H .
$$
The [signal Gram of the sea](JOINT-TARGET.md) has maximum occupied fraction below 0.36 on that signal span. Thus
$$
 b/\eta=\|P_-f_2\|^2\le 0.36+0.28 H+0.96\sqrt H.
$$
For $r\ge0.36$ compare the unit vectors along $\Pi f_2$ and $P_-f_2$, using zero extensions. Their overlap has modulus at most 0.6. Resolving along the former and its orthogonal complement gives $\|P_- f_2\|\le0.6\sqrt r+0.8\sqrt{1-r}$, since the cosine expression increases up to overlap $\sqrt r$. Square and relax. For smaller r the asserted upper bound exceeds one. Zero projections give the result directly. This step uses an angle bound, with no assumption that the occupied projector preserves the signal span.

## JR11 · NUMERICAL · exclusion certificate

[Integer interval calculation](checks/outer.py) and [output](experiments/outer.txt). Every real quadruple $(x,y,a,b)$ is covered by closed boxes with integer endpoints scaled by $Q_0=10^8$. Bisection shares the midpoint. It never restricts the unknowns to lattice points. Box lower and upper endpoints are written in lower and upper case in the code. The signs and endpoint order are as follows.

1. Clip by the linear constraints and $d\ge2v$. Use $d_{\min}=\max(2v,x_{\min}-y_{\max})$ and $d_{\max}=x_{\max}-y_{\min}$. When the enabled angle test is used, upper bound $x/d$ by $1+y_{\max}/d_{\min}$ in H. Compare the residual to the square-root term by squaring only a positive residual. The factors 25, 9, 7 and 576 come from clearing the denominator in JR10.
2. The program's s and t bound the nonnegative absolute Z numerators from below using monotonicity and $4-4\eta+x+y\le 4-2a-2b-x-y$. Clip the negative cross term downward in $M_0$, use only the negative part of the cross term for $M_1$ and round divisions outward. Use the two upper products for U. After clearing denominators reject when the lower squared length exceeds $1/v^2$. A box lacking any possible $c>0$ cannot work. Limit or width exhaustion is reported as undecided.
3. The first relaxation excludes $v\ge0.13325$. An early 0.133 and 0.130 check stopped at small undecided boxes. An early implementation used $xy\ge v^2$ from the two single outcomes and the raw lower numerator for $Z_1$. The retained calculation removes that extra pruning condition and uses the positive numerator bound throughout. Turning on the independent JR10 angle test excludes $v\ge0.1325$ in 68,749 boxes. The attempt at 0.1320 is inconclusive. It gives no lower witness.
4. If a gate plane is invariant under pointwise complex conjugation it has an orthonormal real basis by taking real and imaginary parts and orthogonalizing. Each real gate has exactly half of its intensity below the edge. Hence $a+b=\eta$ in every basis. With this equality the simpler test excludes even $v\ge0.09$. Conjugation alone differs from reflection followed by conjugation.

These bounds cover every aperture two-frame, including with no derivative cutoff, in the specified loss and background model. The upper 0.1325 is an exclusion, not an attained optimum.

## JR12 · NUMERICAL · feasible lower certificate

The [screen](checks/search.py) used real coordinates on the odd sines and imaginary coordinates on the even sines in $\sqrt2\sin(n\pi(s+1/2))$. The signal overlaps and occupied compression are then real, so a full-rank plane has normal readout along the second Pauli axis. A coordinate trial on nine sines gave about 0.10790, followed by two simplex refinements to 0.11047 with derivative price 265.36. Those values were diagnostics. The retained 16-mode screen runs five deterministic starts, two simplex refinements and a smoothed maximum of squared inverse lengths with finite-difference inverse-Hessian updates. It repeats the last step with 32 modes. The [search log](experiments/search.txt) keeps the 16- and 32-mode inputs. The final witness uses integer coefficients, independent of floating optimization accuracy.

In [witness.py](checks/witness.py), divide SELECTED by $10^7$, multiply the even-indexed sines (one-based) by i, Gram–Schmidt in column order and read in the $+y,-y$ basis as in JR8. No final conjugate reflection here. These two modes are in $H^1_0$, with finite peaks. The program repeats the reviewed [DR9 kernel](../phase-005-detector-response/PULSES.md) and the fixed-point outward arithmetic of 009. [The receipt](experiments/witness.txt) gives
$$
 0.1155542728656272774<V_J<0.1155542728656272775,
 \qquad 0.6086388021046369131<p_J<0.6086388021046369132 .
$$
Here subscript J denotes the physical witness and differs from the restriction operator. Direct interval evaluations check all sixteen word values on the four inverse vectors. The sum of dimensionless derivative squares is below 784.584. Thus [DR3](../phase-005-detector-response/CAPTURE.md) gives $C\le4B_{\rm der}$ and command RMS below 1.963 at 112 GHz and 100 ps. This test uses the full-norm bound. The [independent calculations](INDEPENDENT.md) use a time-domain kernel.

## JR13 · PROVED · an exact converging characterization with a physical pole

Fix $T=100$ ps, the single pole at 112 GHz and the joint command ceiling 2 as in the [design](DESIGN.md). Let $\theta=1/(2\pi f_{\rm pole}T)$ and let the derivative price ceiling be $C_*=(4-2\log 5)/\theta^2$. The set of orthonormal zero-trace frames with $C\le C_*$ is compact in the uniform topology by [DR3–DR5](../phase-005-detector-response/THRESHOLDS.md). All four weights are strictly positive. The occupied projection is strictly positive on any two-dimensional aperture plane by Fourier analyticity of compactly supported gates. Coincidence is therefore positive, the singles are positive by loss, and the empty event has positive probability by $\eta<1$. This also applies to every fixed finite price sublevel.

The visibility functional is continuous on those sublevels. Normalize gradients by their positive central weights. The answer is
$$
 V=\min_{\|u\|=1}\max_i u^t d_i/w_i .
$$
Indeed the convex hull contains zero since the weighted sum is zero. The ball inclusion follows from all supporting half-spaces, with zero radius at rank loss. The expression is Lipschitz with respect to the maximum displacement of normalized vertices, even there. Consequently the optimum exists. At any maximizing plane the price can be made **strictly** feasible with arbitrarily little change of visibility. Otherwise a maximizer on the ceiling would be a local minimum of C on the frame manifold in $H^1$. [DR6](../phase-005-detector-response/THRESHOLDS.md) proves that every such stationary plane is ordinary-conjugation invariant. Its visibility would be less than 0.09 by JR11, contrary to JR12. This argument uses the independently bounded lower witness and has no analogue here for arbitrary additional active constraints.

The following two computations converge to the same maximum. They give an exact description even though the exhaustive nets have not been enumerated.

1. Use [DR8 steps 1–4](../phase-005-detector-response/THRESHOLDS.md) with the derivative norm ceiling of DR3 at $C_*$. On mesh h enumerate the rounded nodal frames with polar Gram correction. Its explicit $E_h,D_{C,h}\to0$ cover every true feasible frame by a candidate within $E_h$ in uniform norm and of price at most $C_*+D_{C,h}$. Evaluate price with absolute error at most h and retain relaxed candidates by comparing the lower enclosure to the upper relaxed ceiling. All surplus tolerances on constants can be taken below h.
2. Compute w and D by the centre and six axial probes. On a candidate each probability differs from the true nearby frame by at most $e_h=12\eta E_h$ by the DR8 covariance estimate. Use the same bound for each gradient component by differencing antipodal probabilities. For candidate centre weight w, the corresponding normalized vertex error is bounded by $(1+\sqrt3)e_h/(w-e_h)$ when $w>e_h$, by $|d|\le w$. Include numerical enclosures, using for example a lower endpoint for w. If positivity cannot yet be guaranteed use the trivial upper 1 for that frame. Evaluate candidate V by a finite unit-sphere h-net and the supporting expression, with error h from the net plus interval errors. Rationally gridded cube faces followed by normalization give such nets by refining the mesh below $h/4$. One may refine the vertex arithmetic at each fixed candidate to any precision since its weights are strictly positive.
3. Maximize the upper enclosures enlarged by the above error on relaxed candidates. This is an upper bound. The relaxed prices stay bounded. Compactness implies a uniform positive minimum of the four weights over that sublevel even without computing it. A subsequence of maximizing candidates has a feasible limit by lower semicontinuity. Thus the upper error vanishes and the upper values converge.
4. Maximize lower visibility enclosures over strictly price-certified candidates, retaining witness J as a floor. The previous strict approximation argument supplies a fixed strictly feasible near-optimal frame for any tolerance. Its DR8 approximants eventually pass the strict test. Take running best bounds on both sides.

Together these establish a computable maximum $V_*$ with
$$
 0.11555427286562727<V_*<0.1325 .
$$
The sign-constrained plane result in JR8 is separate. For arbitrary pulse planes with the extra weak sign floor the same **outer** sequence, additionally requiring the relaxed sign probability from DR8, converges to that constrained maximum by compactness and continuity. A lower bound is Rim. No two-sided convergence rate or sharp evaluated all-plane sign tradeoff is claimed.
