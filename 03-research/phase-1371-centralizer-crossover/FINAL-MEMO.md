# CLOSED · Uniform local depth laws on dominated rays

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use [CD1368](../phase-1368-centralizer-depth/FINAL-MEMO.md) and [OM1369](../phase-1369-orbit-meter/FINAL-MEMO.md) with a known operating point, ideal within-batch POVMs, independent copies, and classical memory between batches of cap L. The [PC1370](../phase-1370-polarization-crossover/FINAL-MEMO.md) spin calculation motivates the question. We do not assume spin symmetry, a trace on the accessible algebra or simple spectrum.

## CC1371A · PROVED · Statement

In the GNS representation of a faithful normal state ω₀ on a von Neumann algebra take bounded self-adjoint X,Y in its centralizer with C=i[X,Y] nonzero. Use a fixed bounded self-adjoint K in the commutant, of zero vector mean at ξ₀. Put

B=(I+rK)^(1/2),   ξ=Bξ₀,   ω_r=ω₀+rν,

where ω_r is the vector state of ξ. Take 0≤r≤r₀≤1 sufficiently small that r₀‖K‖≤1/2. At each r take the two local symmetric logarithmic derivatives to be X,Y centered in ω_r. Their variances are uniformly positive by domination and faithfulness. Fixed invertible real basis changes preserve orders of maximum fractional Fisher loss by positivity of the loss form. The constants below may depend on the fixed ray and score pair.

Write a=ν(C). Let p be the rank on the real score plane of T ↦ (A ↦ iν([T,A])) for self-adjoint A. Uniformly in L≥1 and r near zero the optimal larger fractional loss has order

| Condition | Order |
|---|---|
| a≠0 | max(L^(−1/2), r) |
| a=0, p≥1 | min(L^(−1/2), 1/(L r²)) |
| p=0 | L^(−1/2) |

At zero omit the reciprocal in r. The third condition implies a=0. For r>0, p counts directions modulo the centralizer of ω_r. In particular the fourth-power transition survives on every fixed nontrivial orbit ray with zero mean commutator, including perturbations with degenerate spectra. The result concerns bounded scores and known state rays, with no uniformity in the choice of ray.

## CC1371B · PROVED · A converse without a trace density

For A in the initial centralizer let R₀(A) be right multiplication on the GNS core, sending Zξ₀ to ZAξ₀. Its norm is at most ‖A‖ since ω₀(A*Z*ZA)=ω₀(Z*ZAA*)≤‖A‖²ω₀(Z*Z) by centralizer cyclicity and positivity. These commutant operators reverse products, preserve adjoints and have tracial vector expectation on this right algebra. For T=X,Y put R=B R₀(T) B^(−1). Then Rξ=Tξ and ‖R−R₀(T)‖=O(r) by scalar functional calculus on K.

Take H=exp(iθ R₀(C)), θ=t/√b for batch size b and fixed small t>0. Write W=H^⊗b, Ω=ξ^⊗b, C_b for the sum and F(Z)=⟨Ω,W Z Ω⟩. With inner products linear in the second slot,

|F(C_b)|=b |⟨ξ,H Cξ⟩| |⟨ξ,Hξ⟩|^(b−1) ≥ c√b.

Indeed the imaginary part of the first pairing has derivative at zero equal to ⟨ξ,R₀(C)Cξ⟩, real and uniformly positive for small r by continuity from ω₀(C²)>0. The sine remainder is O(θ³). The other modulus is at least 1−θ²‖C‖²/2, giving a positive product bound by Bernoulli's inequality after reducing t.

For a finite POVM E_j subtract each classical score and the input centering constants from the corresponding sums, writing U_j,V_j for the resulting X,Y residual operators. Their total absolute loss l equals the sum over j of the two squared norms of √E_j U_j Ω and √E_j V_j Ω. To move T_b from right to left in F(Z T_b), the error relative to F(T_b Z) is ⟨ζ_T,ZΩ⟩ where

ζ_T=(R_b* W*−W* R_b)Ω

and R_b is the sum of right representatives. This follows from commutation with the accessible algebra and R_b Ω=T_b Ω. Scalar shifts cancel. Thus in Σ_j F(E_j[U_j,V_j]) the moved terms are F(V_j E_j U_j−U_j E_j V_j), costing at most l in modulus after summation. For each error use Z=E_j U_j or E_j V_j, split the effect into square roots and sum by Cauchy–Schwarz. Consequently

c√b ≤ l + √l (‖ζ_X‖²+‖ζ_Y‖²)^(1/2).

Each ζ is the sum of single insertions of z=(R* H*−H* R)ξ into unit vectors u=H*ξ. We have ‖z‖=O(r+θ) and |⟨u,z⟩|=O(rθ). For the latter, ⟨ξ,Rξ⟩ is real, so the overlap equals ⟨ξ,(H R* H*−R*)ξ⟩. At r=0 this vanishes by the right trace. Replacing ξ₀ and R₀(T) by ξ and R* changes the expression by O(rθ), because the conjugation difference map has norm ≤2‖H−I‖ and both replacements cost O(r). Thus b‖z‖²+b(b−1)|⟨u,z⟩|²=O(1+br²).

