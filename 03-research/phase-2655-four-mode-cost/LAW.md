# Ideal aperture restriction is strictly costly for the fixed triple
## Record check
[GS](bibliography/), [residual geometry](../phase-2641-third-mode/LAW.md), [previous cost](../phase-2654-joint-holevo/LAW.md). Reopen 2654-6 by admitting one further mode in the same time interval. Priority open.

## FM2655A · CONDITIONAL · Experiment
Keep the previous calibrated local packet model, X=0, center Y=Z=0, loss weights 1 and 1/200, known background, unit efficiency, no change of aperture. Compare Holevo functionals on accessible algebras. Collective asymptotic benchmarking does not provide a finite-copy measurement circuit.

## FM2655B · PROVED · Extension
With x,y the graph columns used in 2654, take the normalized residuals of Dx,Dy perpendicular to their plane as in 2641, D the signed signal involution on its support and zero outside. Phase the second so their overlap is real nonnegative (the unnormalized overlap is the signal overlap because the compressed D is diagonal). The previous z is the normalized sum. Append the normalized difference, perpendicular by equal norms and reality. E checks nondegeneracy. Thus the new span lies inside the same continuum aperture. The kernel in the script is the inherited sea plus the restricted pure packet outer product in these four modes with no attenuation.

## FM2655C · PROVED · Charge blocks
For each pure Y or Z endpoint with one-body density K, equal-size ordered occupation subsets a,b have density entry

    sum over c disjoint from a and b of (−1)^|c| det K[a+c,b+c].

Concatenation retains order. Indeed take the expectation of the creation string for b, the vacuum projector and reversed annihilation string for a. Expand the projector as a product of (1−n_j). Repeated creators or annihilators vanish and Wick gives the displayed minors. Unequal sizes vanish by gauge symmetry. Equivalently with R the ordered complement of b use the determinant of

    [ K[a,b]   −K[a,R]   ]
    [ K[R,b]    I−K[R,R] ].

Expand the lower identity, deleting matched row-column pairs with positive signs and taking a minus for each remaining right column. Repeated rows kill overlap with a. Average the two Y endpoints for the center and use half differences along each axis. Never apply Wick directly to the mixture.

## FM2655D · PROVED · Feasible cost
In each charge sector solve the midpoint anticommutator system for two trial Hermitian scores L_j by rounded elimination. Treat the results as fixed, without requiring any accuracy of the solve. For derivatives D_i and central state ρ form H_ij=tr D_i L_j and G_ij=tr ρ L_i L_j over all sectors. B=H^(−T) makes U=B L locally unbiased since HBᵀ=I. Subtracting each mean preserves derivatives and decreases the real Gram by a positive outer product without changing its imaginary part. Thus with M=BGBᵀ a feasible upper bound is

    M₁₁ + M₂₂/200 + 2 |Im M₁₂|/√200

by JH2654B. H uses exact model responses enclosed by intervals, independent of unknown local offsets.

## FM2655E · NUMERICAL · Certificate
[Script](checks/), [enclosures](experiments/control.txt). Difference norm exceeds 0.5378, det H exceeds 0.23955, and the upper bound is below 3.935083. All four endpoints pass trace, adjoint, partial trace, coherence and independent inclusion-exclusion overlap checks. These are consistency tests. C proves the identities.

RETRACTED 2027-01-01 — during development an incorrect identity contribution in the upper right block duplicated rows and erased coherences. The resulting trial value near 4.203 is invalid. Normalization and partial trace alone missed this error. The corrected determinant above is checked against the explicit minor expansion for all entries.

## FM2655F · PROVED · Separation
The aperture can restrict to these four modes. JH2654 gives the ideal triple cost above 3.994154. Therefore

    1.005 ≤ C_aperture ≤ C_four < 3.935083 < 3.994154 < C_triple,
    0.059071 < C_triple − C_aperture < 3.003916.

This is a strict loss from discarding modes even with perfect detection. It does not bound every optimized triple away from the aperture, identify its exact cost, or certify a four-counter implementation.
