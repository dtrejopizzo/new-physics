# Continuous calibration on an open aperture
## Record check
[2318 E](../phase-2318-dark-reference/LAW.md) left continuous profiles open. Local record and context search for continuous profile with dark reference found the discrete precursor. [Screen](bibliography/). The dyadic cover, analytic compensation and allocation were chosen in the proof.

## CC2319A · CONDITIONAL · Statistical target
Translate I to (0,1). Keep the nominal terminal blank experiment of 2318A with fixed known θ>0. F is either positive real with fixed lower and upper bounds straddling one, or unit modulus. The class is known and has a fixed positive Lipschitz cap. In the latter class choose the representative making ∫aF positive real for the short nonnegative unit mass anchor a of [2312 D](../phase-2312-weak-calibration/LAW.md), bounded away from zero. Global phase cancels exactly. We estimate F in root expected squared L² error. Constants may depend on all fixed bounds.

## CC2319B · PROVED · Lower power
The minimax error has power n^(−1/4) up to logarithms. For the lower bound take [2318 D](../phase-2318-dark-reference/LAW.md) with K comparable to n^(1/4). Its fixed signs give constant average bit loss since n=o(K⁴ log K). For Hamming distance d the unrotated real profiles differ in squared norm by 4ε²a_K²d/K² by Fourier orthogonality, with a_K=(K log K)^−1/2. For phase profiles the same holds up to constants even modulo rotation. Indeed for the real phase difference f of mean zero and sup norm O(1/K), the squared quotient distance 2(1−|∫exp(if)|) dominates 1−|∫exp(if)|², the double integral of 1−cos(f(t)−f(u)), bounded below by a constant times ||f||². Nearest admissible word decoding loses at most a factor four in squared distance by the triangle inequality. Thus root risk is at least order 1/(K√log K) in either class.

## CC2319C · PROVED · A refinement step
Suppose an admissible pilot P has ||P−F||₂≤2/K. Write e=conj(F/P)−1. Then ||e||₂≤C/K, ||e'||∞≤C and ||e||∞≤C K^−2/3 by integrating on an interval about a maximum. It is real in the amplitude case and Re e=−|e|²/2 in the phase case. Thus one Fourier half suffices up to L² error O(K^−5/3).

