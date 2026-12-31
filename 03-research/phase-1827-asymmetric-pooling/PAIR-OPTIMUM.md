# Exact central readout for two unequal equatorial qubits

## Record check

[Design](DESIGN.md), routes 276–278, [1661 A](../phase-1661-one-qubit/FINAL-MEMO.md), [1662](../phase-1662-pair-dual/FINAL-MEMO.md), [JO–JQ](ADJACENT-GAIN.md), [JN](HERALD-CEILING.md), [screen](bibliography/). Reopen JO with optimized joint readout and both trigger branches. The equal-slope value and triplet construction are internal antecedents. Branch envelopes and the broader charge bound were chosen after analysis. Priority OPEN.

## AP1827JR · PROVED · Exact piecewise trace

Consider two independent qubits with Bloch vectors (ax,ay,0) and (bx,by,0), 1≥a≥b≥0 after sorting and known sign corrections. At the disk center the maximum classical Fisher trace over a single joint POVM is

    F(a,b) = 2(a+b)²/3       if a≤2b,
             a²+2b²         if a≥2b.

This is local at the center. For a=b=0 any measurement suffices. Normalize each nonzero effect by its trace. At the center these density matrices average to I/4 with outcome probabilities as weights. The score components are expectations of aX₁+bX₂ and aY₁+bY₂. Conversely any such ensemble gives a POVM by multiplying each member by four times its weight.

Use endpoint vectors E±=(00±11)/√2 and middle vectors M±=(10±01)/√2. The X score operator couples E± to M± with respective strengths λ±=a±b. A diagonal cost K has entries c² on both endpoints and d±² on M±. It commutes with common axial rotations, so rotate any score onto X. In each block a pure vector of endpoint probability p has squared X score ≤4λ±²p(1−p). This is at most c²p+d±²(1−p) if c+d±≥2λ±, since the difference at equality is [cp−d±(1−p)]². Convexity combines the blocks and mixed states. Thus the trace is at most (2c²+d+²+d−²)/4.

For a≤2b take c=2λ+/3, d+=2c, d−=0. This gives the first bound, attained by JK's triplet phase vectors and singlet. For a≥2b take c=a, d±=a±2b. In each block use the real positive superposition with p±=d±/(c+d±). Randomize over three common axial rotations by angles 0,2π/3,4π/3. Assign total probability (c+d±)/(4c) to each block's orbit. These probabilities sum to one, each middle vector receives mass 1/4, and the combined endpoint mass is equally divided between 00 and 11 by the phase average. All cross terms between different charges of the axial rotation vanish. Thus the mean is I/4. The X bound is saturated on the unrotated seed and the Y expectation vanishes there. Both constructions give isotropic Fisher matrices. The transition at ratio two expresses a change of the optimal measurement, without a discontinuity in the value.

## AP1827JS · PROVED · Optimized triggering after local charge one

Keep JK's signal banks, apertures, efficiency and spectator geometry. Permit any joint POVM after successful Bell delivery, and initiate on any subset of the first informative branches given first spectator charge one. Otherwise keep the separable baseline. The Bell step, predetermined rows and fallback on failure remain fixed. No later charge is known at initiation.

For an initial slope l define G_l(t)=E_k[F(tl,k)−k²], with arguments sorted. Here k is the second slope including zero. F is convex in its first unsorted argument since each fixed measurement yields a quadratic sum of squared linear scores at the parameter-independent central state. Thus G_l(t)≤tG_l(1) and G_l(0)=0. All nonzero slopes lie within a factor of two at t=1, so G_l(1) is JO's polynomial at unit visibility. Even if a noisy delivery changes the optimal POVM, it cannot beat this chord.

For a triggered subset S with branch probabilities u_l put A=Σ_S u_l G_l(1), D=Σ_S u_l l². The net relative gain over the fixed separable optimum 2B is bounded by

    p[(η−p)A−(1−p)D]/B,

since Wt=2z≤2p(η−p). This includes the cost of failed deliveries. For every nonempty subset ηA>D here. The supremum equals (ηA−D)²/[4B(A−D)] by JO–JP with p=(ηA−D)/[2(A−D)]. The touching log rows approach t=1. Randomized triggering cannot improve the maximum since the reward is linear in each initiation probability for fixed rows. Both informative branches together win: the [check](checks/pair_optimum.py) gives less than 1.4 percent for either alone and a supremum between 1.885 and 1.891 percent for both.

For the finite JP construction set target p=.2, q=.6. Use the same error and contamination bounds as JQ. The actual visibility keeps every informative pair within the triplet regime. Relative gains exceed 1.1, 1.4 and 1.69 percent at log widths 96, 128 and 192 respectively [receipt](experiments/pair_optimum.txt). The earlier width-96 rate obstruction for this waveform still holds because modulation does not change the envelope. The finite example at 128 exceeds JO's old supremum but worsens the control burden.

## AP1827JT · PROVED · Ceiling for all charge-preserving local protocols

Keep two fixed identical spectator lines, the same predetermined row per line in each slot and the same independent signal banks. Permit arbitrary local charge-preserving instruments and classical messages with no further entanglement or quantum communication. The spectator state can be dephased in each local charge because the signal is locally charge invariant and local operations respect charge. JN gives a mixture of a separable state and a singlet of weight w=2(z−de)₊≤2z≤η²/2. This algebraic decomposition needs no minimum separation. Grant its parameter-independent tag.

On the singlet component grant any joint measurement of both signal banks. The independent auxiliary singlet cannot improve on arbitrary global POVMs because partial expectation in its state induces a signal POVM. The sector labels can be granted and JR bounds the trace by E F(l,k). With r,J,B as in JO, this equals

    2(1−r)B + (4/3)(rB+J²).

The first term includes exactly one informative qubit. The second includes two. On the separable component the trace is ≤2B. Hence the relative improvement is at most

    (η²/2) [(1−2r/3)B+(4/3)J²−B]/(2B) < .0786.

This bound includes non-Bell decoders. It does not cover arbitrary local parity operations mixing charges zero and two, superconducting resources, adaptive choice of the later incident row or correlated trains. It concerns Fisher trace at the center, not global reconstruction risk. OPEN. Test whether coherent even-sector use can beat this obstruction under a priced phase reference, or derive a stronger charge-independent bound.
