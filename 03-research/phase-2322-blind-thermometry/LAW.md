# Estimating the temperature inside the calibration budget
## Record check
[2308](../phase-2308-centered-sea/LAW.md) allowed a changing sea on a different injection interface. [2096](../phase-2096-thermal-reference/LAW.md) fixed the temperature. Project and context searches for unknown temperature, temperature determinants and cross ratios found no direct transfer for [2321](../phase-2321-shape-transfer/LAW.md). [Screen](bibliography/). The rank test and the allocation below are analytical choices.

## BT2322A · CONDITIONAL · Contract
Keep [2312 A](../phase-2312-weak-calibration/LAW.md) with common unknown stationary θ in a known nontrivial compact interval [l,u] inside (0,∞). The Fermi energy origin is known. Use either the separate shape classes of 2321 or the complex Lipschitz class with slack of [2315 A](../phase-2315-hidden-carrier/LAW.md). The estimator knows the class. Preserve the two public epochs, private controls and aggregate floors. Write α(t)=arctan(t)/π. Bounds suppress fixed powers of log n.

## BT2322B · PROVED · A profile-independent zero
On one rail let F be the actual fixed profile and β_i=η_i |g_i|². For a trial temperature t use [2312 D](../phase-2312-weak-calibration/LAW.md) with the candidate sinh multiplier. The delta term vanishes, and the product remaining after cancellation of the principal value is the ordinary kernel

    F(x) conj(F(y)) R(t,θ,x−y),
    R(t,θ,z)=(θ/t) sinh(πtz)/sinh(πθz),   R(t,θ,0)=1,

times β_i. Take two nonnegative smooth unit-mass anchors on small disjoint interior intervals at fixed center separation d>0. Denote by B(t) the two by two matrix of their integrated kernel products before β_i. At t=θ it has rank one. Moreover uniformly

    c |t−θ| ≤ |det B(t)| ≤ C |t−θ|.

For point anchors the determinant is the product of squared center moduli times 1−R(t,θ,d)². Its t derivative is strictly negative and bounded away from zero by compactness because πd coth(πtd)−1/t>0 (differentiate x cosh x−sinh x). Both B and its derivative approximate the point versions uniformly to O(anchor radius) by the fixed Lipschitz bound and smooth extension at z=0. Hence so does the determinant derivative. Choose a sufficiently small fixed radius. The first diagonal is also bounded above and below by positive constants uniformly. This proves the claim without point observations.

## BT2322C · PROVED · A stopped thermometer
Write λ_i=β_i β'_i for the two rails, β'_i≤L, and let Σλ_i≥f n in the calibration epoch (absorb epoch proportions into f). Estimate every B(t) times the same accumulated β. To do this expand the two real exponential factors of the sinh difference in scaled aperture monomials through degree ceil(C log n) each. The anchor times monomial tests vanish at the endpoints, have bounded height and logarithmic slope. The coefficient absolute sum is uniformly bounded by the exponential series and l>0. The discarded tail is ≤n^−12 in operator pairings by the contraction of the true covariance and the factorial remainder. Randomly choose one anchor pair and pair of powers uniformly with inverse probability weights. Apply complex polarization and the strength interpolation of 2312C, independently of the current predictable nuisance. Thus every raw moment has polylogarithmic range and conditional mean β_i times its fixed true covariance moment up to negligible bias.

Uniformly over prefixes, all summed moment errors are O(√n) up to logs with failure O(n^−8), by bounded martingale tails and a union bound. The coefficient sum transfers this simultaneously to every candidate t. Hermitize the estimates. With b a known positive lower bound on B₁₁(l), stop at the first crossing of b f n/(4L) by its accumulated estimate, returning a fallback on exhaustion. On the good event the stop occurs, the overshoot is polylogarithmic, and the consumed β sum S is of order n and at most f n/(3L) eventually. Thus at least two thirds of the required product mass remains. This budget works even if all active trials are late.

Divide the stopped matrix sum by n. Its determinant approximates (S/n)² det B(t) uniformly to O(n^−1/2) up to logs by boundedness. Minimize the absolute estimated determinant on a mesh of spacing at most 1/n including both endpoints. By B the chosen t satisfies Δ=|t−θ|=O(n^−1/2) up to logs. No calibration data from before the stop need be reused. Subsequent martingale bounds apply from this stopping time, counting failed mass tests as fallback on the global exceptional event. They require only the remaining mass and the original deterministic horizon as an upper bound.

