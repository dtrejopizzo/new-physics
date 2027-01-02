# Periodic operation with one cold start
## Record check
[2664](../phase-2664-residual-frontier/LAW.md), [2662](../phase-2662-phase-speed/LAW.md), [GS](bibliography/). Reopen 2664-1 and 2664-4 with a persistent line and paid elapsed time. Priority open.

## PL2665A · CONDITIONAL · Resource contract
Use RF2664's fixed unknown r in [l,H], 0<l<H, c>0 and gap T. Start the line at zero only once. Repeat cycles of fixed period P with zero command outside the gaps and require |ω|≤cST³ at every gap end for every rate. Time is dimensionless as before. Place two sampling times α before gap start and β after gap end, with α,β≥0 fixed and α+β+T<P. Optimize the minimum over rates of the average signed phase between these times in N cycles. Compare arbitrary deterministic open-loop command trains. No rate-dependent selection. The separate statistical task allows adaptive settings between fresh electronic copies, with a stable screen, independent level resets and no feedback from the electrons to the line. Assume all operations fit P. No reset of the classical line between copies.

## PL2665B · PROVED · Memory law
Set q=exp(−rP), y_j=ω at gap end divided by ST³, y₀=0. Let z_j be the same output starting that gap at zero. Linearity gives y_j=q y_{j−1}+z_j. For the normalized command moments a_j,B_j of RF2664B,

    z_j=r(a_j−rB_j)+O(T),
    phase_j/(ST³)=a_j+[exp(−r(P−T−α)) y_{j−1}−exp(−rβ)y_j]/r.

The second identity integrates the line equation between the sampling times, including the earlier tail. Errors are uniform by RF2664B. All a_j are bounded since |z_j|≤2c. A repeated command satisfies every endpoint bound indefinitely iff |z|≤c(1−q), by the geometric sum.

## PL2665C · PROVED · Sharp train frontier
Write g(r)=(1−exp(−rP))/r and define

    B* = min(1/32, c inf_{l≤x<y≤H} (g(x)+g(y))/(y−x)),
    a* = min_r (rB*+c g(r)),
    D(r) = [exp(−rβ)−exp(−r(P−α))]/(1−exp(−rP)).

The optimum guaranteed average phase divided by ST³ equals

    min_r [(1−D(r)) a* + D(r) rB*] + O(T+1/N).

For the upper bound denote cycle averages by bars. Then z̄=(1−q)ȳ+q y_N/N. Thus |ā−rB̄|≤c g(r)+O(T+1/N). Pairwise interval overlap bounds B̄ above by B*+O(T+1/N) using RF2664B for the moment cap. For this perturbation use a minimizing pair for the ratio, which exists away from the diagonal since g is strictly positive. Therefore ā≤a*+O(T+1/N). Substitution of ȳ in the phase average gives the displayed coefficients, both nonnegative since 0≤D≤1. This is uniform over rates as 1−q is bounded below.

Conversely pairwise overlap ensures |a*−rB*|≤c g(r). Repeat the RF2664C ramp construction with these moments, scaling by 1/(1+CT) where C≥4|a*| and Cc(1−exp(−lP))≥H²|a*|/2+H³/8. This meets the exact repeated endpoint bound for small T. The transient incurs O(1/N) average error by B. Both a* and B* are positive, so the leading phase is uniformly positive. This proves optimality to leading order even against alternating commands for this signed phase objective. It does not rank designs by average squared contrast.

## PL2665D · PROVED · Calibrated information per elapsed time
For the repeated design the steady relative phase between any two fixed opposite-side aperture times is bounded above and below by positive multiples of ST³ by C, uniformly on compact separated lobes with a period margin. Its variation within either lobe is bounded by cST³ times time separation since the command is off. RF2664D's localized evaluation pairs therefore still give a steady response matrix with singular minimum at least a constant times T³. Alternatively turn off the detuning command throughout and use the h² arm. Choose one strategy for the entire run. Here h is the short capture duration independent of T.

To justify calibration during startup, in cycle j the actual and periodic line solutions differ by O(ST³ exp(−lP(j−1))) uniformly across the probed period, by the homogeneous decay from their initial difference. Integrated phase errors obey the same bound for fixed P. The L² row error is bounded by this phase error times the row norm using |exp(ix)−1|≤|x|. CAR bounds then give the same order of error in every mean occupation or occupation difference, uniformly in the packet. With the fixed schedule and proportional groups in PS2662D, each sample mean differs in expectation from its steady counterpart by O(ST³/N) by geometric summation. Its variance is O(1/N) by independent electronic copies under deterministic commands. Hence the same least-residual bound applies with an added squared bias O(S²T⁶/N²) before inversion. No stabilization trials are omitted.

Conversely on every admissible history the endpoint cap and B bound all within-window phase differences by O(ST³), using free decay outside gaps and the integrated gap equation across them. PS2662D's conditional probability and divergence bounds apply, including adaptive controls with the cap on every history. With N=floor(elapsed time/P)≥1 the calibrated minimax squared error has order

    min(b², 1/[N(h⁴+T⁶)]).

This is a fixed-period result. The constants need not be uniform in P. It assumes independent electronic preparations and readout resets, not a memoryless control line.

## PL2665E · NUMERICAL · Exact example
[Checks](checks/), [results](experiments/control.txt). Set [l,H]=[1,2], P=log 2 and α=β=0. Then D=1. The minimizing pair in C is (1,2): increasing y decreases the ratio since g is decreasing, and at y=2 the derivative in x has numerator g′(x)(2−x)+g(x)+g(2)>0 since |g′|≤P²/2<1/2 by the integral representation of g and g≥3/8. Thus B*=min(1/32,7c/8) and the threshold c is 1/28. At c=1/96 the two endpoint constraints touch at a*=11c/8. The guaranteed coefficient is 7/12 of the fresh-start coefficient in RF2664E. This concerns phase between gap boundaries, not a measured gain at finite lobe width.

## PL2665F · NO-GO · Naive repetition
At those same parameters the fresh-start construction of RF2664E has z at r=1 tending to c. Its second gap yields y₂ tending to 3c/2, violating the cap for sufficiently small T. Exact zero residual across an interval also remains impossible for a nonzero common train: apply BRK1 to the first gap and induct.
