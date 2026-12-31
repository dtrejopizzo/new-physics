# CLOSED · Optimized three-symbol separation and four-symbol recovery

## Record check

[242-1](../phase-242-trine-crossing/FINAL-MEMO.md) reopens by optimizing the signal POVM and every letter. Keep the [FPT1](../phase-222-finite-phase-test/FINAL-MEMO.md) trial and [PPR1](../phase-241-polar-price/FINAL-MEMO.md) polar convention. [Search](bibliography/). Priority OPEN.

## TSO1 · PROVED · Antipodal three-estimate law

On early pass measure only the two signal copies with a POVM of at most three outcomes. Given the outcome apply any channel from the early reference qubit to the message. No residual signal enters that channel. On early failure allow arbitrary signal channels. A restricted late decoder has a passing polar unitary of zero message partial trace. Thus in some message basis it is off diagonal by TFL1, and conjugating by message Z negates it. Its four eigenvalues are two antipodal pairs.

On an ideal Bell pair the best **pre-pilot** cosine score for these encoders and restricted decoders is 3√3/8. Indeed each conditional output state contributes a convex combination of the four eigenvalue estimates by spectral decomposition. Maximizing a linear objective selects one estimate per outcome. Three choices contain an antipodal pair unless there are repetitions, which can be padded to three entries including a pair. After rotation take estimates 1,−1,exp(iθ).

For completeness let Z be the diagonal estimate operator on a direct sum of outcome spaces. A POVM is realized by the isometry stacking the square roots of the effects. Denote its excitation columns by a,h,c. Conversely any such orthonormal triple defines a POVM by compression of the outcome projections. The two adjacent signal harmonics have weight 1/√8. Up to conjugating estimates the score is

    Re(〈a,Z h〉+〈c,Z* h〉)/√8.

At fixed h project both target vectors onto h perpendicular. The maximum is the sum of their singular values divided by √8, by polar completion (extend on a kernel using spare dimensions). Write p,q,r for the three probabilities of h and μ=p−q+r exp(iθ). The projected two-column Gram trace is 2(1−|μ|²). Its determinant equals the three-column Gram determinant of h,Zh,Z*h by orthogonal elimination of h. In each outcome all three components are proportional. Hence this determinant is pqr times the squared Vandermonde magnitude for the three unit phases, namely 16pqr sin²θ, by multiplying each row by its phase. This includes zero probabilities by continuity.

At fixed r, Cauchy gives |μ|²≥r² sin²θ but that alone does not optimize the expression. Put l=p−q, u=cos θ. Four times squared score at the optimum over outer columns equals

    1−r²−l²−2rlu + 2√r √((1−r)²−l²) √(1−u²).

Maximizing the last two u-dependent terms gives 2√(r(1−r)²−r(1−r)l²) by the Euclidean support formula. Thus l=0 is optimal, with u=0. For t=√r the expression becomes (1+t)³(1−t), maximized at t=1/2 by differentiation. This gives the stated score. Choose p=q=3/8,r=1/4 and the polar completion above in three dimensions. Send three orthogonal Bell letters by Pauli operations. Assign their estimates and the missing fourth root of unity to the Bell basis. This unitary has zero message partial trace because the phases sum to zero, so the upper bound is attained.

With unrestricted polar the optimum is 1/√2, attained by TRC1's trine with perfect visibility. The upper bound follows immediately from the two unit-vector pairings above, even with more outcomes. Four letters suffice for restricted recovery: use the four equally spaced phases and equal probabilities, making h,Zh,Z*h orthonormal, and send all four Bell letters. Thus the loss survives full optimization inside the three-outcome architecture.

## TSO2 · PROVED · Flag-inclusive separation

Use k=2b², p=1/4+k², m=1/2−p, and normalize by the ideal separable score 1/(2√2). The pilot multiplies the pre-pilot score by 1/√2, so the normalized factor is two. In the absence of extra noise,

    unrestricted optimum ≥ p+√2 k,
    restricted optimum ≤ 1+k(3√3/4−1).

The first is TRC2. For the second split the resource linearly into the ideal Bell component of weight k and product components of total weight 1−k. On the former apply TSO1 to the actual passing polar. All remaining components score at most one even with branch revelation by FPT1. Hence at b=1/2 both bounds are exact: the flags agree and a transmitted signal attains one on failure. With four outcomes both optima there equal (1+√2)/2, also an upper bound for coherent signal encoders by trace norm contraction of the input harmonic under a channel (the adjoint compresses unitaries by an isometry).

Two noise controls on 0.493≤b≤0.5 give strict separation:

* As in TRC2 depolarize the message on early pass with visibility 3/4. The unrestricted lower bound exceeds 1.001. Early failures weigh 1/2 and retain their bound. The restricted upper bound is 1/2+(3/4)[1/2+k(3√3/4−1)] < 0.988. This comparison optimizes the three-outcome POVM and letter channels even on the restricted side.
* With uniform link visibility 0.86 instead, both noiseless bounds scale by 0.86. Replacement by the maximally mixed message leaves no harmonic by no signalling. The [check](checks/alphabet.py) gives full >1.009 and restricted <0.989 by monotonicity. These straddle the **ideal** bypass. The noisy separable optimum is 0.86 by the same scaling, so this is not loss of all advantage over the noisy benchmark.

## OPEN

The restriction is on the internal classical signal alphabet before the message channel. It is not a bound on a coherent encoder. Neither the noise controls nor the optimized gap at high coherence lower the unrestricted switch. Determine what physical memory or readout constraints enforce this alphabet in a finite aperture.
