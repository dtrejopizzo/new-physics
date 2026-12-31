# CLOSED · Conditioning a quantum score on a classical past
## Record check
[Screen](bibliography/). Reopen [1781](../phase-1781-phase-pooling/FINAL-MEMO.md) for conditional hybrid decisions. The normality test, register damping and rational witness were added during analysis. Priority OPEN.

## HS1782A · PROVED · Operator score
Use a correctly labeled center in the [1779 A](../phase-1779-coherent-calibration/FINAL-MEMO.md) sector task with c>0, success amplitude √p z on the center, z=exp(iθ), bypass amplitude one on both neighbors. Normalize the gain (reduction relative to 2n+1) by c². Given classical history h, the current finite program state before science is σ_θ, with posterior moments
    S=E[σ_θ | h],   T=E[z σ_θ | h],   L=R/c.
Here R bounds the modulus of the final report. Optimize only readout, keeping program preparation fixed. On the support of S the exact conditional normalized gain is
    max_{‖Y‖≤L} F(Y),   F(Y)=2√p Re Tr(Y T) − p Tr(Y S Y*).
Indeed the science failure has no cross term. In the sector formula of [1777 A](../phase-1777-path-visibility/FINAL-MEMO.md) the successful center density is pS and both center-to-leg blocks after sector rephasing are √p T. Equivalently purify the posterior mixture with a common inaccessible label. Scaling the second moment by c² gives gain 2√p ‖√M T‖₁−p Tr(SM), 0≤M≤L²I. Writing Y=U√M and optimizing the unitary by singular value decomposition gives the formula. Any specified Y is attainable using the same three Fourier blocks with identical leg unitaries implementing U, even if not optimal. All moments vanish outside supp S by positivity of the component states.

The unique optimum on the support is the weighted projection of B=T* S⁻¹/√p onto the norm ball: the gain equals Tr(T* S⁻¹ T) minus p times the minimum squared Hilbert–Schmidt norm of (Y−B)√S. This also defines a conditional policy for arbitrary record-dependent preparations. It does not optimize how the past was acquired.

## HS1782B · PROVED · Two lossless-conversion tests
If the program is measured first by a POVM E and only the classical result survives, the subsequent optimal scalar reports use coefficients a with |a|≤L. This follows from A on a one-dimensional program at each posterior. The gain is F(Y) minus
    p Tr[S(∫|a|²dE−Y*Y)],    Y=∫a dE.
For finite L the maximum exists: push outcomes onto the compact coefficient disk, where positive operator measures of fixed identity mass are weakly compact entrywise in finite dimension and the objective uses continuous moments. The difference inside parentheses is positive by dilating E to an isometry V with normal multiplication Z by a. It equals V*Z*(I−VV*)ZV.

Thus early conversion is lossless exactly when the projected optimum is normal on supp S. Necessity follows because zero trace slack forces ZV=VY on that space. A finite-dimensional invariant subspace of a normal multiplication operator restricts to a normal operator: take an eigenvector, which is also an adjoint eigenvector by normality, then induct on its orthogonal complement. Sufficiency follows by measuring the spectral projections of Y. With no active cap this tests B itself. A normal operator commutes with its adjoint, so this tests simultaneous readability of the two score components, not commutation of the original quadratures.

Discarding h while retaining the same program on a common space is lossless exactly when one feasible Y maximizes F_h almost surely. Indeed the blind functional is the average of the conditional functionals, and a maximizing matrix exists by compactness. The nonnegative pointwise gaps must vanish almost surely. Conditional values are measurable by a countable dense set of matrices. When supports vary this means a common optimizer in the full space. With common full support it means the projected matrices agree. The two tests distinguish classical conversion from forgetting history.

## HS1782C · PROVED · Continuous-phase separation
Start at uniform phase. Use one earlier pilot and one current pilot of the same flagged channel, followed by one current science use. Between pilots use the independent circular increment of 1781 A with first moment ρ. Only a classical record crosses that interval. Set L=1. Compare Bayes gains.

For any first pilot converted to classical data the previous likelihood has degree one, so after rephasing the predictive density is 1+2a cos θ relative to uniform, 0≤a≤ρ/2. Any current pilot also converted early gives likelihood proportional to 1+2 Re(b z) with |b|≤1/2. Both facts follow from the degree expansion of 1780 A and positivity, allowing arbitrary ancillas. The posterior mean modulus is |a+conjugate(b)|/(1+2a Re b). Its square is ≤1/2 because half the squared denominator minus squared numerator equals 1/2−a²−|b|²+2a²(Re b)²≥0. Even uncapped subsequent classical readout therefore gains at most 1/2.

Ignoring the previous pilot entirely, any current coherent strategy gains at most (√5−1)/2. Grant p=1 and ideal memory, which simulate the actual channel by adding a known flag filter after each ideal phase query. In the one-step uniform tree of 1779 A, for fixed normalized radius r≤1 maximize 2r√(x(1−x))−r²(1−x) over center mass x. The top eigenvalue of the two-by-two form with diagonal −r²,0 and off-diagonal r solves λ²+r²λ=r². It increases to the stated bound.

Now use a balanced previous pilot and measure path X on success, returning a random sign on failure. The sign likelihood is (1±√p cos θ_previous)/2, so after a known π correction a=ρ√p/2. Put current amplitudes (1,t)/√(1+t²) on bypass, center. Discard current failures with zero report. For success keep the unnormalized qubit (1,t√p z)/√(1+t²) with off-diagonals damped by v. Use Y with first column (u,w) and second column zero, u²+w²=1. Apply A with subnormalized moments to include success probability. Since T_00=a/(1+t²), T_01=v t√p/(1+t²) and S_00=1/(1+t²), the gain is
    p (uρ+2vwt−1)/(1+t²).
The first term uses the saved sign and the second uses present coherence. This is a joint path-program measurement with all outcomes charged. A sign-conditioned encoder that consumes the history before readout is itself a hybrid strategy and is not ruled out.

## HS1782D · NUMERICAL · Decision
[Rational replay](experiments/local.txt) sets p=.99, ρ=.9, v=.98, t=8/5 and (u,w)=(7,24)/25. The normalized gain exceeds .629195 versus <.619 without history and ≤.5 with early conversion. This is one conditional terminal task, not a cumulative mixture advantage. At v=.96 this witness no longer clears the ideal blind bound. OPEN — optimize pilot acquisition and reuse with a causal horizon, and audit priority independently.
