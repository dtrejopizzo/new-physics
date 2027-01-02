# Joint occupation from a common terminal metric
## Record check
[Screen](bibliography/), [signed comparison](../phase-2836-signed-sectors/LAW.md), [lift](../phase-2835-complex-parity/LAW.md), [transfer](../phase-2834-guard-transfer/LAW.md), [coordinates](../phase-2833-sobolev-ceiling/LAW.md). Reopen 2836-7 with a joint operator constraint. Thresholds selected after exploration. The .0015 signed budget exhausted depth 30, which does not refute it. The first exploratory pivot scan used .01 increments. Only the final feasible value is certified.

## JO2837A · CONDITIONAL · Access
Keep CP2835A and use SC2833C coordinates over complex scalars. M includes .64 and combines the sea with half the two source projectors. H is the same energy metric for both contributions. Our object is the one-particle covariance averaged over endpoints. Its largest eigenvalue is the maximum single-mode occupancy after output rotation.

## JO2837B · PROVED · Tail split
Write coefficients as low x (0 to 63) and high y (64 onward). The matrix H0 in the [check](checks/control.py) follows by expanding SC2833A on the Legendre sums. The mass term couples distances zero and two. For the carrier cross term the derivative of column j has only degree j+1 and overlaps the neighboring columns, giving −4ω per adjacent matrix entry before the common multiplier. Thus the cross block only involves the final two low and first two high indices. Its Frobenius norm is below .2 by exact arithmetic. By twice-product control and the SC2833C derivative floor,

    H ≥ x*Lx + τ ||y||²,
    L=H_low−.2 diag(0,…,0,1,1),   τ=.0022·4·131−.2.

The L² norm squared of the high profile is at most 4||y||²/129 by the sum of its two shifted orthogonal series and the squared triangle inequality. Consequently its M cost is bounded by .64 times this quantity by physical contraction.

## JO2837C · NUMERICAL · Low certificate
The replay checks .35 L−M_low positive definite. It uses SC2833D's source approximation and sea entries with absolute entry error below 10⁻¹⁷. After scaling by 10¹⁴ and truncating toward zero, subtracting 100 on the diagonal covers the symmetric error by absolute row sums below 64·1.001. At each positive pivot the code takes the exact Schur complement rounded by flooring the subtracted outer product quotient, then subtracts 64 on the diagonal. The upward error before subtraction has row sums below 64 even for negative entries. Every resulting matrix therefore lies below the exact complement in quadratic form order. Backward substitution of positive pivots proves the assertion and L>0. Real symmetric certificates apply to complex columns by splitting real and imaginary parts.

## JO2837D · NO-GO · Physical occupation
By triangle inequality for the M seminorm and weighted Cauchy applied to the two blocks,

    M ≤ c H,    c=.35+.64·4/(129τ).

Density extends the bound to all zero-trace profiles. Thus the repaired midpoint obeys kX*MX≤kc I with k=1.00381 and kc<.372241. For a unit output combination the full profile changes by less than .000012427 in L² by GT2834E. Each profile has norm at most one by passivity and the repaired energy bound. Expanding against the same physical midpoint contraction costs at most twice the profile error, so the actual occupation stays below .375. The .7 eigenvalue in SS2836E is impossible even after arbitrary unitary mixing.

## JO2837E · PROVED · Improved lift
Since c<.375, M≤.6(H−M). In CP2835C the variance multiplier therefore improves to 1−.6(k−1). For repaired occupations a,b≤.375, Q≥.625(a+b). The diagonal scores have modulus ≤1/.625 and the off diagonal ≤2√(ab)/Q≤1/.625. Hence the score Hilbert–Schmidt norm divided by √2 is below 3. The skew residual multiplier falls from 6 to 3. The same increasing squared test gives G<.03396.

## JO2837F · NUMERICAL · Signed transfer
The [output](experiments/control.txt) applies SS2836B–D with the tightened G and occupation box. Across 621 live nodes the signed increase is below .00175. Adding .000189 for physical transfer gives .035899 as a strict midpoint upper bound. The witness above .0319524 therefore exceeds 89 percent of the complex supremum. Neither a finite-risk guarantee nor a comparison of different clocks follows.

## JO2837G · NO-GO · Scope of exclusion
Halve both endpoint covariances of SS2836E. Then a=.005, b=.35, u=.0025, v=0 and e=.000875. Positivity is preserved and the midpoint satisfies even the .372241 screen. The exact mixture information 17440201/1525902939 exceeds G=6275/559588. Thus this occupation screen and Gaussian budget alone cannot exclude a positive correction. This scaled example remains an algebraic control. Realizability needs joint constraints involving Y as well as M.
