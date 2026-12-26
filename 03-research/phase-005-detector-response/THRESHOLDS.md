# An exact two-sided threshold construction

## Record check

12 December 2026. [Design](DESIGN.md), [screen](bibliography/), [routes](../../05-meta-and-planning/ROUTES-INDEX.md). The search for Sobolev, resolvent, cutoff, threshold and switching in the project and context found the unconstrained graph equation in [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), §§3–5 and Appendices A–B. [G4](../phase-004-global-modes/GLOBAL-BOUNDS.md) alone controls the unconstrained score. Here its stationary equation is used at an arbitrary high local maximum. No claim of priority for compactness, interpolation, variation or the use of nets.

## Definitions

Use [DR1–DR3](CAPTURE.md). Write $\mathcal G$ for all orthonormal two-frames in $H^1_0(0,1)$, $p(g)$ the optimal equal-prior success using their four outcomes. Let $p(L)$ also optimize the basis of the plane L. The prices $J=B,C$ are constant over this basis. For each target $a$ strictly between $p_s=(1+\eta d)/2$ and the unrestricted $p_*$ define
$$
 L_J(a)=\min\{J(g):g\in\mathcal G,\ p(g)\ge a\}.
$$
In particular $a_0=p_k$ and $a_1=(p_k+p_*)/2$ from [G7](../phase-004-global-modes/experiments/certificate.txt). Their sum and half use outward arithmetic. The two respective thresholds are approximately 0.66486886168053817 and 0.66680153702458454. Strict crossing is required for the first.

## DR5 · PROVED · Compactness and absence of high local score maxima

A bounded price implies bounded B. The frames are equicontinuous with modulus $\sqrt B\sqrt{|s-t|}$ and uniformly bounded. Pass to a uniformly and weakly $H^1$ convergent subsequence. Its limit remains orthonormal with zero traces. Probability is continuous because each covariance is a compression of a bounded contraction. B is weakly lower semicontinuous. For C the weights $D^{-1/2}$ converge uniformly and the cubic term converges, so weak lower semicontinuity follows from DR2 as well. Thus every nonempty price sublevel attains its maximum score. Smooth compactly supported pairs, orthonormalized, approximate every $L^2$ frame, giving finite prices above each target. Consequently each displayed minimum exists.

Suppose a high plane, $p(L)>p_s$, were a local score maximum in the $H^1$ topology. In the eigenbasis of the compressed difference divided by d write its eigenvalues as $t,-u$. The normalized variation is
$$
 (2p(L)-1)/(\eta d)=\max(t,u,t-j,u+j),\qquad
 j=\eta(t(K_m)_{22}-u(K_m)_{11}).
$$
This is the [decoder lemma](../phase-004-global-modes/GLOBAL-THEOREM.md). Both eigenvalues must be nonzero. One active branch, say $F=t-j=f>1$, must itself have a local maximum. For the other branch reflect and conjugate first, only for this unrestricted *local score* argument. This is a homeomorphism on $H^1_0$.

Use the unique graph $Y=[e,v]+X$ with $[e,v]^*X=0$. Columns of Y belong to $H^1_0$. Variations in $(H^1_0\cap S^\perp)^2$ are dense in $(S^\perp)^2$. Indeed first approximate there in the ambient $L^2$ by smooth columns, then cancel projection errors using two fixed smooth compactly supported functions with invertible signal projection. The threshold function $\Phi_f=\det(Y^*Y)(F-f)$ is differentiable in these $L^2$ graph coordinates, vanishes and has zero first variation. Hence [the G3 derivative](../phase-004-global-modes/GLOBAL-BOUNDS.md) applies with this f and the positive semidefinite $N=\nabla p_f(X^*X)$, irrespective of global optimality. In column notation, for $J_z=\mathrm{diag}(1,-1)$,
$$
 YD_0(0)-\eta AYJ_z\ \text{has columns in }S,\qquad
 D_0(\lambda)=\mathrm{diag}(f,f-1)+N-\eta\lambda J_z .
$$
This follows by projecting onto $S^\perp$ and using the G3 equation there. $D_0(0)$ is positive definite. Its determinant pencil has a positive zero q by the negative leading coefficient. For a nonzero null vector r at q,
$$
 \eta q(|r_1|^2-|r_2|^2)=r^*D_0(0)r>0,\qquad q\ge f/\eta>5/4 .
