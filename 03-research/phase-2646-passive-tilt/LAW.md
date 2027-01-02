# Passive access to the third orbital reverses a local comparison
## Record check
[Screen](bibliography/), [PT2644](../phase-2644-peak-tomography/LAW.md), [PE2645](../phase-2645-precision-ellipsoid/LAW.md). Reopen 2645-6 by changing which plane is read. Its fixed-plane theorem remains valid. Priority open.

## PM2646A · CONDITIONAL · Matched resources
At the center of the incident Paper 02 packet Bloch ball, capture exactly the orthonormal x,y,z of PT2644 with identical independent transmission 4/5. Compare the balanced ideal PE2645 schedule with passive mixing on these three modes. Both read two occupation bits per shot with a recorded choice of three bases/settings, independent copies and matched reference shifts. Allow lossless postcapture optics. Only the first design needs nonlinear control. This is local estimation, not binary decision accuracy.

Write F₀ for the original sector matrix and G₀=LᵀL for the original directional conditional information envelope in PE2645. The balanced active design has full matrix F_A=F₀+γ_A G₀ with γ_A<0.33661. The reference frame for comparing other designs stays fixed even when the actual charge-sector probabilities change.

## PM2646B · PROVED · Passive plane design rule
On any selected plane let F be its sector Fisher matrix, m its one-count probability, s its conditional Bloch vector and S the derivative of s in the original incident coordinates. Define

    G = m Sᵀ (I−ssᵀ)⁻¹ S.

Assume positive sector masses, ||s||<1 and G positive definite. The exact full passive region for this plane is F+R where R is positive semidefinite and tr(G⁻¹R)=1. Indeed, writing L'=√m (I−ssᵀ)^(−1/2) S, the matrix L'^(−ᵀ) R L'⁻¹ ranges over trace-one real positive matrices by PE2645B. Use its orthonormal eigendirections a with probabilities equal to their eigenvalues. For each, measure the passive imbalance along normalized (I−ssᵀ)^(−1/2)a. Thus three bases suffice.

A target H can be dominated in positive-semidefinite order if and only if the sum of positive eigenvalues of G^(−1/2)(H−F)G^(−1/2) is at most one. Necessity follows by tracing against its positive spectral projection. Sufficiency follows by taking the positive part and filling any remaining trace with a positive matrix. In particular the largest attainable minimum eigenvalue of G₀^(−1/2)(F+R−F₀)G₀^(−1/2) is the unique level where that positive trace equals one for H=F₀+γG₀. The trace increases strictly once positive because G₀ is positive definite, and runs continuously from zero to infinity. If H−F is positive at the root, then

    γ = [1−tr(G⁻¹(F₀−F))]/tr(G⁻¹G₀),    R=F₀−F+γG₀.

## PM2646C · PROVED · Construction
Use the z phase convention of PT2644. Apply two real rotations

    l=(x+0.4 z)/√1.16,   z'=(z−0.4 x)/√1.16,
    r=(y+0.2 z')/√1.04.

Use the plane l,r and the three bases of B. The rotations preserve orthogonality. D verifies the positive branch and hence attainment of F_P=F₀+γG₀. For every nonzero incident displacement u,

    uᵀ F_P u > 1.1598 uᵀ F_A u.

Indeed D checks positive definiteness after replacing γ_A by its upper bound. For locally efficient full-rank designs the inverse covariance bound thus decreases in all directions by inversion of positive matrices. This is an example of strict dominance, without a claim about optimality across planes.

## PM2646D · NUMERICAL · Interval test
[Replay](checks/), [results](experiments/control.txt). Recompute the six pure-input three-mode covariance compressions with PT2644 padding. For each new basis compress the pure covariance first, then evaluate determinant, singletons and complex off-diagonal coherence. Use half differences for derivatives and the antipodal mean for central values. For each sector with probability p and gradient d add ddᵀ/p. For conditional imbalance vector b, compute d_i=∂_i b−s ∂_i m and use

    G_ij = [d_i·d_j + (d_i·s)(d_j·s)/(1−s·s)]/m.

The selected γ lies between 0.52279510 and 0.52279580. All three leading minors of R are positive, determinant above 0.00000760. The full comparison F_P−1.1598(F₀+0.33661G₀) has all leading minors positive with determinant above 6.3·10⁻⁹. Rational interval comparisons use unrounded endpoints. The plane and ratio were chosen after inspecting trial bounds. Grid rows marked False fail the positive-residual shortcut only; they are not excluded by the general test in B.

## PM2646E · PROVED · Reference pricing
For the common unknown shift of PE2645E, balance each setting between signal and reference. The efficient full matrices per total trial become F_P/4 and F_A/4, so C survives unchanged as a ratio. This follows also by writing the signal and reference scores for shifts b+δ and b at δ=0. Subtract half the common score from the displacement score to obtain orthogonal residuals with opposite signs. The comparison is exact for randomized designs with known nominal derivatives. Consistent preliminary calibration at vanishing fractions gives only an asymptotic statement. This does not prove a finite-budget risk ratio.

## PM2646F · NO-GO · Attribution
The conjecture that the balanced PE2645 design beats every passive strategy with equal three-mode access is false. Releasing the passive plane changes sector information as well as its conditional ellipsoid. The old fixed-plane comparison cannot isolate an interaction advantage. Since a receiver with optional interactions can always turn them off, no conclusion that optimal active designs are inferior follows. The unresolved test optimizes both classes over the same input support.
