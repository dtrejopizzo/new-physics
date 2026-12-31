# From a branch commutator to the full record frontier
## Record check
[Design](DESIGN.md), [source comparison](bibliography/), [1846B–C](../phase-1846-filtered-record/FILTER.md) and [1845D](../phase-1845-shared-spectrum/SHARED.md). Reopen 1846-3 with phase-dependent branch orientation. The objective is the pair of squared pointer noises, with one pre-disclosure classical record and real reports in [−1,1].

## AL1847A · PROVED · Matched preparations and channels
Keep the three-level state ρ=diag(q,r,r), 0<r≤1/16, q=1−2r, v=1−r and x_j=|0⟩⟨j|+|j⟩⟨0| for j=1,2. Allow an observed probability label l independent of this preparation. Replace the two rare basis vectors of 1846B by

    |s,l⟩=(|1⟩+s exp(iφ(l))|2⟩)/√2,      s=±1,

for measurable φ. The maps K_s send |0⟩ to |0_out⟩/√2 and the rare component along |s,l⟩ to |1_out⟩. Orthogonality gives trace preservation. The direct integral means classical labels with arbitrary measurable fiber effects. Changing φ precomposes storage by a label-dependent rotation preserving ρ. Thus the entire order-interval curvature budget Δ is unchanged by the bijection of centered dominated tangent tests, even for a global centering constraint. The same holds for any fixed input-versus-output spectral quantity optimized over that invariant test set.

The preparation Gram s_in(x_i x_j) is v I. The averaged commutator vanishes even though [x₁,x₂]=|1⟩⟨2|−|2⟩⟨1|. Treat the two symmetrized velocities {ρ,x_j}/2 as local derivatives, realized by normalized exponential tilting at zero. The conditional output reference is diag(q,2r), and branch probabilities 1/2 have zero first derivatives. The conditional symmetric logarithmic derivatives are

    L₁=v X,      L₂=v s (cos φ X−sin φ Y).

Indeed the off-diagonal entry of the conditional second velocity is v s exp(iφ)/2 in standard Pauli convention. The unconditional complex score Gram is v² I because the cross term changes sign with s. Even the matrix of modular spectral measures of the two output score columns is independent of φ after averaging branches: each diagonal uses the same two off-diagonal matrix units with fixed magnitudes and each cross term cancels at every frequency. Thus all quadratic tangent metrics built by integrating this matrix against a scalar modular kernel agree.

Define D=|sin φ|. Intrinsically this is the positive central multiplier |[L₁,L₂]|/(2v²) and √(1−D²)=|{L₁,L₂}|/(2v²). Write μ for its probability law under the output reference. Only in this class are these formulas asserted.

## AL1847B · PROVED · Exact weighted frontier
Let R(w) be the least w n₁²+(1−w)n₂², 0≤w≤1. Then

    R(w)=v−(v²/2) [1+∫√(1−4w(1−w)D²) dμ].

Here and below the integral uses the scalar variable D with distribution μ. In a single labeled branch let n_j be the unit real planar direction of L_j/v, and set H=w n₁n₁ᵀ+(1−w)n₂n₂ᵀ. For each effect with diagonals a,b, upper off-diagonal z and null probability d=q a+2r b, the linear coefficients equal v times the projections of (Re z,−Im z) on n_j. Completing both report squares bounds the weighted improvement by v² λ_max(H) times Σ |z|²/d. This sum is at most one by 1845D. Arbitrary records reduce by finite rounding of the two reports. Thus the bound also applies when the observer ignores the labels.

Measure the spin along a principal unit eigenvector e of H and report the measured sign times v n_j·e for coordinate j. This attains the bound and respects the report range. A measurable choice is obtained by normalizing the first nonzero column of the top spectral projection, using the first basis vector at degeneracy. A single POVM can incorporate all labels and these reports. Since trace H=1 and determinant H=w(1−w)D², its top eigenvalue gives the formula. The closed upward risk region is determined by these supporting minima by convexity under randomization, compactness as in 1845B and separation with nonnegative weights.

