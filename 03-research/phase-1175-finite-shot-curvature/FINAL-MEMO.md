# CLOSED · A finite-shot correction in the joint limit

## Record check

Reopen [1174-2](../phase-1174-sharp-visibility-coefficient/FINAL-MEMO.md). Keep the full one-way vacuum class, known P=p²s>0 fixed, t²=3/16 and let k=4t². Unlike [1169D](../phase-1169-radial-nuisance-law/FINAL-MEMO.md) condition on the number of coincidences. [Checks](checks/) and [screen](bibliography/).

## FSC1175A · PROVED · Joint limit

If visibility lies in [1−ε_N,1] with ε_N=o(N^(−1/2)), the full-disk minimax risk satisfies

    NPt² R_N = 1 − √(8/(NP)) + o(N^(−1/2)).

This is relative to the leading ideal asymptotic benchmark. It does not measure the difference between finite-sample known and unknown visibility risks. The [1174](../phase-1174-sharp-visibility-coefficient/FINAL-MEMO.md) coefficient takes the sample limit first.

## FSC1175B · PROVED · Count-conditioned estimate

Use floor(N/2)=n independent shots on each coordinate. Use equal head shares and opposite signs on each Pauli axis with the chosen quadrature phase. As in [1169B](../phase-1169-radial-nuisance-law/FINAL-MEMO.md), conditional on K coincidences the K product bits, ignoring axis labels, are independent with mean √k g x_j, g=(1+2v)/3. Here K is binomial (n,P), independent of x and v. Put g₀=1−2ε_N/3. For K>0 divide the bit sum by √k g₀(K+√K), otherwise report zero. Finally project the vector to the disk.

The conditional coordinate risk before projection is

    1/[k g₀²(√K+1)²] + x_j² [(1−g√K/(g₀(√K+1)))² − g²/(g₀²(√K+1)²)].

The bracket is nonpositive if |g₀(1+1/√K)−g|≤g/√K, ensured by g₀≥(√n−1)/(√n+1). At K=0 the constant alone bounds the error. For y=1/(K+1),

    1/(√K+1)² = y/(1+2√(y(1−y))) ≤ y−2y^(3/2)+6y²

by 1/(1+z)≤1−z+z² and √(1−y)≥1−y. Use E y≤1/[(n+1)P], E y^(3/2)≥(nP+1)^(−3/2) by Jensen, and E y²≤2/[(n+1)(n+2)P²] by y²≤2/[(K+1)(K+2)] and binomial index shifting. Thus

    R_N ≤ 2/(k g₀²) [1/((n+1)P) − 2/(nP+1)^(3/2) + 12/((n+1)(n+2)P²)].

This yields the upper expansion in A.

## FSC1175C · PROVED · Curvature bound for all one-way controls

Grant known perfect visibility. Write r=||x||≤1/√2 and B=I−k xxᵀ/2. For any single-shot classical information matrix I_x,

    Tr(B I_x B) ≤ P k (1+2r⁴).

Use the paired representation of [1171B](../phase-1171-disk-design-constant/FINAL-MEMO.md) at this point and mass weights of [1173B](../phase-1173-unit-visibility-rate/FINAL-MEMO.md). For tail share q, Bob axis n' and complex unit tail y, put s₀=|n'·y| and k_q=4q(1−q). The conditional binary mean is m=m₀+√k_q s₀ ξ with ξ the projection of x onto a unit real direction e. Indeed the two signal coefficients are the real and negative imaginary parts of n'·y. The offset satisfies |m₀|≤q(1−s₀²) by the area bound on the plane perpendicular to n'. Hence

    1−m² ≥ s₀²(1−k_q ξ²),

since q²(1−s₀²)+2q√k_q s₀ r ≤ q²+k_q r² ≤1 by square completion. Rows with no derivative contribute zero. The normalized contribution is at most

    (k_q/k) [1−k ξ²+(k²/4)r² ξ²]/(1−k_q ξ²)
    ≤ k_q/k + (16/3)|q−b|r² + (3/8)r⁴,

using k_q−k≤2|q−b| at b=1/4, k_q≤1 and denominator ≥1/2. The frame mean of q is b. Thus E(k_q/k)=1−(16/3)E(q−b)². Completing the square costs at most (4/3)r⁴, giving the claim. This proof prices the directional information rather than separately maximizing both coordinates.

## FSC1175D · PROVED · Integrated lower bound

Take prior density proportional to (1−2r²)^m on r≤1/√2 for integer m≥2. Then 2r² has density (m+1)(1−z)^m on [0,1], with R₂=E r²=1/[2(m+2)] and R₄=E r⁴=1/[2(m+2)(m+3)]. Let S be the joint score of observations and prior. Integration by parts gives expected inner product of the error with B S+div B equal to E Tr B, since the boundary density vanishes. The likelihood score has conditional mean zero and adaptive information adds. The prior term B∇log prior + div B has squared mean norm bounded in expectation by

    8m(m+1)/(m−1) + 6k + (9k²/4)R₂.

Indeed div B=−3kx/2, the prior score is −4mx/(1−2r²), B is contractive, and E[r²/(1−2r²)]=1/(2m), E[r²/(1−2r²)²]=(m+1)/(2m(m−1)). Thus Cauchy–Schwarz yields

    R_N ≥ (2−kR₂/2)² / [NPk(1+2R₄)+8m(m+1)/(m−1)+6k+(9k²/4)R₂].

Take m asymptotic to k√(NP/32). After normalization the losses k/(4m) and 8m/(NPk) sum to √(8/(NP)), with all remaining terms o(N^(−1/2)). This proves A.

## FSC1175E · NUMERICAL · 100000-shot enclosure

At N=100000, P=1/4, v∈[0.999,1], the finite inequalities with m=22 give

    0.00020912 < R_N < 0.00021010.

See the [rational receipt](experiments/finite.txt). These are vacuum-model bounds for squared complex loss, not a numerical estimate of the one-sixth coefficient. The ideal asymptotic leading term 16/75000 exceeds the entire interval, including when visibility is unknown. No claim is made for uncontrolled phases, different encodings or a real detector.

## Check correction

The first upper certificate missed the stated cutoff with a loose factor four for the second moment. The direct binomial shift bounds E[1/((K+1)(K+2))] by 1/((n+1)(n+2)P²), giving the factor two used above.

## Next decision · OPEN

Determine the actual finite penalty relative to a receiver told v, particularly at ε_N proportional to N^(−1/2). This requires comparing like finite budgets. Priority and hardware remain open.
