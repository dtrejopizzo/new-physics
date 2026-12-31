# CLOSED · Finite X separation with unrestricted bias
## Record check
[Coverage](bibliography/). DERIVED. Inherit [CT1409](../phase-1409-clock-transfer/FINAL-MEMO.md) and [FR1408](../phase-1408-finite-clock-risk/FINAL-MEMO.md) with independent input-blind flags, sign-blind device errors and stationary uninterrupted string law across pauses. Compare supremum expected squared error in x over x²+y²≤f² and −0.91≤r≤−0.89. Both sides may use any bias. Clock yields both reports but the loss here ignores y.

## BP1410A · PROVED · Oracle lower bound
Fix r=−0.91 and y=0 for the reference lower bound. Grant the full initial string, r and 101000 slots against the clock's 100000 plus 50 pauses of 20 slot durations. Under the [RS1401](../phase-1401-retained-spectator/FINAL-MEMO.md) pinching of each pair before mixing charge sectors, the surviving signal copies on this diameter commute after known sign corrections. The retention pattern given the string is parameter independent. Conditional Fisher information is at most the number retained divided by 1−x², by measuring in their common eigenbasis and classical data processing. The expected retention per slot is Q=P+(B+3A)/4. No independence of retention indicators is needed.

Use FR1408C with the cosine-squared prior. Its second moment is ≤f²/3 since on the positive half the density decreases while x² increases (integrate the product of their opposite differences over two uniform points). Thus E[1/(1−x²)]≤1+f²/[3(1−f²)]. Integration by parts and π<22/7 give the worst-risk lower bound

    1 / [101000 Q (1+f²/(3(1−f²))) + 484/(49 f²)].

This applies to every joint decoder, including a decoder dedicated solely to x, within the pair-first experiment.

## BP1410B · PROVED · Continuous upper enclosure
Write μ=A₁ Im U₀₀, m₂=(1−A₂ Re W₀₀)/2 and p,q for Im U₀₁, Im U₁₀ in CT1409. Let δ=4e. Before erasure the mean differs from μ by ≤δ and second moment by ≤2e. With survival h in [s,1] the variance is h times pre-erasure variance plus h(1−h) times squared pre-erasure mean. By CT1409B the averaged signed report variance is bounded by F/50 where

    F = m₂+2e−max(0,μ−δ)²+(1−s)(|μ|+δ)²+3(|p|+δ)(|q|+δ).

For divisor c the absolute raw bias is bounded by max over h=s,1 of |hμ−cx| plus δ. These bounds apply separately even for unequal block faults. Symmetric sign randomization suffices to restrict x≥0.

To interpolate, each conditional harmonic factor has modulus at most one, is affine in x and has derivative of magnitude ≤ha d_i for harmonic index h. The chain estimate FR1408A gives a E Σd_i<4 and a² E(Σd_i)²≤a²[(bR)²+9bR]<16 with R the whole-box upper slope. Differentiate the product under the finite sum, retaining endpoint signs of modulus one. Hence μ,p,q have first and second derivative magnitudes ≤4,16 and m₂ has second derivative magnitude ≤32. The raw bias bound lies below its endpoint maximum plus 16 times squared mesh width divided by eight, by linear interpolation of each signed branch.

For F the negative squared positive part contributes second derivative ≥−2(16+16)=−64. The erasure term contributes ≥−(1−s)32(1+δ). The product term contributes ≥−3[32(1+δ)+32]. Together with m₂ these give F''≥−320. At zeros of absolute values the derivative jumps only upwards because the other factors are nonnegative. The squared positive part is continuously differentiable. Thus F+160x² is convex and the 320 interpolation allowance follows. No derivative of a device fault is assumed. Endpoint enclosures use CT1409 arithmetic on 40 correlation intervals. Square the bias cap, add the variance cap and divide by c².

## BP1410C · CONDITIONAL · Separation
[Replay](checks/local.py) and [grid](experiments/local.txt). Post-design exploratory settings include smaller radii as controls. The initial exploratory interpolation constant 128 was discarded as unjustified before certification. The final comparison uses 320 and the prior second moment above. Radius selected after inspection. On the entire radius 0.10 disk, the unchanged 3.50 divisor certifies

    clock worst X risk ≤ 0.000069492 < 0.000070044 ≤ pair-first minimax X risk.

The grid also separates at 0.11 and 0.12 with different divisors. The original 0.05 disk remains undecided. This is a model-specific single-coordinate result with a continuous two-parameter input and a simultaneous receiver. It does not prove a joint minimax improvement, cover all passive receivers, or establish feasible device parameters. Next bound Y on the same radius 0.10 disk for this exact receiver to test maximum coordinate risk. All gates OPEN.
