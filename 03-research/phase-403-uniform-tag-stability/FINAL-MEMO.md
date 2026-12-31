# CLOSED · What three small excess risks control

## Record check

[402-1](../phase-402-shared-tags/FINAL-MEMO.md) reopens for stability. [Search](bibliography/). Priority OPEN. Keep SHT1's faithful normal pair r≤K s and TAG3. The record is a single fixed POVM on the tagged algebra. Excess is squared sign risk above the unrestricted optimum at that setting. Classical processing may depend on the setting after disclosure and on the specified state model.

## UTS1 · PROVED · Quantitative interpolation on the record dilation

Use p=t/(1+t) in (0,1), ω_p=(1−p)A₀+pA₁ and κ_p=2 sqrt(p(1−p)/K). Write F as in SHT1, the sum of r on the off-diagonal blocks. The optimal contraction H_p satisfies

    ω_p(H_p Y+Y H_p)=κ_p F(Y).

Fix three distinct interior nodes p_i. Suppose the same record admits excesses at most ε_i there. Replace each decoder by its conditional mean, minimizing squared risk. Let μ be the record measure for A₀+A₁, u the density for A₁ and C the density for F/2 relative to μ. The signed measure is absolutely continuous since the signed half-difference of the two output laws is κ_p F/2 and dominated in absolute value by the average. Put B_p=(1−p)(1−u)+p u. The optimal classical decoder at every p is

    D_p = κ_p C/B_p.

Here 0≤u≤1 and |D_p|≤1. These functions can be used on one common full-measure set by first imposing the inequalities for rational p and using continuity. No estimate of an unobserved quantum operator on a single trial is required. The functions use population probabilities.

Dilate the record as in SHT1 with isometry V, writing functions as multiplication operators. Null sets of μ have zero POVM effect by faithfulness, so they act trivially in the simple-function dilation. Lift ω_p and F by compression V* (·) V wherever the compression belongs to the tagged algebra. Denote these lifts by hats. All words below in bounded multiplication operators and V Y V* for algebra elements Y have this property: factor each compression at every such insertion into POVM integrals and algebra elements.

For self-adjoint words Y or real linear combinations define

    Q_p(Y) = ω̂_p((C/B_p)Y + Y(C/B_p)) − F̂(Y).

At node i set E_i=D_i−V H_i V*. Then ω̂_i(E_i²) is the actual excess by SHT1, and κ_i Q_i(Y)=ω̂_i(E_i Y+Y E_i) by compression. Thus

    |Q_i(Y)| ≤ 2 sqrt(ε_i) ||Y|| / κ_i.

This uses Cauchy in the lifted vector state. For fixed Z the expression Q_p(B_p Z B_p) is a polynomial of degree at most two, since its first term contains C Z B_p+B_p Z C and the state is affine. With Lagrange basis l_i at the three nodes, substitute Z=B_p⁻¹ Y B_p⁻¹ after interpolation. This gives

    |Q_p(Y)| ≤ 2 ||Y|| Σ_i |l_i(p)| sqrt(ε_i) ||B_i/B_p||² / κ_i.

At the desired p take Y=E_p. By the same compression identity κ_p Q_p(E_p)=2ω̂_p(E_p²), with ||E_p||≤2. Consequently the excess e(p) of the recalibrated record obeys

    e(p) ≤ 2 Σ_i |l_i(p)| sqrt(ε_i) (κ_p/κ_i)
                    max{p_i/p,(1−p_i)/(1−p)}².

The ratio bound follows by comparison of the two nonnegative summands of B. This uses neither a density matrix nor a spectral gap.

## UTS2 · PROVED · All positive scales, including both tails

Put m=min(p,1−p), ε=max ε_i and

    C₀ = 2 Σ_i sup_[0,1] |l_i| max(p_i,1−p_i)² / sqrt(p_i(1−p_i)).

UTS1 gives e(p)≤C₀ sqrt(ε) m^(−3/2). Independently a zero report has risk one. By TAG3 the available gain is bounded by 4p min(K,1/t)/K ≤4m because K≥1. Taking the smaller bound and using min(a,b)≤a^(3/5)b^(2/5) with a=4m gives

    sup_{t>0} e(t/(1+t)) ≤ min(1, (64 C₀² ε)^(1/5)).

For t=1/9,1,9 the [check](checks/stability.py) maximizes the absolute quadratics at endpoints and stationary points, giving C₀=259/16. At ε=10⁻¹⁵ the [receipt](experiments/stability.txt) gives a sufficient uniform bound .006997. This conservative exponent and constant are not claimed optimal. A weighted mean node excess δ with positive node weights implies ε≤δ/min_i weight_i. The same record is kept. Accuracy of extrapolated decoders trained from finitely many samples is a different problem.

## UTS3 · NO-GO · Fixed-reference commutation need not be close

In two dimensions take r=(I+X/2)/2 and s_h=(I+hZ)/2 for Pauli X,Z and 0<h≤1/4. Then r≤2s_h by the extreme eigenvalues and both are faithful. Keep K=2. At h=0 a common exact record exists by SHT3. Use it unchanged with the old bounded decoders. At each scale either signed input changes only in the top diagonal by (1−p)(s_h−s₀), of half trace norm (1−p)h/2. Any clipped decision's risk therefore changes by at most 2(1−p)h since its loss is in [0,4]. The infimum shifts by at most the same amount. The fixed record has excess at most 4h simultaneously for every scale.

Yet every density commuting with s_h is diagonal in the Z basis. Its difference from r has off-diagonal entry 1/4, hence half trace norm at least 1/4 by the two eigenvalues of the traceless difference. The diagonal state I/2 attains equality. Therefore no modulus tending to zero bounds distance of r to the centralizer states of the **fixed** reference in terms of the three excesses alone, even with bounded domination and a common lower eigenvalue bound. This does not exclude approximating both states together by a commuting pair.

## OPEN

Ordinary excess control does not by itself justify integrating with the singular TAG3 weight on an infinite interval. Test whether a common classical record can price the entropy integral after a finite truncation, and whether a different record is required near infinity.
