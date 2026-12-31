# Two questions, irreducible access and a quantum erasure test
## Record check
[Protocol](DESIGN.md), [screen](bibliography/), [1989 B–E](../phase-1989-matched-recovery/LAW.md), [1988](../phase-1988-periodic-weights/LAW.md). The common transverse component below was introduced after the commuting example reduced to a classical bit.

## II1990A · PROVED · An irreducible restriction
Let A be the visible product factor of 1989 and R an infinite tracial qubit product in its trace representation, with trace τ. Let α act by conjugating each site by Z, defined first on local matrices and implemented on the trace Hilbert space by the trace-preserving isometry. Write B=R^α and E=(id+α)/2. Use

    N=A ⊗ B ⊂ M=A ⊗ R,     reference ω⊗τ

with spatial von Neumann tensor products. The inclusion is proper since X₁ changes sign. It is irreducible. Indeed a member of B'∩R has its trace conditional expectation on every n-site prefix commuting with all matrices block diagonal in prefix parity. The commutant of these two full blocks consists of their scalar blocks, hence the expectation is a scalar plus a multiple of Z₁⋯Z_n. Consistency with the next prefix kills the second coefficient by the zero trace of Z. These expectations converge in trace L² by density of local matrices, so the element is scalar. This also proves factoriality of B. Commutation with A⊗I first reduces a relative commutant element to I⊗R by normal slices and factoriality of A. Thus N'∩M is scalar. A proper tensor erasure inclusion would have a nonscalar relative commutant.

## II1990B · PROVED · Same data without a third label
For either matched profile in 1989B at any prescribed degree m≥2, take the original uniform question P=X,Y and independent fair sign σ. Put e_X=1,e_Y=−1. Fix c>0, h≥0 with c²+h²≤1, z=λ c, y=λ h and the small-signal conditions of 1989. The full state is

    μ_{P,σ}=ν_{P,σ}⊗ψ_P,   dψ_P/dτ=I+e_P z X₁+y Y₁.

These faithful states restrict to ν_{P,σ}⊗τ|_B because both transverse terms are odd. No extra question is disclosed. The restricted sign midpoint is identical for both questions. The full sign midpoint carries question information and is not the zero-signal reference. The additional chain is statistically fixed on N. It can be appended or ignored by normal channels, so the optimal accessible delayed Shannon regret at every memory dimension equals the visible one. In particular the quartic signs differ as in 1988.

At zero signal the full symmetric logarithmic derivative on the sign-labelled path is σ S_P⊗I+I⊗(e_P c X₁+h Y₁), and the restricted one is σ S_P⊗I. The product expansion from 1989B matches their ordered words through m in the reference and corresponding signals. All pairwise relative entropy drops coincide across the profiles by product additivity. They equal the relative entropy between the two first-site densities, with the reference represented by I/2. For instance the drop to the reference is [(1+r)ln(1+r)+(1−r)ln(1−r)]/2 for r=√(z²+y²), strictly positive. The opposite-question drop is z² ln((1+r)/(1−r))/r by diagonalizing each Bloch matrix. This comparison concerns drops and does not assert equality of the full entropies.

## II1990C · PROVED · Recovery before disclosure
A common channel receives only the restricted input. Averaging over σ gives the same recovered first-site qubit for either P, with some Bloch vector t. This uses linearity even if the channel exploits correlations with all accessible spins. Trace distance contracts under restriction to this qubit, and convexity bounds average error below by the mean distance from t to the two target vectors (±z,y,0), in half Euclidean units. The triangle inequality gives z/2. Keeping the visible input and preparing first-site vector (0,y,0) and the tracial tail attains z/2 on every input. Thus this is the exact uniform Bayes and minimax error.

For squared fidelity the optimal average and worst-case value is

    [1+√(1−z²)]/2.

Indeed fidelity cannot decrease upon restriction to the first spin by the common-vector characterization. For qubits with vectors t,v the squared fidelity is (1+t·v+√((1−|t|²)(1−|v|²)))/2 by the trace and determinant of the two-by-two fidelity product. It is concave in t for fixed v, so averaging σ before evaluation gives an upper bound. Averaging the questions leaves y t_y+√(1−r²)√(1−|t|²) in the numerator besides one. Cauchy–Schwarz bounds this by √(1−z²). Preparing vector (0,y/√(1−z²),0) gives equality separately for each question. Identical visible states and tails preserve the qubit fidelity by product purification and restriction. The optimal centers for the two losses differ when y>0.

## II1990D · PROVED · The price of preserving the reference
If recovery must preserve the reference, the common averaged qubit is tracial. The same bounds then give trace error r/2 and squared fidelity (1+√(1−r²))/2, both attained by the predual of id⊗E. This is reference Petz recovery: in the reference Hilbert representation compression to the subspace generated by N gives the conditional expectation by bimodularity and reference preservation. Modular action on the tracial factor is trivial and the visible modular groups agree, so rotations leave the map unchanged. The two constrained criteria therefore coincide with the unrestricted optima for h=0 and are strictly worse for h>0. The same separation of visible memory powers persists in both cases.

## II1990E · NO-GO · What irreducibility does not remove
As a statistical experiment this is still equivalent to dropping a quantum qubit. From M take the visible and first R spin marginals jointly by restricting to A⊗M₂. Conversely append an independent tracial tail. On N drop or supply the fixed B state. These channels reproduce the labelled states and reference at both levels. For the reverse simulation, restricting the appended product to N gives the desired fixed B state on this family because the first-site biases are odd. No claim of equivalence on arbitrary ambient inputs is made.

When h=0 the first-site densities commute, so measurement and preparation in the X basis reduce them further to a classical bit. When h>0 no such two-way classical reduction exists for the sign-averaged full experiment. Otherwise fixing and tracing out its common visible state and tail would give a measure-and-prepare channel fixing both qubit targets. Subtracting them forces that channel to fix X as an operator in the Schrödinger picture. The outputs on the two X eigenstates must then be those same pure eigenstates: their difference is X and their traces are one. In any measure-and-prepare realization the two corresponding outcome laws must concentrate on preparations of the respective pure states by extremality. Thus the laws have disjoint supports up to null sets. Any event null for one eigenstate has a positive effect killing it, so every effect is diagonal in X by splitting events between these supports. Such a channel maps both targets to X-diagonal states, contradicting y>0. This rules out equivalence to a classical experiment for the averaged pair, including a visible product with an erased classical register depending only on P. It does not eliminate quantum product erasure. A coupled, statistically nonproduct example remains open.

## II1990F · NUMERICAL · Checks
[Exact controls](checks/control.py) test finite-prefix commutant dimensions, center identities and inequalities. [Output](experiments/control.txt). Finite prefixes alone are reducible. Their consistent intersection is handled in A.
