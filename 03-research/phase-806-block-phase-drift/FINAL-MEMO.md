# CLOSED · The information price of resetting a phase reference

## Record check

[805 CPF2–3](../phase-805-collective-phase-frontier/FINAL-MEMO.md) bounds single-attempt passive records. [779 LPM2–4](../phase-779-local-pair-minimax/FINAL-MEMO.md) supplies the spatial problem and packing. [662](../phase-662-blind-drift/FINAL-MEMO.md) randomizes gain standards. Here a phase nuisance rotates the signal and can cancel the entire first harmonic. [Search limits](bibliography/README.md), [checks](checks/drift.py), [receipt](experiments/drift.txt). The weighted polynomial comparison below was developed during analysis. Priority OPEN.

## BPD1 · PROVED · A block information law

Use N attempts grouped by known consecutive boundaries every m shots, 1≤m≤N, possibly with a shorter final block. Use the fixed transfer and duration of CPF2. Each fresh disk input has unit coordinate exp(i(θ+δ)), where θ is the requested phase difference and δ an arbitrary additive offset common to the block. This rotates the **relative** phase after the original common offset twirl. A paid pilot has θ=0 with the same offset and response. No absolute reference is available. Conditional on the field and offsets, shots are fresh. Arbitrary classical adaptive passive programs of CPF1 and endpoint choices are allowed, with counting after each attempt. No joint quantum storage. Fix T, the CPF2 optimal midpoint trace per shot, in [0,1]. Allow known hardware parameters for design.

For m≥2 put

    B = N T min(1,mT).

The minimax squared chord risk for one unknown continuous angle is comparable to min(1,1/B). For the LPM1 unit Hölder field of exponent β on the circle with edge range h and integrated squared chord loss modulo one global rotation, it is comparable to

    min(1, B^(−2β/(2β+1)) + 1/(B h²)).

Constants can depend on β. At m=1 both risks have constant order since independent uniform offsets erase every input dependence. The same holds for T=0. These lower bounds average over deterministic nuisance sequences and therefore apply to worst-case sequences. The crossover is in rates, not an exact jump at mT=1.

## BPD2 · PROVED · Paid construction

Take k=min(floor(m/2),ceil(1/T)) for T>0. In each complete block form floor(m/(2k)) groups of k pilots and k identical target queries each. Discard leftover shots. CPF3's Z has mean κV times the rotated unit phase and second moment 4V, T=κ²V. Multiply the target mean by the conjugate pilot mean and divide by (κV)². The result has the required edge mean with no offset and second moment

    [1+(4/T−1)/k]².

The bound follows by independence and is an equality with the CPF3 random axis. Known normalization is unnecessary when projecting products of edge averages to phase. The group count n is at least N/(8k), since each floor loses at most half. As min(1,mT)/3≤kT≤2, the second moment is ≤36/(kT)² and n(kT)²≥B/24. These bounds hold conditionally for every offset sequence.

Averaging groups and normalizing gives the scalar upper rate. For the field use LPM2 with independent groups as queries. Explicitly use K=ceil(1/h) anchors and M a multiple of K rounding B^(1/(2β+1)) upward. In the nontrivial regime B≫K² take floor(n/(2K)) groups per successive anchor edge and floor(n/(2M)) per bin-to-anchor edge. The product along a path has correct mean and second moment at most exp(C(K²+M)/B) by independence. Normalizing costs at most four times the mean square error. Bin approximation costs O(M^(−2β)). If the displayed budget or allocations are too small, a constant-risk estimate suffices after increasing the rate constant. In particular the construction prices phase calibration, assuming a known order for T when batching.

## BPD3 · PROVED · Adaptive block converse

Give each block a fresh independent uniform offset. Fix a past history and compare a base field with alternatives j. At every possible query let Δ_j denote its phase change with Σ_j Δ_j²≤D² uniformly. For the tent flips only two endpoints can contribute. We show that the sum over j of conditional squared Hellinger distances (integral of squared square-root difference, without half) for a block of length l≤m is bounded by

    C D² lT min(1,lT).

