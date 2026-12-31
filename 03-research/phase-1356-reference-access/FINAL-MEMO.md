# CLOSED · The price of reading the reference first

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Two separate comparisons use the continuous [DR1355](../phase-1355-direct-reconstruction/FINAL-MEMO.md) covariance family. The first charges pilots under unknown drift. The second compares measurement classes at the same known operating point with identical input states and no calibration asymmetry. Neither comparison presumes that the clock angle is reported.

## RA1356A · PROVED · Random interleaving with unknown exogenous drift

Use N=100000 slots, a uniformly random subset of m=66000 known c=1 pilots, and n=34000 unknown signals. Condition on any fixed exogenous response trajectory independent of this allocation. Require the DR1355A one-slot model, independent readouts conditional on trajectory and allocation, and its TV tolerance 10⁻⁵. The complex vector μ_i may change arbitrarily, with ‖μ_i‖≤3/32. Require only ‖μ̄‖≥r=0.055 for the full trajectory mean. This is a new design promise, not inferred from individual magnitudes. Independent common full rotations are still fresh per slot. A signal and a pilot at the same potential slot must have the same response coefficient.

Use the clipped records, pilot average V and signal average U from DR1355B. Write μ_P,μ_S for the two subset means. Averaging the inner products of centered vectors over distinct draws without replacement gives minus the population mean square deviation divided by N−1 (the centered sum vanishes). Hence

E‖μ_P−μ_S‖² ≤ N/(N−1) (1/n+1/m)(3/32)² < 0.00064².

Set b=V/max(r²,‖V‖²) and report the clipped real projection of U on b. Conditional on allocation and pilot results, the projected signal variance is at most Q/(nr²) with Q from DR1355B. The projection inequality there applies to μ̄. Thus absolute conditional bias is at most

(‖V−μ_P‖ + ‖μ_P−μ̄‖ + ‖μ_S−μ̄‖ + β)/r,

where β bounds the one-slot mean error. The two middle norms sum to ‖μ_P−μ_S‖ because μ̄ is their convex combination. Since the root mean square of the first norm is bounded by √(P/m)+β using the pilot second moment P, the unconditional squared risk is at most

[Q/n + (0.0148 + 2β + 0.00064)²]/r² < 0.148.

The [certificate](checks/local.py) checks this with β=1.5(10⁻⁶+98·10⁻⁵), P=57/4+2·49²·10⁻⁵ and Q=(57/8)(33/64)+2·49²·10⁻⁵. The split uses all 100000 launches, two input electrons per launch in the direct design. Conditioning also permits a random exogenous path satisfying the floor almost surely. It does not cover a device that responds to the current hidden label.

## RA1356B · PROVED · Exact coherent information at zero covariance

Now give both receivers the same known reference density σ on oscillator levels 0,2,4, diagonal I/3, independently rotated with the signal through a fresh common uniform angle per copy. A known relative jitter distribution may first be absorbed into σ by averaging its rotation. Assume ideal access before loss. Use level indices 0,1,2 for the reference. Write Z for the strictly upper nearest-neighbor part of σ, x=tr Z*Z. The signal has centered Gaussian covariance 3I+2cJ, J exchanging the coordinates. At c=0 write its density as ρ. By [CR1338A](../phase-1338-correlated-reference/FINAL-MEMO.md) its symmetric logarithmic derivative is L=2D/(9+1/4), D=(XP+PX)/2 on the dilation domain there. Its Fisher information without angle averaging is F=4/(9+1/4)=16/37.

With a=(X+iP)/√2 the annihilation operator, D=i((a*)²−a²)/2 on finite Hermite vectors. Write L=B+B* where B raises oscillator number by two. Under rotation B acquires exp(−2iθ). The reference Z acquires exp(2iθ). At zero the averaged density is Ω=ρ⊗I/3, and differentiating the twirl retains only the opposite-frequency terms. Since ρ commutes with rotation, the joint symmetric logarithmic derivative is

L_joint=3(B⊗Z+B*⊗Z*).

Indeed its Jordan product with Ω is exactly the averaged derivative. The operator is a direct sum of Hermitian matrices on fixed total excitation spaces of dimension at most three. Use the self-adjoint domain of vectors with square-summable images under those blocks. The identity holds blockwise and in trace class by the finite second moment below and the trace-norm differentiation of CR1338A. No unbounded product domain beyond the finite Hermite core is required.

