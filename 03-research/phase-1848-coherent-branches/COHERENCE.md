# Visibility in a coherent branch register
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1847A–B](../phase-1847-angle-law/ANGLES.md), [1846B–C](../phase-1846-filtered-record/FILTER.md). Reopen 1847-1,2 by retaining the off-diagonal blocks. All errors are squared pointer dilation noise with one common record, bounded reports and equal minimax priority, as in [1845A](../phase-1845-shared-spectrum/SHARED.md).

## CB1848A · PROVED · Coherent experiment
Use ρ=diag(q,r,r), q=1−2r, 0<r≤1/16, v=1−r, questions x_j=|0⟩⟨j|+|j⟩⟨0|. Keep the perpendicular branches of 1846 coherently by the isometry U=Σ_s |s⟩⊗K_s. On the flag apply dephasing with real visibility 0≤λ≤1, multiplying off-diagonal flag blocks by λ. Equivalently mix U and Z_flag U with probabilities a=(1+λ)/2, b=(1−λ)/2. The mixing coin is not accessible. Reading the flag first gives precisely 1846 at every visibility. A known unitary change of basis alone, with full quantum access, cannot affect the optimum since it conjugates the POVM bijectively.

Let ± denote the normalized sum and difference of flag basis vectors in what follows. In output basis c₁=|+,0⟩, c₂=i|−,0⟩, e₁=|+,1⟩, e₂=−i|−,1⟩ the two isometries, up to an overall phase on the second, send the input basis to

    (c₁,e₁,e₂),     (c₂,e₂,−e₁).

Indeed the second is i Z_flag U. Thus the output reference has diagonal (qa,qb,r,r). The symmetrized velocities corresponding to {ρ,x_j}/2 have real off-diagonal entries v/2 times the following links, with their transposes:

    j=1     a c₁↔e₁,    b c₂↔e₂
    j=2     a c₁↔e₂,   −b c₂↔e₁.

The preparation variance remains v. Discard null support at b=0.

## CB1848B · PROVED · Exact reduction over all records
Write p₁=a,p₂=b and f_p(t)=p²t/(qp+rt), with f₀ identically zero. The optimal worst squared noise is

    J_λ² = v − (v²/2) max_{t₁+t₂=2, t_j≥0} [f_a(t₁)+f_b(t₂)].

To see the upper bound on gain, round reports as in 1845D, take the real part of each effect in A's basis (positive by averaging with complex conjugation), then split it into real rank-one effects by spectral decomposition. This preserves all relevant pairings if the reports are retained. For a rank-one vector with coordinates (u₁,u₂,z₁,z₂) let P=Σ p_j u_j² and D=z₁²+z₂². The null probability is qP+rD. The two linear coefficients divided by v are

    a u₁ z₁ + b u₂ z₂,      a u₁ z₂ − b u₂ z₁.

Their squared sum is (Σ p_j² u_j²)D. Completing squares even with unbounded reports, the summed gain divided by v² is at most

    (Σ p_j² u_j²)D/(qP+rD) = Σ u_j² f_{p_j}(p_j D/P)

when P>0, and zero otherwise. Sum over outcomes. Completeness gives Σ_out u_j²=1 and Σ_out D=2. Jensen for the concave increasing functions gives the upper bound Σ f_{p_j}(t_j) where t_j=Σ_{P>0} u_j² p_j D/P and Σ t_j≤2. Any unused mass can only increase the upper bound. For worst risk use that the maximum dominates the average.

For equality, for each j take the four effects given by outer products of

    [c_j + √(t_j/2)(ε₁ e₁+ε₂ e₂)]/2,     ε₁,ε₂=±1.

Summing gives the identity. Each outcome reports the two optimal conditional coefficients divided by its probability: signs (ε₁,ε₂) for j=1 or (ε₂,−ε₁) for j=2, times

    v p_j √(t_j/2)/(q p_j+r t_j).

Report zero for null outcomes. For t_j≤1 the magnitude is at most v/(q√2)<1, and for 1≤t_j≤2 the denominator is ≥v p_j. Both coordinate gains are equal and the Jensen bound is attained. Hence the same optimum holds without report clipping, using L² truncation for finite-second-moment reports. The t_j are POVM allocations in a rare two-dimensional subspace, not probabilities of receiving the original flags.

