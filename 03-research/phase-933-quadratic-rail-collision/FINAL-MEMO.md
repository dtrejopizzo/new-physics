# CLOSED · A local semibounded preparation and the price of blind marginals

## Record check

[932](../phase-932-correlated-monitor-contrast/) projects a linear dispersion, losing strict spatial locality. Compare [542](../phase-542-flight-command/) on dispersive rails. Here locality means kinetic differential operators and finite-range multiplication in the two coordinates. [Search](bibliography/), [rational bounds](checks/gap.py), [receipt](experiments/gap.txt). Parameters selected analytically. No priority or laboratory claim.

## QRCX1 · PROVED · The unrestricted advantage disappears

Use the 932 independent single pilot, uniform phases, cosine score and one electron in each monitor group. Only the rail reduction is accessible, with no preparation labels or extra purification. For a pure monitor with sector probabilities p₀,p₁,p₂ the norm of the first harmonic is √p₁(√p₀+√p₂)≤√(2p₁(1−p₁))≤1/√2 by orthogonality of the two adjacent blocks. Convexity extends this to all mixtures. The product |+⟩|+⟩ attains equality. Thus without local blindness there is **no optimal-score advantage** over separable tags. This product supplies local phase information unavailable in the matched comparison.

Let a,b be the complex local means of X+iY and u,w the two transverse-Z contrasts of 932. The two harmonic blocks have norms ||(a,b)±(u,w)||₂/4, by summing and differencing conditional coherences (conjugation and coordinate permutation do not affect the norms). By the parallelogram identity and the product-vector bound |u|+|w|≤1 for all separable states,

    S_sep ≤ √η √(1+|a|²+|b|²)/4.

This holds for any joint readout on the stated pilot and rails. For the *fixed* G-optimal receiver of 932 the score on an arbitrary input is instead

    S_G = √η (⟨XZ⟩+⟨ZX⟩)/(4√2).

Indeed its polar map pairs the symmetric one-excitation vector with 00 and pairs 11 with minus that symmetric vector. Contracting the two rows cancels both local means. Thus this fixed receiver alone has separable ceiling √η/(4√2), even without local blindness. Distinguish a witness for a fixed receiver from a comparison against all receivers.

## QRCX2 · PROVED · Explicit finite carrier without a spectral projection

Use dimensionless length ℓ and time ℓ/v, energy ℏv/ℓ with physical effective mass m and K=mvℓ/ℏ. Take K=1000, hbar one in scaled coordinates. The two opposite-moving rail groups have one electron each, hence ordered antisymmetric Fock embedding is isometric to the tensor model. On L²(R²) with four rail labels use

    H=(p_x²+p_y²)/(2K)+W(x−y)|11⟩⟨11|,
    W(z)=π(1+cos(πz)) for |z|≤1, zero outside.

The kinetic multiplier on H²(R²) is nonnegative self-adjoint. The bounded nonnegative interaction preserves that domain and self-adjointness. It only acts at separation ≤1. Prepare |++⟩ times exp(iK(x−y)) f(x+2)f(y−2), where f(z)=2 cos²(πz/2)/√3 on |z|≤1, zero elsewhere. The value and first derivative vanish at the edges, hence f belongs to H²; direct integration gives norms 1, π/√3 and π²/√3 for f and its first two derivatives. The mean initial energy is K+π²/(3K), with zero initial interaction. This is a finite mean, not hard momentum support.

Remove the carrier unitarily and the constant energy K. The resulting generator is p_x−p_y+W|11⟩⟨11| plus the residual kinetic term (p_x²+p_y²)/(2K). The comparison solution omitting the residual translates by (t,−t) and multiplies branch 11 by exp(−iΦ), where Φ(t,z)=½∫_(z−2t)^z W(s)ds. At t=4 all initial differences in [−6,−2] have crossed the support, so Φ=π and the target is a translated envelope times G.

At every intermediate time |Φ_z|≤π and |Φ_zz|≤π² by the endpoint formula. Thus each pure second coordinate derivative of the comparison solution has norm ≤π²(2+√3)<38 by the product rule, also for the full normalized spinor. The comparison path is in H² and differentiable in L². Differentiating its propagation back under the exact unitary and integrating gives vector error ≤4·38/K=0.152. A bounded self-adjoint rail perturbation with integrated operator norm ≤0.01 adds at most 0.01 by the same unitary comparison (assume norm-continuous perturbation preserving the rail groups). No unbounded momentum expansion was used.

Since XZ and ZX have eigenvalue +1 on the target, each negative eigenspace has actual probability ≤0.162² by projecting the vector error. Apply the independent forgotten stabilizer twirl of 932 after the interaction. It preserves the two expectations and makes each local rail density I/2. Hence

    S_G ≥ √η (1−2·0.162²)/(2√2).

This exceeds the matched separable optimum for every η>0. The interaction is local and semibounded simultaneously. Instantaneous rail controls after propagation, common phase, ideal orbital-insensitive readout and absence of other particles are assumptions. The experiment uses rail observables, not reconstruction of the full spatial wavefunction.

## QRCX3 · PROVED · Conditional 100000-preparation comparison

Use independent identical preparations with the same rail reduction on all trials, no leaked labels. Uniform independent target and common phases are secret from the receiver until scoring. Use 5000 preparations for each of XI,YI,IX,IY before phase imprinting and 80000 for the fixed angle test. Require all four empirical local means in [−0.08,0.08] and empirical score ≥0.285. The ideal mean of each test may be perturbed by at most 0.005 in absolute value with independent bounded outcomes in [−1,1]. Assume η≥0.9 for completeness only. For the prepared alternative ideal local means vanish and the ideal angle mean exceeds 0.31 by QRCX2.

For any separable preparation, if a true transverse component exceeds 0.16 in magnitude, passing that check requires deviation ≥0.075. Otherwise the separable score for any receiver is at most √(1+4·0.16²)/4<0.263 even at η=1. Therefore a false pass has probability at most

    max(exp(−5000·0.075²/2), exp(−80000·0.017²/2)) < 0.00001.

For the alternative the false rejection probability is ≤8 exp(−5000·0.075²/2)+exp(−80000·0.020²/2)<0.000007 by [932 CMGX5](../phase-932-correlated-monitor-contrast/FINAL-MEMO.md). The first case of the false pass uses a single offending signed component fixed by the true state. These are prospective error bounds, not observed frequencies. The 100000 preparations include the four local checks but not independent certification of the hardware bias, fixed-charge sector or source independence. No claim of a complete Grand Goal IV protocol follows.

Next test whether a physically restricted count receiver can realize the G polar measurement when unresolved longitudinal orbitals are present. The unconstrained product control must remain in all comparisons.
