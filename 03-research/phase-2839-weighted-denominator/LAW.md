# Actual risk at the center of the paid experiment
## Record check
[Screen](bibliography/), [formula barrier](../phase-2838-certificate-floor/LAW.md), [physical witness](../phase-2831-loss-planes/LAW.md), [pilot law](../phase-2810-selective-storage/LAW.md), [ratio estimator](../phase-2809-plane-deformation/LAW.md). Reopen 2838-7 by weighting the realized denominator. The threshold sweep is post-inspection. The inherited risk upper output and the present lower output have different meanings.

## WD2839A · CONDITIONAL · Test point
Keep the actual LP2831 terminal pair and signed count (zero on rejection), independent n=43000 targets, m=47000 equally split pilots at ±L with L=.8 and 10000 unused monitors. Set x=z=θ=0 and visibility .8, inside PV2778A. Write T for the target average, A for the average of all signed pilot outcomes and S for their average after multiplication by command sign and division by L. Use D=T−A, B=max(c,S), c=b+.00067 as in LP2831G. The estimate is D/B clipped to [−R,R], R=.35. Its squared error here is min(D²/B²,R²).

## WD2839B · NUMERICAL · Physical intervals
The [check](checks/control.py) reproduces LP2831 and encloses c between .0358002 and .0358004. The ideal sharp second moment lies between .0604573 and .0604574, the command slope between .0351689 and .0351691. LP2831F's mass pad 10⁻⁹ and determinant pad 10⁻⁹ (on d, with slope .512√d) cost below 10⁻⁸ in each quantity since the slope exceeds .035. The sharp guard transfer of LP2831E costs at most .000004 in event probability and .000008 in mean at either endpoint. By affinity every second moment lies in [P,Q]=[.060452,.060463]. The target mean has magnitude below .000009. Either pilot mean has magnitude between .02812 and .02815 by multiplying the ideal slope by L before charging mean error. The common intercept cancels in E D=0 and in β=E S, which lies in [.035160,.035178] by charging the incident slope error before visibility. Let p=P−.02815² and q=Q−.02812² bound each pilot variance.

## WD2839C · PROVED · Weighted pilot moments
Write W=S−β and weight expectation by D²/E D², denoting this by E*. Independence gives

    V=(P−.000009²)/n+p/m ≤ E D² ≤ U=Q/n+q/m,
    |Cov(D,W)| ≤ (q−p)/(2mL).

The latter uses opposite pilot signs and equal group sizes. All centered individual outcomes have modulus at most h=1.03. Expanding centered products, only shared pilot indices contribute to E D²W. For E D²W² the pair partitions give E D² E W² + 2 Cov(D,W)² and the shared-index fourth cumulant is at most the fourth moment. Therefore

    |E* W| ≤ h q/(m² L V) = t,
    E* W² ≤ q/(mL²) + [2 Cov(D,W)² + h² q/(m³ L²)]/V = j,

using the covariance upper bound in j. This keeps the dependence between the calibration error and numerator.

## WD2839D · PROVED · Random denominator
For c in [c₀,c₁] above the upper β bound, let r=c₁−β_low. Write the maximum as c+(S−c+|S−c|)/2. Cauchy under the weighted law gives

    E* B ≤ c₁ + (β_high−c₀+t+√(j+2rt+r²))/2 = H.

Convexity of the inverse square now gives E[D²/B²]≥V/H². This direction needs no replacement of B by a deterministic lower threshold.

## WD2839E · PROVED · Output clipping
Each centered summand of D has magnitude at most h/n since m≥n. Set M₀=1, M₁=0 and for l≥2 use

    M_l = Σ_{k=2}^l choose(l−1,k−1) U (h/n)^(k−2) M_{l−k}.

This bounds the absolute moment expansion of the signed l-th power after singleton blocks vanish. Group equal indices in a partition, choose the block containing the first position, bound each block by its variance times the magnitude cap to power k−2 and drop distinctness between blocks in the nonnegative sum. In particular E D⁸≤M₈. For z≥0, (z−1)₊≤27 z⁴/256 by maximizing the ratio at 4/3. With z=D²/(B²R²), clipping costs at most 27 M₈/(256 c₀⁸ R⁶).

## WD2839F · NO-GO · Fixed estimator
The [output](experiments/control.txt) gives H<.036272155 and clipping cost below .000000114560. The actual center risk exceeds .002033233, above .002028031. This is a counterexample to the uniform guarantee for this particular estimator, stronger than a failure of its proof template. It gives no minimax lower bound against other estimators.

## WD2839G · NUMERICAL · Necessary threshold
Re-evaluate D at the fixed threshold .03586, retaining the more conservative clipping allowance of E. Risk still exceeds .002028031. At x=0 clipped squared loss decreases pointwise with the threshold for positive thresholds. Thus all thresholds through .03586 fail with these same profiles and split. The .03587 lower enclosure falls below target and does not establish feasibility. Next test increased thresholds against interior nonzero displacements, where shrinkage bias can reverse the benefit.