Squaring and tracing kills the two same-direction terms. Both reference cross traces equal x/3 before multiplying by nine. Thus the joint optimum is **3xF**. The spectral measure of L_joint attains it because the outcome derivative is the eigenvalue times its probability. The Hilbert–Schmidt bound of CR1338A rules out improvement by other POVMs. For independent nonidentical known references σ_i the sum of these scores gives exact optimum 3F Σ x_i by centering and factorization. A common unknown angle across launches would change the input.

## RA1356C · PROVED · Sharp universal penalty for a classical reference record

Allow a single arbitrary collective POVM on all references, retaining only its classical outcome, then any collective measurement of all signals conditional on that outcome. This includes adaptive processing within each stage. The first-stage distribution is independent of c. For an outcome effect E normalize it to trace one and denote its site-i reduction by T_i. For a continuous POVM use its positive matrix density relative to the scalar trace measure. Averaging T_i over outcomes gives I/3 since the reference marginal is maximally mixed.

Tracing the joint score identity against the effect gives conditional signal score Σ_i (α_i B_i+conjugate(α_i) B_i*), with α_i=3 tr(T_i Z_i). At zero the conditional signal state remains the product of ρ, so the information is F Σ_i |α_i|². Each conditional score is a scaled rotation of the dilation score or zero. Its spectral measurement attains this conditional bound. Correlated posterior angles cannot contribute first-order cross terms because the other signal factors are rotation invariant at zero.

Write p_j for the three diagonal entries of T_i. By positivity and Cauchy–Schwarz,

|tr(T_i Z_i)|² ≤ x_i (|T_{10}|²+|T_{21}|²) ≤ x_i p₁(1−p₁).

The mean of p₁ is 1/3. Concavity gives E|α_i|²≤2x_i. Thus the entire reference-first class has information at most **2F Σ x_i**. For equal magnitudes of the two adjacent coherences this is attained: choose an orthonormal Fourier basis with equal component moduli and fixed row phases aligning the two edge products. The Fourier column phase difference is identical on both edges, giving equality at every outcome. This proves the factor 3/2 is sharp as a universal lower ratio when Σ x_i>0. It does not bound protocols keeping quantum memory from stage one or interleaving the two systems in both directions.

A finite readout suffices to retain nearly this separation. At zero ρ has oscillator probabilities (1−q)q^j with q=5/7: the coherent-state mixture has mean occupation 5/2, exponential intensity of that mean from its two isotropic Gaussian displacement coordinates and uniform phase. Integrating the Poisson weights exp(−s)s^j/j! gives the geometric law. Project the signal onto levels 0 through K, flag overflow and measure the compressed joint score on success. The compressed score satisfies the projected Jordan identity because the projection commutes with Ω. Overflow has zero derivative. Each retained link j to j+2 contributes in proportion to (j+1)(j+2)(q^j+q^(j+2)) by the ladder matrix elements and the two equal reference cross traces. Thus the retained fraction is

(1−q)³ Σ_{j=0}^{K−2} (j+1)(j+2) q^j / 2,

using the twice-differentiated geometric series. At K=30 the ratio to the unrestricted reference-first upper bound exceeds 1.496, including the overflow probability. This is a detector cutoff on the continuous input, not a finite-state source promise. The excitation-conserving block basis depends on the known coherences and is not yet a certified electronic circuit.

## RA1356D · NO-GO · Per-slot visibility alone

Choose an admissible reference with both adjacent entries nonzero, and independently flip their signs together by a private fair quarter turn in each slot, preserving the gap-four entry. Conditional norms are unchanged. After marginalizing the flips, the effective reference is invariant under a quarter turn. Hence c and −c have identical joint states by shifting the common angle, including pilots whose laws are unchanged. Any schedule-independent uniform risk guarantee over all such deterministic sign paths would also hold under this mixture. The endpoint average forces worst risk at least one. This refutes dropping all path restrictions even for collective receivers. It does not prove the mean floor necessary for every structured path class.

## OPEN

Derive a finite-risk coherent advantage against the same reference-first class with both parties charged for learning the unknown response. The local Fisher ratio does not imply this comparison, and the finite risk bound concerns a different calibrated receiver. Audit priority and physical control costs before any publication.
