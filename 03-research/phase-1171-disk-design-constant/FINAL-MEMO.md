# CLOSED · A finite design formula for the unknown-visibility constant

## Record check

Reopen [1170-2](../phase-1170-mixed-row-nuisance-gap/FINAL-MEMO.md) under precisely its vacuum model and architecture. [1168](../phase-1168-internal-visibility-pilot/FINAL-MEMO.md) supplies initial estimates. [Checks](checks/) and [screen](bibliography/). This is a variational answer, not a numerical evaluation.

## DDC1171A · PROVED · Formula

Let 0<l<u≤1 and P=p²s>0. Use Cartesian parameters θ=(x₁,x₂,v), x=x₁+i x₂. At θ=(ρ,0,l), 0≤ρ<1, choose at most seven atoms with probabilities summing to one. Each is a complex Alice row (h,√3 z) of unit norm and a real unit Bob axis n. Require

    E |h|²=1/4,    E |z₃|²=1/12.

Use L=a|h|²+b||z||² and B from 1170B. Put m=n·B/L, g=∇θ m, and

    J = 4P E [ L ggᵀ/(1−m²) ],

setting a term with |m|=1 to zero. Delete entries 12,21,23,32 by symmetry. Define

    C(ρ,l) = min [ 1/J₂₂ + 1/(J₁₁−J₁₃²/J₃₃) ].

Use zero for 0/0 in the nuisance subtraction and infinity for an unidentifiable target direction. Then

    lim N R_N = sup_{0≤ρ<1} C(ρ,l).

In particular the upper endpoint u does not affect the constant for any fixed nondegenerate interval. For l=0 the protected strategy and converse of 1170 already give the answer. The excess over the known-visibility constant equals this supremum minus 1/[Pt²F(l)]. Its strict sign follows from 1170. No assumption of a least favorable radius attaining the supremum is needed.

## DDC1171B · PROVED · Reduction of the information region

Refine Alice effects to weighted unit rows and disclose the refinement. The total weight is four. Loss flags give no information. Given a row, Bob can refine to unit Bloch vectors with weights μ and zero weighted mean. A single effect contributes L μ ggᵀ/(1+m) before transmission and row weights. At the design point replace this POVM by a recorded random choice of projective axes n with probabilities μ(1−m), which sum to one. The paired Fisher contributions agree exactly. The probabilities are frozen when taking derivatives. Zero-probability effects at interior points have zero derivatives by separate affinity and positivity. Continuity even at those effects follows from the uniform segment argument in 1170B. This replacement is local in parameter and preserves the full matrix.

For an unreflected Fisher matrix J the loss functional is

    Φ(J)=sup_Y [2 Tr(Y Eᵀ)−Tr(Y J Yᵀ)],     E=[I₂ 0],

over real 2 by 3 matrices. Completing squares gives Tr(E J⁺ Eᵀ) if E annihilates the kernel, infinity otherwise. This is convex, lower semicontinuous and decreasing in positive order. It is the displayed objective after reflection.

Simultaneously rotate z,n by proper signed rotations preserving the Z line, keeping h fixed. They commute with the channel and rotate B, hence leave the information unchanged. Averaging the four proper diagonal sign flips and a quarter turn about Z removes frame cross terms and equalizes transverse diagonals. Also average with (−conj h,conj z,−n). The latter replaces x by its conjugate in m because r changes sign. At real x this reflects the second score, never increasing Φ by convexity. These orbit averages realize exactly the stated frame constraints and information deletion. Rotating a general disk point to the real axis uses only an Alice head phase and orthogonal score coordinates.

The resulting atoms record two frame moments and four Fisher entries. The compact convex hull in six real dimensions requires at most seven points by Carathéodory. Conversely each orbit mixture is implemented by scaling the Alice rows by square roots of four times their probabilities and completing the isometry with empty ports. Bob measures the specified axis on receipt of the row index. Hence no collective or external calibration is hidden in the formula. The minimum exists by compactness and lower semicontinuity. Finite positive definite designs exist by mixing protected quadratures and circular pilots.

