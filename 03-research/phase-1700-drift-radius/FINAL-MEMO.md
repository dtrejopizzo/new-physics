# CLOSED · Exact minimax radius under source switching
## Record check
[Screen](bibliography/). Reopen [1699 D](../phase-1699-sea-calibration/FINAL-MEMO.md) with drifting blanks. The explicit upper endpoint estimator and synthetic comparison were chosen during analysis. Priority OPEN.

## DR1700A · PROVED · Two limits on hidden capture
Keep the continuum compression of 1699 A. Each independent use supplies only the captured pair, with downstream ancillas independent of the unknowns. Available inputs are the unknown disk signal r and vacuum blanks. Each setting has its own fixed symmetric residual word distribution with parameters h,c on signal and H,C on blank, |h−H|≤δ, δ≥0. No restriction beyond word positivity on c,C. Common scalar capture p∈[a,1], 0<a<1. This is an adversarial class of residual preparations on orthogonal continuum modes, not a class restricted to stationary thermal seas. The loss is squared Euclidean error on r. Count every use. Allow adaptive setting choices and collective quantum processing of captured systems.

Let u=p r, q be the signal single probability before the Bell mixer, and t the difference in pre-mixer mean charges (signal minus blank). From 1699,
    q=p+2(1−p)²(h−c),   t=p+2(1−p)(h−H).
Since 0≤h−c≤1/2, an observable upper endpoint is
    b=min(1,q,(t+2δ)/(1+2δ)).
Indeed p≤b and b−p≤Δ where
    Δ=min((1−a)²,4δ(1−a)/(1+2δ)).
The first bound uses single occupancy and the second uses switching drift. Either can dominate.

## DR1700B · PROVED · Exact minimax limit
The minimax risk at any sample size is at least R=(Δ/[2(a+Δ)])² and tends to R. For the lower bound put B=a+Δ<1, e=Δ/[2(2−a−B)]≤δ. Take p=a,B with r=(a/p,0) and
    h=1/2,   c=1/2−(B−p)/[2(1−p)²].
These are valid since Δ≤(1−a)². They give common M=1, q=B and u=(a,0). Set H=1/2−e on the low branch and 1/2+e on the high branch, and C=2e[(1−B)/(1−p)]². The blank mean 2(1−p)H matches by definition of e and double mass (1−p)²C matches as well. For validity write k=(1−B)/(1−a)∈(0,1]. Then 2e=(1−k)/(1+k), low H=k/(1+k) and low C=k²(1−k)/(1+k)≤H. High C=2H−1≤H. Thus both blank states are physical and identical by rail symmetry. Full signal states match by 1699 A. Equal preparation channels for each classical setting imply identical outputs by induction even with adaptive memory. The two targets are Δ/B apart. The parallelogram identity bounds the average risk below by R. At δ=0 the bound is zero.

For the upper bound let P denote projection onto the closed unit disk and use
    F(u,b)=[P(u/b)+P(u/max(a,b−Δ))]/2.
Both extremes lie on the same ray and bracket the true vector. Writing l=max(a,b−Δ), their separation is at most 1−l/b: for norm of u below l it increases linearly and above l it decreases. Since b≤l+Δ this is at most Δ/(a+Δ). Thus the population error norm is at most √R.

For an explicit uniform finite bound take n even signal uses equally split across axes and m blank uses. Resolve the Bell classes of 1699. Estimate u by 4/3 times the two sign means, q by 2 minus four times the frequency of non-single mixer outputs, and t by twice the difference in observed mean charges. Substitute into b and clip to [a,1]. The mean square errors for u,q,t are bounded respectively by 64/(9n), 4/n and 4(1/n+1/m) from bounded ranges. The minimum is Lipschitz in maximum norm, so the b error second moment is at most 8/n+4/m. Projection is nonexpansive (add the two nearest-point variational inequalities), hence the change in F is bounded by ‖error in u‖/a + |error in b|/a² using ‖u‖≤1. Triangle inequality in mean square gives risk at most
    [√R + 8/(3a√n) + √(8/n+4/m)/a²]².
This proves the limit uniformly as both counts grow. No efficiency claim is made for the remainder.

## DR1700C · CONDITIONAL · Source-on control
Allow a trusted +X electron in the identical packet with unchanged p. Its residual occupations and correlations may differ arbitrarily within the symmetric class. This is an additional preparation resource. The pilot mean signed X reading is 3p/4 by 1699 A irrespective of the residual. Clip 4/3 times its sample mean to [a,1]. For m pilots and n unknown signals as above, estimate r by projecting the estimated u divided by the pilot estimate. Subtract r before projection. The error norm is at most (‖error in u‖+|error in p|)/a. Squaring gives total risk at most
    2[64/(9n)+16/(9m)]/a².
Thus arbitrary occupation changes between these settings do not impose the blank floor. An unknown pilot polarization or setting-dependent transmission breaks this proof. Unitary rotations of the unknown alone cannot replace the pilot in this model because they rotate the identical u in both lower-bound worlds and leave their charges unchanged.

## DR1700D · NUMERICAL · Matched trial comparison
At a=1/2 and δ=1/10 the blank floor is 1/64. With 66666 unknown preparations and 33334 pilots the upper bound is 6400064/5000049999, below one twelfth of that floor. [Exact replay](experiments/local.txt) checks 1599 matched parameter pairs. This compares worst-case risks with different input controls at equal trial count. It does not establish device feasibility, a Fisher advantage over all signal benchmarks, or a quantum witness. Next test whether the trusted preparation can be replaced by a calibrated physical channel with imperfect polarization and capture mismatch. All gates OPEN.
