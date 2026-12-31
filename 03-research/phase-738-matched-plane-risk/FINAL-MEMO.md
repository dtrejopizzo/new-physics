# CLOSED · Matched capture and calibration do not establish an advantage over the signal plane

## Record check

[721](../phase-721-local-signal-comparison/FINAL-MEMO.md) compares individual real rows. [722](../phase-722-phase-contrast-optimum/FINAL-MEMO.md) prices one phase contrast. [737](../phase-737-finite-band-risk/FINAL-MEMO.md) compares switched against fixed detuning. Here the rival decoder is unrestricted at one specified switched schedule. [Search limitations](bibliography/README.md), [certificate](checks/plane.py), [receipt](experiments/plane.txt). The frame, trine, denominator threshold, prior and tolerances were selected during analysis. Priority OPEN.

## MPR1 · PROVED · Lower bound for every FBR45 decoder

Use the [LCD1](../phase-720-low-carrier-disk/FINAL-MEMO.md) disk and the paid four blocks of FBR45 with 100000 slots, no additional standards and the same independent rested trials. Fix d=.001 and η=.9 and disclose them. For each coordinate take independent density cos²(πx) on [−.5,.5]. This square lies inside the disk. Integration gives second moment 1/12−1/(2π²)<.131/4 and score second moment 4π². The joint score of prior and observations has expected squared norm below T+80, where T is computed in the check.

Indeed for a row with probability p₀+u·z and y≥||u||, bound 1/p by averaging the two signs of z. With p a lower bound on p₀, the result in expectation is at most

    (1 + .131 y²/[4(p²−y²/2)])/p.

This follows from p₀/(p₀²−(u·z)²) and ||z||²≤1/2. Bound the complementary reciprocal by 1/(1−p−.000001−y), using the [FBR8](../phase-737-finite-band-risk/MIXTURE.md) coefficient tolerance. Multiply the sum by y² and the count to bound Fisher trace. Conditional scores have zero mean, hence the traces add. For any disk-projected decision, integration by parts against the joint density gives expected dot product of error (estimate minus target) with joint score equal to two, since the density vanishes at the edges. Cauchy–Schwarz yields worst risk at least 4/(T+80)>.00603. Independent randomization does not change this. This bound includes the fourth block.

## MPR2 · PROVED · A three-direction receiver below .00554

Give an ideal receiver arbitrary complex selection in the two windowed modes S. Each trial measures one occupation with an empty attenuation port, matching the capture weight q of the corresponding physical pulse. Keep the same ordered counts 28578,33969,29327,7946 and three 60-slot charges. Only the first three blocks enter the decision. All three use the same pulse-2 weight. The fourth may measure any fixed direction at pulse-0 weight and discard the result. This grants ideal mode synthesis and the same settling charge by hypothesis. No external calibration data enter.

### Row construction

Use columns U,−iV of LSC1 with Gram entries a,b,c (real symmetric). Let r=b/a and s=c−br. Orthogonalize in this order, taking e₁=U/√a and e₂=(−iV−rU)/√s. In this frame the two orbitals are columns (f,0) and (g,v), with

    f=√(a/(12π)),    g=b/√(8πa),    v=√(s/(8π)).

The LSC1 form of 2π(1/2−A) in the original U,V basis has diagonal h,o and upper entry j+ik. Multiplying the second column by −i changes that entry to k−ij. Transform the form to the orthonormal frame and add the two half-weight orbital projectors to the sea. Call this midpoint matrix K. Its diagonal entries and real and imaginary upper entry are aa,bb,re,im in the code. The [LSC1 receipt](../phase-721-local-signal-comparison/experiments/sea.txt) uses integer ten-thousandths. Expand each bracket by one unit on both sides for its Taylor error.

Use directions (e₁+exp(−iθ)e₂)/√2 at angles 0, 2π/3, 4π/3. With x=cos θ and y=sin θ, direct expansion of the LCD1 covariance gives the ideal row on (1,Re z,Im z)

    R_i=q ((aa+bb)/2+x re+y im, (fg+x fv)/2, y fv/2).

The trine sum still depends on the real coordinate. Use the full matrix inverse approximation W printed in the code. The common weight interval includes the FBR8 load error 1/24000². Its lower endpoint is positive.

### Decision and tail

For the first three empirical fractions Y set (H,X)=W(Y−.0005·1) with X two-dimensional. Return the disk projection of X/H for H≥.77 and zero otherwise. Let e_i be row absolute sums of WR−I. Then the mean residual in component j of X−Hz has magnitude bounded by

    .0005 |Σ_k (W_jk−z_j W_0k)| + e_j + e_0.

Indeed the gain multiplies (1,z) with gain at most one. The coefficient of each independent centered fraction is W_jk−z_j W_0k. Its variance is at most (.001+R_k(1,z))/n_k on the physical disk. The interval check covers the disk by all intersecting closed squares of side .02. It bounds the total second moment of the residual by .00328 and variance of H by .000326.

The mean of H exceeds .77 by at least δ=.9−.77−.0005 Σ W_0k−e₀>.11. For centered independent summands bounded in absolute value by B=max W_0k/n_k, the exponential series and m!≥2·3^(m−2) for m≥2 bound the log moment generating function of either signed sum by t²V/[2(1−tB/3)] for 0<tB<3, V the variance bound. Markov with t=δ/(V+Bδ/3) gives the displayed code tail. Charge four on failure and divide the residual moment by .77² on success. Projection contracts. This yields risk below .00554 uniformly over the original nuisance box.

The code uses FBR8 moments and decimal precision 48. Interval operations pad by 1e−35 with magnitude below 1e6. Outside interval operations the score reciprocal denominators p²−y²/2 exceed 1e−5 on these four rows, all count divisors exceed 7000, and the tail exponent denominator exceeds .0006. Allowing 1e−30 absolute local error amplified by 1e12 for reciprocals and 1e10 for counts and aggregation leaves less than 1e−8. The printed margins exceed that allowance.

## MPR3 · NO-GO · Scope of the switching claim

The schedule of FBR45 cannot beat all matched-weight ideal signal-plane receivers even with a better decoder. The guaranteed risk reduction in the reverse direction exceeds 8 percent since .00554/.00603<.92. This does not order the optimized class of all switched controls. Nor does it establish a feasible signal-plane implementation. It preserves the full-band result of 737 against its own competitors. Next price the loss of approximating the three directions by physically admissible controls including filter startup and phase speed. A physical comparison must include the changed sea term and attainable loads.
