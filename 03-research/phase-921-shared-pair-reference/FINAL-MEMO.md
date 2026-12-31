# CLOSED · One quantum charge reference for source tomography

## Record check

[920](../phase-920-uncapped-parity-tomography/) assumes a calibrated phase. [914](../phase-914-recycled-tracking-memory/) studies a different energy ladder with drift and a persistent span constraint. Here the group is electric charge, the source has arbitrary parity-preserving correlations and there is one shared reference for N copies. [Search](bibliography/). Priority pending. [Shift control](checks/shift.py) and [receipt](experiments/shift.txt) test a rational amplitude vector and two-charge readout only.

## SPRX1 · PROVED · Resource comparison for an arbitrary reference

Keep the P source class, loss and aperture of 920, fixed M,a>0. Let R_N be minimax risk with arbitrary collective aperture POVMs and ideal phase. Supply one independent known reference state τ carrying nonnegative integer pair number J, allowing degeneracy. It is aligned with the convention defining the unknown density. No additional asymmetric resources. Let R_N(τ) use all POVMs invariant under simultaneous charge rotations of the N aperture copies and reference. In pair angle θ these are U_θ=exp(iθ n/2) on electron Fock space and V_θ=exp(iθ J) on the reference, n the number operator. Use the spectral domains of the respective number operators (square-summable number-weighted components). States commute with parity so conjugated states are 2π periodic. Let h(τ) be the minimax expected chord |exp(iθ)−exp(iθ̂)| for estimation on the single orbit V_θ τ V_θ* with unrestricted POVMs.

    max(R_N, b h(τ)/2) ≤ R_N(τ) ≤ R_N + (M/2) h(τ),

where b=√(p(1−p)), p=min(1/2,4M²/(5π²)). These constants are uniform in N and τ.

Indeed adjoining a known state cannot improve unrestricted risk. Restrict the source to rotations of √(1−p)|vac⟩+√p |s₁∧s₂⟩, using 919 sine modes. Its moment is 5π²p/4. Pairwise trace distances equal b times the chord. Project any estimate to the nearest orbit point (maximize overlap phase of its two-sector off-diagonal entry for the qubit case, or simply minimize trace distance on a fine finite angular net and pass to the limit). The triangle inequality costs at most twice the original loss plus vanishing mesh error. By invariance and covariance of vacuum aperture loss, rotating the source is statistically identical to oppositely rotating τ with the fixed unrotated aperture copies. Those known copies can be absorbed into a POVM on τ by taking their partial expectation. Thus even infinitely many copies cannot eliminate this reference cost.

Conversely twirl a near optimal reference angle POVM F to covariance by drawing a uniform shift, rotating the input and subtracting the shift from the estimate. This cannot increase worst risk. Take an ideal tomography POVM D with estimator as outcome, averaged over total parity without changing its statistics. The joint POVM

    ∫ U_t^(⊗N) D(·) U_t*^(⊗N) ⊗ F(dt)

is invariant by the common shift of both factors. The integral uses weak matrix elements, equivalently a controlled measurement following F before twirling, and is normalized and positive. On the input its law averages the ideal procedure on sources rotated by −t with a single common offset. There is no independent jitter per shot.

On the r-electron sector the moment operator is at least (π²/4) Σ_(j=1)^r j² ≥ r² by antisymmetry. Thus E n²≤M². In each parity block remove the scalar phase of its smallest charge. For charge r the residual phase differs from one by at most floor(r/2) times the chord by telescoping. The distance between pure states is bounded by the vector difference. Decompose the density within parity blocks and apply Cauchy–Schwarz. The resulting source distance is at most M/2 times the chord. Triangle inequality and infima give the claim. This is a comparison of risks, not a formula for R_N.

## SPRX2 · PROVED · Sharp initial mean charge order

Optimizing τ with Tr τJ≤B gives risk Θ_M(R_N+1/(B+1)). This prices pairs initially supplied above a fixed vacuum, not a signed deviation from a large unpriced reservoir.

For θ=1/(8(B+1)), a purification has overlap modulus at least 1−θB with its rotation by |1−exp(ijθ)|≤jθ. Thus orbit trace distance ≤√(2θB)≤1/2. Integrating the chord triangle inequality over the common mass of any two outcome laws gives h≥|1−exp(iθ)|/4≥θ/(2π). This defeats rare high-charge tails without a variance bound.

For the upper bound use D=floor(2B)+1 levels j=0,...,D−1, amplitudes c_j=√(2/(D+1)) sin(π(j+1)/(D+1)). Reflection gives mean (D−1)/2. The covariant angle POVM with vectors Σ_j exp(ijt)|j⟩ and measure dt/(2π) is normalized by Fourier orthogonality on this support. Its mean cosine is Σ c_j c_(j+1)=cos(π/(D+1)) by the sine recurrence with zero endpoints and normalization by the geometric sum. Hence mean chord ≤π/(D+1) by the second moment. In contrast an arbitrarily large superposition supported only on even pair numbers is invariant at π and has h≥1 by the two indistinguishable antipodes. Energy or spread alone is not sufficient for a given device.

## SPRX3 · PROVED · Sequential realization with expanding storage

For the upper construction of 920 choose d aperture test modes per copy (complete a smaller span if needed). Each ideal finite parity POVM can be refined into rank-one effects |v_y⟩⟨v_y| of definite parity e_y by spectral decomposition. On an input occupation basis x of charge r_x and pair register j use Kraus maps

    K_y |x,j⟩ = ⟨v_y|x⟩ |j+(r_x−e_y)/2⟩,

with zero output for mismatched parity. Send e_y electrons into a discarded flag. This conserves charge including the flag. Completeness follows because for fixed input parities the overlap of shifted registers depends only on the initial total charges and not y, and summing the effect entries gives the identity. Distinct parity inputs have disjoint outcomes. The map needs no negative levels. Neutral outcome labels can be copied to a classical record.

Along a transcript the register shift is the sum of the displayed increments. Tracing the final register weights two input strings x,x' by the overlap of the corresponding shifted initial vectors. For the real sine amplitudes this is Σ_j c_j c_(j+Δ) with zero extension and Δ the total charge difference divided by two. It is precisely the Fourier coefficient of |Σ c_j exp(ijt)|² dt/(2π). Thus the transcript realizes the common-offset average above even with adaptive settings. Only even local effects enter, so ordered fermionic tensor signs introduce no cross-copy phase. Capacity D+N floor(d/2) levels suffices, with one extra flag electron channel per trial. This is a charge-conserving instrument existence result. The general Kraus operations have not been synthesized using passive counters or finite-bandwidth superconducting couplers.

Together with 920 this gives consistency with diverging optimized initial pair budget and diverging chosen d up to order √(log N/log log N), using the stated expanding memory. The lower comparison holds even for collective instruments. Next separate the required persistent span from deterministic accumulation of captured charge. Neither a clock drift budget nor a laboratory energy conversion has been inferred.