In particular the separately optimized squared risk is v−v². At w=1/2 the bisector of n₁ and the sign-adjusted n₂ gives equal squared projections (choose either bisector for perpendicular axes). Therefore the least maximum squared noise is exactly

    J_Φ² = (v−v²) + (v²/2) [1−∫√(1−D²) dμ].

The first term equals the input shared optimum of 1846C. The second is precisely the additional cost of requiring one shared output record. At parallel axes it vanishes. At perpendicular axes it reproduces 1846C. Equality for the summed gain requires saturation of the qubit effect inequality and alignment with the top eigenspace for nonzero planar components, as well as optimal reports on positive-weight coordinates. With q,2r>0 the former requires equal diagonals and saturation of |z|²≤ab for each nonzero effect (almost everywhere for effect densities).

## AL1847C · PROVED · An inverse result
At known v, knowledge of R(w) for all w determines μ. Set t=4w(1−w). The resulting transform ∫√(1−t D²) dμ has Taylor coefficients at zero equal to the moments of D² times the nonzero binomial coefficients of √(1−t). Termwise integration holds uniformly on every |t|≤a<1. Equality gives all moments, hence equality of laws on [0,1] by polynomial density and invertibility of the nonnegative square root. Conversely B uses no other branch information. This is identifiability from ideal population optima, without stability or a finite-sample guarantee. Neither branch ordering nor orientation signs can be inferred this way.

## AL1847D · CITED · KNOWN · Global information regret
Lu and Wang, [source lines 123–143](bibliography/), bound the two normalized square-root information regrets d_j by

    d₁²+d₂²+2√(1−c²)d₁d₂ ≥ c²,

with the refined mixed-state coefficient given by the trace norm of the sandwiched commutator divided by twice the geometric mean of the single-question quantum Fisher informations. We apply this citation only to finite flag lists. B is independently proved also for measurable labels.

## AL1847E · PROVED · Sharp range at fixed scalar coefficient
For finite labels the refined coefficient is c=∫D dμ, since the commutator in each branch is proportional to iZ and the reference is diagonal. The unrefined coefficient vanishes by A. The same mean is well-defined for diffuse labels. At a fixed c the exact possible range is

    1−√(1−c²) ≤ 2[J_Φ²−(v−v²)]/v² ≤ c.

The lower endpoint follows by strict concavity of √(1−D²) and is attained precisely for D constant. The upper follows by its endpoint chord and requires support on {0,1}. Both and all intermediate values occur by mixing these laws under the same label measure, for example a uniform diffuse label. The lower endpoint agrees with D's inequality at equal regrets: the optimum in B uses conditional likelihood scores as reports, so the achieved Fisher gains divided by v² are the normalized gains. For arbitrary reports completion of squares can only increase the noise over the corresponding information regret. Thus the examples do not violate the prior inequality.

Explicit control: on two fair labels take D=1/2 everywhere versus D=0,1 on the respective labels. Both have c=1/2, identical preparation, Δ, global score Gram, modular Gram measures and single-question optimal errors. Their normalized shared penalties are 1−√3/2 and 1/2. Even the stronger scalar coefficient therefore cannot predict the joint optimum.

## AL1847F · PROVED · Post-design control matching the minimax point too
On a common uniform label, put equal weight on D=3/5 and 4/5 in model I. In model II put weight a=(1/5)/(1/√2−1/2) at D=1/√2 and split the remainder equally between zero and one. Here 0<a<1. In each case both E D and E √(1−D²) are 7/10. Thus even the refined scalar and the symmetric minimax value agree. Yet E D⁴ is 337/1250 in I versus 1/2−a/4 in II, unequal since the latter is irrational. By C their unequal-weight frontiers differ. All these comparisons vary only the storage bases.
