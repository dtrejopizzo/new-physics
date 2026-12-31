# CLOSED · Preparation cost of common records

## Record check

[Design](DESIGN.md), [screen](bibliography/), [recovery](../phase-071-recovery-risk/FINAL-MEMO.md). This returns to pillar I independently of the deferred [stopping problem](../phase-1201-adaptive-information-ceiling/FINAL-MEMO.md). No novelty assertion.

## CP1202A · PROVED · Two nested preparation problems

Let Ω represent a faithful normal reference in standard form of M. Let B be M or a unital von Neumann subalgebra N. Choose finitely many self-adjoint contractions X_j in M', with positive question weights w summing to one. The target is the spectral outcome of X_j on the purifying side, j drawn independently and disclosed after a common classical record in B. Joint probabilities are vector expectations of commuting effects across sides. This does not posit joint values across j.

Write U_B for the infimum over finite normal positive decompositions of the vector state on **B'** into probabilities p_i and states φ_i of

    Σ_i p_i Σ_j w_j Var_{φ_i}(X_j).

Then U_B is exactly the minimal mean squared prediction risk (infimum). For sign observables with X_j²=1 and error probability loss replace variance everywhere by (1−|φ_i(X_j)|)/2. More generally any finite-outcome commutant question with finite actions uses its minimum conditional expected loss.

Indeed a finite POVM E_i yields the functionals ⟨Ω,E_i (·)Ω⟩. Conversely for a component ψ_i=p_i φ_i define the form on B'Ω by ψ_i(a* b) on aΩ,bΩ. Domination by the vector state and Cauchy–Schwarz make this well defined and bounded by the identity as a positive form. The domain is dense since M'Ω is dense. Its representing effect commutes with B' by shifting any factor from one argument to the other as its adjoint. Thus it belongs to B and the sum is identity. This also works if Ω fails to separate B'. Conditional means uniquely minimize squared loss by completing the square. Decisions for signs select the more probable outcome. Arbitrary records give no improvement since one can push forward to the vector of actions, clipping squared estimates to the unit interval [-1,1] and rounding at mesh h with loss change at most 4h. Randomization is included. No trace, finite-dimensional approximation of the algebra or gap is used.

For squared loss each component obeys preparation Gram positivity by applying φ_i to Y*Y for every complex linear combination Y of centered X_j. Consequently every uniform weighted variance floor on these states survives record optimization. A floor using only the original expectations need not survive conditioning.

## CP1202B · PROVED · Accounting and entropy control

Write L_B for the weighted sum of the separate infima (one decomposition per question), H_B=U_B−L_B and ΔU=U_N−U_M, ΔL=L_N−L_M. All four costs H_M,H_N,ΔU,ΔL are nonnegative by feasible set inclusion or restriction of decompositions. Exactly

    U_N−L_M = H_M + ΔU = ΔL + H_N.

Zero H_B is equivalent to existence for every ε>0 of one decomposition within ε of each separate optimum (bound each excess by total excess divided by its weight). Zero ΔU is equivalent to arbitrarily near optimal M' ensembles for the joint objective admitting positive extensions summing to the prescribed N' reference, by restriction and the construction above. No attainment assumption enters.

For a finite spectral partition per question let P_jk be the projections, p_jk their reference probabilities and ρ_jk(a)=⟨Ω,P_jk a Ω⟩/p_jk on M, dropping zero probabilities. For squared loss choose representatives within mesh h of each spectral value in its cell. Let d_jk be the relative entropy drop to N against the reference as in RR1. Assuming finite input entropies, both ΔU and ΔL are bounded above by

    8h + 4 Σ_jk w_j p_jk sqrt(1−exp(−d_jk)).

Indeed each algebra's value changes by at most 4h. Apply RR1 to the discretized ensemble with loss divided by four and rounded actions, then let action mesh vanish. Alternatively replace the square root by the half predual error of any single recovery map by simulating the full POVM. Separate games use the same map. For exact binary decision take h=0 and prefactor one. This prices restriction, leaving intrinsic common-record cost separate.

## CP1202C · PROVED · Cancellation test

Use a maximally entangled qubit pair with M acting on the first, X,Z Pauli questions on the second, equal weights. Every conditional pair of means lies in the unit disk since (aX+bZ)²=(a²+b²)I. Separate risks vanish by measuring the matching real basis. The disk gives U_M≥1/2 for squared loss and ≥(1−1/√2)/2 for binary loss by Cauchy–Schwarz. Measuring (X+Z)/√2 on the first side attains both since the two conditional vectors are opposite diagonal unit vectors. With scalar N both means vanish in every component by the POVM representation, giving U_N=L_N=1 or 1/2 respectively. Thus H_N vanishes while ΔU is strictly positive. For binary labels independently flipped with probability (1−r)/2, 0≤r≤1, every conditional bias scales by r and the full common excess is exactly r(1−1/√2)/2.

## OPEN

The target is a reference-side observable. A fixed physical family on M may require unbounded likelihoods or a different reference. Determine which continuous electron experiments have a bounded representation with the same reference and how approximation error scales under aperture restriction. No universal identification of preparation and measurement noise follows.