$$
The last inequality follows by dropping N and the second positive diagonal term. Multiplication by r now gives $\psi=YJ_z r\in H^1_0$ with $(q-A)\psi\in S$. Conjugate reflection exchanges e and v and preserves both A and S. Thus $\psi$ and its reflected conjugate have independent signal projections, by the unequal moduli of $r_1,r_2$. Their images under $q-A$ span S by invertibility. This would put $(q-A)^{-1}b_1$ in $H^1_0$, contradicting [EP3](ENDPOINT.md).

Every high plane therefore admits arbitrarily small $H^1$ perturbations strictly improving the optimized score. Equivalently a nonzero first variation of the active branch supplies a direction. Basis rotation after perturbation is free. The ideal global score is never attained at finite price.

## DR6 · PROVED · No high minimum-price trap

For B, stationarity subject only to the orthonormality constraint gives the Dirichlet equation $-g''=g\Lambda$ with a Hermitian multiplier. Constraint regularity follows by varying the frame by a constant Hermitian matrix. Diagonalize $\Lambda$. Each scalar Dirichlet eigenspace is one dimensional, spanned by a real sine. Such a plane cannot exceed $p_s$ by [EP4](ENDPOINT.md).

For C use b as the coordinate and impose $W(0)W(0)^*=\delta I$ as in DR1. This is a regular four-real-component constraint. In R coordinates it is the Gram constraint and the inverse is smooth in a neighborhood with $D>0$. Varying $W'=Wbb^*/2$ with terminal W fixed gives
$$
 \delta W(0)W(0)^{-1}=-\tfrac12\int_0^1 W\,\delta(bb^*)\,W^{-1}.
$$
At the constraint, the derivative of the endpoint Gram matrix is $\delta$ (the scalar loss complement) times this variation plus its adjoint, with the scalar multiplying both terms. Pair with a constant Hermitian multiplier and use the real trace pairing. After absorbing real constants and sign, stationarity gives the distributional equations
$$
 -b''=\tfrac12(K+K^*)b,\qquad K=W^{-1}\Lambda W,\qquad K'=[K,bb^*]/2,\qquad \Lambda=\Lambda^* .
$$
Indeed the endpoint variation depends on $\mathrm{Re\,tr}(K\,\delta(bb^*))$, which retains exactly the Hermitian part. Continuity upgrades b to $C^2$. At zero K is Hermitian since $W(0)$ is a scaled unitary. Choose a constant unitary basis diagonalizing $K(0)$, then rephase the coordinates so $b'(0)$ is real. Also $b(0)=0$. The real-polynomial ODE in b, its derivative and K is invariant under complex conjugation. Uniqueness makes b and K real in that basis throughout. W with terminal identity and hence R are real in the same basis. The resulting gate plane is invariant under ordinary conjugation and again excluded by EP4. This also proves that a minimum-C plane, even if different from the minimum-B plane, cannot beat $p_s$.

## DR7 · PROVED · Strict versus weak crossing

A minimizing plane at a high weak target has optimized success exactly a. Otherwise continuity would make it a local minimum of the price without the score constraint, contradicting DR6. By DR5 higher scores occur at arbitrarily close prices. Hence
$$
 \inf_{p>a} J=L_J(a),\qquad
 \max_{J\le b}p\ >a\ \Longleftrightarrow\ b>L_J(a),\qquad
 \max_{J\le b}p\ \ge a\ \Longleftrightarrow\ b\ge L_J(a).
$$
Treat empty sets as failing the inequalities. Each $L_J$ is strictly increasing here since achieving a higher threshold at the same price contradicts equality at a minimizer. For the first target the infimum itself fails strict gain. For the second, equality works. At a finite budget a maximum over frames is attained. A plateau of high scores is excluded by DR5. This conclusion depends on EP3 and EP4 for this particular pair.

## DR8 · PROVED · Two computable sequences converging to each price

The following slow construction avoids assuming a convergence rate for threshold roots. It controls every admitted competitor and a continuous price with nonconstant derivative weights. A finite net used without the relaxation below would only give upper witnesses.

