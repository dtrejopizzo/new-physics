# Reference transfer and the price of stationarity
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1837](../phase-1837-free-return/DRIFT.md), [1834](../phase-1834-weighted-stability/STABILITY.md). Change the scoring state, holding the physical generators fixed. This is not a statement about arbitrary fixed tangent functionals under a change of metric.

## RT1838A · PROVED · Loss as a reference-dependent residual
Let M be in standard form, s faithful normal, H_j fixed self-adjoint unitaries generating A, finitely many. For H use the normal tangent x ↦ s((Hx+xH)/2)−s(H)s(x), realized by normalized exponential tilting with exp(θH/2). For normal unital CP storage adjoint L:B→M, let δ_s be the sum of input minus stored symmetric logarithmic derivative (SLD) Fisher informations. Storage support is independent of faithful reference since sL(b*b)=0 iff L(b*b)=0. With V the Stinespring isometry and π the output representation,

    δ_s = Σ_j inf over bounded self-adjoint y in B of
          ||(π(y)V−VH_j)Ω_s||².

Indeed the stored score is the real Riesz representative of the stored tangent in the symmetric L² completion. Boundedness follows by Cauchy–Schwarz and Schwarz for L. Subtract the supremum of twice the tangent pairing minus the squared output norm from the centered input variance. Translating the output test by s(H) gives the displayed square. Its operator inside the expectation is L(y²)−L(y)H−HL(y)+H² ≥0 in M.

## RT1838B · PROVED · Qualitative transfer without a density floor
For any two fixed faithful normal states s,t and any sequence L_n, δ_s→0 iff δ_t→0. To see this, take near minimizers y_n for one H and set D_n=π_n(y_n)V_n−V_n H. Since D_n*D_n belongs to M, ||D_n b'Ω_s||≤||b'|| ||D_n Ω_s|| for every b' in the commutant. Thus convergence holds on the dense subspace M'Ω_s even though ||y_n|| may diverge.

For z=±i the resolvent difference

    (π_n(y_n)−z)⁻¹ V_n − V_n(H−z)⁻¹

on (H−z)b'Ω_s equals −(π_n(y_n)−z)⁻¹ D_n b'Ω_s. These inputs are dense because H−z is boundedly invertible. The difference has norm ≤2 so convergence holds on every fixed vector. Add both signs. The bounded self-adjoint replacement 2y_n/(1+y_n²) is a contraction, and the same function of H equals H. Evaluate at Ω_t and use A. Swap references for the converse.

For any bounded family of errors x with ||x||≤2, ||x||_s→0 implies ||x||_t→0 uniformly by approximating Ω_t by b'Ω_s. Thus the free, pointwise and projection qualitative criteria of 1837 transfer in both directions (take near optimizers, uniformly on their target sets). The return class must be independent of the state here. If a faithful normal centralizing reference t exists, the qualitative criterion is therefore tracial rigidity as in 1835. If the symmetries are not centered at t, the uncentered residual in A still gives each loss 1−||P(H)||₂² for tracial Markov storage P as used in the converse, and the upper proof below handles centering.

## RT1838C · PROVED · Quantitative comparison
If c t≤s≤C t with c>0, then c δ_t≤δ_s≤C δ_t by A, and the free RMS modulus satisfies f_s(u)≤√C f_t(u/c) with the analogous reverse bound. This also holds for the two pointwise criteria. Thus the free square-root threshold is the full gap of 1836 whenever t centralizes A.

For clarity, the centralizing upper bound does not require centered symmetries. Apply 1833F's column calculation to H−t(H)1, whose tangent is bounded between ±2t (rescale by two to apply the dominated calculation). Its returned correlation is at least the squared stored centered score norm. Adding the constant back uses stationarity and gives 1−Re t(HLR₀(H))≤d_H, the centered Fisher loss. Thus the dilation energy is ≤2δ_t and the proofs of 1834E and 1835C apply without a zero-mean restriction. The pinching and lazy converse calculations likewise subtract identical constant terms on both sides.

## RT1838D · PROVED · A necessary stationarity test
Store by inclusion A→M. All losses vanish by A. If stationary RMS tends uniformly to zero, there exist normal unital CP maps R_n:M→A preserving s and approaching identity on the A ball in s-RMS. A pointwise ultraweak cluster subnet exists by compactness of the bounded balls. Its limit is unital CP and preserves s. It fixes A by faithfulness and lower semicontinuity of the squared state norm (supremum of continuous affine minorants from testing against vectors aΩ_s). It is normal because s is faithful normal and detects the positive defect on every increasing bounded positive net. Schwarz equality on A gives bimodularity. Thus an s-preserving normal conditional expectation E:M→A is necessary.

