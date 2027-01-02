# Private routing against threshold erasures and dark clicks

## Record check
[Design](DESIGN.md), [screen](bibliography/), [fanout](../phase-2997-threshold-fanout/LAW.md), [fidelity](../phase-2996-hidden-modes/LAW.md), [sorter](../phase-2995-relational-sorter/LAW.md). Reopen 2997-7. Searches included threshold fanout, dark counts and detector permutations. Post-design change from eight to sixteen bins per station after the unit penalty check. No minimality claim.

## PB2998A · CONDITIONAL · Price and trust
Keep the uniform orthogonal axes, arbitrary unresolved labels and setting-independent upstream losses of TF2997. Split each rail equally into eight vacuum paths preserving labels. At each station privately permute the sixteen paths uniformly and independently before the physical buckets, then decode by the inverse permutation. Charge 32 final threshold detectors and two fresh private permutations per trial. In the trusted null, before settings and permutations a joint mask declares each detector live (nonempty indicator), dead (zero) or stuck (one). Allow arbitrary correlations between masks, history and preparation provided the conditioned state remains convex Gaussian. This permits additive dark clicks overriding a live bit. No dependence on current secret assignment, settings or arriving multiplicity is allowed. No additional sign confusion.

Set J=−1 whenever either station has multiple clicks. Otherwise use the usual signed product with zero for a silent station. Never discard these trials. For the separate local null J is pointwise at most the ordinary signed score assigning zero on multiple clicks, hence conditional mean ≤1/2 even with arbitrary local reporting. 

## PB2998B · PROVED · Reduction to occupied buckets
Condition on a fixed ideal bin pattern after the axes. This is a classical reduction because routing merely permutes the projectors. If any station has a stuck detector, pretend it reports only its first fixed stuck detector. Its decoded sign is fair independently of the other permutation, so the resulting signed score (using zero for other-side multiples) averages to zero. The actual score only decreases on additional clicks. Hence such masks cannot have positive mean.

Otherwise let k≥1 be occupied logical bins at a station with l live detectors. Among C(16,k) equiprobable physical sets, U=l C(16−l,k−1) give one click and V=C(16,k)−C(16−l,k)−U give multiples (out-of-range choices zero). The decoded single is uniform among occupied bins. Its mean sign has modulus at most min(k,16−k)/k because each rail holds eight bins. Even allowing any opposite-side sign, independence of permutations bounds the score by

    B(k,l)=[U min(k,16−k)/k − V]/C(16,k).

A silent station cannot contribute positively. For k=2,3 the bound is ≤3/8, and for every k≥2 it is ≤1/2 by E. This calculation assumes bucket erasure, not independent thinning of each particle.

## PB2998C · PROVED · Controlling all large sectors
If one station has n≥1 particles, the probability of occupying only one logical bin is at most 8^(1−n) by the exterior-power argument in TF2997B. For two positive local counts with total j the joint bound is 8^(2−j). For j=3 the score is thus at most 3/8+(5/8)/8<1/2. For j=4 each station has at most three particles when both are populated, giving at most 3/8+(5/8)/64<2/5. With one empty the bound is zero.

For j≥5 the exceptional single-bin event cannot simply be added to 1/2. If at least one station has live fraction ≤1/2, even on that event its single-click probability is ≤1/2. Otherwise both have l≥9 and B(k,l)≤3/8 for k≥2 by E. Then use 3/8+(5/8)/512<1/2. Total-number sectors combine incoherently because the effects preserve both local totals.

## PB2998D · PROVED · Gaussian ceiling
For j=2 only one-per-side gives a positive contribution. With one electron per side, the mean is the ideal score times the product of live fractions, independent of orientation and labels. The upper bound is therefore min(P₂,P₂/2+√(P₀P₄))/√2 by HM2996B and the positive Bell projection. This is at most

    .50 P₂ + .42 √(P₀P₄) ≤ .50 P₂ + .50 P₀ + .10 P₄.

Indeed replace 1/√2 by .71, then take weights 29/71 on the first argument and 42/71 on the second. The last inequality follows by completing the square. Adding C gives conditional mean ≤1/2 without a lower bound on live fractions or an upper bound on dark probabilities. Only false rejection is controlled uniformly.

## PB2998E · NUMERICAL · Replay and shots
[Rational replay](checks/control.py), [output](experiments/control.txt). Finite enumeration certifies B and C. Eight bins give 3/7 at k=2, missing the chosen 3/8 bound. The original 5500 witness successes and .548 threshold give null tail ≤exp(−6) by the stopped range-two argument of RS2995C,E. For power one sufficient alternative is HM2996E with otherwise faithful signs and conditional probability of any defective bucket ≤1/2000 per round even given flags and training history. The additional change of any bounded signed mean is at most .001. Training uses the ordinary signed product, test uses J. With coordinate allowance .123 the same tangent bound gives .22 radians and the test mean exceeds .578. Thus the miss bound becomes exp(−11)+8 exp(−9)+exp(−2.4) by HM2996E with test gap .030. No certification of this power assumption is included.

## PB2998F · NO-GO · Assignment leakage
If the mask learns the ideal occupied bins, settings and permutation, it can force one dark click with prescribed decoded sign per station and disable all other buckets. A joint controller can enforce J=1 even on vacuum. This is outside the local null. Also, a dead-only mask destroys all information, so a uniform power assertion fails even with perfectly secret assignment.

## PB2998G · OPEN · Next audit
Can the final readout be validated directly from the records without assuming rare mask faults for power? Distinguish conditional accuracy of reported phase estimates from guaranteed probability of reporting. Occupancy-dependent detector loss is outside this proof.