For blank-only thermometry this power is sharp. Fix nominal gains and profiles and compare two interior temperatures separated by c/√n. The derivative of the square root of the logistic multiplier is uniformly bounded on the full frequency line on this compact interval by its exponential tails. The click square root is the norm of that multiplier applied to the fixed capture row, hence Lipschitz uniformly over settings. The complement square root is likewise Lipschitz by the action cap. Conditional squared Hellinger distances are O(c²/n) for both independent blanks combined. Telescoping affinities over adaptive histories gives squared Hellinger O(c²), hence total variation below one half for small c. Nearest-temperature testing then gives worst expected absolute error at least a constant times n^−1/2.

## BT2322D · PROVED · Calibration stability
For any two tests the candidate rank query differs from the true rank query by at most CΔ times the product of their L¹ norms before gain scaling, since R−1 is uniformly O(Δ). The distinction between the two classes matters.

For [2314 B–G](../phase-2314-detail-sketch/LAW.md) every profile query pairs one test with a fixed anchor a. With candidate cancellation the effective normalized profile is exactly

    G_t(x)=F(x) ∫ a(y) conj(F(y)) R(t,θ,x−y) dy / B_aa(t).

Here B_aa denotes the corresponding anchor square. It is positive and bounded below for small Δ. This profile differs from the true anchor-normalized G by O(Δ) in Lipschitz norm since the z derivative of R−1 is O(Δ). The common monitor uses the product of the two modified anchor squares. Thus the entire sketch proof applies to G_t with enlarged fixed bounds, conditional on the initial record. On the signal legs returning to G adds O(Δ) error per bounded probe up to logs by the modulus floor and bounded implemented corrections. This avoids charging separate errors for every sketch coefficient.

For the restricted profiles, retain the true G throughout. Normalize scores in [2320](../phase-2320-drift-calibration/LAW.md) by the true anchor monitor in the analysis. Its measured conditional mean differs by O(Δ) times the gain factor. Every normalized low coefficient has extra bias O(Δ), since the local normalized tests have bounded L¹ norms up to logs. The same applies to the adjacent anchor ratios in 2321C whose denominators stay separated from zero. Accumulating along O(log n) anchors costs only logs. High scores in 2320C use the actual sea directly without a candidate cancellation. Their tail estimates hold uniformly using u as temperature upper bound. The only additional high-index error is the common monitor scaling O(Δ) times a bounded coefficient. Stopping thresholds can use half the known lower bounds. Thus at any resolution k≤n^(1/4) the additional local synthesis sup error is O(kℓ Δ) up to logs (including low terms since kℓ≥1), physical slope error O(k² Δ), and overall L² error O(k Δ). For the 2320 pilot choose the final pilot resolution smaller than n^(1/4) by sufficiently many log powers as in 2321B, making this smaller than any fixed multiple of 1/k. For the 2321 refinement the additional directional error is O(Δ) up to logs by the absolute Fourier summability estimate in 2321D, including the factor ℓ from integration. Hence both the refinement slope allowance and directional accuracy survive. These conditional bias statements concern the predictable parts of stopped scores; the centered variance bounds are unchanged because the candidate belongs to the fixed compact interval.

## BT2322E · PROVED · Transfer and powers
The flag-weighted signal estimates use the actual matched blanks, so their mean before the inverse is still based on X_θ=H_θ ρ H_θ as in [2309](../phase-2309-heralded-pair/LAW.md). Apply the candidate [2311 C–E](../phase-2311-thermal-power/LAW.md) inverse directly to this X_θ. Its input has the same positive-frequency and derivative bounds by multiplier contraction. On positive frequencies the one-leg inverse multiplier is 1+exp(−ω/t). Its t derivative is bounded uniformly for ω≥0 and t≥l. Thus the full candidate inverse applied to the true filtered source differs from the desired bare source by O(Δ) in trace norm, by telescoping bounded tensor factors against the unit trace input. Aperture restriction is contractive and the target trace floor preserves this order on normalization. This comparison is made before truncation, so no spurious exponential penalty multiplies Δ here.

The 2311 truncation bounds are uniform on this compact interval (imaginary height between 1/u and 1/l). Conditional on the chosen candidate the same tuple cutoffs, signal timing and normalization of 2321G and 2314G apply by D. Since |α(t)−α(θ)|≤Δ/π and Δ log n tends to zero on the good event, the adaptive upper exponents at each true θ are

    separate shape classes    min(1/10, α(θ)/2),
    complex class with slack  min(1/10, 2α(θ)/5).

The corresponding fixed-temperature lower bounds of 2311F, 2310F and 2315B remain valid on each slice. The minimax power over the whole interval is obtained at l. No uniform claim down to zero temperature, moving edge, drifting bath or arbitrary occupation law follows.

## BT2322F · NUMERICAL · Controls
[Checks](checks/control.py) test finite determinant perturbations and stopped activity budgets. They do not replace the derivative or statistical arguments. Priority open.
