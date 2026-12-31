# CLOSED · A preparation uncertainty cost inside the information frontier

## Record check

[1033](../phase-1033-absolute-transport-frontier/FINAL-MEMO.md) route 1033-1 reopens under a source duration cap. Use [1028](../phase-1028-thermal-source-rotation/FINAL-MEMO.md) for capture and [1023](../phase-1023-calibrated-soft-phase/FINAL-MEMO.md) for calibration. [Design](DESIGN.md), [search](bibliography/), [checks](checks/duration.py), [receipt](experiments/duration.txt). The optimized duration comparison and elementary strict bounds were added during analysis. Priority OPEN.

## DTL1 · PROVED · Preparation functional

Use ATF1–4 with fixed positive temperature, matched loss η>0, q∼1/L as there, price cap e, c=1 for symmetric S or c=3/2 for occupied P. Let f be the outgoing line column from the memory and g=f/||f||. Require ||g'||₂≤H on the entire line, including zero extension for positive-only access. By Plancherel this is the RMS time about the aperture center in aperture units. It constrains the prepared column, not every actuator or the duration of an experimental cycle. Define

    a=e/(2cq),    τ=aH,    J₀,s=η s e L F_k(q,D)/(2πc).

Here s=1 denotes the positive half-line and s=2 the whole line. Define C_s as the infimum of ||u'|| ∫|y| |u(y)|² dy over unit H¹ profiles of that support with finite first moment. The positive case has zero trace at zero. The signed case does not.

These constants are positive and attained. Dilation allows ||u'||=1. A minimizing sequence then has tight mass by its bounded first moment and local L² compactness by the H¹ bound. Its strong L² limit has norm one, derivative norm at most one and no greater first moment. A smaller derivative norm would allow dilation to lower the moment. Positivity also follows from ||u||∞²≤2||u'|| for unit profiles by integrating the derivative of |u|². Compact smooth profiles approximate the infimum by cutoff followed by mollification, shifting slightly to the right first on the half-line. Equivalently the form infimum λ_s of ||u'||²+∫|y||u|² equals 3(C_s/2)^(2/3) by minimizing over dilations. This is the linear-potential Airy variational problem. No tabulated zero is needed.

On the half-line |u(y)|²≤y||u'||². Integrating the probability tail lower bound 1−r²||u'||²/2 up to √2/||u'|| gives C₁≥2√2/3. On the line the normalized profile proportional to exp(−y²/2) gives C₂≤1/√(2π) by Gaussian integration. Thus C₂/C₁<9/20. These are comparison bounds, not exact evaluations.

## DTL2 · PROVED · The lost fraction

For τ tending to a finite τ₀>0, the leading optimum over all ATF preparations satisfies

    sup J / J₀,s → 1−C_s/τ₀       if τ₀>C_s.

Below C_s there are eventually no admissible preparations. At equality any feasible sequence has vanishing normalized information. If τ diverges the ratio tends to one. Here J uses a single mode at receiver bandwidth D≥π, or arbitrary local records for D infinite.

To prove the converse, first ||f||²=2q+O_k(e). The incoming line row has this same mass by unitarity. Its vacancy-weighted mass is q, and the error in replacing V by 1/2 is O_k(e) since |V−1/2|≤C_k min(|y|,1). For S the incoming absolute moment is bounded by e by cut balance. For P its truncated moment is bounded by a constant times e by integrating b(t) over |t|≤1 as in ATF1. The ATF2 argument also controls the full neighborhood |x|≤δ², δ=1/L, without its lower cutoff: c times the outgoing absolute moment there is at most (1+o(1))e. Globally ∫|x||f|²≤e.

