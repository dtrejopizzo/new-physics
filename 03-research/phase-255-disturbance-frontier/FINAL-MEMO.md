# CLOSED · Exact signal-only disturbance frontier

## Record check

[254-1](../phase-254-spectator-law/FINAL-MEMO.md) reopens with trace-distance slack. Keep SPL3's signal-only access and the two half-Pauli observables. Use [LCR1](../phase-253-local-covariance/FINAL-MEMO.md) for the product limit. [Search](bibliography/). Priority OPEN.

## SDF1 · PROVED · General reduction and full-transfer cost

Let ω be any normal state of a signal qubit S and spectator von Neumann algebra R. Write ρ for the signal density matrix. A channel from a three-level code and S to S has fresh independent ancillas only. It cannot act on R or any purification of ω. Let Λ be its central channel on S (code input zero). Constrain the central disturbance

    D((Λ ⊗ id)ω,ω) ≤ δ,

where D is half the predual norm difference, channels acting on states. This is not a bound for other code inputs. Use the transfer L of SPL3 with observables P₁/2=X/2, P₂/2=Z/2, so the pre-pilot cosine is L/2.

For fixed Λ the exact optimum is

    L(Λ) = (1/2) tr √[ρ (Λ*(P_i P_j)−Λ*(P_i)Λ*(P_j)) ρ]_{i,j=1,2}.

The trace is on a four-dimensional matrix. Maximize this expression over feasible qubit channels for the general frontier. The maximum exists by compactness of normalized positive Choi matrices, continuity of the finite matrix operations and norm continuity of the state output in the finitely many channel coefficients.

Indeed let V₀ be a dilation isometry for Λ, and V₁,V₂ the other code columns, all with mutually orthogonal ranges. The score is half the real trace pairing of the outer row [V₁,V₂] with the row of columns (I−V₀V₀*)P_j V₀ρ. Optimizing by polar completion gives the stated Gram expression. Unused ancillary dimensions allow isometric completion on the kernel. This constructs the entire channel without resource access beyond S.

The minimum budget for L=1 is exactly

    δ_full = D(ω, (I/2) ⊗ ω_R).

In fact each term before the factor 1/2 has real part at most one by Hilbert–Schmidt Cauchy on V_j√ρ and P_j V₀√ρ. Equality forces these columns identical. On the support of ρ this gives V_j=P_j V₀. The three orthogonality conditions then force the support compressions of Λ*(X), Λ*(Z) and Λ*(XZ) all to vanish. These span the traceless matrices, so the central output is maximally mixed and independent of R: all conditional signal slices of ω are supported on supp ρ by positivity. Conversely the completely depolarizing Λ makes V₀,XV₀,ZV₀ mutually orthogonal isometries. This includes rank-one ρ and needs no trace on R.

## SDF2 · PROVED · What can survive zero error?

Take normalized conditional signal states from all positive spectator effects of nonzero probability. Exact preservation is equivalent to fixing each such state under Λ by linearity and separation by product observables.

* If all slices coincide, ω is a product. The optimum is the LCR1 covariance value for the two half-Paulis at ρ, by discarding S and preparing afresh. The reverse bound follows by restricting an arbitrary encoder to signal observables.
* If at least two slices differ and all commute, let n be their common unit Bloch axis. The maximum is √(1+n_y²)/2, where y is perpendicular to the measured X,Z plane.
* If two slices do not commute, the maximum is zero.

To prove the latter two cases, fixing two states fixes their nonzero traceless difference, proportional to n·σ. The two eigenprojectors of n·σ must then remain fixed: their output Bloch vectors lie in the unit ball and differ by 2n. Hence V₀ maps each basis vector |i〉 to |i〉|e_i〉 with unit environment vectors. A fixed state with a nonzero off-diagonal entry forces their inner product to be one and Λ to be identity, giving zero by SDF1. Otherwise ρ is diagonal in that basis. In the projected row of SDF1 each input i contributes only the flipped basis component with environment vector e_i projected off e_{1−i}. The two input groups have orthogonal output directions. Each group contributes one singular value, its population times √(1−|〈e₀,e₁〉|²) times the Euclidean norm of the two flip amplitudes. The latter norm is √(2−n_x²−n_z²). Summing and choosing orthogonal environment vectors proves the claim.

Thus the obstruction can occur with separable correlations: store distinct nonorthogonal pure qubit states conditioned on a binary classical spectator. No entanglement is required.

## SDF3 · PROVED · Complete Bell-mixture curve

For ω=q P_Bell+(1−q)I/4, 0<q≤1, the maximum is one for δ≥3q/4. Below that threshold let t in [0,1] solve

    A(t)=(1−t²)/(1+2t+2t²),     δ/q=(A(t)+2−2t)/4.

Then the exact maximum is (1+t)√A(t). The budget function decreases strictly from 3/4 to zero. At q=0 the maximum is one even at zero budget.

**Reduction.** Mix complete encoders under simultaneous rotations of signal input and output by Pauli conjugations and the Hadamard interchange of X,Z. On the code rotate the outer basis by the matching signed permutation, leaving the center fixed. This preserves L by contraction of the two matching indices and ρ=I/2. The central disturbance is unchanged under each rotation because ω is invariant under U⊗conjugate(U), and cannot increase on mixing by convexity. No physical operation on R is needed. Averaging the finite conjugation group kills the affine offset and off-diagonal Bloch entries and equates X,Z gains. Thus one may take Λ with gains (t,u,t) in X,Y,Z order.

This channel is the Pauli mixture with weights (1+2t+u,1−u,1−2t+u,1−u)/4 in I,X,Y,Z order, by acting on the Pauli basis. Nonnegativity is necessary by applying it to a Bell pair and sufficient by construction. The central distance equals q times the nonidentity weight e=(3−2t−u)/4 by orthogonality of the four Bell states. SDF1 gives

    L=(√(1−u)+√(1+u−2t²))/2,

since the unweighted Gram has equal diagonal 1−t² and cross block (u−t²)XZ. The full threshold follows also from SDF1 since the four eigenvalue deviations from white noise are 3q/4 and three copies of −q/4. Below it an optimum uses the full budget: otherwise mix slightly with a full-transfer encoder for strict improvement.

**Optimization.** At fixed e=δ/q the feasible interval is 1−2e≤t≤1−e. Write A=2(t−1+2e) and B=4−4e−2t−2t² for the two radicands. For 0<e<3/4 the objective is strictly concave on the interior and its derivative has sign of √B−(1+2t)√A. It is positive at the left limit and negative at the right, where B=(1−e)A. When zero lies in the interior the derivative there is positive since B−A=6−8e. Thus the unique maximizer is positive. Solving B=(1+2t)²A using A+B=2(1−t²) gives the displayed law. The endpoint e=0 forces identity. The Pauli mixture and SDF1 polar completion attain every optimum.

As δ/q decreases to zero, A=(2/5)(1−t)+O((1−t)²) and e=(3/5)(1−t)+O((1−t)²), by Taylor on a denominator bounded away from zero. Thus L=√(8e/3)+O(e^(3/2)). This limit is not uniform in q at fixed δ. The [rational check](checks/frontier.py) tests the parametrization, including e=13/40 giving L²=27/40.

## OPEN

Determine how the correlation cost changes for a restricted set of accessible signal operations in a continuous electron channel. The central disturbance is a preparation constraint, not a universal measurement error–disturbance law. No hardware or novelty claim follows.
