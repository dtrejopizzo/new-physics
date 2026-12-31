# CLOSED · The frame and maximal variance miss a cubic effect

## Record check

[956](../phase-956-anisotropic-recovery-curvature/FINAL-MEMO.md) separated frame operators with different V. Here both invariants are matched. [Design](DESIGN.md), [sources](bibliography/), [rational checks](checks/skew.py), [receipt](experiments/skew.txt). This is a theorem about worst-family guarantees, not detector data. Priority open.

## MSS1 · PROVED · Two designs

Use the spin game, root frontier R and reference score moments m_k of ARC1. Write x=3/5, y=3/10, z=1/10. The following lists use unit directions and weights summing to one.

* A. Put p=x+z. Give weight p/2 each to (√x,0,±√z)/√p and weight y to the y axis.
* B. Put a=3/14, r=x+a and c=y−a. Give weight r/2 each to (√x,±√a,0)/√r, weight c to the y axis and weight z to the z axis.

The opposite tilts cancel the off-diagonal entries so both frames equal diag(x,y,z). For A, write U,V₁ for the tilted guess symmetries and W for the third. In the memory reference vector ξ let d=||(U−V₁)ξ||. Expanding ARC1 with the third axis orthogonal to both others gives

    m₂ = px+y² − k d²,    k=p(x−z)/4=7/80.

Equality at d=0 is possible. Thus V=51/100.

For B let u,v be unit real Gram vectors of the tilted pair, l=||(u−v)/2|| and A₀=√(rx), B₀=√(ra). The three row lengths of the ARC1 matrix are A₀√(1−l²), at most B₀l+c, and z. The first two bounds are attained together by aligning the third sign vector with u−v. The sum of squared lengths is therefore maximized at l=B₀c/(A₀²−B₀²) in (0,1) by a concave quadratic. The maximizing lengths X,Y,z satisfy

    X²=217/450,   Y=2/15,   X²+Y²+z²=51/100.

Take the sum and difference directions orthogonal along the first two coordinate axes and the last sign along the negative third. The resulting two-qubit score is X σ_x⊗σ_x + Y σ_y⊗σ_y − z σ_z⊗σ_z. With tracial visible reference its third moment is 6XYZ>1/20. Indeed the matched products commute and the three unsigned products multiply to −I. For A the equal tilted signs can be taken along one Pauli axis with the other sign perpendicular, giving a Bell score of third moment zero.

## MSS2 · PROVED · Uniform control on the collapsed pair

For A on any memory with any reference,

    |m₃| ≤ 6(p/2)² y d ≤ √(V−m₂).

The normalized Pauli trace of three directional observables is i times their oriented determinant. Repeated indices vanish. In the alternating sum of the six memory words the common determinant has modulus at most one. For UV₁W and V₁UW replace the leftmost sign by its neighbor in the reference expectation, costing at most d each by Cauchy–Schwarz. Both become W in expectation and cancel. For WUV₁ and WV₁U replace the rightmost sign likewise. For UWV₁ and V₁WU replace the two occurrences of U, one per word, by V₁ at the outer ends, again costing at most d each. No cyclic permutation of a nontracial memory state is used. The last inequality follows by squaring the constants.

Set b=t/(4V), L=1/2+3t²/(16V) for 0≤t≤V/2. The common recovery tangent of ARC2 before bounding the cubic gives, with Δ=V−m₂,

    R_A(t) ≥ L + inf_{Δ≥0} (3 b² Δ − 2 b³ √Δ) = L − b⁴/3.

This is uniform over all strategies and states because the score may use each state's optimal sign operators while the channel stays fixed.

## MSS3 · PROVED · Converse with remainder

Use the Bell scores of MSS1 and the ARC2 permutation construction at probabilities (1+t s_i/V)/4 for the four eigenvalues s_i. The root upper bound is half the uniform mean of (1+t s_i/V)^(3/2). Rational approximation from strict score slack is as in ARC2. On [−1/2,1/2] the fourth derivative of (1+u)^(3/2) is (9/16)(1+u)^(−5/2)<4. The cubic coefficient is −1/16 and the fourth absolute moment of the score is at most V. Thus

    R_A(t) ≤ L + t⁴/(12 V³),
    R_B(t) ≤ L − t³/(640 V³) + t⁴/(12 V³).

In particular the cubic correction vanishes for A, whereas the limsup of (R_B−L)/t³ is strictly negative. No exact cubic coefficient for B is inferred.

## MSS4 · NO-GO · Joint sufficiency

At t=1/100 the bounds separate by at least 689/129891859200 in root fidelity, verified with exact fractions. The squared gap is strictly larger because both comparison bounds exceed one half. The score threshold is 101/200. The same separation holds for every smaller positive t since the favorable term is cubic and all penalties quartic. Splitting A's y query into two identical requests can equalize list lengths without changing the signed norm score.

Thus even the full weighted frame together with V fails to determine the recovery frontier. The separation concerns a small-bias asymptotic and is not evidence for macroscopic experimental gain. Next determine whether the sharp cubic coefficient always comes from qubit sign vectors or whether larger memory algebras can improve it. All global gates remain open.
