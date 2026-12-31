# Unrestricted posterior score and a limit of product priors

## Record check

[737-18](DUAL.md) leaves a nonlinear correction. Instead integrate against a continuous prior as in [FDB3](../phase-736-fixed-detuning-band/FINAL-MEMO.md), now retaining the two output coordinates and the four actions together. [Search limits](bibliography/README.md), [program](checks/smooth.py), [receipt](experiments/smooth.txt). Center, radii, cells and upper comparison design were chosen after exploration. The shifted center (.1,−.1) with signal radii .54 gave a weak mid-band bound. The attempted ceiling .0163 failed subdivision, so the upper test uses .01695. Neither trial was an optimization certificate. Priority OPEN.

## FBR25 · PROVED · One continuous prior, no estimator restriction

Use the FBR4 disk and calibration domain. Set

    (d,η,ηz₁,ηz₂)=(.0005,.95,0,0)+diag(.0005,.049,.636,.636)s.

The four components of s are independent with density 15(1−s²)²/16 on [−1,1]. The support is feasible since .636√2<.901 and d+η≤1. At the outset choose a frequency cell independently of the input. Thereafter all four pulses and any frequency in that cell may be chosen using the entire previous record. The final estimate M can be arbitrary with finite risk, including projection, thresholding and feedback. Use N=100000 trials.

Let S be the total score in s of the prior times the likelihood. With G a constant real four-by-two matrix, integration by parts gives

    E〈M−z,GᵀS〉 = E〈∂z,G〉 = .636 E(1/η)(G₃₁+G₄₂),

using one-based indices. The gain derivative averages to zero by signal symmetry. The density vanishes at the faces, the parameter-independent decisions are fixed at each history and all physical means on the box are separated from zero and one by the check. One may first project onto the disk or condition on the policy seed. Each prior score has second moment 10 by integrating 15s² and the four are orthogonal. The conditional scores are centered increments. With a_j the slope in s of a Bernoulli action having mean p_j,

    E||GᵀS||² ≤ 10||G||²_F + N E max_j ||a_jᵀG||² / [p_j(1−p_j)].

The maximum here denotes a supremum over pulses and frequencies in the cell. Cauchy gives a risk lower bound by the squared first display divided by this upper bound. The two entries in the trace are checked positive, so use E(1/η)≥1/.95. No derivative of the estimator mean needs to be controlled.

For a cell of length L use the [FBR7](MIXTURE.md) allowance e=.0000004+L²/32. At each endpoint with nominal intercept p and slope r use the numerator root bound

    ||rᵀG|| + e(.098||G₂||+.636||G₃||+.636||G₄||)

and lower mean p+r·s−3e. The factor .098 overbounds the gain coefficient .049. The interpolated numerator root is bounded by a linear interpolation by convexity. The variance at the interpolated lower mean is a lower bound by monotonicity below one half and is concave in the interpolation parameter. Thus take the maximum of the endpoint ratios.

This maximum is convex in each input since 1/[q(1−q)]=1/q+1/(1−q). Apply the secant bound separately on [−1,0] and [0,1] in each coordinate. Since E|s_i|=5/16 the resulting three weights are (5,22,5)/32. This bounds the adaptive expectation with 81 evaluations per cell. The 30 inverse iterations only propose G. The certificate uses its rounded entries, independently of optimality.

The 640 aligned cells of width 1/32 cover [−10,10]. On the first 512 cells the certified risk exceeds .017263. Across all 640 it exceeds .009107. Both estimates use the same prior, so they survive any initial lottery over the corresponding cells. In particular every fixed-frequency lottery on [−10,6] loses to [FBR4](FOUR.md) even with 450 paid slots per change: counts (28242,33571,28984,7853) give worst risk below .017256 by FBR8. The lower comparison still holds after mixing .0002 full-support feasible volume into the prior. This allows any estimator but does not allow adaptive moves across distinct cells on the competing side.

