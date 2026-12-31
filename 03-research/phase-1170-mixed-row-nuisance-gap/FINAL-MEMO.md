# CLOSED · A strict full-disk nuisance gap for general one-way measurements

## Record check

Reopen [1169-1](../phase-1169-radial-nuisance-law/FINAL-MEMO.md). Keep the [1167 channel](../phase-1167-full-dephasing-law/FINAL-MEMO.md) and [1166 notation](../phase-1166-dephased-optimal-allocation/FINAL-MEMO.md). Replace separate axes and sublinear pilots by arbitrary single-copy Alice-first local POVMs with unrestricted forward classical communication, classical adaptation between independent copies and any internal pilot fraction. Every shot uses the same unsigned source and unencoded waiting channel. No external standards, quantum memory across shots, return message, shared entangled ancillas or pre-wait Bob processing. [Checks](checks/) and [screen](bibliography/).

## MNG1170A · PROVED · Statement

Let P=p²s>0 be known, v unknown in a fixed interval [l,u]⊂[0,1], l<u. Write R_N for minimax squared disk risk and F for the normalized curve of 1167. Then

    liminf N R_N > 1/[Pt² F(l)]     if l>√(11/20).

For l≤√(11/20) the limit equals the right side by 1169 attainment and the known-v central converse (grant v=l). Thus the threshold for a strictly positive cost survives the enlargement, although the size of the gap above threshold is not determined. The comparison constant is attainable with revealed v by the known allocation and rescaled score in 1168C. All limits concern the vacuum attenuation model.

## MNG1170B · PROVED · Compact directional experiment

Refine Alice to rows (h,√3 z) normalized by d+e=|h|²+||z||²=1, with weights outside the rows summing to two by completeness. Bob's conditional qubit state before measurement has mass L=ad+be and unnormalized Bloch vector

    B=C [b r + 2t Re(x conjugate(h) z)],    C=diag(v,v,1),

by expanding the two logical columns, with r from TT*=eI+r·σ. Reversing a phase convention just conjugates the disk. Bob effects are μ(I+n·σ) as in 1166. For any two local parameter derivatives B₁,B₂ and weight A≥1 the maximal weighted information per row divided by 4Pt² is the maximum over unit n of

    J = [A²(n·B₁)²+(n·B₂)²] L / [4t² (L²−(n·B)²)].

Indeed the probability is μ(L+n·B) conditional on survival with the row weight suppressed. Bound the numerator using the maximum, divide by L+n·B and sum using Σμ n=0. The opposite pair ±n attains the bound. For upper bounds allow any measure of mass two over normalized rows and unit n satisfying Alice frame completeness. This is compact in the weak topology by compactness of the underlying finite-dimensional spheres and closed moment conditions. Every such measure implements the paired protocol.

Near x=0 and an interior visibility v, J extends by zero when one sign has zero probability. To see uniform regularity, each sign probability is nonnegative and separately affine in the disk coordinates and v. On a smaller interior box each first derivative is bounded by a constant times that probability by evaluating at both ends of a fixed small segment. Mixed derivatives obey the same bound by applying the segment argument in succession (neighboring probabilities are bounded by a constant times the central value). Thus each squared-score quotient and its first derivatives along smooth parameter paths with bounded derivatives are O(probability), including near a zero. At a zero separate affinity forces that probability to vanish throughout the small box. This proves joint continuity and uniform first-order expansion along the paths below. Constant failure records add no information.

## MNG1170C · PROVED · Stability against a small nuisance slope

Fix v=l>√(11/20), v<1. At x=0 let the first derivative be ∂₁−λ∂_v and the second ∂₂, with A=1. We show that for sufficiently small fixed λ>0 the maximum is still F(v), with the same equality points as at λ=0.

At zero slope the pointwise majorant is

    M = d k²/b + Σ |z_i|²(c_i−k)²/a,  c=(v,v,1), k=(1+2v)/12.