## DDC1171C · PROVED · Adaptive lower bound

Fix an interior point. Use the cosine product prior of 1162C on a three-dimensional box of half-width N^(−1/4) there. Integration by parts gives E[(estimate−Eθ) scoreᵀ]=E, where Eθ denotes the first two coordinates and the score includes the prior. For any Y, nonnegativity of the mean square of √N times the error minus Y times the joint score divided by √N yields N times Bayes risk at least Φ of the expected joint score matrix divided by N. Conditional likelihood scores add in second moment and the prior contributes O(N^(−1/2)) after division.

For each history refine the chosen measurement. At each point in the box represent the refined information by the local paired construction, before reflection. Moving those frozen designs to the center changes the per-copy matrices by o(1) uniformly by compact row continuity. Their history and prior average belongs to the compact convex frame region there. Along any subsequence take a converging subsubsequence. Monotonicity and lower semicontinuity therefore bound the liminf below by the pointwise minimum, even if the limiting matrix is singular. Now let interior v decrease to l at fixed ρ. Compactness and continuity give lower semicontinuity of the minimum by the same subsequence argument. Taking the supremum yields A.

## DDC1171D · PROVED · Boundary-safe attainment

Fix 0<c<1 and tolerance ε>0. On the compact design segment (ρ,0,l), ρ≤c, use a finite library of positive definite designs with Φ at most sup C+ε. Indeed at each point mix an optimizer with a sufficiently small amount of a positive definite reference design. By positive order this inflates a finite cost by at most the reciprocal retained fraction. Alternatively approximate directly within the seven-atom hull by applying the reduction after mixing. For each fixed finite design omit outcomes identically zero. Every remaining probability is positive throughout the segment since a zero of a nonnegative separately affine probability at an interior point forces identical vanishing. Continuity gives neighborhoods and a finite subcover with uniformly bounded inverse matrices and scores. The supremum is finite by the protected measurement.

Use two independent batches of floor(N^0.8) copies for a protected disk estimate and circular visibility estimate, projected to the parameter set. For visibility use the sample mean of the signed pilot times the flag divided by its known probability P/6. Both estimates have uniform fourth error moment O(N^(−1.6)) by expanding independent bounded centered sums (only paired or repeated indices survive). Write their joint estimate as θ₀.

On remaining copies rotate the disk by a phase R making R x₀ real nonnegative. Apply independent unrecorded head sign flips of mean c, and extra Bob dephasing with factor l/v₀ immediately before readout. These simulate the virtual parameter

    θ'=(c R x, l v/v₀),    θ'₀=(c |x₀|,0,l)

with complex coordinates expanded in the natural way. This is feasible even at v=1 and uses no pre-wait Bob intervention. The virtual error is bounded by a constant times the initial error since v₀≥l. Select a library design at θ'₀. Add to θ'₀ its inverse Fisher matrix there times the average likelihood score evaluated there. Return the first two coordinates after inverse rotation, division by c and disk projection.

Conditionally on the pilots the expected score is J(θ'₀)(θ'−θ'₀)+O(||θ'−θ'₀||²) by the bilinear probability formula. Score covariance is J(θ'₀)+O(||θ'−θ'₀||). Constants are uniform by the finite library, even if true probabilities vanish. Thus the squared bias contributes o(1/N) and the limsup scaled risk is at most (sup C+ε)/c². Send ε to zero and c to one after the N limit. This proves the identity without assuming uniform differentiability at pure input states or uniform knowledge of v.

## Next decision · OPEN

Produce certified bounds on the radial supremum and test strict improvement over separate-axis calibration. The formula is asymptotic. It counts no physical delay beyond the given storage model and supplies no finite-shot apparatus guarantee. Independent priority pending.
