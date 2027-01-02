> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). RETRACTED original control certificates in 2785B, 2785C, 2785E, 2785F. Historical text below. Use the revised assumptions in PC2791B–C.

# Early exchange without inverse shaping
## Record check
[Screen](bibliography/), [serial](../phase-2783-guard-clock/LAW.md), [exact overlap](../phase-2784-dark-transfer/LAW.md), [input](../phase-2782-pole-tails/LAW.md), [transfer](../phase-2781-transfer-budget/LAW.md). Reopen 2784-7 by allowing missed amplitude. Width and error box selected after risk exploration.

## EE2785A · CONDITIONAL · Access
Use GC2783A and PT2782 unchanged (100000 attempts, independent banks, θ≤.01, common pole .02±.000004, input command slew ≤6000). Replace only the serial swap. Two empty memory slots have no line port. In T units start the same triangular hopping at 1−p with p=.002 and end at 1+g with g=.0005. Width w=p+g. Allow an unknown static common multiplicative error ≤.0019 on both pairs. No detuning. Remove the common swap phase at output.

## EE2785B · PROVED · Damping
Compare first using the original unwarped B. Within the last p, |B|≤62p by PT2782B, hence |B'|≤40+(62p)³/2<41 by PT2782C and |B|≤41(1−t). Write E=41²p³/3. For comparison only, omit the damping BB*/2 after 1−p while retaining the input forcing. The output error for a unit field is ≤E/2 in norm: propagate the omitted damping applied to the true trajectory by the undamped unitary, using true trajectory norm ≤1 from passivity. Two output rows cost ≤√2 E/2 in Hilbert–Schmidt norm. Doing this in both the early and perfect serial reference costs less than 2E. The auxiliary undamped map is not treated as physical.

## EE2785C · PROVED · Missed arrivals
In the undamped comparison a bright input at elapsed time x from swap start reaches memory with coefficient cos δ, where δ is π/2 minus the remaining actual angle. The ideal serial coefficient is one. For zero error the elapsed angle A obeys A≤π(x/w)² because the rising linear envelope dominates the triangle. Thus the nominal missed row norm squared is at most

    41² π⁴ p³ (p/w)⁸ /4 · ∫₀¹ u⁸(1−u)² du,

using 1−cos A≤A²/2. The integral is 2/990. Only late arrivals contribute, since preexisting bright storage transfers exactly. This gives norm below .000335.

## EE2785D · PROVED · Calibration
Remaining-angle error is at most q=.003 by the total area. On late arrivals cosine Lipschitz continuity adds ≤q√E. On the state already loaded at 1−p the amplitude error is ≤q²/2 by stationarity at full transfer. Its two-row map has Hilbert–Schmidt norm ≤√2 by contraction, so add at most q². This quadratic benefit would not follow for arbitrary axis errors.

## EE2785E · PROVED · Delivered pulse
At fixed actual hopping the PT2782D input perturbation still costs ≤.0011 for pilots and ≤.0001 differentially by TB2781B projected onto two rows. Combining B–D gives pilot error ≤.00147. On the guard the delivered tail is bounded by 1.00007·62·.000004 and propagation contracts, giving exterior norm ≤.000006. Substitute these three budgets in PT2782E and TB2781C–D. This explicitly trades a larger interior error for a smaller exterior allowance.

## EE2785F · NUMERICAL · Comparison
The [exact rational replay](checks/control.py) gives [risk](experiments/control.txt) below .002034525 against GC2783C's floor .002035. This is a certified separation of bounds, not a measured effect size. At T=100 ps the width is .25 ps and nominal hopping peak π/w divided by 2πT is 2 THz (actual ≤2.0038 THz). Nominal hopping slew 2π/w² is one twenty-fifth of the serial value. These ratios concern the serial triangular design only. The input waveform and pole allowance are unchanged.

## EE2785G · OPEN · Physical cost
A sub-picosecond gate, fresh banks and tightly calibrated poles remain assumptions. Neither macroscopic advantage nor a universal ceiling follows. Next compare the required hopping energy and rise time with a documented electron coupler and test whether lengthening T preserves the thermal and source budgets.
