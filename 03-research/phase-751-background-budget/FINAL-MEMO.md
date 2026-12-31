# CLOSED · Accessible background occupation prices blind exchange

## Record check

[750](../phase-750-exchange-ceiling/FINAL-MEMO.md) limits pairs. Replace the pair by any finite passive output bank, possibly growing as transmission falls. Count the input background modes touched by its rows, not all particles of an infinite sea. [Search limits](bibliography/README.md), [check](checks/budget.py), [receipt](experiments/budget.txt). Four-port choice and margins are post-design.

## BGB1 · PROVED · Sector bound without a Wick assumption

Use the independent gauge-invariant background and one-electron disk of [749](../phase-749-dephased-counts/FINAL-MEMO.md). Work on x=0, |y|<1. Each of k simultaneous canonical output modes is a linear annihilation row on signal, background and independent vacuum, with no creation part. Assume every individual occupation mean is blind to y. Let B be the span of the background projections of these rows, N its particle number, μ its mean. This finite CAR restriction exists even when the global state has no finite particle number. In particular μ≤dim B≤k. It charges all touched directions irrespective of overlap strength.

Give each output independent pure loss with common transmission q. Smaller transmissions and independent bit noise are downstream randomizations. Occupation-preserving phase noise just before counting is irrelevant since loss followed by counting has diagonal effects. Equal vacuum loss commutes with passive mixing: extend the orthonormal rows to a finite unitary on the retained inputs, and rotate the independent vacuum copies by the same unitary. The resulting output annihilators are the same linear combinations as with input loss. Thus one may first attenuate the signal and B independently.

Reveal whether the signal survived and whether any background particle survived. These flags have parameter-independent probabilities and conditioning is legitimate since each attenuated factor is block diagonal in number. Given N=n, the probability of zero background survivors is (1−q)^n: in the occupation basis each occupied column splits independently, and distinct fully lost strings have orthogonal environment records. If the signal is lost there is no dependence. If only the signal survives, at most one output clicks, and its probabilities are the squared signal projections averaged in the disk state. Their y slopes vanish by the original blindness since the background adds only constants to means. When both survive, even revealing the circular signal label with probabilities (1±y)/2 gives only 1/(1−y²) Fisher information. The record is a parameter-free randomization of that label within this sector. Conditional expectation of the score cannot increase its second moment. Consequently

    I(y) ≤ q E[1−(1−q)^N]/(1−y²) ≤ min(q, μ q²)/(1−y²).

The last step uses the union bound. For 0<q<1 concavity also gives q[1−(1−q)^μ] in the numerator. For independent fresh trials controlled by earlier outcomes, sum the conditional bounds in expectation since score increments have zero conditional mean. At the center an average per-trial information ≥c q for fixed 0<c<1 requires average μ≥log(1−c)/log(1−q) by Jensen, even under this adaptation. This is necessary only. Growing k at bounded μ cannot change the exponent. A fixed finite aperture by itself does not bound μ uniformly in k for an ideal sea.

## BGB2 · PROVED · Four outputs beat the pair ceiling in the continuum

Take the two positive-frequency orbitals F,G of [720](../phase-720-low-carrier-disk/FINAL-MEMO.md) and a normalized negative-frequency packet C with smooth compact spectrum strictly below zero in the filled sea. Use output columns

    a=(1,0,1,0)/√2, b=(0,1,0,1)/√2, c=(1,i,−1,−i)/2

for F,G,C respectively, completing by a vacuum column. They are orthonormal. At opposite circular endpoints the signal columns are (a±ib)/√2 up to interchanging labels. All means are blind. The two-particle probabilities are squared minors with c. In lexicographic pair order the two laws are

    (0,1,1,1,1,0)/4 and (1,1,0,0,1,1)/4.

Thus four cells have central mass 1/8 and absolute slope 1/8, the other two have zero slope. Independent loss preserves both particles with probability q². Single survivors are blind by equal marginals and fixed particle number. Central information is exactly q²/2. Here μ=1. At q=.092 this is more than three times the unrestricted two-output upper bound q²/[2(2−q)²] of EXC2. This comparison uses two additional outputs, not equal hardware. Rotate the first two columns by a real proper π/4 rotation to make the x slope of the first mean nonzero (absolute value 1/4 before loss). Circular endpoints acquire only global phases. Together with one nonzero pair slope this identifies the disk by affinity for known response.

### Finite aperture transfer

Take increasing centered finite intervals with projections Q. Orthonormalize QF,QG in order to h₁,h₂. Their coefficients and signal overlaps are real because the envelopes have a common carrier. For the third row use normalized QC after removing both h projections. Its signal overlaps vanish exactly by support. These three modes converge in norm to F,G,C: with δ the largest discarded L² tail, each normalized residual differs from its target by at most twice the pre-normalization error, and each removed projection has norm at most δ plus the corresponding earlier mode error by orthogonality. Hence the errors are bounded by 2δ, 8δ and 26δ for sufficiently small δ. Mix these modes with vacuum by the same rotated matrix. Each signal row remains real, so blindness holds exactly. Now μ≤3.

For each endpoint, ideal occupation probabilities converge by the CAR norm bound on smeared annihilators and telescoping products of at most four occupation or vacancy projections (each projection difference at most twice its mode error). Each exact two-click cell after thinning divided by q² is a sum over its ideal supersets weighted by (1−q) to the excess cardinality. These weights are bounded by one, so central masses and slopes after this division converge uniformly for 0<q≤1. All six limiting central masses are positive. Their summed Fisher contribution divided by q² therefore converges uniformly to 1/2. In particular some fixed finite aperture gives more than .44 q² for all q, still above three times the pair ceiling at .092. Mean and pair slopes after division by q and q² respectively retain nonzero triangular rank by the same continuity. This is an existence proof, not a duration or controller certificate. It gives matching quadratic order with bounded μ for a continuum source.

## Limits and next dependency

The added reference comes from the filled sea. Vacuum extension, known mode selection, calibrated efficiencies and arbitrary passive processing before loss are granted. No bandwidth or unknown drift guarantee inside capture, no claim of device feasibility or nonclassical certification. Next test whether μ growing as 1/q can actually produce linear information or whether CAR imposes a stronger occupation-independent obstruction.
