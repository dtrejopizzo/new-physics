# Signed and squared phase select different controls
## Record check
[PL2665](../phase-2665-periodic-line/LAW.md), [RF2664](../phase-2664-residual-frontier/LAW.md), [PS2662](../phase-2662-phase-speed/LAW.md), [GS](bibliography/). Reopen 2665-3 with squared phase and a separate local estimation comparison. Priority open.

## AL2666A · CONDITIONAL · Contract
Keep the cold start, independent trials, pole interval [l,H], fixed period P and uniform endpoint cap of PL2665. Set α=β=0 for the control objective. Let Q be the supremum over robust open-loop trains of the minimum over rates of the average of squared gap phases divided by S²T⁶. The comparator repeats one command admissible indefinitely. For the separate Fisher test fix the same finite-width remote occupations in both arms, allow no other readout and use known conditional likelihoods at the true rate. This does not eliminate unknown-rate nuisance by estimation.

## AL2666B · PROVED · Pointwise ceiling
With q(r)=exp(−rP), put g±(r)=(1±q(r))/r and

    B± = min(1/32, c inf_{l≤x<y≤H} [g±(x)+g±(y)]/(y−x)).

Each fresh contribution z_j=y_j−q y_{j−1} satisfies |z_j|≤c(1+q). By RF2664B, |a_j−rB_j|≤c g+(r)+O(T). The interval overlap test and moment cap give |B_j|≤B+ + O(T), uniformly, using a minimizing pair as in PL2665C. At the gap boundaries the scaled phase is rB_j+O(T) because the earlier residual contributes only (exp(rT)−1)q y_{j−1}/r. Testing r=l gives Q≤l² B+²+O(T). The same bound with B− holds for the repeated comparator by PL2665B, and its positive periodic optimizer attains that leading coefficient. The sign of the target phase is immaterial here.

## AL2666C · PROVED · Feasible optimal alternation
Take a+=min_r(rB+ +c g+(r)). Pairwise overlap and RF2664C give a single base command with B=B+ +O(T) and |z(r)|≤c(1+q(r)). Specifically use its ramp perturbation with moments a+,B+ and divide by 1+CT with C≥4|a+| and Cc≥H²|a+|/2+H³/8. The pointwise tolerance for this isolated command is intentionally larger than the allowed endpoint in the train.

Let ρ=exp(−lP). In cycle j≥1 apply the base command multiplied by (−1)^(j−1)(1−ρ^j). Then

    y_j=(−1)^(j−1) z t_j/(1+q),
    t_j=(1+q)(1−ρ^j)−q t_{j−1},    t₀=0,
    1−t_j=C₀ ρ^j+(1−C₀)(−q)^j,    C₀=ρ(1+q)/(ρ+q).

Here 1/2≤C₀≤1 and q≤ρ, so 0≤1−t_j≤ρ^j. Every endpoint is feasible, including startup. The average squared multiplier differs from one by at most 2ρ/[N(1−ρ)]. Thus

    Q = l² B+² + O(T+1/N).

This proof uses the actual phase multiplier 1−ρ^j, not the endpoint factor t_j. Alternating with full amplitude from cycle one need not be feasible.

## AL2666D · PROVED · Example and temporal objective
At [1,2], P=log 2, c=1/96, the plus ratio is minimized at (1,2). Increasing y reduces it. For y=2 the numerator of its x derivative is g+'(x)(2−x)+g+(x)+g+(2), increasing since g+ is convex (differentiate exp(−Px)/x and 1/x). At x=1 it equals 5/8−(log 2)/2>0. Hence B+=17c/8 versus B−=7c/8 from PL2665E. The leading mean-square ratio is 289/49. This does not contradict signed optimality, since alternating phases cancel in the signed average.

## AL2666E · PROVED · Finite-width Fisher separation for a fixed menu
Use p=2 in PS2662, a fixed real positive screen on the relevant square, and the same two-lobe remote gates in both designs. The gap tends to zero around an interior cut. For any sufficiently small fixed ε>0 choose two independent evaluation pairs from open intervals immediately left and right of the cut, each within ε of it. Independence follows by the analytic continuation argument in DR2663E. Fix these pairs before choosing widths. Use nonnegative unit-integral smooth bumps of equal weights at each pair, scaled by a common small amplitude γ via SA2661C. The physical coupling is real, and detuning multiplies the effective row by the phase accrued from entry to readout. Take only the final remote occupation. Use 100000 cycles, discard the first eight in both designs, and group the rest into 49996 consecutive pairs, one use of each setting per pair.

Here are details to control the potentially ill-conditioned evaluation matrix. Let M have rows 2ηD(t_i,s_i)W(t_i,s_i) in PS2662C notation with a consistent orientation. It is invertible. Divide each cycle's mean derivative by γ²ST³ c r. At point probes its row is the corresponding row of M multiplied by the scaled gap phase divided by cr (gap phase already in ST³ units), up to an additive multiplier bounded by 2ε/l from integrating the two free tails and a uniform O(T⁶) sine error. Indeed within-lobe diagonal contributions vanish and the endpoint detuning bound is cST³. Choose ε so 2ε/l<1/400. For smooth lobes the error from point evaluation tends to zero uniformly as widths decrease: within each lobe the phase divided by ST³ has derivative bounded by c, and the cross phase divided by ST³ is uniformly bounded by B. Here B denotes the bound in section B. The packet kernels are uniformly continuous. These estimates apply to the scaled sine as well by its Lipschitz inequality. After fixing M make the two-row error times M inverse smaller than 1/400 in operator norm by narrowing the bumps. Then choose T small enough that the sine and moment remainder errors after normalization together are below 1/200. Thus on each cycle pair the normalized derivative matrix times M inverse differs by at most 1/100 from a diagonal with entries

    alternating: ±(1−2^(−j))17/8,    repeated: B_command/c clipped to [−7/8,7/8].

Clipping changes the repeated coefficient by O(T) by B. All smallness choices can be uniform over allowed repeated commands, j and r. The slope singular values in these coordinates are therefore bounded below by 0.99·17/8−0.01 for alternating, and above by 7/8+0.01 for repeated (respectively minimum and maximum).

At θ=0 the central Bernoulli probability converges uniformly to the same mixed reset population as γ decreases because the captured row norm is O(γ) and the initial level is independent. Use one fixed reset population in (0,1). Choose γ small enough for every inverse Bernoulli variance to be within relative 0.01 of the common limit and to meet the peak and slew caps. Fisher is the sum of the derivative outer products weighted by these inverse variances. Undoing the common coordinate and scale changes preserves positive order. Consequently the conditional two-parameter Fisher matrix of alternating operation strictly dominates five times that of any repeated command on this same menu, for all rates in the interval. The conclusion is existential for sufficiently small but finite widths, γ and T. Absolute information may be arbitrarily small. It is not a comparison against optimized signal-plane measurements, and it is not a calibrated 100000-shot risk certificate.

## AL2666F · NUMERICAL · Margins
[Controls](checks/), [results](experiments/control.txt). Exact endpoint examples and the rational lower comparison factor 30861875/5625296 exceed five for the stated margins. Existence of sufficiently small controls follows analytically in E, not from the finite recurrence checks.