Example. Take a qubit with density (1+rZ)/2, 0<r<1, and H=X. Then A is the X diagonal. An expectation kills Z because its two diagonal corners vanish, contradicting s(Z)=r. More explicitly a stationary decoder gives two conditional states with Bloch coordinates x_±,z_± and average z equal to r. Its RMS error on X is ≥1−(x_+−x_−)/2 ≥1−√(1−r²) by concavity. Equality on X is realized by the pure conditional states with x_±=±√(1−r²), z_±=r. This is also the ball optimum by unitality and the bound one on the X coefficient. Free recovery by pinching is exact for this storage. Tensoring M with a type III spectator in a faithful product state and using X⊗1 gives the same obstruction by restriction and product extension. This is distinct from [prior family recovery failures](bibliography/).

## RT1838E · PROVED · Repairing drift on a finite score algebra
Post-design sufficiency test. Assume a faithful normal centralizing state t₀ exists and the expectation E of D exists. Put τ=t₀ restricted to A and t=τE. Then t is faithful normal (faithfulness of E follows from sE=s) and centralizes A. Write s restricted to A as τ(h ·) with h a faithful positive tracial L¹ density. We use the standard finite trace representation of normal functionals and its L² Hölder inequality as in [1836](../phase-1836-rms-gap/GAP.md). In particular s(x)=τ(h E(x)). If c t₀≤s≤C t₀ then c≤h≤C and the comparison also holds with t.

Take a sequence of storages with δ_s→0. Under qualitative rigidity, B gives δ_t→0 and the stationary unrotated return R₀ for t has uniformly vanishing dilation error on A. Indeed its dilation vector is bitracial on A with generator energy ≤2δ_t, so 1835B,C give supremum defect ε≤2g(2δ_t)→0. Under a generator gap γ this is ≤2√(2δ_t/γ). Set T=LR₀ and S=ET restricted to A, a τ-stationary normal unital CP map. At the true reference the induced density is k=S_*h on A.

For bounded h the stronger estimate ||k−h||₂≤||h||∞ ε follows by testing on x in A. In the dilation T(a)=W*π(a)W the difference τ(hS(x))−τ(hx) equals

    ⟨WhΩ_t−π(h)WΩ_t, π(x)WΩ_t⟩.

Here bimodularity of E gives the first pairing and stationarity of T gives the second. The last vector has norm ||x||₂. For general h, truncate h and use contraction of S_* in L¹ to obtain ||k−h||₁→0.

Construct a repair with λ=k+(h−k)_+ ≥ h,k. There is a contraction b with √λ b=√h, by the range factorization for positive order. Explicitly √λ x ↦ √h x on the range in tracial L² is contractive by the form inequality, extends by density and commutes with the right action. Its adjoint is b in A and testing the adjoint identity gives the displayed equality. Thus b* k b≤h. Set

    Q(a)=b a b* + φ(a)(1−bb*),

where φ has density (h−b* k b)/τ(h−b* k b) if the denominator is positive and is arbitrary normal state otherwise. Then Q is normal unital CP and τ(k Q(a))=τ(h a). The return R=R₀ Q E is exactly stationary for s, including on M outside A.

We give details of uniformity. Since λ−h=(k−h)_+, the square-root inequality of 1836C gives ||√λ−√h||₂→0. Hence ||√h(b−1)||₂→0. Cutting on the left by 1_[a,∞) of h bounds the cut norm of b−1 by a^(−1/2) times this quantity, while the remaining norm is ≤2√τ(1_[0,a) of h). Faithfulness lets a decrease to zero. Thus ||b−1||₂→0 and uniformly for contractions x, ||Q(x)−x||₂≤4||b−1||₂. Also ||Q(x)−x||∞≤2. To convert to k-weighted RMS replace k by h at squared cost ≤4||k−h||₁ and truncate h at any fixed level, paying at most four times its L¹ tail. The resulting error tends uniformly to zero. Schwarz bounds ||T(Q(x)−x)||_s by this k-weighted error. Finally ||T(x)−x||_s→0 uniformly by B. This proves stationary qualitative sufficiency.

If c≤h≤C, then 0≤k≤C by τ-stationarity and unitality of S. Also λ≥c and

    ||b−1||₂ ≤ ||√λ−√h||₂ /√c ≤ ||k−h||₂ /(2c).

The second estimate uses the Lipschitz constant on [c,∞) in the joint left-right spectral law, and contraction of the positive part in norm against zero. Therefore the repaired ball error is at most

    √C (1+2C/c) ε ≤ 2√(2C/(cγ)) (1+2C/c) √δ_s

under the gap. These constants are not optimized.

## RT1838F · PROVED · Scope of the equivalences
When a faithful normal centralizing comparison state exists, qualitative stationary recovery is equivalent to tracial rigidity plus existence of the s-preserving expectation. With two-sided state comparison to such a state, stationary square-root recovery is equivalent to the full tuple gap plus that expectation. Necessity follows from B–D by dropping stationarity and separately testing inclusion. Sufficiency is E. The proof prices the SLD residual and does not identify it with relative entropy curvature. It leaves open arbitrary score algebras admitting no faithful centralizing comparison, and quantitative rates under unbounded density ratios.
