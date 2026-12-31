# Random assignment removes skew but leaves a calibration cost
## Record check
[Design](DESIGN.md), [screen](bibliography/), [XS2172](../phase-2172-exchange-symmetry/LAW.md), [CG2171](../phase-2171-coupled-gap/LAW.md). Exploratory tolerance scan. Independent priority open.

## RR2173A · CONDITIONAL · Physical assignment
Keep XS2172 including the entire physical fixed-tensor ball with h≥.65, q=.99×.98 signal survival and N=40000 signal electrons. Only spectator detectors change. Their fixed efficiencies are η±Δ in [0,1], |η−e|≤t with nominal e=.98. Conditional on assignment, occupied rails click independently without dark counts. Before destructive counting, independently swap the two spectator paths with probability half on every pair, then restore site labels in software. Assume a lossless charge-preserving crossing independent of signals after the collision. The spectator state is diagonal in occupancy so fermionic permutation phases disappear. Use the same nominal estimator, ignoring switch labels after restoring site order. At most 20000 routing operations and 20000 fair bits are added. No extra electrons. This does not switch the signal rails. The comparator may already see every true occupation so its easier lower experiment remains valid.

## RR2173B · PROVED · Symmetric but dependent flags
Set v=Δ²≤(1−η)². Single click probability is pη, joint click probability p²(η²−v), and disagreement probability d=2p[η−p(η²−v)]. The joint click law is exchange invariant. In particular the antisymmetric tensor term still cancels as in XS2172C. Given disagreement the chance of a genuinely mixed occupation is (1−p)/(1−pη+pv/η), obtained by dividing 2p(1−p)η by d. The signed H conditional mean therefore uses this factor times q² k sin δ. Randomly relabeling already recorded clicks would instead average the signed reading to zero even when δ is nonzero. The physical switch is essential to this implementation.

## RR2173C · PROVED · Mismatched transfer
Write E=exp(iδ), b=1−p. For transverse vector represented as a complex amplitude, a single occupied site contributes multiplier −E. With J=1−(C₁+C₂)/e the mean data gain equals

    γ'=b²+p²E+(η/e−1)p[(1+p)E−b].

Indeed the unweighted mean gain is b−pE and each click-weighted term follows by fixing one occupation to one. The real shift from the nominal gain is bounded by (t/e)p(2p+.02). Its imaginary part is now [p²+(η/e−1)p(1+p)] sin δ. The fixed real estimate remains G=.498.

For each occupation subinterval [L,U] let low=e−t, high=e+t. The replay bounds the conditional sine factor divided by c=.665e between

    r₀=.625(1−U)/[c(1−U low+U(1−low)²/low)],
    r₁=.70(1−L)/[c(1−L high)].

These follow by monotonicity in p,η,v. The discordance floor is the minimum of 2x(1−x) at x=L low,U high. Use this floor in the CG2171E reciprocal-count bound with second moment ≤q²(1+.70)/2.

## RR2173D · PROVED · Biased occupancy estimate
Condition on the pilot flag sums. Put p*=clip(pη/e) in [.47,.53] and let p̂ be the clipped total click fraction divided by e as before. The raw centered fraction after dividing by e has variance ≤1/(8me²) since the within-pair click covariance is −p²v. Its two one-sided first moments coincide. For actual conditional ratio r in [r₀,r₁], split the sine coefficient error into

    r(p̂²−p*²) + [r p*²−p²−(η/e−1)p(1+p)].

The second term has deterministic sign for each nuisance point. With u=.53, D=max(|1−r₀|,|1−r₁|), M=max(1,r₁), bounds on the two scaled terms are

    b₁=2u M/(√8 e),
    b₂=√m [u²D+2u M U t/e+U(1+U)t/e].

The first uses clipping about p* and the second uses |p*−p|≤Ut/e. As in XS2172D the cross term needs only one sign of the centered raw fraction, so use (b₁²+b₁b₂+b₂²)/25. The real bias adds m times the squared bound from C using endpoint extrema and the minimum at the projection of .5 onto [L,U]. Empty discordance costs at most m(1−d_min)^50. Together with C this yields the scaled transfer bound V.

## RR2173E · PROVED · Joint data price
E J² is at most the larger endpoint value of 1−4x/e+(2x+2x²)/e² for x=L low,U high because the covariance is nonpositive. Conditional on mixed occupation E J²=1−2η/e+η/e², decreasing with η. Insert these bounds in XS2172E. For axial weights the both-occupied disagreement probability is 2η(1−η)+2v≥2 high(1−high), and under mixed occupation it is η. Hence with B the maximum of p²+(1−p)² at L,U,

    A=.35[B(1.55)²−2L² high(1−high)2.2]
      +(1+4(.70)/3−.65)[.45²+(1−low)2.2]/2.

The unnormalized axial mean multiplier is 1+.55[(1−2pη)²−4p²v]. Bound the absolute normalized bias by the larger of .0018+2.2U²(1−low)² and .55 max(1−2x)²−.0018, dropping the beneficial divisor 1.0018. Apply XS2172E with this bias and V. All moments use independent switch draws and ignore switch labels. This does not assume independence of the two restored flags.

## RR2173F · NUMERICAL · Finite margin
[Code](checks/control.py), [results](experiments/control.txt). Sixty closed intervals of width .001 cover p. Exact rationals and upward square roots at 10⁻¹⁵. First columns are absolute mean tolerance in millionths, scaled risk ceiling in millionths, and floored savings ppm against 5.78. At t=.00025, the upper bound is below 5.771152, retaining over .153 percent under arbitrary physical imbalance, including efficiencies .96 and 1 at η=.98. At .0005 this bound is inconclusive. The comparison assumes the mean envelope is supplied. It is not a certificate of device performance.

## RR2173G · NO-GO · Learning the mean from ordinary counting
Suppose instead that the envelope must be checked by independent occupied single-electron trials. Compare η=.9797 and .9803 with Δ=.01. Estimation to absolute error .00025 with probability .95 at both would test the two hypotheses with success ≥.95 by thresholding at .98. Even granting the choice of either detector adaptively, each conditional Bernoulli square-root overlap is at least 1−x with

    x=.0006²(1/.9697+1/(1−.9903))/8.

Indeed subtract the square roots for clicks and misses by rationalization, then use half their summed squared differences. At each history the same randomized policy is applied under both hypotheses, so summing the conditional overlaps inductively gives joint overlap ≥(1−x)^M after M trials. Variation is at most the square root of one minus squared overlap by Cauchy–Schwarz. At 20000 trials use variation ≤√(40000x). At 100000 trials use overlap ≥(1−10000x)^10. The replay gives success below .717 and .893 respectively. This rules out uniform high-confidence measurement of the specified precision by this trial model. It neither proves that such precision is necessary for reconstruction nor excludes an independently characterized apparatus.

## RR2173H · OPEN · Next
The nominal mean tolerance is now the bottleneck. Seek a joint record estimator that never needs a separate high-confidence mean certificate. Distinguish known signal efficiency from spectator calibration. Temporal drift, false clicks, routing loss, device validation and priority remain open.
