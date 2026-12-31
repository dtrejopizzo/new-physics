# CLOSED · Two imperfect references and a paid second read

## Record check

[730-1](../phase-730-calibrated-design-order/FINAL-MEMO.md) assumed trusted standards. Route 412-1 treated a different reference. Searches covered imperfect standards, nondemolition, unknown purity and self-calibration. [Search limits](bibliography/README.md). The effective calibration columns, one-percent tolerance and boundary argument followed analysis. No priority or device claim.

## PRS1 · PROVED · What identifies the readout

Use the stationary repeatable signal experiment of CAD1. Write l=d and h=d+η for conditional click probabilities at latent occupations zero and one. Thus 0≤d≤0.001, η≥0.9 and h≤1. Instead of known standards, use two independent sources of reference occupations. Their unknown constant probabilities of occupation are r₀∈[0,0.01] and r₁∈[0.99,1]. On each reference preparation read the **same** occupation twice without changing it. Conditional on the occupation the two errors are independent with the same l,h. The pair is one indivisible experimental action costing two trials, with no stopping after the first bit. Signal actions cost one and are read once. All actions use fresh preparations. Classical feedback is free between actions. There are no extra calibration displays or trusted standards.

For reference j let U=(Y₁+Y₂)/2, V=Y₁Y₂. Their expectations m_j,k_j satisfy

    m_j=l+r_j η,      k_j=(l+h)m_j−lh.

Thus m₁−m₀≥0.882. The slope and intercept of the line through the two moment points determine l+h and lh. The ordered roots recover l,h with separation at least 0.9, then the two purities follow. This uses simultaneous control of the same hidden bit, not two fresh draws from its marginal law.

A single read of each preparation identifies only m₀,m₁ from the references. For interior parameters, small changes of l,h compensated by r_j=(m_j−l)/η preserve both. The same failure occurs for unrestricted conditional error dependence, which permits Y₂=Y₁. With exactly two independent signal slopes put their physical intercepts in c and slopes in the rows of B. Keeping their mean vector p fixed, set z=B⁻¹((p−l 1)/η−c). At interior z, varying l with η fixed moves z while keeping it in the disk for small changes. All adaptive laws then agree by induction. This failure need not extend to a richer family of signal means spanning the nuisance directions.

## PRS2 · PROVED · The calibrated design norm for pairs

Retain θ=(d,η,x), x=ηz and G=(0,−z,I₂)/η from CAD1. Denote the full parameter by ξ=(θ,r₀,r₁). Signal columns and standard deviations are unchanged. For each pair define the scalar statistic with coefficients frozen at the design point

    W=[V−(l+h)U+lh]/η.

Its expectation is zero for either latent occupation. Keeping the coefficients frozen, the derivative of its expectation with respect to θ is the column

    t_j=(2r_j−1, r_j, 0, 0)ᵀ.

Indeed the conditional expectation at click probability p is (p−l)(p−h)/η, whose derivatives at l,h are −1,+1. Its derivative with respect to either purity is zero. The conditional variance at p=l or h is

    D(p)=v(p)/2 + v(p)²/η²,    v(p)=p(1−p).

Expand the numerator in the two independent centered bits. The coefficients of the linear terms after division are ±1/2 and the centered product has coefficient 1/η. The terms are orthogonal. Write σ_j²=(1−r_j)D(l)+r_j D(h).

Define L(ξ) by the CAD1 coefficient constraint Σ a_i t_iᵀ=G using these two effective columns and the ordinary signal columns. Minimize

    Σ_signal σ_i ||a_i|| + Σ_pair √2 σ_j ||a_j||.

With C=sup_ξ L(ξ), the minimax squared disk risk satisfies lim N R_N=C² over arbitrary adaptive policies of total cost N. Here and below limits are as N tends to infinity. In particular, the factor √2 charges both reads. The following details justify the reduction even when purities are unknown.

### Lower bound

At an interior ξ use the full six-dimensional parameter and all action outcomes. For a pair, symmetrizing any statistic in the two labels preserves its mean and its derivatives and cannot increase variance. Centered symmetric functions are spanned by U−m_j and W, since the three counts have positive probabilities and the quadratic term is independent of the linear one. The purity derivative of the former is η and that of W is zero. Only this action contains the nuisance r_j.

More explicitly, choose a two-by-four supporting matrix D for the displayed norm at G as in CAD1. On signal columns ||D t_i||≤σ_i, and ||D t_j||≤√2 σ_j for pairs. Extend D by one vector column per purity. For pair j choose its new column so the extended D applied to the full expectation gradient of U equals Cov(U,W) D t_j /σ_j². This is possible because the purity derivative is η. Applied to the frozen W gradient the result remains D t_j. Consequently the extended D applied to the pair likelihood score equals W D t_j /σ_j² in mean square: both are centered symmetric functions with identical inner products against U−m_j and W. Its expected squared norm is ≤2. Signal scores still cost at most one in squared norm. The derivative pairing with the target is unchanged.

