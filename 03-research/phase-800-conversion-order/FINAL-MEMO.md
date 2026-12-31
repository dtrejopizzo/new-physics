# CLOSED · First erasure bounds the information that control can save

## Record check

[799](../phase-799-conversion-dephasing/FINAL-MEMO.md) CDP3 optimizes a sequential single-slot contrast. [782](../phase-782-survivor-frontier/FINAL-MEMO.md) SVF3 supplies a different, rare parity event. [665](../phase-665-parallel-exchange/FINAL-MEMO.md) concerns parallel pointers on different preparations. Keep the same parity readout in both schedules here. [Search limits](bibliography/README.md), [exact comparisons](checks/order.py), [receipt](experiments/order.txt). The equal-area pulse comparison was developed during analysis. No priority or device claim.

## CVO1 · PROVED · A control-independent first-event bound

Take the continuum-embedded four-slot source of [778](../phase-778-drift-quotient/FINAL-MEMO.md), ordered by packet then arm. Average a fresh common phase as in HIN2, leaving weights 1/4 on 0000 and 1111 and 1/2 on ψ_θ=(u+exp(iθ)v)/√2, where u=0011, v=1100. Here θ is the difference of the two sampled field phases. Only that harmonic is unknown. The two alternatives differ on every slot.

During a conversion window each slot independently suffers complete rail dephasing at Poisson rate ν>0 and removal at rate γ. These are projections with unobserved outcomes and traces into inaccessible environments. All gates preserve each slot occupation. At the deadline apply full occupation dephasing before downstream access. There is no early memory, measurement, free mixing or coherent bypass. For a lower risk bound we even allow arbitrary bounded many-slot driving Hamiltonians, provided the total angular operator norm is ≤Ω and ≤St at elapsed time t. The latter follows from zero start and derivative norm ≤S. Known diagonal phases can be absorbed into the frame. No unlimited off-diagonal controls. Define

    a=min(1,Ω/ν,S/ν²).

At the first dephasing or removal, or the deadline if earlier, write τ for elapsed time. The first-event distribution is independent of input and drive since all four slots remain occupied until any removal. Fix its time and type. The pre-event propagator U obeys ||U−I||≤min(2,Ωτ,Sτ²/2) in the diagonal frame. Implement the event by an isometry V copying a rail bit to the environment, or transferring that bit there on removal. At the deadline copy all bits. There exists an environmental projection P onto the record corresponding to v rather than u. Then exp(−iθP)Vψ_θ is constant. The derivative in θ of exp(−iθP)VUψ_θ is therefore bounded in norm by 2||U−I||, by subtracting the undriven vector. The environmental phase has no effect on any later system operation.

Purify the unchanged components with separate flags and use the same dilation for the remaining dynamics at fixed event. Integrating the derivative for a phase difference d and taking half the squared vector distance bounds real overlap deficit by d² E||U−I||². Since τ is bounded by the first of four dephasing clocks this expectation is at most

    min(4, Ω²/(8ν²), 3S²/(128ν⁴)) ≤ 4a².

Averaging purifications with common flags and using the adaptive branch argument of LPM3 gives a per-attempt budget O(a²), including arbitrary post-deadline measurements and quantum memory. The bound only needs one event whose inaccessible complement distinguishes the two unperturbed words. Complete loss of the initial harmonic before access is different from full dephasing after a controlled encoding.

## CVO2 · PROVED · A matched pair of schedules

Set the common deadline to 1/ν and take γ≤ν. Use disjoint exchanges of slots (1,3) and (2,4) with real rotation convention of SVF3 and controllable relative phase φ. Require all four electrons at the deadline, an event of probability s=exp(−4γ/ν)≥exp(−4) independent of θ. Read whether bits 1 and 2 disagree. A loss is recorded separately. Terminal dephasing leaves this event intact. No claim here about later lossy storage.

* Parallel. Each exchange is a symmetric triangle of duration 1/ν and peak aν/8.
* Serial. Use consecutive symmetric triangles each of duration 1/(2ν) and peak aν/4.

Both have identical window, individual integrated angle a/16 and aggregate peak aν/4. The sum of absolute slopes is at most aν² in either case. Both fit Ω,S. Define A=a/8, the Bloch rotation angle of each pulse. Assume a>0.