For a fixed-frequency lottery let β be its probability of choosing above 6. Its worst risk exceeds

    (1−β) .017263 + β .009107.

Thus matching the no-delay .017022 upper certificate requires β>.029. This is a necessary condition only. In particular a lower bound over 80% of the frequency interval does not settle 80% of the minimax problem.

## FBR26 · NO-GO · A ceiling even with optimal constant score matrices

Consider all product priors in coordinates u=(d,η,b₁,b₂) with ηz=ηm+b, ||m||≤1. Require feasible support, independent coordinates, centered symmetric signal factors, and one-dimensional densities with square roots in the zero-boundary Sobolev space H¹₀ on their enclosing intervals. The nuisance densities need not be symmetric. The following rules out proving a uniform floor of .017022 by any constant matrix times the joint first score as in FBR25. It does not bound physical risk from above.

For a factor on an interval of half-length r, Fisher information is four times the squared derivative norm of its normalized square root, hence at least π²/r². Indeed expansion in the Dirichlet sine basis on length 2r multiplies the squared mode coefficients by (kπ/(2r))² for k≥1. Use half-length bounds

    r=(.0005,.05,1−|m₁|,1−|m₂|).

The signal bounds follow from symmetry and independence: both signs of b_i must fit at the same η, so |b_i|≤η(1−|m_i|). Coordinate faces of zero width cannot carry the stated densities. The prior information dominates V⁻¹, V=diag(r²/9.86).

At frequency 8.25 let a competitor take pulses 0,1,2 with counts n=(44000,44000,12000). Let A have rows (1,c+m₁X+m₂Y,X,Y) and P select the last two coordinates. Mean target derivative is E(1/η)P. The predictive click mean is at most p_i=.001+A_i2 by independence, centering, η≤1 and nonnegative occupation. Jensen gives E[1/(p(1−p))]≥1/Ep. With D=diag(p_i/n_i), total score information dominates V⁻¹+AᵀD⁻¹A. Optimizing the Cauchy ratio over constant matrices by completing squares therefore gives at most

    tr[P(V⁻¹+AᵀD⁻¹A)⁻¹Pᵀ]/.81
    = min_W {||(P−WA)V^(1/2)||²_F + ||WD^(1/2)||²_F}/.81.

The equality follows by substitution of W=PV Aᵀ(AVAᵀ+D)⁻¹. This W bounds a proof functional. It is not asserted to reconstruct z with that risk.

The check covers m by 162 retained squares, discarding only squares certainly outside the unit disk. With center (x,y) and half-width h use the smallest possible absolute coordinate for each radius bound. For the second column use error h(|X|+|Y|)+3ε from the nominal row, with ε=.0000004. For the last two columns use ε. Use the upper second column for p_i. Plug in the rounded candidate W, bounding each residual entry by its nominal absolute value plus the absolute weights times column errors. Each box passes below .01695. As this comparator is admissible, no uniform constant-score certificate of the specified class reaches .017022. Nonproduct laws, nonconstant test fields, or additional likelihood statistics are outside this obstruction.

## Arithmetic and decision

The 48-digit check uses the same quadrature and Taylor margins as FBR7. It checks lower means above 10⁻⁶, score denominator above 10⁻⁸, |G_ij|<2 and |W_ij|<10000. Candidate solves need no accuracy guarantee. After rounding, numerator and mean errors below 10⁻⁴⁰ before division, reciprocal derivative below 10¹³, 100000 trials and 81 terms leave absolute denominator error below 10⁻¹⁹. With the denominator guard this is below 10⁻¹¹ relative. Ceiling residual evaluation uses only sums and products of bounded entries. The reported inequalities retain at least 10⁻⁷ slack.

FBR6 remains OPEN. The upper-frequency comparison requires another proof mechanism. Seek a parameter-dependent field with its divergence term included and verify whether the improvement survives one common law.