Fix a small constant δ>0. We construct an estimate of arbitrarily small fixed multiple of δ/K root error for all sufficiently large K at cost K⁴ times polylog K, with constants depending on δ. Use dyadic cells [h,2h] for h=1/4,1/8,... down to h_min comparable to b K^−2/3, and their reflections. Choose b small. Use enlarged windows of length ℓ=2h centered on each cell and local coordinate x in (0,1). On each use the plateau bump u of 2318B rescaled to this coordinate, with plateau covering the middle half (start instead with plateau [−5/16,5/16], support inside [−3/8,3/8]). Estimate local Fourier coefficients of u²e, normalized by dx. Parseval weights squared errors by ℓ in physical coordinates. The omitted tail beyond J_ℓ=ceil(AKℓ) costs in total squared error at most

    C/(AK)² Σ_windows (||e'||²_window + ℓ^−2 ||e||²_window) ≤ C'/(AK)²,

by bounded overlap and the pilot bound. Take A large. Extend the final cell estimates into each omitted endpoint by reflection across the cell boundary. The extra true-profile discrepancy in root norm is O(h_min^1.5), arbitrarily small relative to δ/K by choice of b.

For |j|≤2s with s=D ceil(log K), rounded to an integer, estimate the coefficient directly by [2312 C–D](../phase-2312-weak-calibration/LAW.md). Use the rank-one cancellation there for the moment of conj(F) against u² exp(−2πijx)/(ℓ conj(P)) and the anchor. Recover the anchor itself by its squared moment, clipping to its known positive range before taking the square root. The test has sup and slope bounded by M=O((1+s)/ℓ²). In the polarization scale both test and anchor by a small constant divided by M. To clarify variance, the test norm can grow as ℓ^−1/2. Instead scale the test by 1/M and the anchor by a fixed small constant, so the click variance is bounded and the rescaled score costs O(M²) second moment up to logarithms. This uses separate input scales in polarization and the same interpolation as 2312C. The anchor-normalized moment is bounded. Subtract the known bump moment. With K⁴ log^B K trials per low coefficient the total squared contribution is at most a polylog factor times K^−4 ℓ_min^−3 = O(K^−2), with an arbitrarily large inverse log saving by increasing B. Here ℓ_min=2h_min.

## CC2319D · PROVED · High coefficients
For 2s<j≤J_ℓ seek the coefficient against exp(2πijx), i.e. the negative Fourier index. Write M_r=exp(2πirx), and use z in {±1,±i}. On the window prescribe

    U=u M_s,  V=u M_{s−j},  w=c(ℓ U/s + z V/K).

Choose small fixed c depending on A and the caps. For strength t in (0,1) command

    conj(b)=√t w / [conj(P) √(1−t W)],    W(y)=∫_y^1 |w|²

in physical coordinate y with zero extension. Peak and slope fit since j/ℓ≤AK+1/ℓ and P has bounded derivative and inverse. As in 2318B the actual row divided by √t is exactly

    (1+e)w exp(−(t/2)∫_y^1 (|1+e|²−1)|w|²/(1−tW)).

The blank probability divided by t extends analytically to |t|≤3 with uniformly bounded magnitude by choosing c small. In the conjugated factor continue the real-axis formula with conjugated coefficients, leaving t unchanged. Interpolate to zero by [2312 C](../phase-2312-weak-calibration/LAW.md) with sufficiently many O(log K) nodes. Taylor truncation on the unit interval has geometric error by Cauchy bounds, making the interpolated bias ≤K^−12 including weights.

Write T=√C. Uniformly ||TU||₂ and ||(1−C)V||₂ are ≤K^−10 by the sinc estimate of 2318B with D large, since rescaling increases the physical frequency gap. For real t the exponential differs from one by O(||e||₂ ||w||∞²), hence the filtered divided row has norm O(√ℓ/K + ℓ/K) by contraction on e w and the reference. Consequently the interpolated score has second moment at most polylog times ℓ/K², including the smallest node and random weights. Cycling as in 2318C and dividing by the cross prefactor c²ℓ²/(sK) estimates

    ⟨(1+e)V,C(1+e)U⟩ / ℓ

with variance bounded by polylog times ℓ^−3 per cycle. Its linear term is the desired coefficient up to O(K^−10/ℓ) by the two tail bounds. The quadratic terms over all j in a window have sum of squares at most

    ||e||∞² ||e U||₂² / ℓ

by Bessel on the interval applied to conj(e) times C(eU) times the common bounded envelope and phase. Thus after weighting and summing their root contribution is O(K^−5/3). Fill the opposite half by conjugation for amplitude or negative conjugation for phase using C above. Allocate ceil(K⁴ log^B K / J_ℓ) cycles per high index. Total variance per window in physical squared norm is at most polylog times J_ℓ²/(ℓ² K⁴ log^B K). There are O(log K) windows. Increasing B beats all fixed log losses. These estimates prove C after synthesizing F=P(1+conj(e)) and reflecting at the ends.

## CC2319E · PROVED · Iteration and scope
Take δ small so one independent refinement is within 1/(10K) with probability at least 7/8 by Markov. Repeat O(log N) times for final dyadic resolution N, conditionally on the pilot. The probability at least half fail is ≤2^r(1/8)^(r/2) for r repeats. Choose an estimate having a strict majority within 2/(10K) of it, or a fixed fallback. With majority success this is within 3/(10K). Fit within 1/(10K) of the best L² distance in the anchored class via a countable dense set. This gives error ≤1/K. Initialize at fixed large K₀ by finitely many sine moments from 2312D and compactness (uniform tails by a finite L² net), repeating likewise. Double K through N. A union bound makes failure probability O(N^−4), with bounded loss on failure. Geometric summation costs O(N⁴ polylog N) for root risk O(1/N). This proves B. The theorem calibrates continuous profiles under nominal gains. It does not yet price drift or propagate the result into a sharp bare-pair rate.

## CC2319F · NUMERICAL · Checks
[Exact control](checks/control.py) tests allocation scaling and the majority bound only. No simulation substitutes for the continuum estimates.
