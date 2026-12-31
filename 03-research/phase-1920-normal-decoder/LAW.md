# Fixed-reference decoding without rotation symmetry
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PA1919A](../phase-1919-petz-allocation/LAW.md), [EC1828E](../phase-1828-entropy-curvature/CLASSICAL-RECOVERY.md). No finite-dimensional, tracial, rotation or spectral gap assumption on the observable algebra. The record is classical and fixed throughout.

## ND1920A · PROVED · Normal primal attainment
Let s be faithful normal on M. Measure a POVM E in a unital von Neumann subalgebra N, on any measurable outcome space, with probability p=sE. For a nonempty family of normal target states ρ on M let f_ρ=d(ρE)/dp. These densities exist by faithfulness. A decoder is a normal unital positive map D from M to L∞(p) in Heisenberg form, subject to ∫D(X)dp=s(X). Positivity implies complete positivity here by testing positive matrices on a countable dense set of scalar vectors at each matrix size. Write

    R(D)=sup_ρ ‖ρ−∫ f_ρ D dp‖,     R*=min_D R(D).

Physical worst trace distance is R/2. In particular the Petz map P is feasible, defined by ∫_B P(X)dp=j_s(E(B))(X) as in PA1919A.

First allow all unital positive maps without normality. Their set K is compact convex for pointwise weak-star convergence by closedness of the linear, unit and positivity constraints in the product of weak-star compact balls. The reference constraint cuts out a closed nonempty subset (constant s is feasible). Every map there is normal. For an increasing bounded net of positive X_i with supremum X the difference D(X)−sup D(X_i) is positive with integral zero by normality of s and integration. Faithfulness of integration gives equality. The objective is lower semicontinuous since it is a supremum of continuous evaluations against the L¹ densities. Hence a normal minimizer exists.

## ND1920B · PROVED · Exact test for Petz optimality
Take any finite list of states ρ_i from the family, probabilities w_i, self-adjoint contractions H_i in M and one arbitrary bounded self-adjoint A in M. Put B(y)=Σ w_i f_i(y)H_i, with f_i=f_{ρ_i}. Then

    R* = sup [Σ w_i ρ_i(H_i) − s(A) − ∫ top(B(y)−A) dp(y)],

where top is the upper spectral endpoint. The supremum ranges over all these choices. In particular P is minimax exactly when there are such lists and multipliers with both nonnegative slacks tending to zero:

    R(P) − Σ w_i [ρ_i(H_i)−∫ f_i P(H_i) dp],
    ∫ top(B−A) dp − Σ w_i ∫ f_i P(H_i) dp + s(A).

No attainment by the multipliers is required. This uses only state tests, the known posterior and spectra, with no competing decoder in the criterion.

For proof, for D in K take the weighted test reward Σ w_i [ρ_i(H_i)−∫ f_i D(H_i)dp] plus ∫D(A)dp−s(A). Its supremum is infinite if the reference fails by scaling A, and otherwise equals R(D). The infimum over K and supremum over tests commute. Indeed below the primal value the strict superlevel sets cover K. Choose a finite subcover. The compact convex image of the resulting reward vector avoids the closed lower orthant at that level. Strict separation gives nonnegative weights summing to one whose average beats the level uniformly. Combine the tests and multipliers by these weights.

For fixed tests the supremum over K of Σ w_i ∫ f_i D(H_i)dp−∫D(A)dp equals the integrated top. For simple densities on a common finite partition this follows by order for the upper bound and by choosing a normal state near each cell's spectral top for the reverse bound. L¹ approximation extends the result by contractivity and the norm Lipschitz bound for top. This proves the dual. The two displayed slacks sum to R(P) minus the corresponding dual value, proving necessity and sufficiency.

## ND1920C · PROVED · An explicit criterion under a uniform noise floor
Consider an affine ball ρ_θ=s+Σ θ_i ℓ_i of normal states for real ‖θ‖₂≤1 in finite parameter dimension d, with score vector v=d(ℓ E)/dp. Then ‖v‖₂≤1 almost everywhere by positivity in a countable dense set of directions. Let G=∫ vvᵀdp be the center Fisher matrix, Q the orthogonal projection onto its range and G⁺ its inverse there, zero elsewhere. Suppose

    E(B) ≥ γ p(B) I     for every measurable B,    0<γ≤1.

This means a uniform signal-independent component relative to the actual center law. It gives P(X)≥γ s(X) for positive X by the standard-form formula. Put L_i=ℓ_i−∫ v_i P dp and write Lθ=Σ θ_i L_i. Then

    R(P)=‖L‖,     P is minimax iff ‖L‖=‖ℓ(I−Q)‖,

using Euclidean-to-predual operator norms. The right side is the unavoidable error on invisible directions. Indeed any feasible decoder returns s on ker G. If G=0 the equality is automatic. Otherwise choose

    t=min(1, γ/(2‖G⁺‖)),     D_t(X)=P(X)+t Σ (G⁺v)_i L_i(X).

For X positive, ‖(L_i(X))_i‖₂≤2s(X) by positivity of both the input and the recovered unit balls around s. Thus D_t is positive. It is normal and unital since the L_i are normal and centered, and preserves s since ∫v dp=0. Its residual is L(I−tQ) because ∫G⁺v vᵀ dp=Q. Consequently

    R(D_t) ≤ (1−t)R(P)+t ‖ℓ(I−Q)‖.

This proves strict improvement whenever the invisible lower bound is slack. If G is invertible and nonzero, R(P)>0: for a nonzero tangent the signed output total variation norm is at most (1−γ) times the tangent norm by subtracting γ p I and normalizing the remaining POVM. Decoding contracts this norm. Thus full score rank with the stated floor excludes Petz optimality. No analogous inference follows from full rank alone.

## ND1920D · PROVED · Boundary checks
On a tracial qubit take density (I+c θ Z)/2 with c=1/2, effects (I±a Z)/2 and 0<a≤1. The reference is I/2. The Petz output has Bloch coefficient a²c while pure signed Z outputs give ac. These latter outputs preserve the center and are optimal by trace-norm contraction after measurement. The errors R are c(1−a²) and c(1−a). At a=1 the floor is absent and Petz is optimal despite full rank. For a<1 the floor γ=1−a works. Now add a second tangent cX/2 over the Euclidean disk. Its direction is invisible, with norm c. The Petz residual has orthogonal Bloch coefficients c(1−a²) and c, so R(P)=c and it is minimax even with the floor. This tests both directions of C. Constant spectator lifts and product slicing preserve these examples on type III factors.

[Exact arithmetic](checks/control.py) and [output](experiments/control.txt) check the explicit correction on rational qubit instances. Priority remains open.