1. Fix a verified strict witness of price below H for the target, for instance H = 7000 for either price using the [pulse tests](PULSES.md) and DR3. Choose an integer $M\ge1$ greater than the resulting upper bound on $\sqrt B$ throughout $J\le H$ by DR3. Use $h=1/n$. Piecewise linearly interpolate each frame on the mesh, rounding the four real components at each interior node to the nearest multiple of $h^2$, keeping zero endpoints. Enumerate all such nodes in $[-M-1,M+1]$ per coordinate. Let z be the rounded interpolant. With Frobenius or Euclidean norms,
$$
 \|z-g\|_\infty\le e=M\sqrt h+2h^2,\qquad
 \|z'-\mathcal P_h g'\|_2\le r=4h ,
$$
where $\mathcal P_h$ averages on cells. These follow by Cauchy–Schwarz on each cell and differencing the rounding errors. In particular no derivative tail is discarded.

2. For $e<1/2$ let $q=z(z^*z)^{-1/2}$ with the integrated Gram. Discard singular nodal frames (exact rational test). The intended approximant has singular values before correction in $[1-e,1+e]$. Its uniform and derivative errors satisfy
$$
 \|q-g\|_\infty\le E=e+(M+e)e/(1-e),\qquad
 \|q'-\mathcal P_h g'\|_2\le R=r+(M+r)e/(1-e).
$$
Consequently $B(q)\le B(g)+D_B$ with $D_B=2MR+R^2$. A compressed covariance changes by at most $2\eta E$ in operator norm, by telescoping the isometries. The determinant changes by at most twice that operator bound by expanding columns of contractions. The four-word total variation changes by at most six times the covariance bound for one label (sum the four absolute errors and halve). Thus $|p(q)-p(g)|\le12\eta E$ including decoder optimization for this basis.

3. Let $U_g=\eta D_g^{-1}$ so $w_g=g U_g g^*$. Write $K=\eta/\delta$, $F=2\eta^2 E/\delta^2$, $Z=\eta^2 M^2 h/\delta^2$. Then $\|U_q-U_g\|_\infty\le F$ by the inverse identity and the operator norm of the two isometries restricted to any suffix. The oscillation of $U_g$ on a cell is at most Z. For constant positive weights at a cell endpoint, averaging the derivative can only reduce its weighted integral by Jensen. Using the oscillation twice and the preceding derivative bound gives
$$
 C(q)\le C(g)+D_C,\quad
 D_C=K D_B+(F+2Z)M^2+
 \tfrac34[K(M+E)^2]^2 [K(2M+E)E+FM^2].
$$
The last term bounds the change of the subtracted cube in DR2. All three errors $D_B,D_C,E$ tend to zero. No symmetry between time directions was used.

4. Evaluate cost and success and the target on each finite grid to absolute error $\le h$ (or use intervals of width h). The nodal products and D are piecewise polynomial, with inverse denominator bounded away from zero. Integral enclosures converge by uniform refinement on each piece. The antisymmetrized sea kernel in [the sine calculation](PULSES.md) is bounded for piecewise linear gates by their Lipschitz constants. Bound a shrinking diagonal strip by area and integrate the remainder by interval subdivision. The target is computable by [G4](../phase-004-global-modes/GLOBAL-BOUNDS.md), with G7 enough for the displayed operating comparisons.

5. Keep every frame whose upper success bound is at least the lower target bound minus $12\eta E$. The minimum lower price over them less $D_J$ is a lower bound. The minimum upper price over frames whose lower success exceeds the upper target bound, or the witness H, is an upper bound. Intersect successive brackets. Use outward bounds on constants, refining their excess to zero. A true minimizer is covered by steps 1–3. A sequence of lowest relaxed prices has bounded B and a compact subsequence by DR5. Its limiting score meets the target, and lower semicontinuity forbids any limit below the minimum. For upper convergence use DR5 to approach the minimum by a strictly successful frame of price below H. Its nodal approximations eventually pass the strict test. Hence both bounds converge and one can stop at any prescribed positive price width. The full grid was not enumerated. It is an exact characterization with a stopping test, separate from the practical numerical brackets.
