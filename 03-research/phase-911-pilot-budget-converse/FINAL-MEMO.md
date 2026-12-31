# CLOSED · A schedule-independent obstruction and a smaller working budget

## Record check

[910](../phase-910-paid-phase-tracking/FINAL-MEMO.md) PPTC1–3 price 3200 labels. [909](../phase-909-shared-drifting-burst-clock/FINAL-MEMO.md) SDRC1 moves the collective drift through covariant channels. [Search](bibliography/), [program](checks/budget.py), [receipt](experiments/budget.txt). Block and grid parameters chosen after establishing the bounds.

## PBCV1 · PROVED · Time-weighted pilot converse

Keep PPTC1's 100000 attempts, uniform four-rail phase family, fixed routing independent of data, independent availability ρ≤0.72 and one common Gaussian detuning ξ of standard deviation σ=0.00015 per attempt. Require immediate reports, initially invariant receiver, covariant instruments, no auxiliary asymmetric inputs, deterministic pilot positions and known fixed pilot phases. Pilots are independent preparations of the same family, scoring zero. Permit arbitrary finite receiver memory for the converse. This does not constrain feedback-selected pilot times.

Condition on the availability mask. Just before a data trial i, move every preceding drift rotation backwards through the covariant maps. Equivalently run the drift-free preparation channel with each successful prior pilot at time t rotated by (i−t)ξ. Indeed a simultaneous rotation of all inputs produces the output rotation with invariant classical history, and all intervening unlabelled inputs average to invariant states. The initial memory is invariant. The first charge mode trace norm m of this averaged history-inclusive state bounds the present expected cosine by 3m/4 on availability by SDRC1 and the three input adjacent entries.

For any real λ and prior successful pilot times t_1,...,t_k,

    m² ≤ I/(1+I),   I = λ²/σ² + 5 sum_j (1−λ(i−t_j))².

To prove this, rotate the entire preparation output by angle s. Its mode has a contraction witness of opposite charge difference with expectation m exp(is) up to sign convention, by polar decomposition of its first mode. Purify the rotated preparation using a continuous auxiliary coordinate x=ξ+λs. The amplitude density is the square root of the Gaussian density at x−λs. Each pilot now has angle (i−t_j)x + (1−λ(i−t_j))s plus its known phase. Use the original four-rail pure vectors before the fixed covariant encoders and rephase each by its mean charge. Availability is independent of phase. The squared derivative norm of this unit vector is I/4: the density term contributes λ²/(4σ²), and each centered rail generator has variance 5/4, with cross terms zero by centering. The derivative is orthogonal to the vector. Fixed channel dilations preserve these statements. Differentiating the witness expectation at zero and subtracting its mean from both witness and adjoint bounds m by √I √(1−m²) by Cauchy–Schwarz. This proves the claim. With no pilots the state is invariant and m=0.

## PBCV2 · PROVED · At least six fixed pilot attempts

Suppose j pilots have been scheduled and the last was at time ≤t≤i. Choose λ=2/(2i−t), making the absolute residual for every prior pilot at most t/(2i−t). Comparing also with λ=0 gives

    I_eff = min(5k, (4/σ²+5k t²)/(2i−t)²).

The resulting mode bound increases with t and k and decreases with i. Relax availability to k distributed as Bin(j,0.72) by monotonicity. The present data trial succeeds independently, so multiply by at most 0.54 after averaging. This relaxation is only for data positions.

Partition attempts into 200 bins of 500. In a bin w indexed from zero use the left time i=500w and last pilot bin u≤w with t=500 min(w,u+1). For w=u use the trivial 5k bound including the zero denominator case. Grant even the latest pilot in a bin to all earlier data in that bin and give pilot positions the same upper bound for free. For earlier data with fewer pilots this is valid by monotonicity. These relaxations favor the receiver.

The program maximizes this sum over all nondecreasing pilot bin lists. For j=1 the prefix before the first pilot has value zero. For each possible jth bin u append the bin envelopes from u up to but excluding the next bin w, maximizing the resulting prefix at w. Equal consecutive bins add zero length. Also test termination at the horizon. This enumerates all lists by induction. Square roots are rounded up in units of 10^−7 by integer square root of the floored squared scaled rational plus one outside the root. Binomial averaging is rounded upward again. With five pilots the upper bound is below 0.469, and all smaller budgets fail. The six-pilot relaxation is inconclusive.

## PBCV3 · PROVED · 1040 suffice

Keep the exact block receiver, guard, memory and reset of PPTC1–3 with n=26 pilots instead of 80 in each 2500-attempt block. For W=Z/μ and r=|W−1| use the sharper global bound

    1−cos(arg W) ≤ r²/2 + 3r⁴/2.

For r<1 the real part is positive and the deficit is at most 1−√(1−r²)=r²/2+r⁴/[2(1+√(1−r²))²]. For r≥1 the right side is at least two. Hence the directional deficit is ≤V/2+3U/2 using PPTC2's second and fourth moments evaluated at n=26. Average the linear drift term using the actual mean data time (2501+n)/2. All other estimates hold unchanged, including the finite guard trace bound. The rational lower score exceeds 0.482468 including misses and pilots. This is an ensemble expectation, not independent-error performance.

## OPEN

The minimum lies between 6 and 1040 for the stated fixed schedules and 17046-level cap. The converse is loose because it gives early access to pilots in a bin and ignores compatibility across reports. Seek a drift extrapolator using multiple blocks and an adaptive stopping converse. Hardware and priority remain open.
