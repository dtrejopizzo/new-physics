# CLOSED · Direct loss propagation and a sharper separable benchmark
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1430-3](../phase-1430-clock-loader/) under the same three-port vacuum loading and [1429](../phase-1429-gibbs-pilots/FINAL-MEMO.md) schedule, unknown stationary r in [−0.91,−0.89], disk radius 0.1 and constant phase uncertainty ±0.13 radians. Transmission T here is per occupied register mode, known and independent of the pre-existing spectator attenuation η=0.9801, γ=0.98505. No extra loss flags. Keep the 100000 attempts including 6000 for calibration and guards.

## DL1431A · PROVED · Score law after loss
Use (second moment, slope, squared eigenvalue, drift numerator) rows as in [1413](../phase-1413-common-attenuation/FINAL-MEMO.md). Set h=Tη, z=3l²/2. In charge one only a,b are scored. In charge two the bright vector is √3 l ab + m ac, coupled to bc, squared eigenvalue K=3l²+m². Rows add within a word. Inactive sectors score zero.

* Vacuum gives (T,T,1,0). Initial a gives (T²z,0,K,T²z) and (T(1−T),0,1,0). The successful ab mass is 1/2 with equal chances to lose either particle.
* Initial b,c retain the charge-two row of 1413 with all entries except K multiplied by T². In charge one set x=T(1−h)w. The row is (x+T(1−T)(1−w),x,1,0). Indeed the ac,bc components losing c leave the full transverse qubit with mass x. Losing one particle from ab gives equal a,b weights. Other surviving single-mode coherences with c are invisible to these score operators. This last simplification is invalid for an arbitrary competing POVM.
* Initial ab,ac,bc fill the last hole with respective probabilities p=1/8,3/8,1/2. From abc the surviving pair ab has mass pT²(1−h), and ac and bc each have mass y=pTh(1−T). Put z₀=3l²pT²(1−h). Projection gives (z₀+(m²+K)y,0,K,z₀+(m²−K)y). Equal residual singles a,b give (2pT(1−T)(1−h),0,1,0). Initial abc never succeeds.

This follows by independent vacuum thinning on each occupied rail, with no-jump amplitudes √T. Common losses on ac,bc have equal fermionic sign. Gauge invariant conditional factors stay products on disjoint triples.

## DL1431B · PROVED · Control bound
For a normalized informative branch of [1426](../phase-1426-separable-frontier/FINAL-MEMO.md) write Bloch vector z=(gθ,D) with g²+D²=1, absorbing known orthogonal sign changes into θ. For positive E=uI+v·σ put p=u+z·v, L=u−z·v. With w the transverse part of v,

    pL ≥ |v|²−(z·v)²
       = |w|²−(θ·w)² + (g v₃−D θ·w)².

Hence ||∇p||²/p ≤ g² L/(1−||θ||²). The positive linear functional L takes value one at the identity. The product-effect contraction in 1426 applies verbatim, including cancellation of distinct-slot derivative products. The trace budget per informative qubit is therefore g²/(1−||θ||²). This is pointwise tight on the normalized branch by a transverse projective measurement along θ, arbitrary transverse direction at zero. No simultaneous optimality of one fixed measurement is implied.

Grant the 1412 Kraus labels before register loading. Every informative two-electron branch lives on a fixed occupied orbital and one qubit in its orthogonal complement. Indeed the basis is a wedged with a normalized vector u in span(b,c), and bc, which equals u wedged with its orthogonal partner up to phase. Uniform vacuum thinning commutes with this basis change by rotating the empty environment too. Losing the fixed particle leaves the qubit intact. Losing the variable particle erases the parameter because the two environment images are orthogonal. Their survival flags are independent of θ and may be granted. One-particle branches likewise retain their information with probability T. This proves a factor T on the oracle budget, without assuming loss of a laboratory b particle erases all information.

Fix r=−0.90 and zero offset. With J from 1426 and its disk prior, E||θ||²=0.01/4, so E[1/(1−||θ||²)]≤397/396. The same integration by parts gives a control floor

    4/(101000 T J ·397/396 + 2400) − 0.04·10^−8.

The subtraction covers finite capture by 1427. Pilots cannot increase the oracle information given the word. Taking T=1 gives the stronger competitor without register loss.

## DL1431C · CONDITIONAL · Calibrated finite separation
[Code](checks/local.py) and [output](experiments/local.txt). For each fixed transmission replace only the row table in the 1413 signal proof, use 47 blocks and recompute the 1429 pilot gain, variance and endpoint coefficients from the same table. The code checks nonnegative slopes summing to at most one per word, an upper mean below 0.19, positive facing slope coefficients even after the cosine bound, and at most one nonzero drift per word. These preserve the interpolation bounds 16 and 320, negative signal covariance sums and drift bound of 1410–1413. X uses 80 closed correlation cells and spacing 0.001 with outward fixed point arithmetic at 10^−18. Y uses 200 cells. Pilot response remains quadratic in |r| and uses the same two guards and Bernstein bounds. Loss acts locally so the finite-port comparison remains contractive. No whole-train loss penalty is needed.

| Additional loss | Clock upper | Matched control lower | Lossless-register control lower |
|---|---:|---:|---:|
| 1% | 0.000163884 | 0.000177490 | 0.000175903 |
| 2% | 0.000169011 | 0.000179107 | 0.000175903 |
| 3% | 0.000176107 | 0.000180753 | 0.000175903 |
| 4% | 0.000183148 | 0.000182430 | 0.000175903 |
| 5% | 0.000190877 | 0.000184138 | 0.000175903 |

At 3 percent the matched worst-risk reduction exceeds 2.5 percent. The 1430 control construction now needs action 3 log(100/3) per triple and its peak and slew estimates still apply because the startup inverse norm decreases. These are five discrete certificates. Overlap at 4 and 5 percent leaves optimality open.

Post-inspection record. The first run overwrote the survival and fault constants with pilot variables, invalidating its X column. Separate names and assertions now guard those constants. Exploratory matched bounds that ignored surviving c coherences or the b jump were discarded. The common-orbital proof replaces both. The grid beyond one percent and divisor selections were made after inspection, including 5 percent trials with X divisors 3.25 through 3.32. No threshold or experimental feasibility claim. Next determine how much information the unobserved word and branch labels actually give the control, to narrow the overlapping bounds. All gates OPEN.