Rescale u_e(y)=√a g(ay). It has unit norm, derivative norm at most τ and globally bounded absolute first moment. Along any bounded-τ subsequence take a strong L² limit u as in DTL1. It has derivative norm ≤τ₀ and moment at least C_s/τ₀. The rescaled moment inside |x|≤aL has liminf at least this much by first restricting to fixed bounded y intervals. Consequently the range aL<|x|≤δ² has at most 1−C_s/τ₀+o(1) rescaled moment along a maximizing subsequence, since δ²/a diverges and the entire neighborhood has moment at most 1+o(1). This proves infeasibility below threshold, also for τ tending to zero by compactness.

The low range |x|≤aL contributes only o(√(eL)) to the constant Fourier amplitude: below a use √a ||f||, then use weighted Cauchy–Schwarz with log length log L. Above δ² up to one the same estimate uses 2 log L. On the remaining middle band use ATF3 weighted Cauchy–Schwarz with the residual moment and ∫V²/|x| dx∼sL/4. The refined amplitude A' of ATF3 therefore has squared modulus at most

    (s e L/(8πc)) (1−C_s/τ₀+o(1)).

All nonconstant errors, the rank-uniform covariance control and full-aperture converse are unchanged from ATF3. This yields the upper bound even at threshold. For τ diverging use ATF3 directly.

## DTL3 · PROVED · Matched construction

Take any fixed 0<ρ<1−C_s/τ₀, with the upper endpoint interpreted as one for infinite τ₀. By DTL1 and dilation choose a smooth compact unit core u of derivative norm strictly below τ₀ and first moment strictly below 1−ρ. Place it at scale a as u(x/a)/√a. Add a disjoint real tail on each allowed sign,

    √(aρ/(sL)) χ_e(|x|)/|x|.

Use smooth cutoffs supported between aL and δ², equal to one between 2aL and δ²/2 with derivative bounded by a fixed constant divided by |x| (scaled smooth steps). Both the first and second powers of χ_e integrate against dx/x on the positive range to L+O(log L). Thus the tail has squared norm O(L^−2), absolute first moment aρ(1+o(1)), and squared derivative norm O(1/(a² L⁴)) by integration of x^−4. Normalize the sum to g. Its RMS duration is within H eventually. The core contributes O(√a) to its integral, while the tail contributes √(s aρ L)(1+o(1)).

Rotate into g with p=q/⟨g,Vg⟩=2q(1+o(1)). ATF4 gives either transport price at most (1+o(1)) c p ∫|x||g|²<e, using the strict slack. For symmetric pricing the same holds for the squared path length there. With V=1/2+o(1) throughout the support, the squared signal amplitude is asymptotic to ρ s e L/(8πc). ATF3 gives normalized information tending to ρ. Taking the supremum over fixed ρ proves the claimed limit. No duration is assigned to the discontinuous trial of phase 1033.

## DTL4 · PROVED · Equal caps and rate proxy

At common duration cap H=2C₁/a the limiting signed-to-positive information ratio is 4−2C₂/C₁>3.1. For the separate optimization of information per unit RMS duration, the frontier yields

    sup J/H ∼ a J₀,s /(4C_s).

Indeed (1−C_s/τ)/τ peaks at τ=2C_s by completing a square. Arbitrary optimizing sequences reduce to DTL2 by subsequences, with divergent τ giving zero normalized rate by ATF3 and vanishing τ infeasible. Using actual duration or optimizing over its upper bound gives the same supremum. The limiting ratio of these two optimized rates is 2C₁/C₂>23/5. The elementary bounds use only π>3. The accompanying checks verify algebra, not continuum compactness.

At a common cap above both thresholds the calibrated risk comparison follows from ATF4 with the reduced per-copy information and diverging total information. A serial clock proportional to RMS duration would inherit the rate comparison only under that extra scheduling assumption. RMS width neither gives disjoint trials nor enforces a causal pulse. Even optimal durations diverge like q/e and information per duration vanishes. Next require a genuinely time-local source and charge its out-of-band leakage. Exact positive spectral support cannot be combined with a nonzero compactly supported time pulse because the Fourier transform of such a pulse is entire.
