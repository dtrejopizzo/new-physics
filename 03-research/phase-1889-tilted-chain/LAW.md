# A sharp coarse-resolution frontier
## Record check
[Design](DESIGN.md), [screen](bibliography/), [pricing and triangular correction ME1864Y–AA](../phase-1864-modular-escape/ENDPOINT.md), [binary envelope BE1865](../phase-1865-binary-envelope/LAW.md), [stationary bound SR1888B–C](../phase-1888-spectral-response/LAW.md). Reopen 1888-3 at the zero-frequency maximum with a reflection whose tilt is exactly the positivity threshold.

## TC1889A · PROVED · Critical tilt
Use BE1865 notation, with d a scalar here. Fix m=M−L, 0<L<m, M<T<2m. Write A=m−L, U=T−M, r=√(L/m), h=2mr, k=T/(T+h), a=(1+r)/2, c=(1−r)/2, d=2ak−a, p=ad, q=c², ρ=a(q−d²)/(rd). Thus q/a<d<c and 0<ρ<1. Put

    t=U/A=(p−q)/(c(a−d)) ∈ (0,1),    b=2m(p−q)=(1−k)U.

These identities follow by substituting k and A=4mac. Use the trace-one signed H of ME1864Z with this ρ. On each matched source and target of levels j and j+1 replace the swap by the symmetry

    S = [ τ_j          √(1−t²) ]
        [ √(1−t²)      −τ_j   ],       τ_j=(−1)^j t.

On a matched pair H is a positive scalar times diag(1,−ρ). Define Y=m(pH+qSHS)/(p+q). After removing the positive scale, the determinant of pH+qSHS is

    (p−qρ)(q−pρ)−pq(1+ρ)² t² = 0.

Indeed p−qρ=a(p²−q²)/(rd), q−pρ=(p²−q²)/r and 1+ρ=(a−d)(p+q)/(rd). The trace is positive. Thus Y is positive semidefinite of trace m, and larger absolute tilt fails positivity. Faithfulness is required of the reference blocks, not of this score seed.

## TC1889B · PROVED · Simultaneous triangular repair
Put B_±=aI±cS, A_±=B_±√Y, Z_±=2ak√Y. The dual covariances agree and

    R_±=(Z_±−A_±)A_±* = m(p−q)H ± c(dYS−aSY),
    dYS−aSY = m[(dp−aq)HS+(dq−ap)SH]/(p+q).

Since dp−aq=ρ(dq−ap), the upper interlevel block vanishes. On an entire level j the compression of S is τ_j I because −τ_{j−1}=τ_j. Thus the diagonal level block of R_± equals

    m[(p−q) ± c(d−a)τ_j] H_j = m(p−q)[1 ∓ (−1)^j] H_j.

These coefficients are nonnegative. Apply the ME1864Z triangular corrections to H_j multiplied by the corresponding coefficient separately on each edge. The last negative block is replaced by zero. For chain length l=n even tending to infinity the correction matrices E_± have trace norms bounded by 2m(p−q) times the vanishing bound there. Corrected products are lower triangular in the original basis with nonnegative diagonal and summed trace b/(1−ρ^l).

Because the corrections differ, the common covariance needs a separate repair. Factor E_j=W'_j A'_j* with both squared Hilbert–Schmidt norms ||E_j||₁ by singular value splitting, now using j for labels. Append these columns, taking Z'_j=A'_j+W'_j. Set C_j=A'_j A'_j*, D=Σ B_j⁻¹ C_j B_j⁻¹. Append score and identical dual columns √(B_j D B_j−C_j), valid by congruence. Let N_j denote the entire added dual covariance so far on edge j. Append zero score and dual √N_opposite. Then both dual covariances have increased by N₊+N₋ and neither repair alters the residual products. All increments have vanishing trace since B_j lies between rI and I and Tr D≤Σ||E_j||₁/r².

Scale all columns by √γ with γ=m/Tr(Y+D). The seed Y'=γ(Y+D) has trace m. Since B₊Y'B₊−B₋Y'B₋=2ac(SY'+Y'S), its sign on the two S sectors is respectively nonnegative and nonpositive. The corresponding classifier has exact correct and incorrect masses m and L by the eigenvalues 1,r of B_j. Idle rows can be padded as in ME1864AA. The key imbalance is

    Tr(ω₊−ω₋)=4ac Tr(SY') → A t=U,

since Tr(SY)=m Tr(SH), all interior H_j are traceless, and the endpoint contribution is t(h₀−h_l)=t for even l, with h_j=ρ^j/(1−ρ^l).

Choose the increasing diagonal P of ME1864AA separately at each size so that after similarity the sum of trace norms differs from γ b/(1−ρ^l) by less than 1/n. This uses only lower triangularity in finite dimension. ME1864Y supplies faithful bottom blocks with charge U exactly and residual charge tending to b²/U by rescaling. The shared gain F therefore has limsup at most (2ak)²m+U−2b+b²/U=kT. BE1865A gives the reverse bound. Hence C→kh at the prescribed budgets.

## TC1889C · PROVED · Exact envelope and balanced control
For every fixed w≥1/8 the supremum over approaching sequences of limsup m(w) equals

    (M+U)/2 = T/2.

The same sequence realizes this limit at every such width. Always guessing plus survives every unital smoothing and gives the lower bound by B. SR1888B gives the matching upper bound. At M=5,L=1,T=6 normalized success tends to 3/5, a loss of 1/5 from raw success. The earlier width 1/(16 log 2) is below 1/8 and remains outside this equality theorem.

For exact label balance take a direct sum with a label-reversed copy, giving each summand half weight in the reference and retaining the corresponding scores. Separate gains, bottom masses and optimal classifier success average by block decomposition. Shared gain also averages: any record can be refined by the central summand without decreasing Fisher gain (Schwarz on merged outcome scores), and independent near-optimal records on the two blocks attain the average in the limit. The flow preserves the central flags. Guess plus on the first and minus on the second. This has identical success to the unbalanced construction and exactly equal total label masses. The flag is accessible side information. Neither construction proves phase sensitivity within an irreducible sector or electronic detector performance.

## TC1889D · NUMERICAL · Independent algebra controls
The [script](checks/control.py) checks the tilt, determinant signs, cancellation and budget identities on a rational grid of 361 pairs with m=1. [Output](experiments/control.txt). This does not simulate the chain limit.
