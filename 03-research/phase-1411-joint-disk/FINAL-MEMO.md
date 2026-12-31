# CLOSED · Simultaneous finite disk risk
## Record check
[Coverage](bibliography/). DERIVED. Freeze [BP1410](../phase-1410-bias-parity/FINAL-MEMO.md) at f=0.10 including the same signs, stationary train, clock, faults and block timing. Compare maximum of the two expected squared errors, then their sum. Neither criterion takes a samplewise maximum. Keep the original 3.50 and 345 divisors and 50 blocks of b=2000. The reference has 101000 slots. No extra probe is used.

## JD1411A · PROVED · Negative signal cross terms
For the Y marginal, tracing the meter after diagonal coupling samples a generator g from its prepared diagonal. Independent Z dephasing does not change those weights. Condition on g, survival and the initial string. For a surviving block the conditional slot mean after sign correction is

    v [y D_i(g) + ξ ε_i Z_i(g)],   D_i(g)=d_i cos(κ_i ag).

Here v=49/50, ξ is the block y sign and ε alternates. Use the [CT1409](../phase-1409-clock-transfer/FINAL-MEMO.md) rows. Conjugation by the X rotation mixes Y only with population difference. The vacuum branch has no drift. For initial a,b,c the drift is sin(kag)/k times respectively

    z_a=3l²/2, z_b=((3l+m)²−k²)/8, z_c=3((m−l)²−k²)/8

up to a common sign. These follow by subtracting the bc contribution from the bright contribution in the score square. Other rows vanish. Hence E Z_i²≤a²g² E z². The unchanged slot second moment averages to V_actual independently of x,y. At fixed g and string the local outcomes factor. The block sign removes all mixed drift-signal products, and independent block signs remove cross-block drift.

For consecutive triples h slots apart the covariance of two functions is the product of their facing spin coefficients times r^(3h−2), by [FR1408A](../phase-1408-finite-clock-risk/FINAL-MEMO.md). Both endpoint coefficients of D(g) are positive: the left one equals its mean, since no nonzero row starts occupied. The right one reverses the c contribution. Even dropping vacuum it is at least

    B (3l+m)·3/16 − A·3(m−l)/4 > 0,

because cos(κag)≥3/4. The check uses minimum B and maximum A. Thus within each block the sum of off-diagonal signal covariances is nonpositive by alternating decrease of (b−h)|r|^(3h−2). Between blocks p≥1 steps apart the summed geometric factor is

    r (r³)^((p−1)b) [Σ_{j=0}^{b−1}(r³)^j]² ≤ 0.

This holds at unequal kicks because both endpoint coefficients stay positive. Erasures simply zero the corresponding terms. The alternating orientation is on the drift only. For drift the constant mean contributes a nonpositive off-diagonal sum by balance. Bound its remaining covariance in absolute value by E Z_i² times |r|^(3h−2).

## JD1411B · PROVED · Finite Y risk
Condition on all kicks and flags, averaging the signs and string. The preceding inequalities bound the expected conditional variance per block by

    noise = b(V+2H v² M a² E z²).

Here H=|r|/(1−|r|³), M bounds the prepared second generator moment, and V is an upper bound for V_actual. This drops the negative diagonal mean squares. The conditional mean on survival is ybv times E D_i(g) over strings. Its variance over independent kicks and flags is at most y² mix per block by comparison to the no-kick no-erasure constant, where

    mix=(vbR)²(1−s+a⁴ M4/4).

R bounds E d_i, and M4 bounds the fourth generator moment. This uses 1−cos u≤u²/2. Preparation trace distance e enlarges each nominal even moment of order j by at most e·63^j in either direction. With M_low the resulting lower second moment, the mean cosine for K=κ² lies between

    1−Ka²M/2 and 1−Ka²M_low/2+K²a⁴M4/24.

Apply separately to the vacuum slope P and remaining slope E d_i−P. Multiply by bv and include survival in [s,1] to obtain slope endpoints L,U. The [check](checks/local.py) uses 200 closed cells of width 0.0001 for |r| starting at 0.89, bounding P,A,B separately as in BC1407. All moment coefficients used for endpoint substitution are nonnegative. For divisor c the uniform risk bound is

    [noise/50 + f²(mix/50 + max((L−c)²,(U−c)²))]/c².

## JD1411C · CONDITIONAL · Two minimax comparisons
The [output](experiments/local.txt) at c=345 bounds Y risk by 0.000064088. BP1410 bounds X by 0.000069492 from the very same record. Thus maximum coordinate risk is at most 0.000069492 versus pair-first minimax at least 0.000070044 by its X diameter alone. Both arms allow bias.

Post-design stronger test: the sum needs a common prior, since two separate worst points cannot be added. At r=−0.91 use density 3(1−t)²/(π f²) on the disk, t=(x²+y²)/f². Its coordinate prior information is 12/f² since t has density 3(1−t)² and conditional mean x² is f²t/2. At fixed y, write each retained qubit as a mixture of the chord endpoints (±√(1−y²),y) with plus weight (1+x/√(1−y²))/2. Granting independent mixture labels gives coordinate Fisher at most 1/(1−x²−y²) per retained copy. Exchange coordinates for the other bound. These are separate bounds on the same decoder. With Q as in BP1410A, integration by parts on each chord (zero boundary prior, clip estimates to the coordinate range) and Cauchy give summed Bayes risk at least

    2 / [101000 Q/(1−f²)+12/f²].

The score calculation may be applied directly to the augmented classical labels and parameter-independent conditional decoder at each fixed transverse coordinate. Consequently the clock worst summed risk is ≤0.000133580 versus pair-first minimax ≥0.000137192. This includes every collective decoder after pair pinching under the stated source, and no claim against all marginal or signal-subspace protocols follows. The gain is small and conditional on the device tolerances, coherent controls and restricted background family. No continuum feasibility or novelty claim. Next test whether discarding the spectator without explicit pinching changes the benchmark and which accessible algebras retain the separation. All gates OPEN.
