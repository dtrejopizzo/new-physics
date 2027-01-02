# Complementary sector weights under confused readout

## Record check
[Design](DESIGN.md), [screen](bibliography/), [matched sectors](../phase-2993-matched-sectors/LAW.md), [swaps](../phase-2957-attempted-records/LAW.md), [source](../phase-2633-repulsive-witness/LAW.md), [amplitude identity](../../05-meta-and-planning/42-MATCHED-AUDIT.md). Reopen 2993-7 with trusted reference patterns. Local searches for sector confusion and complementary amplitudes found 2524-5 on diagonal filters. Thresholds chosen after the analytic bounds.

## SC2994A · CONDITIONAL · Detector
Use MS2993A with fixed axes for the population optimum. Use independent private fair rail exchanges after analysis and undo the signs. Assume a fixed classical stochastic map from the four occupation bits to two ternary reports, blind to settings, swaps and source label given its input. Include all attempts. For the local null use raw corrected reports with arbitrary local readout and no communication. A communicating detector is outside that null even if it obeys the trusted map assumption.

Let w_ij be the true distribution of the two station totals i,j in {0,1,2}. Write m=w_11 and z=(w_00,w_22,w_20,w_02). Let R be the nine-column stochastic matrix of reported activation patterns conditional on totals, averaging uniformly over the orientations of singles. Let κ be the mean corrected product on physical 10,10 before applying the setting sign. AR2957B gives reported signed mean κ times the ideal mean. The reported activation law is Rw since private swaps uniformize each single independently.

## SC2994B · PROVED · Sharp support
For convex Gaussian inputs with these totals the maximum reported signed mean is

    |κ| [m + min(m,2√(z₁z₂)+2√(z₃z₄))] / (2√2).

Thus at any feasible reported table b maximize this expression over the simplex Rw=b. Equivalently introduce nonnegative t₁,t₂ with t₁²≤4z₁z₂, t₂²≤4z₃z₄ and t₁+t₂≤m, maximizing m+t₁+t₂ with the same prefactor. This is a compact second-order cone problem. No inverse of R is required.

For a pure even Gaussian write B for the two by two active amplitude matrix. The four-mode identity gives |det B|≤√(z₁z₂)+√(z₃z₄). The overlap squared with a normalized Bell vector is at most (m+2|det B|)/2 by summing singular values before squaring and dividing by two. This follows by expanding the trace against a unitary in singular coordinates, whose diagonal moduli are at most one. Odd components contribute zero. Cauchy on each complementary pair extends the bound to mixtures. Use MS2993C's spectrum and the trivial active weight cap.

## SC2994C · PROVED · Attainment
For each positive t allocate inactive probabilities u,v from its complementary pair by scaling both available masses by t/(2√(z_i z_j)). Thus 2√(uv)=t. Make an unnormalized even component with these inactive amplitudes of moduli √u,√v and an active Bell amplitude matrix of squared norm t. Its determinant has modulus t/2. Choose the inactive phases to satisfy ac=b12 b34−det B. For vacuum/full this is Gaussian by expanding the pair exponential with pair matrix b/a (a nonzero). For left-double/right-double the two-form has zero Pfaffian, hence rank two and is a single determinant: eliminating a nonzero skew pivot by row and matching column operations leaves a two-dimensional skew block whose entry must vanish. Normalize each component and mix with its squared norm. Choose the Bell sign favorable to κ. Use the aligned product determinant of MS2993C for the unused active weight and occupation strings for every leftover inactive or odd entry. All totals match and the bound is attained. This is an envelope for reported activation and signed mean, not the entire orientation law.

## SC2994D · PROVED · Calibration without tomography
Take E=1 when both reports are active or both inactive, zero otherwise. Use five trusted pre-swap standards for totals 00,22,20,02,11 with fixed orientations. If each has mean E at least .90 then the trusted Gaussian mean of J=H−.35E is below .04. Indeed |κ|≤1 and B gives mean H≤(m+sum z)/(2√2) by arithmetic-geometric means. Subtract at least .315(m+sum z). This upper bound applies conditionally for changing axes and Gaussian preparations under the fixed map. Separately the local mean H≤.5 needs no detector standards.

## SC2994E · NUMERICAL · Paid test
[Exact check](checks/control.py), [output](experiments/control.txt). Use 4000 trials per standard. Require all five observed E frequencies ≥.95. Use RW2633D's eight training groups with 5000 trials each, measuring signed stabilizer products with swaps. Use 40000 fresh dithered signal trials and reject the union only if calibration passes and sample H≥.54 and J≥.10. Total 100000. Under the trusted null, if any standard mean is below .90 its pass probability is at most exp(−20) by testing that fixed standard. Otherwise D gives tail ≤exp(−50) for J of range at most 2.35. The local tail is ≤exp(−32) for H of range two. All tails follow from the conditional argument in MS2993E. The union null error is bounded by the larger of the two null bounds, not their product.

For power assume independent matched preparations of RW2633 at π with p≥.99, η≥.97, κ≥.97 positive, and each even standard E mean ≥.99. Stable swaps multiply both training quadratures by the same κ. Their vector length is at least .97³·.9802. Simultaneous coordinate errors ≤.08 imply angular errors ≤.13 by tangent geometry since √2·.08 is smaller than that length times sin(.13). The dithered mean H then exceeds .578 by multiplying the length by cos(.13)(12/13)/√2. Thus mean J exceeds .228. Failure probability is at most

    5 exp(−12) + 16 exp(−16) + exp(−18) + exp(−200)

by calibration, training and the two test tails respectively. The rational replay uses sin t≥t−t³/6 and cos t≥1−t²/2 on this interval. The five checks certify the null bound, not the power assumptions. Reference preparation and station isolation remain physical requirements.

## SC2994F · NO-GO · Perfect sector labels alone
A detector can preserve activation exactly while replacing every active sign by independent fair noise. Then κ=0, all five checks pass and the witness mean vanishes. Therefore activation fidelity alone cannot imply the power claim.

## SC2994G · OPEN · Drift
Can interleaved standards certify the test against temporal detector drift or reference-dependent behavior without assuming fixed confusion? Hardware realization, independent proof and priority remain open.
