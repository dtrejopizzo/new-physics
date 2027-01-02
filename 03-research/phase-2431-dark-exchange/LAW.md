# A protected pair analyzer with independently fluctuating controls
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [SR2430F](../phase-2430-spectral-readout/LAW.md) by changing both the determinant basis and nominal interaction area. The full charge-selection calculation follows [FM2424C–E](../phase-2424-four-mode-threshold/LAW.md). The differential-hopping extension was added after finding the invariant space.

## DX2431A · CONDITIONAL · Access and units
Use SR2430A's capped continuum class, shell order, 0<s<1/2, matched pilots and ideal four-mode loading, phases and occupation readout. Allow one retimed interaction on the cross batch, with passive input and output rotations. On the four-mode Fock space take
    H(t)/ℏ = Σ_f j_f(t)(a_Lf† a_Rf + a_Rf† a_Lf) + u(t) Σ_i n_i↑ n_i↓ .
The two flavors are conserved labels. Rates are real integrable angular frequencies on a finite time interval, u≥0. They can have unrelated temporal profiles. Assume iid controls across trials, independent of source, visibility and settings, with matched pilot law. No access to the realized controls. Equal site repulsions and absence of uncontrolled site offsets are substantive assumptions. Finite matrices have full domain and the Dyson series converges in norm by the exponential bound on the integrated norm.

## DX2431B · PROVED · Invariant determinants
For each flavor use site orbitals ±=(L±R)/√2. In flavor creator order put A=|+↑,−↓⟩ and B=|−↑,+↓⟩. Load the first selected pair into A and the second into B, preserving the indicated creator order. These orbitals form a complete orthonormal basis. Read in that same basis. Within the one-of-each sector the hopping is diagonal on A,B with eigenvalues Δ=j_↑−j_↓ and −Δ. The double-occupation projector is (I+Z_site⊗Z_site)/2 in the site basis, since it keeps LL and RR. Site Z exchanges + and −. Consequently the code span reduces every instantaneous Hamiltonian, with matrix
    H_code/ℏ = (u/2)I + (u/2)X + Δ Z.
This also proves invariance of its orthogonal complement in the full Fock space. In particular a split input with one electron from each selected rail cannot produce either exact code event, even for noncommuting time profiles. Common hopping cancels identically. This is not cancellation of relative site energies.

## DX2431C · PROVED · Exact signed readout
Score exact A by +1, exact B by −1 and all other records by zero. Before interaction its pulled-back observable on the code is W*ZW where W is the code propagator. Its square on the entire input is exactly the code projector. For Δ=0 let α=∫u dt. Up to scalar phase W=exp(−iαX/2) and W*ZW=Z cos α+Y sin α. In the original four selected modes, |A⟩⟨B| is the pair transfer T of FM2424C. Randomize the phase of the two second-rail modes by exp(iφ N₂) with φ in {0,π/4,π/2,3π/4} uniformly. The factors exp(2iφ) are then the four fourth roots. A spacing of π/2 would alias opposite transfers. For signed record S the complex score i exp(−2iφ) S has expectation κ⟨T⟩ with κ=i E[(W*ZW)_AB], and second absolute moment Pr(A)+Pr(B) before interaction. This follows by averaging the two diagonal terms and the reverse transfer to zero. Spectator modes are traced out, and no trials are discarded.

For common hopping κ=E sin α. At nominal α=π/2 with relative error bounded by 1/20, κ≥cos(π/40)>0.996 for any distribution. This uses half the nominal repulsion area of SR2430, not the same duration unless the interaction strength changes. At the previous area π a symmetric additive error has κ=0. For |α−α₀|≤ε<π/2 the largest guaranteed positive contrast over nominal areas is cos ε: the smaller of the two endpoint sines is at most their average sin α₀ cos ε, attained throughout the interval as a lower bound at α₀=π/2.

## DX2431D · PROVED · Differential hopping and calibration
For arbitrary Δ, Duhamel's integral formula between two unitary evolutions gives ‖W−W₀‖≤∫|Δ|dt, where W₀ uses the same u and zero Δ. Hence |κ−E sin α|≤2 E∫|Δ|dt by expanding the observable difference. The preceding area bound and E∫|Δ|dt≤1/10 give |κ|>0.79. This is a sufficient dimensionless tolerance, not a measured device specification. For constant controls at duration t, write a=u/2, d=Δ, ω=√(a²+d²). Direct exponentiation gives
    κ=(a/ω)sin(2ωt)+i(ad/ω²)(1−cos(2ωt))
for deterministic controls, with continuous value zero when ω=0. Thus a complex pilot phase can be needed. A vanishing mean differential amplitude alone does not enforce a positive contrast: take ±d equally and ωt=π at fixed at=π/4. Each evolution is scalar on the code.

## DX2431E · PROVED · Full reconstruction rate
For the random star and clique probes of FM2424D the projected DL-weighted score has second absolute moment ≤3L+36D by C and that phase's same-rail fourth moment proof. This removes the split noise exactly, without a small-leakage approximation. For common hopping use only the phase of the cross mean, since κ is positive. For differential hopping split M matched pilots as in JX2428E: estimate visibility γ≥b on one batch and κγ by four times the mean score on the other trusted pair-pilot batch. The latter squared error is at most 16/floor(M/2). Rotating by the negative estimated phase adds O(1/(Mb²)) squared chord risk by |κ|>0.79. Implement SR2430D's modulus and phase reconstruction with the corrected phase. Its projected phase contribution is O(√(D/N)/b+1/(Mb²)), including vanishing components by weighting by the smaller squared modulus. Other batches remain passive. Thus the squared orbit minimax order is
    min(1, N^(−s/(2s+1)) + (Nb²)^(−2s/(6s+1)) + 1/(Mb²)).
FM2424E's arbitrary retained-effect lower bound still holds. This is for a retimed single interaction and does not resolve optimality at mandatory area π. The strict rate comparison against passive counting in FM2424F persists. No independent channel for a calibration oracle or additional signal copies is assumed.

## DX2431F · NO-GO · Site imbalance
The term ε(t)(n_L↑ n_L↓−n_R↑ n_R↓) in angular units acts on A as (|LL⟩+|RR⟩)/2=(|++⟩+|−−⟩)/2 in flavor order. This is orthogonal to the code. For example with hopping zero, common area α and integrated imbalance ξ, the symmetric code vector (A+B)/√2=(LL−RR)/√2 leaks with probability sin² ξ, by the phases exp(−i(α±ξ)). Thus unequal site repulsions break this protection in general. This is an obstruction to the stated encoding, not to all possible encodings.

## DX2431G · NUMERICAL · Controls
[Exact checks](checks/control.py) apply the occupation-basis CAR generators to both code vectors, verify the phase filter and contrast margins. Full hardware and priority review remain open.
