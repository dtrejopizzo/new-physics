# CLOSED · How fast must the four-body coherence reach a survivor?

## Record check

[780](../phase-780-before-attenuation/FINAL-MEMO.md) separates a processor and a loss channel. Here the two act together. [349](../phase-349-continuous-drive/FINAL-MEMO.md) treats a different drive. [Search limits](bibliography/README.md), [check](checks/speed.py), [receipt](experiments/speed.txt). The ramp duration, bin count, speed grid and single-survivor converse were selected during analysis. No priority or experimental claim.

## LDC1 · PROVED · Exact law during distributed loss

Keep BAT2's four dual rails in the aperture modes, with one electron per slot initially. Work in angular frequency units. Each slot undergoes independent exponential removal of rate γ>0 over [0,T], including during all pulses. Survival η=exp(−γT). A removal traces that slot and leaves it empty. This follows for equal Markov vacuum losses on the two modes of a slot with jumps √γ a_j. Their summed squared jump operators give γ times slot number. Between jumps the nonunitary part is scalar on each occupied-slot pattern, and summing over the two lost modes traces the rail bit. Fermionic ordering signs cancel within a fixed pattern. The controls preserve patterns and terms involving a missing slot vanish. Consequently the independent removal clocks can be sampled first. No path information from the environment is read.

Use just stages one and two of BAT2. Drive both controlled flips with nonnegative rate f for duration D and exchange with nonnegative rate g for duration E, D+E≤T. Define F(t) and G(t) as their respective integrated angles in local pulse time, capped at the pulse end and zero before the start. Assume F(D)≤π/2 and G(E)≤π/4. For an exponential lifetime τ put

    B = E sin F(τ) = ∫₀ᴰ exp(−γt) f(t) cos F(t) dt
    J = E sin(2G(τ−D)) = ∫₀ᴱ exp(−γ(D+t)) 2g(t) cos(2G(t)) dt
    H = sin(2G(E)).

These follow by integrating the derivative up to the random stopping time. Ignore the B slots at output. Select a uniformly random surviving A slot if any and use the BAT2 packet-dependent vote. Its activation is s=2η−η². For relative phase Δ the mean conditional on activation is

    W cos(Δ+φ)/2,       W = B² (2J−ηH)/(2−η).

Indeed given both A slots survive decoding, a B slot corresponding to input one is rotated to cos F|1⟩−i sin F|0⟩ until removal or pulse end. The input-zero branch remains |0⟩. Tracing B multiplies the off-diagonal by an overlap of magnitude sin F. The two phases cancel between complementary branches, giving B². Early loss of the other A during decoding kills the complementary coherence because that A still stores orthogonal bits. Conditional on a specified A surviving, exchange continues until the other A disappears or the pulse ends. Its generated population difference is proportional to sin(2G) by the BAT2 rotation, and tracing the other A then preserves this difference. All other input coherences are invisible since the measured populations after exchange preserve total A occupation. The uniform diagonal contributes zero. Thus each A vote weighted by its survival has mean ηB²J cos(Δ+φ)/2. On double survival each has conditional mean B²H cos(Δ+φ)/2. Subtract one duplicate and divide by s. No stable common phase is required.

## LDC2 · CONDITIONAL · Finite speed and finite slew

Let Ω bound each driven term's angular rate. For full angles take trapezoids with linear ramps of duration r/Ω each, r=1/4, peak Ω and plateau duration (angle−r)/Ω. Thus D=(π/2+r)/Ω and E=(π/4+r)/Ω. Each amplitude is continuous with slope bounded almost everywhere by 4Ω². This is a slew constraint, not a hard spectral cutoff. Program the exchange phase before the pulse while its amplitude vanishes.

Write R=Ω/γ. The time to accumulate angle x is at most (x+r)/Ω because the total integrated deficit from peak speed is r. Change variables to accumulated angle in LDC1 and use exp(−y)≥1−y. Integrating x cos x gives

    B ≥ 1−(π/2−1+r)/R
    J ≥ 1−(π/2+r+π/4−1/2+r)/R.

