# CLOSED · Matched preparation controls for separated charge-phase performance

## Record check

[Design](DESIGN.md), [screen](bibliography/), [MS1277](../phase-1277-matched-reference-separation/FINAL-MEMO.md), [GP1276](../phase-1276-gaussian-phase-frontier/FINAL-MEMO.md). Use the same profiles, halfway reporting deadline and scaled phase excess 1/4. Price preparation before the unknown signal is used. Acquisition still permits unrestricted invariant storage. The control Hamiltonian below is a physical hypothesis about available interactions. All proofs are within that model.

## LP1278A · PROVED · A common number-conserving local pulse schedule

For a ladder of length W+1, use W cells with two fermionic rails per cell and one electron per cell. Let n_j count the upper rail, X_j^+=a†_{j,1}a_{j,0}, and X_j^- its adjoint. The relative charge is Σ n_j. Fix boundary values n_0=1,n_{W+1}=0. Use a conditional tunnel coupling

    H_j(t)/ℏ = g(t) n_{j−1}(1−n_{j+1}) [exp(iφ) X_j^+ + exp(−iφ) X_j^-].

This is a bounded self-adjoint operator on the entire finite cell Fock space. All factors on disjoint cells are even and commute. Total electron number per cell is conserved, but relative rail charge need not be conserved during preparation. The external drive supplies the phase standard and rail transfer during this stage. Remove it before sensing. This assumes genuine occupation-conditioned tunneling involving up to three cells, not just a tunable free-electron barrier.

Use the ordered cell basis with unary vectors |k⟩ having the first k upper rails occupied and remaining cells in lower rails. The bilinear flip acts with positive unit coefficient because the two signs from earlier occupied cells cancel. On the unary subspace the projectors permit only the transition between |j−1⟩ and |j⟩. This realizes the ladder representation exactly.

Start all cells down. For any positive normalized target amplitudes r_0,...,r_W let b_j²=Σ_{k≥j}r_k². At link j apply two pulses of area π/4 with phases μ_j+δ_j and μ_j−δ_j in that order. Acting on the lower basis vector of the link, their product gives the two components

    −i exp(iδ_j) sin δ_j,     −i exp(iμ_j) cos δ_j.

This follows by squaring the unit-axis Hamiltonian on the two-level sector and multiplying the two rotations. Set sin δ_j=r_{j−1}/b_{j−1} in the first quadrant. Choose the input phase γ_{j−1}=π/2−δ_j, initially an irrelevant global phase. Choose μ_j=γ_j−γ_{j−1}+π/2, with γ_W=0. The lower amplitude is then r_{j−1} and the remaining upper amplitude b_j exp(iγ_j). Earlier amplitudes are untouched. Induction proves exact synthesis. The auxiliary cells are the reference itself, with no leftover coherent bypass.

Use the same duration τ and envelope g(t)=π sin²(πt/τ)/(2τ) on each slot, zero outside. Both quadratures and their first derivatives vanish at each join. For the vector of real and imaginary tunnel controls the peak Euclidean amplitude is π/(2τ), the peak slew π²/(2τ²), and the integrated squared amplitude per pulse 3π²/(32τ). Integrated squared slew is π⁴/(8τ³), by integrating sin² over a period. Thus either input takes 2W pulses, time 2Wτ, identical integrated quadratic costs and identical root-mean-square angular frequency π/(√3 τ) by the derivative form of Parseval. Choose

    τ ≥ max{π/(2g_max), π/√(2s_max), π/(√3 Ω_rms)}

for prescribed positive amplitude, slew and RMS frequency caps. This is a moment of the control spectrum, not a strict spectral cutoff. Neither equality of the full spectra nor equality of energy dissipated in physical hardware is asserted.

## LP1278B · PROVED · Speed scaling under the same peak budget

At one active link the norm of i[H_j/ℏ,Σ n_j] is at most |g| by the two-state flip and commuting projectors. More generally the same argument gives a speed bound g_max for simultaneous links under a sum-of-absolute-amplitudes cap g_max. Both targets have mean W/2 by reflection symmetry. Starting at zero therefore requires time at least W/(2g_max). The common schedule is within a factor 4g_max τ at fixed caps. In MS1277, W=2(ceil(16√n)−1). Both construction and lower bound grow as √n, separately from sensing time. This comparison assumes the stated initial state and transfer budget.

## LP1278C · PROVED · Robust strict separation

Allow coherent preparation deviations within the unary ladder. Suppose the sum over pulses of integrated operator-norm deviations of H/ℏ from the design is at most e/√n, e=10^−5, for each reference. Integrating the difference in the interaction picture and telescoping the product bounds the vector error by e/√n after matching global phase. This holds for arbitrary deterministic deviations satisfying the sum bound. With only constant phase programming errors and exact envelopes, a sufficient per-pulse tolerance is

    |Δφ| ≤ 2e/(π W √n),

