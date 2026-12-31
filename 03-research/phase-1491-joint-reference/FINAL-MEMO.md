# CLOSED · Measure the combined channel before separating its factors
## Record check
[Coverage](bibliography/). DERIVED. Keep the continuum, charge resolution, frame averaging and common independent per-orbital vacuum attenuation of [1490](../phase-1490-capture-tolerance/FINAL-MEMO.md). Reopen 1490-4 through the pilot charge record. Numerical tolerances and the qualification test are post-design. No per-slot lower bound on survival.

## JR1491A · NO-GO · Signal totals do not identify storage
Let A be 1470 A's five by five charge channel. Given input bath charge r, average uniformly over weight-r bits X. The four detected bits for source 1100 have independent conditional means .4(1100_i+X_i), where 1100_i denotes the ith source bit. By 1471 A this gives the same total law for the mixed disk. Subsequent storage multiplies the charge row by B(ξ) with entries binomial(j,k) ξ^k(1−ξ)^(j−k) for k≤j and zero otherwise. For uniform bath weights u the [exact check](checks/local.py) verifies

    u A B(.9) = (93191,66436,39546,68836,31991) A / 300000.

All alternative bath weights are positive. Thus even infinitely many signal totals cannot distinguish .9 from 1. The same holds with gate-only references after storage. This is not a collision of all resolved words. In fact P−Q=Hξ²/2 at constant survival, so even a passive untwisted word measurement with frame inversion can in principle distinguish the losses. The cost of mixing such measurements into the disk protocol is not assumed zero.

## JR1491B · PROVED · A uniform bound even with outages
At fixed ξ, the isotropic bath functional of 1471 A still applies with both splitter probabilities scaled by ξ. Equivalently the two-particle diagonal difference survives with factor ξ² and all higher-sector feeding is symmetric. For the latter assertion, before storage the diagonal is invariant under exchanging the two complementary source words and permuting their occupied pairs internally. This group is transitive on missing orbitals in charge three, and charge four has one word. Thus for bath charge r

    P_r(ξ)=((A B(ξ))_{r,2}+2ξ²/25)/6.

The maximum over [0,1] and all r is 56/625. For a finite proof subdivide into 16 equal intervals. In each local coordinate t express this quartic in the basis binomial(4,k)t^k(1−t)^(4−k). The code solves the unique linear system at t=0,1/4,1/2,3/4,1 (unique by polynomial interpolation and independence by increasing vanishing orders). All coefficients are ≤56/625, hence so is their convex combination. Equality occurs at ξ=1,r=3. This improves the loose feeding estimate of 1490. The polarity-averaged signal second moment bound becomes 112 throughout.

## JR1491C · PROVED · Joint calibration with exogenous drift
Before storage replace 5000 uniformly hidden slots by the local two-electron product pilot of 1490 B, in the preimage of the calibrated local input rotations. This assumes access to the stored orbitals at the start of the loss interval and equal transfer to the signal. Common loss commutes with passive rotations. Record zero unless both electrons survive, otherwise record the signed X result of the chosen bit. Charge is conserved after storage. Thus reference charge divided by two has expectation ξ_i, and the two-survivor indicator has expectation ξ_i². Subset averages estimate the corresponding population averages without bias under exact transfer. The signed report has mean

    w_i=ξ_i² v_i,

precisely the factor in the signal mean. Separate averages would fail. With half the slots transmitting perfectly and half blocked, taking v equal to survival or its complement gives identical separate averages but joint means .5 and zero. No independence between the schedules is needed. The joint response does not reconstruct each individual loss.

Allow signed pilot expectations r_i within e=.002 of w_i and independent trial randomness given the exogenous schedule. Keep 0≤v_i≤1. Set N=100000, m=5000, n=N−m. Predeclare L=.82 and assume the population mean μ of w is ≥L. Divide the mean signal vector from 1490 B by the reference mean R clipped to [L,1] and project to the disk. For clarity, let c,d be the pilot and signal subset means of w, V its population variance, and U=R minus the pilot subset mean mismatch. Then E[U|subset]=c and the expected conditional variance is ≤(1−μ²−V+2e)/m. Inclusion probabilities m/N and m(m−1)/(N(N−1)) give Var(c)=nV/(m(N−1)), and d−μ=−m(c−μ)/n. Clipping U moves it toward μ, hence its squared distance to d is bounded by (U−d)²+(μ−d)². Taking expectations and using V≤L(1−L) bounds that mean square by

    [1−L²+2e+((N²+m²)/(n(N−1))−1)L(1−L)]/m < .0084².

Clipping R adds at most e in RMS. Conditional signal noise is centered given allocation and pilots, so worst disk risk is at most

    [112/n+(.0084+.002)²]/L² < .00192 < .00194.

The last number is the passive floor of 1478 B. For a separately predeclared L=.90 the same calculation with .0064 gives risk below .00155. Neither rule uses a fitted survival. At v=.90 constant, ξ=.96 gives w=.82944, sufficient for the first rule. The same rule permits complete outages on 18 percent of slots if all remaining slots have unit joint response.

## JR1491D · PROVED · A check on the joint premise
Under μ≤.82, each bounded pilot Y in [−1,1] has E[1.1^((1+Y)/2)]≤1+.1(1+r_i)/2 by the chord. Average the product over uniform subsets using independence. The average product of m nonnegative factors sampled without replacement is at most their arithmetic mean to power m. Indeed replacing a maximum and minimum by their average increases the elementary symmetric sum weakly since only terms containing both can change in aggregate. Repetition converges to equality of factors since each step decreases summed squared deviations by half the squared range. Thus the moment bound is 1.0911^5000. Markov gives

    Pr(R≥.85) ≤ 1.0911^5000 / 1.1^4625 < .01.

This is a false qualification bound under the transfer model. It does not turn the unconditional risk bound into risk conditional on passing. A pilot-only improvement of the channel can defeat calibration as in 1473 D. Next test whether the signal record itself can certify transfer without trusted pilot loading. Hardware, general priority and all four program gates remain open.
