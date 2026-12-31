# CLOSED · A lower sufficient carrier at the retained port

## Record check

[Thermal input](../phase-171-thermal-stream/FINAL-MEMO.md), [causal rows](../phase-170-repeated-stream/FINAL-MEMO.md), [literature](bibliography/), [constants](checks/). Route 171-1 reopens by comparing outputs. Priority OPEN.

## TOC1 · PROVED · Decoupling with deterministic guards

Keep TST1 and identical pulses on every fixed slot, with dimensionless empty interval at least G>0 between consecutive uses of a given line. Let q be the common diagonal of K. Write r=exp(−3G/(2B)). Then the entire noise state is within half trace distance

    M R,    R=2 L r / (3 G (1−r))

of independent thermal modes of occupation q, even before processing.

Indeed off the diagonal the convolution kernel of F has absolute value bounded at separation s by exp(−π|s|/(2B))/(π|s|). To see this, Fourier transform F' instead in the distributional derivative identity and divide by |s| away from zero, using kernel normalization 1/(2π). Shift the frequency contour towards decay by π/(2B) in the imaginary direction. The nearest poles are at distance π/B, vertical ends vanish by exponential decay, and the shifted derivative has absolute integral ∫ B exp(Bν)/(1+exp(2Bν)) dν=π/2<2. This avoids assigning any value to the singular kernel at coincidence.

Each normalized pulse has integral absolute value at most √L. Slots j steps apart have separation at least jG and distinct lines are independent. The factor t/(1+t) for the incoming part only decreases off-diagonal entries. Summing both directions gives absolute off-diagonal row sum at most R. Hence all eigenvalues lie within R of q by taking a largest eigenvector component. Diagonalize K without changing qI. In this basis both density matrices are products of occupation laws by gauge invariant Wick factorization. Coupling corresponding Bernoulli coordinates with common uniform numbers gives disagreement at most MR. The basis change is only a norm calculation, never an operation on future slots.

## TOC2 · PROVED · Sharp single-use comparison with memory

For a product noise slot write h=1−t². Compared with vacuum, output half trace distance is at most hq with any input and reference, with equality on an empty source. Order spectator modes first, source next and noise last. The even beam splitter acts on the last two factors, with retained row (t,√h) after absorbing a fixed source phase. Its one-particle matrix can have second row (−√h,t), so it fixes the empty and double occupations. For an empty environment, output occupation is t² times input occupation. For a filled environment add h. In both cases the input coherence is multiplied by t, by taking the overlap of the discarded coordinates for the two source basis vectors. Thus on a joint state the mixed-minus-vacuum output equals

    h q ρ_reference ⊗ (|1><1| − |0><0|).

This block calculation includes odd source coherences paired with odd spectator blocks. The spectator ordering is legitimate because the fresh mode has an even product state. Already prepared other rails may be spectators. Replacing slots successively, every hybrid has a common prefix and a contractive common suffix including classical feedback, so the total bound against vacuum is M(R+hq) by TOC1. No conditioning on a successful branch is allowed. For product noise, empty probes and an any-click test attain 1−(1−hq)^M, matching the first-order coefficient for fixed M as q tends to zero by binomial expansion. This diagnostic does not assert optimal risk on the prescribed signal ensemble.

## TOC3 · CONDITIONAL · Strict improvement of the certificate

Take B=25, L=8192, G=800, α=1/50. By TST2,

    q ≤ [t ((32/(αL))^16 + exp(−B(1−α))) + exp(−B)]/(1+t).

The [exact check](experiments/outputcost.txt) uses reciprocal degree-100 positive exponential sums as upper bounds. Total output distance is at most 82265084 × 10^(−15), below 1/4000000. At this B even the infimum in TST1 exceeds that tolerance by monotonicity and the B=28 test. This comparison holds for the same pulse and noise model on both sides. The disk risk surcharge is at most four times the output distance, preserving the [TST2 risk separation](../phase-171-thermal-stream/FINAL-MEMO.md) under its assumptions. With minimum guards the scheduled duration is (100000 L+99999 G)/Ω seconds excluding setup, and longer processing gaps also qualify. This trades time for a smaller carrier requirement. It does not establish a device speed or the least possible B. Next test whether smooth endpoints can remove the thermal guard cost without assuming independence.