Compare at η=.035, the BAT3 Lipschitz radius 2π, full pairing range, 25000 attempts. For R≥15 the pulses fit since γ(D+E)<1<γT. Uniform passive controls under equal continuous loss still commute through each attenuation increment by BAT1, so the same passive risk lower bound .829149 holds. Additional time after pulses is exposed to loss on both sides.

For each of nine equal bins take 2777 comparisons of its center to zero, discarding seven remaining attempts. Choose a fair quadrature on each attempt as in BAT2. Average activated complex votes (vote times 4 or 4i), then project to the unit circle, with a fixed tie convention. The mean on activation is W times the target ratio. No numerical gain calibration is used. For analysis divide the average by positive W before projection. Its conditional single-sample variance becomes V=16/W²−1. With z=2778s, the reciprocal-count proof in BAT3 bounds integrated squared quotient risk by

    4 [1/z + V(1/z+3/z²) + 40/(12·9²)].

The receipt uses outward rational bounds. At R=15, W>.750571 and risk <.768229. At R=20 risk <.683834. Monotonicity of the lower certificates extends each guarantee to higher R. At R=10 the bound is inconclusive. These are sufficient ratios for this design, not optimal thresholds. Actual interaction strengths, mode isolation, finite temperature and losses outside the clock model remain unverified.

For fixed R>0 with full pulses and T sufficiently long, B,J are positive constants and W tends to B²J as η decreases to zero. With known parameters the LPM2 chain can divide each vote by W. Its active second moment 16/W² is bounded at fixed R for sufficiently small η. Thus the linear effective budget order of BAT2 persists for the pair protocol. The survival converse still applies since the all-empty branch has input-independent probability and the remaining conditional channel is trace preserving on the code.

## LDC3 · PROVED · Cubic suppression in the slow regime

Consider the independently offset-averaged pair and condition on exactly one specified survivor. Allow arbitrary one-slot rotations and two-slot pattern-preserving interactions acting only on occupied slots, with sum of two-slot angular operator norms bounded by Λ at every time. No coupling to protected memory. For any final Hermitian observable of norm at most one, its mean differs between any two relative phases by at most

    min(2,48(Λ/γ)³).

Fix the lifetime pattern first. Represent removed slots as inert after their removal, delaying traces until the end. Work in the interaction picture of the local rotations. After the last nonsurvivor dies at time L only local rotations remain. Backward propagation of the measured observable has a nested commutator expansion through order two with an integral remainder at order three. Explicitly, for the propagator U from 0 integrate d(U†OU)/dt=U† i[H(t),O] U and iterate twice more on each fixed inner observable up to its outer integration time. Each commutation with a pair term adds at most one slot to the support of each summand, since disjoint terms commute. Through second order all terms miss at least one slot. Their means coincide because the phase-dependent difference connects words differing on every slot. The remainder norm is at most (2ΛL)³/6 by unitary invariance and simplex volume. Expectation differences cost at most twice this. Conditional on the pattern of survival at T the other three lifetimes are independent exponentials truncated above at T. Their maximum cubed is bounded by their sum of cubes with expectation ≤18/γ³. Averaging proves the bound. The clock pattern carries no input-dependent likelihood.

The exponent is attained up to constants without a slew cap. Take T≥3/γ, D=E=1/γ, square rates Ω with 0<R≤π/4. Condition on A of packet one alone surviving. With probability at least (exp(−2)−exp(−3))³ the other slots all last through 2/γ and die by T. On this event the difference of mean votes at aligned and opposite phase is sin²(R) sin(2R). On all other histories the averaged difference is nonnegative by the stopped-angle calculation. Since sin x≥2x/π on [0,π/2], the difference is at least a positive constant times R³ with Λ=2Ω. The converse concerns the single-survivor branch, not total information from every occupation sector.

Next derive the joint efficiency and speed frontier across survivor counts and test whether rare higher-count branches change the optimal continuum rate.
