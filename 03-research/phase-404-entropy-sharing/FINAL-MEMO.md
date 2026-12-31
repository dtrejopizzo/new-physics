# CLOSED · The entropy cost of delaying the tag scale

## Record check

[403-1](../phase-403-uniform-tag-stability/FINAL-MEMO.md) reopens with the singular weight of [TAG3](../phase-401-tagged-recovery/FINAL-MEMO.md). [Source comparison](bibliography/). Priority OPEN. Use faithful normal states r≤K s on A and natural logs. One fixed tagged POVM E precedes disclosure of t. Its decoder is the population conditional mean at t. The cost integrates separate repeated experimental settings, not a probability distribution on settings. Write D for Araki entropy D(r||s) and Dm for the supremum of classical relative entropy over ordinary POVMs on A.

## ESH1 · PROVED · Exact cutoff identity for any record

For the blocks of E write a=s(E₀₀), h=r(E₀₀), b=r(E₁₁), c=Re r(E₀₁) as densities with respect to the sum of the first three measures. The first three are probability densities. Positivity gives c²≤hb by testing the real two-by-two matrix on rational vectors, and h≤K a. Set m=c²/b, zero where b=0. With e_E(t) the excess squared sign risk above the separately optimal risk, define

    P_E(B) = ∫₀ᴮ K(1+t)/(4t) e_E(t) dt.

The average record density is (a+tb)/(1+t) and the signed half-difference is 2 sqrt(t/K)c/(1+t). Completing the classical square and using TAG3 gives weighted excess

    R_A(t) − ∫ c²/(a+t b).

All zero-over-zero terms here are zero. Put D_B=∫₀ᴮ [R_A(t)−1/(1+t)] dt, so 0≤D−D_B≤1/B by TAG3. Integrating the record term first by positivity yields ∫m log(1+B b/a). On a=0 set every term multiplied by h or m to zero. Add and subtract the expression with m replaced by h to obtain

    P_E(B) = D_B − KL(h||a) + KL(h||(a+B b)/(1+B))
             + ∫ (h−m) log(1+B b/a).

Indeed h/a≤K makes both finite-cutoff KL terms finite. The last term vanishes on b=0 even if h>0. In particular at every cutoff P_E(B)≥D−Dm−1/B, since the top corner is an ordinary POVM. This does not require a finite outcome alphabet.

## ESH2 · PROVED · Infinite cost and its exact optimum

If h≠m on a set of positive measure then P_E(∞)=∞. On b>0 this follows from monotone divergence of the last term whenever slack occurs there. On b=0 with positive h mass it follows from the mixture KL. More generally this KL tends to KL(h||b), without any monotonicity assumption. For the lower limit use Fatou on the nonnegative density h log(h/q)−h+q for q=(a+B b)/(1+B). When KL(h||b) is finite, convexity in the second argument bounds the upper limit by the same value.

Consequently if m=h almost everywhere the exact cost is

    D − KL(h||a) + KL(h||b),

possibly infinite. Every ordinary POVM F on A gives a product record with the tag measured in the balanced real ± basis. Then a=s(F)/2 and h=b=r(F)/2 on each sign, c=±h, so the imbalance cost vanishes. Taking the supremum over F proves

    inf_E P_E(∞) = D − Dm,
    D − Dm − 1/B ≤ inf_E P_E(B) ≤ D − Dm.

This also proves Dm≤D directly from nonnegative excess. The infimum need not be assumed attained. The definition using all classical outcomes agrees with a supremum over finite partitions here: approximate the bounded likelihood ratio h/a by binning its range, then use uniform continuity of x log x on [0,K] for the conditional bin averages.

The gap is zero exactly under [SHT3](../phase-402-shared-tags/FINAL-MEMO.md)'s centralizer condition. Sufficiency uses the common optimal record. For necessity take records with integrated costs at most 2^(−j). Summability gives pointwise convergence of excess to zero almost everywhere by Tonelli. Choose three distinct positive scales there. The shared three-scale minimum is attained by SHT1 and equals zero. SHT2–3 apply. This proof includes type III and assumes domination. The positive definite matrix equality case is known, see the bibliography.

## ESH3 · PROVED · What can be certified from three nodes

Let δ in (0,1] bound all ordinary excesses from UTS2. The weighted integrand is at most K near zero by TAG3. Integrating this bound on (0,δ) and the uniform excess bound from δ to B=1/sqrt(δ) gives

    D−Dm ≤ 1/B + Kδ + Kδ [B−δ+log(B/δ)]/4
          ≤ (1+2K) sqrt(δ).

Use log(1/δ)≤2/sqrt(δ). This controls the optimized gap even if the tested record itself has infinite cost. The cutoff identity gives a stronger operational statement: replacing the record by its top-corner POVM and the balanced tag measurement costs at most P_E(B)+1/B on the entire axis, since D−KL(h||a)≤P_E(B)+1/B. The top corner is implementable on an ordinary input by fixing a fresh tag in its first basis state. No additional copy of that input is required.

## ESH4 · NO-GO · Uniform risk need not control the same record's integral

Take r=s and K=1. With probability η>0 erase the balanced tag outcome and flag this erasure. The lost gain is η·4t/(1+t)²≤η at every setting. Yet the weighted excess is η/(1+t) and the integral diverges. Even a perfectly known small erasure rate cannot remove it by classical decoding. This concerns a fixed readout, not impossibility of using another device.

For a finite nonzero example measure the tag in the real orthonormal basis with first vector (sqrt(3)/2,1/2). Then h=a=(3/4,1/4), b=(1/4,3/4), m=h. The penalty is log(3)/2. The [check](checks/sharing.py) brackets it by monotone right sums for the two separate decreasing terms (each starts at one) and the series for atanh(1/2). The first numerical check incorrectly reused TAG3's 1/B tail bound for this unbalanced record and failed. The corrected tail follows by writing the integrand as

    [Σ h_j²/(h_j+t b_j) − 1/(1+t)] / t

using Σ h_j=1. Equivalently the original integrand is 1/(1+t)−Σ h_j b_j/(h_j+t b_j). Subtracting the mean inside the numerator gives the exact integrand

    t/(1+t)² Σ (h_j−b_j)²/(h_j+t b_j) ≤ 4/[3(1+t)²]

since Σ (h_j−b_j)²/b_j=4/3. Thus the tail is at most 4/(3B) and the [receipt](experiments/sharing.txt) rounds each term down with total rounding allowance 10⁻⁸.

## OPEN

Can the same three settings yield a constructive approximate recovery channel through an ordinary classical record, with a quantitative bound for both original states? The current result prices optimal decisions and gives an ordinary POVM. It does not implement or test a re-preparation channel.