## CB1848C · PROVED · Threshold and controlled limits
For p>0, f'_p(t)=q p³/(qp+rt)² is strictly decreasing. Equality of active derivatives and the sum constraint give

    t_j = [p_j^(3/2)/(a^(3/2)+b^(3/2)) − q p_j]/r

when both are positive. The first allocation is positive since a≥b. Otherwise the unique maximum is (2,0), including b=0. This corner occurs precisely when

    q a (√(a/b)−1) ≥ 2r

for b>0, by comparing f'_a(2) with f'_b(0). The left side increases continuously and strictly from zero to infinity, giving one critical visibility λ_c(r). As r decreases to zero, λ_c→0 and λ_c/r→4 since (√((1+λ)/(1−λ))−1)/λ→1. At equality the optimum still has t₂=0. This is a change of optimal allocation, not a discontinuity in risk.

At λ=0 one obtains t₁=t₂=1 and J₀²=v−v²/2. At λ=1 one obtains J₁²=v−v². For every fixed λ>0 the corner holds eventually and

    J_λ² = v−v² a²/(qa+2r) → 1−a=(1−λ)/2.

At λ=0 the same limit follows separately. More uniformly f_p(t)≤pt/q and the corner test gives maximum at least 2a²/(qa+2r). The difference between a/q and a²/(qa+2r) is at most 2r/q², so convergence is uniform on the closed visibility interval. At any positive visibility there is a strict improvement over compulsory flag reading: using t₁=t₂=1 already improves the summed gain by strict convexity of p²/(qp+r) in p. More generally the optimized gain increases strictly with λ. For t₁≥t₂ the derivative of f_p(t) in p increases with t (differentiate q p³/(qp+rt)² in p), and is strictly increasing in p for fixed t>0. Thus evaluation at any earlier optimal allocation strictly improves as a increases above its earlier value. This also follows weakly by sequential dephasing.

## CB1848D · PROVED · Losing a classical label is a different operation
Measure the original branch label first and flip it independently with probability (1−κ)/2, 0≤κ≤1. Conditional on the reported label the linear coefficients of 1846C are those of orthogonal equatorial axes with respective amplitudes v and κv. The output reference remains diagonal. For any record the two squared gains g₁,g₂ (reductions in squared noise relative to zero reports) satisfy g₁/v²+g₂/(κv)²≤1 when κ>0, by the effect inequality of 1845D after completing report squares. Equality with equal gains is attained by measuring axis one with probability κ²/(1+κ²), otherwise axis two, reporting its signed amplitude on the chosen coordinate and zero on the other. Thus

    J_classical(κ)² = v−v² κ²/(1+κ²).

At zero correlation the second velocity vanishes and zero reporting attains the same formula. Even perfect original-label access cannot match coherent access at λ>0. The old angle law still applies when that label has been fully read without noise, but those diagonal data alone cannot determine the coherent optimum.

## CB1848E · PROVED · Post-design scalar comparison
By postprocessing to the original branch diagonal and curvature monotonicity, the 1840A uniform curvature drop is ≤4r for all λ by 1846B. For a single disclosed question, its SLD uses A's links with amplitudes d_j=v p_j/(qp_j+r), each ≤1. Its squared information is

    F=(qa+r)d₁²+(qb+r)d₂².

Both questions have individual optimum v−F by spectral measurement of their SLD and the quadratic variational identity. The full score Gram is F times identity by the link pattern. Moreover F→1 uniformly as r→0, since each term equals v² p_j/q minus v² r p_j/[q(qp_j+r)], with correction ≤v²r/q². Thus simultaneous cost can have any limit in [0,1/2] while both separate errors and the uniform curvature loss vanish along varying references.

For the refined Lu–Wang coefficient of [1847D](../phase-1847-angle-law/ANGLES.md) the commutator has two real skew blocks of magnitudes 2d₁d₂ and d₁²+d₂² by multiplication. Sandwiching by the square root reference gives

    c = [2q√(ab)d₁d₂+r(d₁²+d₂²)]/F.

At fixed λ this tends to 2√(ab)=√(1−λ²), including b=0 by direct substitution. The optimizing reports in B are likelihood scores for each outcome. Hence the equal relative Fisher regret (J_λ²−v+F)/F tends to (1−λ)/2, the limiting symmetric lower bound (1−√(1−c²))/2. This limiting expression is consistent with the prior inequality. It is not an independent novelty claim. At λ=1 and r>0 the relative regret is r, whereas c=r/v and the bound is strictly smaller (at most c²/2<r). No exact finite-population equality follows from that scalar inequality.
