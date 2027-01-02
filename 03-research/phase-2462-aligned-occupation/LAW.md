# When a strong occupation spike supplies its own direction
## Record check
[Design](DESIGN.md), [screen](bibliography/). Extend [GA2461](../phase-2461-growing-anchor/LAW.md) using two simultaneous column estimators and an independent final score.

## AO2462A · CONDITIONAL · Class
Keep GA2461A's fixed depth B≥2, continuum star tail, D, p, r, ε, known visibility v bounded below and unit efficiency. Replace its envelope by
    R=κxx*+E,  κ≥0,  κr≤2,  ‖E‖≤C/D
for an unknown coefficient and unknown Hermitian residual, subject to the original physical state conditions. C≥1 is fixed. Include x=0 with arbitrary positive R of trace at most two as an extra null case. This admits κ diverging as r decreases. For example a vacuum and a normalized star pair with equal populations and coherence √r≤1/2 have κ=1/(2r), E=0. Concentrate the pair at the first coordinate and let r tend to zero with D. No fixed GA2461 multiplier then suffices. The additive decomposition here need not follow from GA2461's one-sided envelope. The same procedure below also works on that original class.

## AO2462B · PROVED · First line and schedule
Use the same random nested subspaces as GA2461B. On their good event and for r>0 the compressed trace at dimension m is at most (4+C)m/D by κr≤2. GA2461C's initial exchange fit therefore captures at least half of the projected mass when r≥C'ε outside exponentially small failure. For each later batch and each previously retained unit direction h, collect both the exchange score of GA2461D and the neutral score below. Keep both normalized outputs, with any fixed unit line at zero. At most 2^(B−1) final lines occur. Give each estimator and the final validation group a fixed positive fraction of N, depending only on B. Draw all validation settings before the final outcomes. No score needs a setting chosen using data from its own batch.

## AO2462C · PROVED · Neutral column
In the current m-space, take a uniform sign line u, a uniform cube root z and g=u+z h. Measure the single occupation of g/‖g‖ in the conjugate mode convention, calling it C_g. Set the score to zero for g=0. The vector
    m u conjugate(z) ‖g‖² C_g
has mean R_m h, where R_m is the compressed occupation, since averaging conjugate(z) g*R_m g selects u*R_m h and E uu*=I/m. Its second norm moment is at most 4m²(tr(R_m)/m+h*R_m h) by ‖g‖²≤4. For a=h*x_m the neutral mean is κ conjugate(a) x_m plus a vector of norm ≤C/D. The exchange mean is conjugate(a) x_m. Both sample means have conditional squared fluctuation bounded by
    C' m²(1/D+κ|a|²)/N
using the second-output occupation argument of GA2461D. The neutral score is a passive one-body count. No control input or extra electronic slot is required.

## AO2462D · PROVED · A good child always exists in the risk bound
Condition on the good subspaces with r≥C'ε, and suppose h captures at least half the preceding projected mass at dimension l. Then |a|² is comparable to r l/D and ‖x_m‖² to r m/D. If κ r l≤1+r l, the exchange relative mean square error is bounded by
    C [mD/(N l r²)+mD/(N r)] ≤ C'[(ε/r)²+ε/r].
Otherwise κ>1. Dividing the neutral fluctuation by κ²|a|²‖x_m‖² gives the same bound or smaller since κ≥1.

The squared relative bias is at most
    C/(κ² r² l m) ≤ C l/[m(1+r l)²].
For intermediate stages this deterministic bound tends uniformly to zero because l/m≤2D^(−1/B). It suffices to make its square root smaller than 1/8. A further relative fluctuation of at most 1/8 ensures half capture by perpendicular projection. Markov therefore bounds intermediate failure by C ε/r. In the last stage m=D, and l/(1+r l)²≤1/(4r) by the arithmetic-geometric mean inequality. Thus final relative squared bias is at most C/(Dr)≤C ε/r. These comparisons do not require the algorithm to know the good branch.

## AO2462E · PROVED · Validation without another redesign
For analysis follow the child specified by D at each stage. Conditional on preceding success, its fluctuation bound holds on fresh records. The probability of any earlier failure is O(ε/r) including initial and subspace failures. In the last stage the squared sine loss of the selected child against x is bounded by relative squared vector error, by projecting the mean target perpendicular to the fitted line. Thus the expected missed mass of the best final line is O(ε), also for r<C'ε by the trivial bound r.

Use independent [CP2419E](../phase-2419-capped-pairing/LAW.md) full-band passive scores in the last batch. For any fitted final unit line f evaluate the real quadratic average divided by visibility. Its conditional mean is |f*x|² and variance O(D/N) since tr R≤2. With a fixed number of lines the expected maximum absolute deviation is O_B(√(D/N))=O(ε) by p≥4s+1. Select the largest estimate and clip its value to [0,1]. The selected true projected mass is within twice the maximum deviation of the best, and squared amplitude error from taking the square root is at most that deviation. Multiplying the selected line by this amplitude costs the sum of missed mass and squared amplitude error modulo phase. This argument also handles x=0. Add the original tail. For the GA2461 envelope alone, follow exchange at every stage using its own variance bound. Validation is unchanged.

## AO2462F · PROVED · Rate and boundary
The upper order is D^(−2s) for the union of the two band classes. The [FD2460](../phase-2460-feedback-depth/LAW.md) alternatives belong to both, so GA2461F's depth-dependent lower order matches, including the sequential saturation regime there. This is a fixed-depth, resolution-dependent result. An unrelated large occupation component can bias the neutral column and inflate the exchange variance simultaneously. The argument gives no conclusion for arbitrary misalignment.

## AO2462G · NUMERICAL · Controls
[Exact checks](checks/control.py) test branch selection, bias and validation bounds on finite grids.
