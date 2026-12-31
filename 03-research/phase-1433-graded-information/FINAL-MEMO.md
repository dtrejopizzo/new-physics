# CLOSED · One local information budget for two coherence quadratures
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1432-1](../phase-1432-bridge-information/FINAL-MEMO.md). Both diagonal corners may now have arbitrary multiplicity. No trace on the observable algebra is assumed. All information below is at the center, on one copy. Closure refers to ordinary convergence of real two by two matrices.

## GI1433A · PROVED · Exact closed region
Let M be a von Neumann algebra, P a projection, Q=1−P. Define α_t by conjugating with P+exp(it)Q. Let ω be a faithful normal state invariant under α. Suppose ω+θ₁d₁+θ₂d₂ is a normal state for ||θ||≤r with r>0 and self-adjoint normal tangent functionals d_j. Assume the vector d of derivatives transforms by plane rotation under α (either orientation). This holds for a single pair of off-diagonal blocks carrying conjugate complex phases. For N a unital von Neumann subalgebra invariant under all α_t define

    J_N = sup d₁(H)² / Var_ω(H),

over bounded self-adjoint H in N of positive variance, zero for an empty supremum. Then the closed classical Fisher region of all N-valued POVMs is exactly

    { F positive semidefinite : tr F ≤ J_N }.

Here tr acts only on the parameter indices. Proof follows. For a finite POVM write p_i=ω(E_i), v_i=d(E_i). Omit zero effects. Disk positivity gives ||v_i||≤p_i/r. For arbitrary outcome spaces the derivative measures are dominated by the central measure, with bounded score vector by the same inequality on events and a countable dense set of directions. Binning both scores into arbitrarily fine rectangles recovers the matrix in the limit by bounded convergence of the conditional means.

First the best scalar Fisher information is J_N. For real centered reports h_i put H=Σh_i E_i. Then H²≤Σh_i² E_i by expanding Σ(h_i−H) E_i (h_i−H). Taking h_i=v_{i1}/p_i gives d₁(H)=Σp_i h_i² and proves the upper bound, also when the sum vanishes. Conversely approximate any bounded H in norm by finite spectral step operators. Their spectral probabilities give scalar information at least the ratio by scalar Cauchy, and the ratios converge for positive variance. Thus J_N≤1/r².

For each effect independently choose t_i rotating its derivative to (||v_i||,0). Replace E_i by the two effects α_{t_i}(E_i)/2 and α_{t_i+π}(E_i)/2. Their sum is PE_iP+QE_iQ, independent of t_i, so all pairs together resolve the identity inside N. Their central masses are p_i/2 and gradients are ±(||v_i||,0)/2. The resulting first-axis Fisher information equals the original trace. This proves the trace ceiling. Applying the same operation to near-optimal scalar POVMs gives matrices tending to diag(J_N,0). Rotate and randomize with recorded setting labels, allowing an uninformative setting. The spectral decomposition of any target matrix in the stated region supplies the mixing weights. This proves both inclusions. No optimizer or bounded logarithmic derivative is required.

## GI1433B · PROVED · Restriction, preparation and shared records
In the real completion of centered bounded self-adjoints with inner product ω((HK+KH)/2), d₁ is continuous by A. Its Riesz vector S has squared norm J_M. If Π_N projects onto the closed span from N, the restricted squared norm is J_N. In particular

    J_M − tr F = ||(1−Π_N)S||² + (J_N − tr F).

Both terms are nonnegative. Zero restriction loss is equivalent to S belonging to that closed subspace. For a finite record the second term vanishes exactly when the aligned record attains J_N. More explicitly for J_N>0 take H built from the aligned first-axis score above. Equality requires and suffices that H represent Π_N S in the completion and that Σω((h_i−H)E_i(h_i−H)) vanish for the aligned effects. Necessity follows from equality in both norm bounds and d₁(H)=J_N. Sufficiency follows by substitution. For J_N=0 every record has zero trace.

The preparation variance enters through the sharp tangent inequality d₁(H)²≤J_N Var_ω(H). For a tangent d₁(H)=iω([K,H]) with bounded self-adjoint K in M, centered-state Cauchy gives J_M≤4 Var_ω(K). This specialization requires the commutator hypothesis. For two later orthogonal questions on a common classical record the best smaller diagonal information is J_N/2 in the closure, since the diagonals sum to at most J_N and equal randomization attains the limit. Relative to separate one-axis optima the aggregate local deficit is exactly J_N. This concerns information and does not give a relative entropy recovery law.

The statement includes type III algebras under the given action. For example tensor any faithfully normally stated type III factor with a qubit disk (I+θ₁X+θ₂Y)/2, taking P on the qubit. The X measurement gives J=1 by the radius bound, and restricting to the factor alone gives zero derivatives. This example only checks scope. The proof above does not require a product state or a tensor splitting.

## GI1433C · NO-GO · Unrestricted inheritance
Use the same qubit disk with an independent maximally mixed flag qubit. The commuting record algebra generated by the flag value and X on flag zero or Y on flag one has four minimal projections with probabilities (1±θ₁)/4 and (1±θ₂)/4. Their Fisher matrix is I/2. Every POVM in that algebra is a stochastic processing of the four projections, so its first-axis supremum is 1/2, yet trace one is attained. This algebra is not invariant under the specified phase rotation. Alignment would move its effects outside it. [Arithmetic](experiments/local.txt). Thus equality of the two separate direction optima does not suffice to infer the trace budget for arbitrary restrictions.

Open boundaries include noncentral operating points, more than two phase sectors, hybrid memory, and the relation of the tangent projection loss to recoverability. Next test recovery on the entire affine disk when the projected score loss vanishes. All four gates OPEN.
