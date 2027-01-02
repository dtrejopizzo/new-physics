# A common control and the charge sectors of the readout
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PS](../phase-2355-partial-swaps/LAW.md), [BT](../phase-2354-branch-twirl/LAW.md), [SL](../phase-2352-shared-lead/LAW.md), [CC](../phase-2351-causal-combiner/LAW.md). Routes, project and context screened for correlated drives, shared signs and roots of unity. PS2355F invalidated the product formula. Here keep the coherent block and bound its effects. The phase-cycle converse and constants are post-design. Fourier orthogonality itself is standard.

## CO2356A · CONDITIONAL · Remaining control
Keep PS's fixed slot budget, logical phase, fresh fair global permutation and pre-error visibility V in [.90,.95]. Drop all six private local direction signs. Conditional on any fixed external schedule, the residual is ∏ exp(−i δ_j X_j), |δ_j|≤.09, the same after either intended command. The offsets can be identical, unequal or signed. Allow arbitrary classical mixtures of such schedules independent of source, readout and current commands. The proof does not grant a coherent bath control, axis errors, or offsets dependent on which command was selected. Retain the PS survival leakage budget and encoder on arbitrary strings. All transfers are conditional on controls fitting upstream time.

## CO2356B · PROVED · Coherent contrast
Write A=∏ cos δ_j and S=∏ sin δ_j. In the uniform-string block the residual has diagonal A and off-diagonal −S because (−i)^6=−1. Multiplication of the balanced logical density on both sides therefore gives twice its unnormalized upper-to-lower entry
    V_c = V(A²+S²)−2AS.
Only this entry contributes to the all-signal raising product, since that product maps the all-upper string to the all-lower string. The tag correction refers to the actual occupied first rail. We have
    .85 < .90(1−6·.09²)−2·.09^6 ≤ V_c ≤ V ≤ .95.
For the upper bound expand 1=∏(cos²δ_j+sin²δ_j). The 62 nonuniform terms pair with their complements, so their sum is at least 62|AS| by arithmetic-geometric mean. For the lower use A²≥1−Σ sin²δ_j. This is a signal coefficient, not a visibility conditioned on the uniform sector.

## CO2356C · PROVED · Mixed terms and counts
Include rejected paths in each station's signal number. On a good reset there is exactly one signal electron per station. Thus in each raising bilinear both fields must come from the signal or both from the background: a split term changes that station's signal number. The tag readout does not change it. Coherent errors can now leave nonzero terms for any proper subset of whole bilinears. Each background bilinear costs at most q² in operator norm, q=.0011 by CC. The absolute error in the raw complex mean before additional erasure is at most
    E=2[(1+q²)^6−1]<.000015
by the CAR norm, also for a correlated state of the source and lead and for either corrected tag arm.

The logical pair after BT has one-station marginal I/2, since tracing the other five removes its off-diagonal. A product of local rotations preserves that marginal. The vacuum-reference coincidence effect is diagonal on rail strings. Stations two through six have identical matched overlaps on both rails, so only the first marginal is needed and the reference count is unchanged. The first commutator still changes total signal number; CC's .0005 count perturbation holds. These facts concern the current-command average at a fixed past, before seed-dependent erasure.

## CO2356D · PROVED · Hidden comparison without a classical error pattern
For the two constant phases consider the state immediately before the unknown encoding. Its joint distribution of first-station rail occupations for the train is uniform on binary strings. To see this, take a hypothetical first-rail projective measurement after each local rotation, summing over the fresh global seed. For every incoming memory state the conditional outcome probabilities are one half by C. There is no later action on a past preparation by the source, so induction gives the joint diagonal distribution. This statement does not require independence of other observables.

Purify the source including seed registers. Decompose in the physical rail-string basis after the rotations. In the hidden overlap comparison before lead mixing, distinct strings remain orthogonal. At stations two through six this follows from rail labels. At station one the occupied upper and lower paths are disjoint even including rejects and cavity dumps: the lower rail carries respectively zero or one and never meets the controlled pole. Marker alignment does not touch that rail. For fixed reset flags, same-string overlaps for the constant phases depend only on first-rail occupations; memory and seed vectors enter by their squared norms. Consequently averaging overlaps uses exactly the uniform diagonal distribution just proved. Grant the seed registers coherently and then dephase if desired. The DR and CC product of branch averages and hidden floor above .001576 follow. This avoids granting a fictitious independent error-pattern flag for a coherent rotation.

## CO2356E · PROVED · Finite transfer without extra cycling
At a good selected trial, the perturbation from C in the conditional scalar divided by λ=1.75/1.36 is bounded by E/(.66λ)<.000018, since the good complete probability before survival is at least .999^10(.999²+.59²)/2−.0005>.66. This uses the odd-parity identity of CD2347E. The pre-leakage bias allowance .0009 in SL included the tiny all-background error; adding .000018 is conservative. PS's leakage coupling costs 2ε/(.124λ) with ε=.00005. Thus in the EM midpoint proof the vector allowance is
    b=.06(.016+.05/1.75)+2.5(.000918+2ε/(.124λ)) < .00655.
The quota floor .124 is unchanged. PS's root bound .02813 before adding .45b gives risk at most
    [(.02813+.45b)²+(8/20000)·.04²]/(1−.12²)<.001.
The CC good target score exceeds .121 before this perturbation. Subtracting E, 4·10^(−5) for reset faults and 4ε leaves more than .12. The .096 threshold retains each error below .002 under the earlier conditional nulls. Thus the 94400 live trials need no private local reversal bits. This does not eliminate the fresh global exchange bit.

## CO2356F · PROVED · Optional exact cancellation
With command-independent survival on good cycles, put the same unit phase ζ on the upper signal rail at each station after the residual and before combining with the lead. Use the corresponding inverse sixth phase on the first analyzer raising operator. These controls act on the signal before mixing and on the analyzer after mixing, respectively. A contribution with k signal bilinears acquires ζ^(k−6): each upper signal annihilator contributes one phase in the expectation. The marker depends only on occupation. The pre-command state and survival must be independent of the new draw. Uniform seventh roots remove k=0,...,5 exactly and keep k=6. The complete count penalty is not claimed to cancel. Neither faulty-cycle cancellation nor a free physical phase drive is assumed.

For universal termwise cancellation in this single-phase class, all moments of orders one through six must vanish. Even allowing another unit decoder coefficient, exact unit retention forces its product with ζ^6 to equal one almost surely by equality in the triangle inequality. The functions 1,ζ,...,ζ^6 are then orthonormal in the draw law. A discrete design needs at least seven support points. At equality the weighted evaluation matrix is unitary, forcing equal weights from the row norms and distinct pairwise ratios to be seventh roots from the row inner products. Hence minimal designs are rotations of this cycle. The converse is for independent universal coefficient removal, not for every restricted physical family.

## CO2356G · NUMERICAL · Scope
[Checks](checks/control.py) verify margins and integer frequency residues. No circuit bandwidth, genuine quantum drive noise or priority audit is certified.