since |exp(iΔφ)−1|≤|Δφ|. Uniform nearest phase rounding thus suffices with ceil(π² W √n/(2e)) equally spaced settings. These are sufficient worst-case bounds. They allow a growing menu and do not model leakage, dephasing or calibration cost.

For any fixed measurement the square root of its expected chord risk changes by at most twice the vector error. Indeed write the square root as the norm of its dilated measurement vector weighted by chord distance, bounded by two. Taking suprema over phase or infima over receivers preserves this Lipschitz bound. Thus the square root of n times either risk or optimum changes by at most 2e. The nominal total optimal coefficient is below 42 eventually by MS1277A on A, matching on B and the unit signal coefficient. For a protocol within the relevant budgets the scaled square roots on both profiles in the nominal-versus-perturbed comparison are eventually below 7. Therefore the scaled excess changes by at most 56e<0.001, using the difference of squares twice. The comparison is with each reference's own collective optimum. The same argument works for protocols originally designed on the perturbed input when run on the nominal input.

Calibration label laws change by TV at most e/√n. For the same protocol the conditional calibration experiment given l is unchanged. Clip normalized reports to [−n^(1/8),n^(1/8)]. In either experiment the stopped target has uniformly bounded fourth moment: the reference coordinate is bounded by 16 and the stopped signal sum is half a fair sign walk divided by √n in the auxiliary representation of SP1272D. Its fourth moment is bounded by the final fourth moment by conditional Jensen and bounded stopping. Thus clipping adds at most o(1) loss, since it can only hurt when the target is outside and the increase there is at most the squared distance of the target to the interval. For a clipped report the conditional expected loss at each label is O(n^(1/4)) uniformly by the same moment bound. Hence calibration error transfers with o(1) change. Clipping the public report need not alter the subsequent decoder, which may keep its private record.

For A use the MS1277B sign decoder with tilt β=0.249, observation coefficient 0.749 and residual coefficient 0.251. Its nominal scaled excess 4β² plus 0.001 is below 1/4. The wrong-sign probability is still below 2^−70 since 4(0.749·23/4)²>70. With κ=1/12−1/(2π²) the perturbed achievable normalized error has limsup at most

    0.251² [κ/4+484(2^−70+10^−12)] < 0.00052.

For B every admissible perturbed protocol transfers to a nominal protocol with limsup scaled excess at most 0.251. Restricting to the central component of weight above 0.747 as in MS1277B gives effective tilt at most √(0.251/(4·0.747))<0.291. Hence its perturbed normalized error has liminf above 0.0057. The [exact margins](experiments/preparation.txt) certify more than elevenfold separation in mean squared error. Exact matching of baseline, variance and profile symmetry refers to the nominal pair. Perturbations preserve the separation, not exact equality of those summaries.

## OPEN

The three-cell conditional interaction, preparation standard and resolving the many phase settings need independent hardware justification. See the post-design compilation below. Quantify the cost of a finite preparation standard. No finite-shot device performance, novelty or experimental validation is inferred.

## LP1278D · PROVED · Exact nearest-neighbor compilation

Post-design extension. Even the three-cell Hamiltonian need not be native for nominal preparation. On the one-electron subspace put Z=1−2n, X equal to the phase-zero flip, Y the phase-π/2 flip and Xφ=cos(φ)X+sin(φ)Y. Expand the controlled axis as

    (Xφ − Z_left Xφ + Xφ Z_right − Z_left Xφ Z_right)/4.

All terms commute, so each pulse factors exactly into four signed rotations of area π/16. A term with neighbors in a subset S is implemented by conjugating a single central Xφ rotation by the product of controlled-Z gates on those incident edges. Indeed each such gate multiplies the central flip by neighbor Z on conjugation. Each controlled-Z is a density interaction exp(−iπ n_j n_neighbor), with no rail transfer. At endpoints replace missing Z values by their fixed signs, keeping all four rotations. Thus at most eight density pulses and four single-cell rotations per original pulse suffice. Signs use a π axis reversal. The schedule of link types and absolute areas is identical for A and B. Intermediate states need not remain unary but return exactly at each completed controlled rotation. Pure phase programming errors common to the four rotations of one original pulse implement exactly the corresponding perturbed axis and preserve the earlier tolerance result with ideal density gates. Independent arbitrary compilation faults can leak from the unary subspace and are outside that robustness statement.

For each elementary area a>0 use g_a(t)=2a sin²(πt/τ_a)/τ_a, with duration at least max{2a/g_max,√(2πa/s_max),π/(√3 Ω_rms)}. The same amplitude, slew and RMS constraints hold in normalized control units. Both preparation times remain O(W) and match between profiles. This is a construction under independent addressability, switched density couplings and coherent single-cell rail controls. It does not establish the accuracy of an actual device.
