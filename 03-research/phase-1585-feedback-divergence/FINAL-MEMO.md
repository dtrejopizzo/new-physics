# CLOSED · Finite feedback with an unknown orbital reference
## Record check
[Screen](bibliography/). Reopen [1584 C](../phase-1584-alignment-law/FINAL-MEMO.md) for finite information, keeping its binary response class and [1583](../phase-1583-blind-frame/FINAL-MEMO.md) fixed independent repetitions. The spectral lottery, radius interval and local Fisher comparison are post-design. Priority OPEN.

## FD1585A · PROVED · A paid directional pilot
Fix N=100000, q in [.8,1], unknown plane P, unknown valid offset, unknown disk z. Allow stationary additive errors of magnitude at most ε=.001 at each setting, preserving probabilities. A fixed design can randomize its entire schedule independently of data. A feedback design may also depend on earlier outcomes. Include selected controls in the record, with randomization common to all parameter laws. For each radius r compare the infimum of KL(true record || center record) over ||z||=r and all admissible true and center nuisances separately. Logs are natural. This compares whole distributions, not a chosen classifier.

Take m=43200 shots, 40 per setting of 1583 A. Estimate A=q(P−I/3) by the 240L pilot H of 1583 B. Write a=||A||≥.923, E H=A+b, ||b||≤β=.062, E||H−E H||²≤V=19200/m, with Frobenius norms. This holds at every z. For traceless H let t be the sum of positive eigenvalues. Draw a positive eigenvector u proportionally to its eigenvalue and a negative eigenvector v proportionally to its absolute eigenvalue independently given H. Fix a measurable tie basis and use an arbitrary orthogonal pair at zero. Then for D=uuᵀ−vvᵀ,

    E[t D | H]=H,   t²≤(3/2)||H||².

Indeed the positive and negative masses each equal t and the squared norm is at least t²(1/k+1/(6−k)) for k positive entries when H is nonzero. Thus with d=⟨A,D⟩ and h=⟨A,b⟩/a, Cauchy–Schwarz gives

    E d² ≥ a²(a+h)² / [(3/2)(a²+2ah+β²+V)]
         ≥ a²(a−β)² / [(3/2)((a−β)²+V)] > .355.

The middle ratio increases in h since ah+β²+V>0 throughout (a≤1.155); the last expression increases in a. No spectral gap estimate for noisy H is required.

## FD1585B · PROVED · Robust divergence separation
Use one drawn pair for all remaining 56800 shots, equally divided over frame angles θ=0,π/2,π,3π/2 in the convention of 1583 A. Within each pilot or final angle cycle the ideal center probability is constant, even with unrelated center plane and offset. The ideal true modulation is

    [x ⟨A,Dθ⟩ + y ⟨A,Fθ⟩]/8.

Its cycle mean is zero and its final mean square is r²(d²+⟨A,F⟩²)/128. Pilot mean square is r²a²/640 by 1583 A. Consequently the root mean square ideal difference over shots and true histories is at least s r where

    s² = (m/N) .8²/480 + (1−m/N) .355/128 > .0463².

Chain factorization of the likelihood cancels every common control kernel, leaving a sum of expected conditional Bernoulli divergences evaluated at the same histories. If absolute continuity fails the lower bound is automatic. Bernoulli divergence is at least twice squared probability difference by second derivative 1/[p(1−p)]≥4 in its first argument, extended by limits. The two error fields together cost at most .002 in the root mean square norm by the triangle inequality. Hence worst divergence is at least

    2 N (.0463 r−.002)₊².

For any fixed schedule choose zero errors, q=.8, c=.5 and identical nuisance in both laws. Each p lies in [.4,.6] by the double cone in 1582 A, so the same curvature argument gives at most 25/12 times squared probability difference. Average over a common uniform P. For each setting the second moment of the modulation is .8² r²/480 by the isotropy in 1581 A applied to xD+yF of squared norm 2r². At least one plane therefore gives divergence at most

    (25/12) N .8² r²/480.

The chosen plane need not depend on the realized randomized schedule. For every r in [.5,1] the feedback guarantee exceeds this fixed-design ceiling by a factor greater than 1.28. At r=.5 the bounds exceed 89 and fall below 70 nats respectively. This is a ratio of minimax divergence guarantees at each radius. The adaptive rule does not use r or the phase.

## FD1585C · PROVED · Local two-coordinate information
In the zero-error regular model at z=0 define directional efficient information as the infimum of score variance along differentiable nuisance paths for a given unit disk velocity. Use interior parameters and probabilities strictly between zero and one. The minimax criterion takes the worst parameters and velocity. Conditional scores have zero mean, so variances add over histories. For any nuisance derivative, its contribution to probability velocity is constant within each angle cycle because at zero the entire modulation vanishes. Histories are held fixed in differentiation. The pilot outcome space is finite and subsequent lottery weights depend only on that record. Thus the same orthogonal sum of squares applies with r replaced by one, without an error subtraction. Each Fisher weight is at least four. The feedback criterion is at least 4N·.0463² in every direction.

For fixed schedules take the preceding uniform-plane argument at c=.5 and q approaching .8 from above with zero nuisance velocity. At the center probabilities approach the interval [.45,.55], giving an upper bound N·.8²/(480·.2475) for the worst direction. The feedback lower bound exceeds this by a factor greater than 1.59. Free additive errors cannot be included in this local statement: at positive ε, sufficiently small disk changes can be canceled exactly by a setting error opposite to their modulation, since its magnitude is at most q||Δz||/8. Thus the nonlocal KL result and the local information result have different robustness.

## FD1585D · NUMERICAL · Controls and boundaries
[Exact checks](checks/local.py) cover constants and a signed spectrum with zeros. [Output](experiments/local.txt). The filled-channel example of 1583 C with a fixed unknown rail rotation is included in the adaptive guarantee. The fixed converse uses the larger response class with a free offset. There are at most 1084 setting blocks and one feedback boundary. The 1582 C setup bound presumes storage, stable response and trusted SU(4) operations. These comparisons do not certify a physical sorter, a separation from all signal-plane strategies, finite minimax disk error, or a universal uncertainty law. Next test a physical offset constrained by fermionic occupation and loss rather than a freely centered detector. All gates OPEN.
