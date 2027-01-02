# Local parity-resolved windows
## Record check
[Design](DESIGN.md), [screen](bibliography/), [WT](../phase-2410-weighted-tolerance/LAW.md), [MM](../phase-2408-monitored-mixing/LAW.md). The five window choices and asymptotic comparison are post-design. The finite design is selected by analytic bounds, not sampled outcomes.

## LB2411A · CONDITIONAL · Access
Keep WT, including even D=1024, independent η=.85 erasures, known phase settings, the same 28802 clock and N=15000. Replace each final index by a deterministic local symbol. An active interval splits into its two parities; outside the union of active intervals use one overflow symbol. A separate erasure symbol is optional because either overflow or loss gives score zero. All trials count. This is a grouped site POVM (sum the orthogonal site projections); no physical wiring, smaller aperture or lossless aggregation circuit follows. Assume reflection about D/2 permutes active symbols and preserves overflow. Use identical encoders on both arrays.

## LB2411B · PROVED · Aggregated score
Write n=2D, B=binom(n,D), b_i=binom(D,i). At the origin of the uniform limit MM gives joint mass
    p_ij=b_i b_j (i+j)! (n−i−j)!/(n+1)!
and derivative p_ij w_(i+j)= (−1)^(i+j) b_i b_j/[(n+1)B] for one quadrature. In each active rectangle A×C use v_AC=(sum of derivatives)/(sum of masses), zero elsewhere. This is the conditional mean of the full score on that cell. It has modulus ≤1, its sign agrees with parity, and v is invariant under simultaneous reflection. Put J=Σ p_ij v_ij²=Σ p_ij v_ij w_(i+j). It is the contribution of active cells to Fisher information before erasure, hence a lower bound on the information in the grouped record. Cells corresponding to overflow can have nonzero derivatives; no optimality for this convention is assumed.

## LB2411C · PROVED · Finite guarantee
Replace w by v and I by J in the WT estimator. On a clean MM trajectory, the quadrature coefficient in E v is [p(1−p)]^D times Σ v_ij (−1)^(i+j)b_i b_j, nonnegative. Its uniform mean is J. The phase-averaged second moment is an even polynomial in 1−2p by reflection, nonnegative with uniform mean J. Thus WT's relative harmonic error δ applies unchanged. For mixed clocks MP2409C leaves the same one-dimensional diagonal B₀ in the cross term. The coefficient multiplying the conditional amplitude square rescales from (n+1)I to (n+1)J by the clean trajectory formula. Hence WT's gain g and bias bounds are identical, and |v|≤1 gives the same second-moment argument. In particular with q=γT and L=6.1 as an upper bound, define
    lo=(1−q)(1−δ/2−δ²/2)−qL,   hi=1+δ/2+qL.
In the checked range 0<lo≤√g≤hi. The risk bound is
    4[J(1+δ)+2q]/(Nη²J²) + max(1−lo²,hi²−1)².
Projection onto the disk and the four phase settings remain essential to this guarantee. No assumption that the local records are sufficient under mixed clocks is used.

## LB2411D · PROVED · Bounded alphabet for fixed fractional information
For any fixed loss tolerance ε in (0,1), a number of symbols independent of D suffices for J≥(1−ε)I in the uniform origin experiment. Keep |i−D/2|≤A√D on each side, and partition into symmetric intervals of diameter ≤h√D with separate parity labels. At most 2(2 ceil(A/h)+1)+1 symbols suffice by using a center singleton when present and equal-width reflected half-intervals with consistent tie rules.

The discarded information is bounded by Σ_out p_ij |w_(i+j)|. This is C=4^D/[(2D+1)B] times the outside probability for two independent Bin(D,1/2) variables, at most 4C exp(−2A²) by Hoeffding. Moreover C/I=4^D B/binom(4D,2D)=product from k=D+1 to 2D of 2k/(2k−1)≤2 by comparison with k/(k−1).

For D≥16A² and A≥1, active sums satisfy |s−D|≤2A√D. Consecutive log absolute weights differ by |log((2D−s)/(s+1))|≤(8A+2)/√D using the minimum argument D/2. Thus in any active rectangle the ratio of largest to smallest absolute weight is at most exp((16A+4)h). Parity fixes the sign, so pointwise |v−w|≤[exp((16A+4)h)−1]|w|. The loss on active rectangles is exactly the weighted squared projection residual by B. Therefore
    1−J/I ≤ 8 exp(−2A²)+[exp((16A+4)h)−1]².
Choose A large then h small; encode the finitely many smaller D exactly. This preserves a fraction of the available information, not a uniform absolute precision as D grows.

## LB2411E · NUMERICAL · Two budgets
For offsets from 512 keep −45 through 45. The center interval is −3 through 3; on each side take seven adjacent intervals of six sites. Each interval contributes two parity labels. With overflow and erasure there are 32 codes per detector. Active cells retain more than 99.25 percent of the full origin information and C gives disk risk below .020 at γ≤10⁻⁸. With center −5 through 5 and three intervals of ten per side, 16 codes including overflow and erasure retain over 96.47 percent and certify risk below .0205. The four-bit bound does not settle whether four bits can attain .020. The five-bit score needs both local symbols and the known phase setting; the transmitted codes alone are not a full detector cost model.

## LB2411F · NO-GO · Exact losslessness
In the uniform origin experiment every pair of sites has positive mass. For independent local encoders (also conditional on disclosed public randomness), Fisher equality requires the raw score to be constant conditional on each message pair, by the conditional-variance identity. If the first encoder assigns a common output with positive probability to distinct i,i', hold the second site at zero and fix any of its possible outputs. Both scores w_i,w_i' would have to coincide, impossible since absolute weights strictly increase up to D. The same holds on the other side. Thus each side needs at least D+1 distinct symbols on successful detections for exact equality, even with local randomization. This is conditional on coincident detection; an independent public seed cannot help since the loss is nonnegative for each seed. It is not a lower bound for approximate estimation.

## LB2411G · NUMERICAL · Replication
[Exact script](checks/control.py) rounds each nonnegative active Fisher contribution down to a multiple of 10⁻¹⁵. The risk upper bound decreases in J. [Results](experiments/control.txt) list active plus overflow counts excluding erasure. Priority open.