Splitting according to which right-hand term contributes at least half gives l/b bounded below by a constant times min(b^(−1/2),1/(br²)). Pass to arbitrary records by finite partitions as in CD1368A. Conditional additivity and monotonicity extend this to batch cap L. If a≠0, repeat this same movement argument with W=I. The left side is now b r |a| and the insertion has zero overlap and norm O(r). Thus r|a|≤l/b + O(r)√(l/b), forcing l/b≥const·r for 0≤r≤1 (either the first term supplies half or the second forces a positive constant). Combining with the preceding lower bound gives the first row: when r≤L^(−1/2) the square-root lower bound applies, otherwise the linear floor suffices. This sharpens the preliminary r² floor from using only the stacked-vector inequality. When p=0 apply CD1368B directly at each ω_r: the commutator second moment stays bounded below by domination and all norm bounds are uniform.

## CC1371C · PROVED · Uniform instruments

First use a Gaussian pointer on X_b of variance w=√b+br followed by sharp Y_b. The first fractional loss is O(w/b). Ignoring the first report rotates every site by the same normal angle ψ of variance 1/(4w). The change Q in Y has norm O(|ψ|), and mean O(r|ψ|) since ω₀ is invariant. Expanding the summed squared residual gives fractional loss O((1+br²)/w)=O(b^(−1/2)+r), sufficient when a≠0. A preliminary choice w=√b+br² fails this balance because the same angle acts on every site.

For a=0 the mean is O(rψ²) by the vanishing first derivative and bounded second derivative. With w=√b this gives O(b^(−1/2)+r²), sufficient for br⁴≤1 and all p=0 by exact invariance in the latter case.

For a=0 and p≥1 use the orbit meter at b=4n. If p=1 take Y in the kernel after a fixed basis change. If p=2 keep the given basis. Define U_φ=exp(−iφX). Choose two projections as in OM1369A but with ν in place of the state. The scaled coordinates are

s_j(φ,t)=ν(exp(itY) U_φ* P_j U_φ exp(−itY)).

For p=2 their Jacobian is invertible by the same projection argument. For p=1 one projection suffices, take the second zero and note the means are independent of t because ν annihilates all commutators with Y. In either case a fixed smooth compactly supported function f returns φ from s on a fixed small rectangle. At ω_r the means are α+r s where α_j=ω₀(P_j), by initial invariance. Thus use

f_r(x)=r f((x−α)/r).

The output is rφ, its gradient is uniformly bounded and its Hessian is O(1/r). Apply the compact X pointer with the fixed rectangle support and the OM1369B meter F=n f_r(A) in the rotated frame of each half. Divide the Gaussian reading by nr. The angle error δ has moments O(1/(nr²)) and O(1/(n²r⁴)) of orders two and four by Lipschitz continuity and the same binomial argument. Correct the opposite half as in OM1369C.

For H the Y sum on one half the grid proof now yields ‖[F,H]Ω‖=O(√n/r) and ‖[F,[F,H]]‖=O(n). Indeed the Taylor grid errors sum to O(1/r) and replacing the gradient by its value at the means costs O(√n/r). The leading mean still cancels by differentiating f_r(α+r s)=rφ in t. The second commutator and the mixed bound require only the bounded gradient.

One must improve the pure angle remainder of OM1369C. Let G be the X sum. In the expansion of exp(−iδG) H exp(iδG) the change is a sum of site terms of norm O(|δ|) and mean O(rδ²) as above. Its squared vector norm on Ω is O(nδ²+n²r²δ⁴). Conjugating this change by the local meter kick exp(−iψF) costs an additional O(n|ψδ|) in operator norm by the mixed grid bound, while the kick on H alone costs O(|ψ|√n/r+nψ²) in vector norm by the two commutator bounds. In each marginal ψ is independent of the opposite estimate given φ, with variance 1/(4n) and fourth moment 3/(16n²). Squaring and averaging hence costs O(1/r²) per half. The first pointer costs O(1) by its fixed support. This proves the required O(1/(br²)) fractional bound. Use the largest multiple of four within L, handling bounded L by the trivial loss bound. No unknown parameter was used as a free calibration datum: the ray and r are known operating conditions by design.

## CC1371D · NO-GO · The spectrum cannot select the law

Take four levels, X and Y real symmetric unit links 01 and 12 respectively, and densities (I+r(I−4P))/4 with P projecting onto a specified line. These are dominated rays near zero (right multiplication by I−4P in the tracial representation). Every ray has the same eigenvalues at fixed r. For real lines a=0 and p is the real dimension spanned by the two link images modulo the line, since a commutator with P vanishes exactly for an invariant line. Lines represented by (0,0,0,1), (1,0,0,0) and (1,2,0,0) give ranks 0,1,2. The line (1,0,i,0) gives a=1 since C=i(|0⟩⟨2|−|2⟩⟨0|). See the [exact Gram check](checks/local.py) and [receipt](experiments/local.txt).

The first ray stays at square-root loss, the next two change scale at L of order r^(−4), and the complex ray reaches a floor of order r at L of order r^(−2). Even identical distances from the tracial state and identical spectra do not fix the regime. These are orders with ray-dependent constants, not exact thresholds.

## OPEN

Determine uniform rates when the ray itself bends toward a rank change or a vanishing mean commutator. Separate the price of learning the operating point from measurement incompatibility. The theorem does not price physical collective control or extend automatically to unbounded scores. All grand gates and priority remain open.