For lT≥1 reveal the offset. CPF3 bounds conditional squared distance by TΔ_j²/2. To sum under adaptation one may use the following one-sided argument instead of changing histories across alternatives. For each j stop just after the first likelihood ratio against the base leaves [1/4,4], or at block end. The squared Hellinger distance of the stopped experiment telescopes as the sum of conditional squared distances weighted by the geometric mean of the two prefix laws (expand the affinity recursion). Before stopping the weight is at most twice the base law. On exit the two prefix masses a,b satisfy a+b≤5(√a−√b)², including singular exits. Continuing can contribute at most a+b on that subtree. Hence the full distance is at most five times the stopped distance. Summing under the single base law gives the bound. Forgetting the offset contracts distance.

For 0<lT≤1 use the midpoint outcome law at every node as reference, including any random program seed. Each likelihood factor is

    1+f_j,    f_j=a cos(δ+θ_j−φ),    0≤a≤1.

The observable outcome determines a and φ at the node independently of the field. In conditional midpoint expectation E, E f_j=0 and E a²≤T by CPF2, including pilots. Index 0 is the base. For complex z define F_j(z)=∏(1+z f_j) along the transcript at fixed δ. Let W=∏(1+a²). The actual likelihood L_j is the uniform δ average of F_j(1). Pathwise L_j≥1/W. Indeed write a=2b/(1+b²), 0≤b≤1, so that each factor is |1+b exp(i angle)|²/(1+b²). After multiplication the constant coefficient of the analytic polynomial is one, hence its mean squared modulus is at least one, and b≤a. In particular rare unit visibility is allowed.

Set R=(lT)^(−1/2)≥1. On |z|=R the following conditional bounds hold at each node with w=1+a² and g_j=f_j−f_0:

    E w|1+z f_j|² ≤ 1+5R²T,
    |E w(1+z f_j) conjugate(z g_j)| ≤ 3R²T |Δ_j|,
    E w|z g_j|² ≤ 2R²T Δ_j².

Expand and use centering, |g_j|≤a|Δ_j|, w≤2. Thus E W |F_0|²≤exp(5) through the block (use the corresponding prefix products). The next difference is the previous difference times 1+z f_j plus F_0 z g_j. Squaring and using 2xy≤x²+y² shows the weighted sum of squared differences grows by a factor at most 1+8R²T plus an additive 5R²T D² exp(5) at each step. Starting from zero gives ≤5 exp(13)D². All expectations here use the common midpoint history law, so branching does not multiply the number of alternatives.

Average the difference vector over δ. Its weighted squared norm satisfies the same bound by Jensen. Its constant and linear coefficients vanish identically since the history is fixed in the reference experiment. Divide by z² and use the maximum modulus principle in the weighted L² space (test against each unit vector). At z=1 the squared norm is at most 5 exp(13)D²/R⁴. As (√L_j−√L_0)²≤W|L_j−L_0|², this proves the weak-block bound.

Apply the same stopped comparison at block boundaries, now without revealing offsets, to sum over all blocks under the base history law. This yields total squared distance summed over alternatives at most C D²B. For a single angle separation c min(1,B^(−1/2)) the total variation is at most 1/2 for sufficiently small c, giving the scalar lower bound. For the LPM4 sinusoid use amplitude c min(1,1/(h√B)), whose query changes are bounded by 2πh times amplitude. For the M disjoint signed tents of LPM4 take M=ceil(max(1,B)^(1/(2β+1))) and peak c M^(−β). At each vertex Σ_j Δ_j²≤8c²M^(−2β). Average squared distance per flip is ≤8C c²B/M^(2β+1). Choosing c small gives average variation ≤1/2. The LPM4 quotient separation and nearest-vertex argument give the smoothness lower bound. Both alternatives include the same zero pilot. This establishes BPD1.

## BPD4 · NUMERICAL · Finite budget illustration

For one angle only, use the ideal CPF3 example T=560/4369, N=100000. Using whole half-block averages k=floor(m/2) instead of the spatial batching rule, the upper bound is four times the group variance divided by the complete block count. The rational receipt gives less than 0.079 at m=2 and less than 0.0051 at m=1000. These are bounds on squared chord loss, not observed errors or a certified advantage over all hardware. Each attempt uses four input slots. The code checks grouping constants and the polynomial factor inequality on finite grids. It does not verify the analytic converse.

Next test whether offsets varying within a block can be handled without an exact repeat, and whether random pilot placement removes a systematic error floor.