It sums to F(v). In 1167B both cases give strict slack if the normalized r has nonzero third component (the large-q estimate is strict when w>0, and w=0 uses the negative eigenvalue term). If that component vanishes, 1167A before dropping the full negative term gives strict slack for r≠0. The endpoints d e=0 have positive M and zero signal information. Hence equality requires z real up to phase, supported entirely in the transverse plane or entirely along Z, q=be/L equal to k/v or k respectively, and n parallel to that real direction. These conditions follow from equality of the weighted scalar squares and the Rayleigh quotient, and suffice.

Here are details controlling near equality. Normalize W and r by e as in 1167, denoting them by W₀,r₀. Write w=(W₀)₃₃ and E=Tr(CW₀C). In a neighborhood of the equality set d,e are bounded below and q<0.30 since k/v<0.30. Put D₀=E−nᵀCW₀Cn. It is at least v²||r₀||²/4 by the second eigenvalue bound. Hence

    E−nᵀCW₀Cn/[1−q²(nᵀCr₀)²] ≥ (1−0.36/v²)D₀.

The scalar tangent slack from 1167B also dominates a positive constant times w(1−w) at this fixed v. Multiplication by de/L preserves both controls. Thus M−J at zero slope dominates D₀+w(1−w) up to a positive constant.

Choose a real principal unit eigenvector f of W₀. Its eigenvalue is ≥1/2 and f·r₀=0. D₀ bounds half the squared length of the component of Cf perpendicular to n. Consequently up to sign n differs from Cf/||Cf|| by O(√D₀). For transverse projection Q,

    |n·Q r₀| ≤ O(√D₀)||r₀|| + |f₃(r₀)₃|.

Indeed Q C=vQ and ||Cf||≥v. The last product is bounded by |f₃|√(1−f₃²)||r₀|| by orthogonality. Both f₃²≤2w and 1−f₃²≤2(1−w). The entire expression is O(D₀+w(1−w)) by the product inequality. Since ∂_v B=b Qr at zero, the change of J is bounded by a constant times (λ+λ²)(M−J at zero slope), with denominator bounded away from zero in this neighborhood. Outside it compactness gives strictly positive minimum slack and uniform continuity. This proves the assertion, including unchanged equality conditions.

## MNG1170D · PROVED · Strict lower bound

At x=(ρ,0), v=l, keep those derivatives and put A=1+λρ/l. Maximize integrated J over the compact frame measures. At ρ=0 all maximizers live on the equality set in C. There B=0, so the denominator has zero first derivative. For transverse rows the radial numerator amplitude acquires factor A(l−λρ), with zero first derivative. For protected rows the derivative of J is at most 2λ/l times the row value, since only its radial part is weighted. All maximizing frames have the same protected total Z=H_Z/(3aH_Z+b), with H_Z=b(1/k−1)/(3a), by q=k on those rows and Σ|z₃|²=1/3. Therefore the maximum is at most

    F(l) + ρ (2λ/l) Z + o(ρ).

Indeed any sequence of maximizing measures as ρ decreases to zero has a convergent subsequence with maximizing limit at zero. Subtract its zero-parameter value, bounded by F(l), and use the uniform expansion of B. Here B refers to section MNG1170B.

Apply the [1169B prior argument](../phase-1169-radial-nuisance-law/FINAL-MEMO.md) at fixed small ρ>0 with x=(ρ+z₁,z₂), v=v₀−λz₁ and interior v₀↓l after the N limit. On shrinking squares the conditional weighted information bound converges uniformly by B. The prior score cost is o(N). Thus liminf N R_N is at least (A+1)² divided by 4Pt² times the reciprocal of the integrated maximum above. Relative to 1/[Pt²F(l)] this is at least

    1 + (λρ/l)(1−2Z/F(l)) + o(ρ).

The coefficient is strictly positive since F(l)−2Z=(20l²−11)/27 by substitution. Choose a sufficiently small fixed positive ρ. This proves A. No uniform numerical gap as l tends to one or the threshold is asserted.

## Next decision · OPEN

Determine the actual optimal constant above threshold by pricing mixed calibration and signal scores jointly. Test whether a calibrated pilot fraction improves the separate-axis constant. Independent priority and experimental controls remain open.
