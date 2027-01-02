# Paying for both angles
## Record check
[Sources](bibliography/), [HC2703E](../phase-2703-hidden-calibration/LAW.md), [LS2700B](../phase-2700-loader-stability/LAW.md), [CO2696B](../phase-2696-click-orders/LAW.md). Reopen the weak pilot comparison by charging both arms for orientation. This is a different competitor from the free-orientation oracle. Priority pending.

## MR2704A · CONDITIONAL · Contract
Keep HC2703 channels and 100000 slots with b=.1. Each slot holds one fresh target copy or one known disk pilot of radius ≤b, under the same unknown laboratory rotation. No simultaneous reference, no external estimate of that rotation, no pre-rotation processing of the target except known planar rotations. Only classical history crosses trials. Grant Q arbitrary adaptive pilot vectors, target allocation and quadratic measurements with independent ancillas, full-line access after τ=.95, no storage noise, ideal controls, two final bits with η=.012 and no dark counts. I uses the HC2703 physical tolerances, including hidden exogenous axes, private bases and phase band. Compare worst squared error on the full disk. The prior below restricts only the lower bound.

## MR2704B · PROVED · Factorization despite feedback
Restrict Q to a hard parameter subset with constant unknown rotation α and boundary target b exp(i(β−α)), where α and β are independent uniform angles. Laboratory pilots depend on α alone, targets on β alone. Condition on algorithmic seeds and reveal the input-survival and retention flags of CO2696B. Eligibility probability f=τ²η² is independent of the past. Ineligible records carry neither angle. Given a fixed realized history, each setting and pilot vector is fixed. Thus the likelihood factors into an α term and a β term, even for adaptive assignments. The posterior remains a product. Write m_j for the complex posterior means of exp(ij) for j=α,β, and r_j for the moduli of their posterior second harmonics. The posterior mean target is b conj(m_α)m_β. This factorization would fail with coherent joint access to a pilot and a target.

## MR2704C · PROVED · Angular budget
Let d=f b²/(1−b) and J=Nd. An eligible record for the selected angle has probabilities a+s·u with u its real unit direction and |s|≤ab by positivity on the physical disk, also for a rotated smaller pilot. Zero a can be dropped. Its conditional Fisher information for that angle is at most b²/(1−b) by differentiation. Thus the sum of expected squared prefix scores for both angles at step k is ≤kd: score increments have conditional mean zero given the parameters and past, and each slot updates at most one angle. By periodic integration by parts on each prefix likelihood, E(r_α²+r_β²)≤kd/4 as in LS2700B. All nonzero factors have bounded log derivatives. In particular the selected r has second moment ≤J/4 even when selected from the data.

For selected j the posterior covariance C of u has norm ≤(1+r_j)/2 by the double-angle identity. Bayes' rule updates its mean by Cs/(a+s·m_j) in real coordinates. Thus conditional on history the expected squared increment is ≤d(1+r_j)²/4≤d after averaging flags. The other mean is unchanged. Consequently with H=|m_α|²+|m_β|²,
E H_k ≤ k d (1+√J/2)²/4
by mean-zero posterior increments, Cauchy–Schwarz on the selected harmonic and H₀=0.

## MR2704D · PROVED · Product law
For P=|m_α|²|m_β|² the conditional expected increment is the unchanged squared mean times the expected squared increment of the selected mean. It is at most d H_k. Summing k=0 to N−1 yields
E P_N ≤ N(N−1)d²(1+√J/2)²/8.
By conditional least squares the Bayes risk is b²(1−E P_N). Here J=.1444, so replacing N(N−1) by N² still gives worst risk at least .00996309048638. In the small-J regime the possible fractional reduction below b² is at most order J². No optimality of the coefficient is claimed.

### Matching exponent for Q
For even N use the [CO2696C](../phase-2696-click-orders/LAW.md) passive coincidence independently on uniform signed axes. For laboratory vector x, choose sign h and axis k independently and report −12h e_k times the coincidence indicator divided by f. Its mean is x and second moment 24/f from probability f(1−h x_k)/6. With equal blocks of radius-b pilots and targets form T as in E. Each block variance is ≤48/(Nf). For drift within the .05 band, Re[conj(v) E T]≥.995 r² and E|T|²≤M=(b²+48/(Nf))²/b². Shrink by k=min(.4,.995 b²/M) and project. Since 1−2k·.995>0 the worst upper bound is b²−2k·.995 b²+k²M. At small J and fixed b this saves a fraction .995² b⁴/M/b² of b², of order J². Thus the exponent for Q is sharp in its ideal full-line experiment, even without reading the flags.

## MR2704E · PROVED · Matched pilots
For I take 50000 radius-b pilots and 50000 targets, independent private controls. Apply HC2703B–D with a=b and errors u=w=.0032. Both block variances are ≤455/50000=.0091. With pilot and target means A,B set T=conj(A)B/b. At r=|v|,
Re[conj(v) E T] ≥ .995·.368² r² − (.08w+w²),
E|T|² ≤ (.0432²+.0091)²/b².
The .995 factor uses the cosine of the maximum .1 relative drift as in HC2703D. Project .09T onto the disk. The resulting quadratic upper bound increases with r² and at b gives risk below .009903. Hence matched pilots suffice against the adaptive unknown-orientation Q class. The numerical margin is small and does not establish a macroscopic advantage. The pilot allocation and shrinkage changed, not the eight interaction phases or the HC2703F decoder duration.

## MR2704F · OPEN · Free orientation
The .009903 upper bound overlaps the .0094887879 oracle lower bound in LS2700B. Granting α for free makes |m_α|=1 initially, so the zero-initialization step in C no longer applies. This result neither proves nor rules out matched-radius separation against that oracle. The earlier .5 pilot theorem remains separate.

## MR2704G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Rational certification of the margins. No device data.