Now use the six-dimensional interior cube prior and integration by parts from CAD1. At fixed center these projected score bounds hold up to a multiplicative 1+o(1) uniformly on shrinking cubes by continuity, the common interior signal probability floor, bounded signal columns and the two finite pair laws. Conditional scores add orthogonally up to the cost cap, padding stopped histories with no observation. A cube of half-side N^(−1/4) gives negligible scaled prior contribution. Hence liminf N R_N≥L(ξ)² at every interior point.

For completeness, move first from an arbitrary boundary θ to θ_s=(1−s)θ+s θ_int at fixed purities. Signal standard deviations at θ_s dominate √(1−s) times those at θ. Each conditional variance v(p_s)≥(1−s)v(p) and η_s/η≤1+s/0.9. Thus D(p_s)≥(1−s)² D(p)/(1+s/0.9)². Effective columns do not change. The two pair columns have determinant r₀−r₁ in their first two rows and, with two independent signal slopes, form a uniformly invertible basis. Correcting G by O(s) costs O(s). These facts give L(θ,r)≤liminf L(θ_s,r). With θ_s fixed interior, both pair deviations are bounded below uniformly over purities. Hence their coefficients in near-optimal representations stay bounded. Moving purities from the boundary into the interior and transferring back changes the pair columns and costs continuously, with vanishing constraint error corrected by the same basis. This proves the required interior supremum without dividing by a zero variance.

### Attainment

Spend order N^(2/3) trials on both paired references and two independent signal settings in fixed positive proportions, charging two per pair. A pilot estimator of ξ has uniform fourth moment of error O(N^(−4/3)). Indeed average the bounded U,V and signal bits. The fourth-moment bound in CAD1 applies separately to each coordinate. The inverse from PRS1 on feasible moment vectors is uniformly Lipschitz by the slope denominator and root gap, followed by a fixed signal matrix inverse. One may first minimize moment distance over a finite N⁻¹-net of the compact parameter set, using the forward map's bounded derivatives and deterministic tie breaking. This avoids taking roots of infeasible data.

At the pilot point use a finite design with cost fractions π_i. Its scaled variance is Σ cost_i σ_i² ||a_i||²/π_i, minimized in the limit by fractions proportional to √cost_i σ_i ||a_i||. As in CAD1, for any ε>0 one finite cover suffices to keep this below C²+ε, correcting coefficients locally through the four-action basis and assigning positive fractions to its labels. The finite cover bounds coefficients and reciprocal fractions. Allocate floor(remaining trials times π_i /cost_i) actions per label. The finite rounding loss contributes O_ε(1/N) to scaled variance for large N.

Add to the pilot target the sum of coefficient vectors times centered empirical signal means and empirical W means frozen at the pilot. Their first derivative matches the full target gradient, including zero purity columns. The conditional bias is O_ε(||ξ̂−ξ||²) by bounded second derivatives. The scaled conditional variance differs from the pilot design value by O_ε(||ξ̂−ξ||) plus the vanishing pilot fraction and rounding terms, by bounded smooth moments. Projection and the pilot fourth moment prove limsup N R_N≤C²+ε. Send ε to zero.

## PRS3 · PROVED · The mirror saving survives one-percent impurities

Use the same common signal action class and reflected coordinates as CAD2. On shifting the signal intercepts by −δ_i the missing gain column is restored by the difference of the two effective pair columns:

    (1−2r₀)t₁ − (1−2r₁)t₀ = (r₁−r₀) e_η.

Here the first coordinate cancels and the second is r₁−r₀. Thus the extra cost per unit norm of the missing gain vector is bounded by (√2 σ₀+√2 σ₁)/0.98. The uniform bounds D(l)≤0.000502 and D(h)≤0.055 follow from v(l)≤0.001, v(h)≤0.09 and η≥0.9. Hence

    √2 σ₀ ≤ √(2(0.000502+0.01·0.055)) < 0.046,
    √2 σ₁ ≤ √(2·0.055) < 0.332.

The combined cost is below 0.386. On [0,0.301] the Bernoulli standard deviation increases by at least 0.432 times any probability increment since 0.398/(2√(0.301·0.699))>0.432. As in CAD2 the net root cost drops by at least

    (0.432·0.9−0.386) Σ_signal δ_i ||a_i|| ≥ 0.0014,

using Σ δ_i ||a_i||≥1/(2η)≥1/2. Taking infima and suprema gives C₁₀≤C₀−0.0014. These are scaled root risks in the asymptotic limit, not percentages. The constants are conservative and do not supply a 100000-trial verdict.

## Next dependency

Test common back-action or conditional readout correlation. Without a trusted dependence model PRS1 has an exact ambiguity for the two-signal experiment. Physical feasibility requires nondestructive standards, known transfer and priced preparation and reset. This does not close any full pillar or the priority audit.
