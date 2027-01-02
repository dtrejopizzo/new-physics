# A positive score for imperfect four-port records
## Record check
[Design](DESIGN.md), [screen](bibliography/), [loader](../phase-2927-charge-loader/LAW.md), [score](../phase-2926-joint-witness/LAW.md). Reopen 2927-7. Constants chosen after exploring inverse moments before data. Keep the 70000 targets and 2500 references.

## RR2928A · NO-GO · Absorbing products
Independently overwrite the four bits by all ones with probability b=.000002 per target. Every old product is then zero forever after the first overwrite. The final rejection probability is at most (1−b)^70000 ≤ 1/(1+70000b)<.88 even for a perfect alternative. This counterexample concerns the final product rule only.

## RR2928B · CONDITIONAL · Reporting channel
Before arbitrary overwrites, each bit independently flips from zero with probability h≤.0002 and from one with probability l≤.001, constant across all ports and trials. Conditional on past history the probability of any further replacement of the current string is at most b. Replacement may depend on current bits and settings and may affect every port. Require a fixed causal reporting kernel on the classical record with private randomness independent of future trials and no feedback into the source. Impose the budget also in the perfect inventory and vacuum comparison. Settings remain fresh and private until the quantum state is fixed. The budget is an assumption, not an estimate from the data.

Independent reporting is equivalent on all occupation statistics to mixing each port with a fresh thermal mode of population h/(h+l) at transmissivity 1−h−l (identity if h+l=0). This follows from the two diagonal single-bit effects and tensor products of even effects. Equal mixing commutes with passive settings by simultaneous rotation of the isotropic auxiliaries. Quadratic dilation and restriction preserve Gaussianity by linear transformation of the Wick relations, hence also preserve convex mixtures. Thus the null bound applies before replacements. In the comparison with empty reset replace η by e=η(1−h−l)≥.4994 and use offset h. Write s=p e² and s₀=.225(.9988)².

## RR2928C · PROVED · Size
Use JW2926C with Z probability z₀=.08 and each equatorial probability q/2=.46, weighting J by 1/z₀ and W by 2/q. Keep the eight directions. With a=.9 and t=.015 take the factor

    Y = (1+t(d·W−J)−(t²/a)v−a f)/(1+b).

By JW2926B with parameter t/a and multiplication by a, the clean numerator has conditional expectation at most one. Its range lies in [1−a,1+2t/q] because the penalties and equatorial marks are disjoint. The width is below one. Replacement thus increases the conditional mean by at most b. Products of Y are positive supermartingales and the same final threshold 160 gives size at most .05.

## RR2928D · PROVED · Power
At |z|=.12 take the nearest direction as in JW2926E. In the perfect supply comparison let V,L,F be the vacuum, leakage and full probabilities before replacements. By CL2927E,

    V≤.1+.9(1−.4994)²<.328,   F≤(.642·.0002)²,
    L≤4·.0002+s(.15²/8),    E(d·W)²≤(2/q)1.01s.

For the last bound even the vacuum arm contribution is covered by expanding p(e+2h)²+(1−p)4h² and using p≥.9 and e≥.4994. The directional mean is at least .923·.12s(1−.15²/8).

Write R for the clean numerator. On equatorial marks and vacuum use R^(-1/2)≤1−(R−1)/2+.41(R−1)² by Taylor on |R−1|≤2t/q. On leakage the same formula holds with .5 by direct substitution of R=1−t/z₀. Full events cost at most 2.163 above one. Thus E R^(-1/2)≤1−g(s), with g obtained by inserting the preceding bounds in

    t(d·E W−L)/2 − t²V/(2a) − .41[t² E(d·W)²+(t²/a)²V]
    − t²L/(2z₀) − 2.163 F.

The affine lower estimate is increasing. The inverse root ranges within [.98,3.163], hence E Y^(-1/2)≤(1+b/2)(1−g(s₀)+2.183b)=1−G conditionally using the lower estimate. Iterate and use Markov to bound a miss by 13 exp(−70000G). Add CL2927F's inventory and bath distance once by contraction through the reporting kernel.

## RR2928E · PROVED · Estimation
Keep equiprobable reference axes. The clean comparison retains means u z and u with |u|≥s₀(1−.15²/8). For an average over n trials with mark norm at most K, replacements perturb its root mean squared norm by at most 2K sqrt(b/n+b²). Indeed the replacement count has second moment ≤nb+n(n−1)b² by conditioning the later indicator on its past. For this argument require the conditional promise given past replacement indicators as well. Add this error to each clean root variance in JW2926C by Minkowski, with K=2/q on targets and 2 on references. The clean root variances are bounded by sqrt(K·1.01·.4096/n) by D and the same one-per-arm argument on references. Apply the ratio inequality with those two sums and the above lower denominator, then add .0576 times CL2927F's distance to squared risk. Arbitrary replacements can bias population means. Exact identification under unmodeled reporting is not inferred.

## RR2928F · NUMERICAL · Replay
[Exact check](checks/control.py) and [output](experiments/control.txt) bound G above 81313 parts per billion and the miss probability below .045046. The check uses multiplication and squaring for inverse-root estimates and positive partial exponential sums. Constants were tuned exploratorily, not asserted optimal. This is a separate test from 2927 with changed sampling probabilities and weights.

## RR2928G · OPEN · Calibration
A uniform two-per-million replacement promise cannot be inferred merely from a small average error. Even for independent flagged faults, at the boundary b the chance of zero flags in 100000 trials is at least 1−100000b=.8 by the union bound. A deterministic rule certifying a strict improvement on b from zero flags alone cannot have 95 percent coverage. Seek a score with a larger tolerable replacement rate or physical constraints that make the fault detectable in the record.