In a mismatched pair the one-particle bits form a logical two-level system. A hit on either slot projects this logical system in its population basis, so cuts have rate 2ν. For a given pair let α_j be the increments of double angle between successive cuts, including the two ends. Pulling the output sign back through the rotations and cuts gives coefficients

    D=E product_j cos α_j,
    C=E [sin α₁ product_{j>1} cos α_j].

Indeed after the first cut only the population component is carried into each succeeding interval. Include waiting time before the first drive, which can make α₁ zero. The two clocks for the pairs are independent. In the complementary superposition each pair starts in the same logical bit as the other. The two population signs are initially perfectly correlated and the transverse product is cos(θ+φ). Mixed longitudinal and transverse terms vanish because a single flip leaves the two-word support. The other two constant words cannot give disagreement. Consequently conditional on survival

    Pr(odd)=m−c cos(θ+φ),     m=(1−D₁D₂)/4,    c=C₁C₂/4.

In particular 0<c≤m≤A²/4 because cos of a sum is at most the product of cosines here, so D≥cos A. On the no-cut event for a pair C≥exp(−2) sin A in either schedule, hence c is bounded below by a positive constant times a². This is a rare event with probability and contrast of the same order.

## CVO3 · PROVED · A strict finite contrast and information comparison

Normalize each pulse duration to one. The parallel cut process refines the serial one during its pulse by Poisson superposition (rates 2 and 1). Each split increases the cosine product, hence D_parallel≥D_serial and m_parallel≤m_serial. Idle cuts outside a pulse do not affect D.

For any partition the transferred coefficient lies between (1−A²)α₁ and α₁: use sin x≥x(1−x²/6) and the cosine product at least 1−A²/2. The expected first increment is the integral of angular speed times the probability of no earlier cut. A symmetric unit-area triangle on [0,1] is the convolution of two uniform densities on [0,1/2], with Laplace transform

    L(z)=[2(1−exp(−z/2))/z]².

For the parallel pulses the first-increment expectations are both A L(2). For the serial pulses they are A L(1) and exp(−1) A L(1), including the second pulse's wait. Therefore

    c_parallel/c_serial ≥ (1−A²)² exp(1) L(2)²/L(1)²
                       = (1−A²)² cosh(1/4)^4
                       ≥ (1−1/64)² (1+1/32)^4 > 1.095915.

By [787](../phase-787-harmonic-information/FINAL-MEMO.md) HIN1 the directional harmonic energy of the survival-labelled odd record is s c²/[m(1−m)]. This is also the classical Fisher information at quadrature. Since m≤1/2, the parallel to serial ratio exceeds 1.201030 as certified by the rational comparison. This is against the specified equal-area serial pulses, not the optimal serial schedule. It is not a 20 percent reduction in reconstruction risk.

## CVO4 · PROVED · Same optimal order despite the strict improvement

Take φ uniformly among the four quarter turns and return −2 exp(−iφ) on a surviving odd event and zero otherwise. Its mean is s c exp(iθ) and second moment 4s m. Dividing by the known response gives second moment O(1/a²), uniformly for γ≤ν. The phase can be programmed as an exchange coupling phase. The formulas also hold without common twirling since the constant sectors do not enter the odd event. With known rates and the [779](../phase-779-local-pair-minimax/FINAL-MEMO.md) continuous Hölder field and pairing range h, both constructions attain minimax order

    min(1, (Na²)^(−2β/(2β+1)) + 1/(Na² h²)).

Use LPM2 with per-edge second moment from above. Conversely CVO1 gives LPM3's adaptive overlap hypothesis with budget proportional to a². The sinusoid and tent alternatives of LPM4 give the matching order, using independent common offsets in the converse. For a=0 the output is insensitive to the harmonic. Thus neither concurrency nor changing the receiver within the allowed pre-deadline class can improve the order. The gain over a single signed vote cannot be attributed to scheduling alone. The measurement uses a different statistic and requires four surviving electrons.

The receipt checks transform algebra, first-event moments and lower comparison constants. It is not a device simulation. Next remove the mandatory terminal projection and determine how much residual phase a finite-bandwidth memory can preserve without violating the drive budget. No claim of a universal uncertainty principle follows.
