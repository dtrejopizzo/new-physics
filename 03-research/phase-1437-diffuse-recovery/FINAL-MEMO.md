# CLOSED · Exact quantum recovery beyond discrete scores
## Record check
[Coverage](bibliography/). DERIVED. Use [1435 A](../phase-1435-reciprocal-scores/FINAL-MEMO.md) throughout. The four scalar tests are at zero and half radius on each coordinate. For either axis their exact equality places the positive invertible reciprocal operators A,B inside N. Write D=W*(A,B) and n=m+z_j/2. On observables put J_C(H)=(CH+HC)/2 and on functionals use its transpose. Thus n=J_A m and m=J_B n. Treat each axis separately.

## DR1437A · PROVED · Centralization by normalization
Suppose D has a faithful normal tracial state with bounded invertible densities h,k for m,n restricted to D. Then k=J_A h, h=J_B k. On observables put T=J_B⁻¹ J_A⁻¹. The reciprocal identities give m composed with T equal to m, and T(k)=k. Normalize by

    S(X)=k^(−1/2) T(k^(1/2) X k^(1/2)) k^(−1/2).

This unital CP map preserves the faithful functional ψ(X)=m(k^(1/2) X k^(1/2)). Its fixed space on M is D' intersect M. Indeed the integral proof of 1435 B applies with left factors 2k^(−1/2) exp(−tB) exp(−sA) k^(1/2). The norm integrals converge by strict lower bounds. For fixed X integrate the commutator square as in 1435 B. Schwarz and ψ force the integral to vanish, hence each commutator vanishes by continuity and faithfulness. Differentiation shows k^(1/2) X k^(−1/2) commutes with D and therefore k, so X itself commutes with D. Conversely elements commuting with D are fixed by unitality.

Every central projection e of D centralizes m on all M. For X=eX(1−e), S preserves this corner. Cesàro averages are bounded and any ultraweak cluster point is fixed by normality and telescoping. A fixed element in the corner must vanish since it commutes with e. Thus ψ(X)=0. Conjugating by the inverse square root proves m(X)=0, and taking adjoints removes the other corner. Since n=J_A m this applies to n too.

## DR1437B · PROVED · Diffuse finite type I scores, unrestricted ambient algebra
Assume D is a countable product of homogeneous finite matrix algebras over abelian von Neumann algebras, allowing diffuse centers and unbounded finite sizes. On each summand take the measure given by the normalized central restriction of m. Relative to ordinary matrix trace and this measure, the restricted state densities are measurable positive definite matrices almost everywhere. Indeed take Radon–Nikodym derivatives of their finitely many matrix entries. Positivity follows on a countable dense set of vectors, and a nontrivial measurable kernel would contradict faithfulness. Their traces are bounded by normalization and order comparison. Adopting normalized matrix trace only rescales densities by the size.

Partition centrally by size and positive lower bounds on both densities. On any two pieces together their compressed observables satisfy the same Jordan equations with compressed functionals since the units commute with A,B. Use any positive mixture of the two normalized traces. The argument of A needs only that an element commuting with both compressed generators commutes with their generated algebra, which contains the two piece projections by compression of D. Hence cross expectations vanish between any two pieces. Within each piece A works for every central projection. Countable normal summation gives centralization of the entire center by m and n.

Fix one piece and its matrix units. For Y in the 11 corner, define an array of complex measures by

    X_ba(E)=m(E E_a1 Y E_1b)

for central projections E. Centralization gives absolute continuity and variation bounded by ||Y|| times the central m measure, by compressing both sides to E. Do likewise for n. The density arrays obey the two matrix Jordan equations almost everywhere, by approximating the central entries of A,B with simple functions and moving central projections through the functional. The fiber matrices A,B generate the full matrix algebra almost everywhere. To see this, on a positive measure failure set choose a measurable nonscalar commuting matrix by solving the finite linear commutation equations with zero trace using pivot partitions and normalizing. Its extension by zero belongs to D and commutes with the generators, contradicting centrality. Thus [1435 B](../phase-1435-reciprocal-scores/FINAL-MEMO.md) forces X to be the local density of m times a scalar function φ(Y), and the n array has the same multiplier.

Here φ is the central Radon–Nikodym derivative of the sum of diagonal measures with respect to the central m measure. This defines a positive unital normal map on the corner into the center, identifying its unit with the piece unit. Normality follows by monotone convergence against the faithful central m measure and normality of the summed functional. It is CP since scalar positive functionals are CP and the range is abelian. Applying φ entrywise to E_1a H E_b1 defines a normal unital CP map to the piece of D. It preserves the two functionals by the array factorization. Combine over pieces, deleting cross blocks. This gives pair recovery from D.

Example: take the qubit in 1435 with k=1/4 and longitudinal polarization z uniform over (0,1/2), recorded in a diffuse center. The reciprocal A=I+kX and B=cI−ckX+(1−c)zZ, c=(1−z²)/(1−z²−k²), generate the center too: averaging B and XBX gives c(I−kX), so c and then z are measurable in D. The transverse X and longitudinal Z then generate all matrix fibers. The same holds for the Y axis after rotation. [Sample arithmetic](experiments/local.txt). The theorem does not assume an independent spectator.

## DR1437C · PROVED · Finite tracial ambient algebra, arbitrary score type inside
Instead suppose M has a faithful normal tracial state τ and m has density H bounded above and below by positive constants. Denote the density of n by K. The τ-preserving expectation E onto D exists here by trace duality: for 0≤X≤cI the restriction of τ(X·) to D lies between zero and cτ, hence is represented by a density between zero and cI. Equivalently use the order interval separation argument of 1435 A with tracial reference. Extend linearly. Testing against D gives bimodularity and normality. For a positive matrix [X_ij], testing the output on columns of D in the trace Hilbert space gives positivity by bimodularity, hence complete positivity.

Let h=E(H), k=E(K), bounded invertible with the same order bounds. Now use the reversed map U=J_A⁻¹ J_B⁻¹ which fixes H and h and whose trace adjoint fixes k. Apply A's fixed-space argument to U normalized by h with faithful functional τ(k h^(1/2) · h^(1/2)). Thus L=h^(−1/2) H h^(−1/2) belongs to D' intersect M. Consequently H=hL, K=kL by the first Jordan equation, and E(L)=I. The normal unital CP map

    X ↦ E(L^(1/2) X L^(1/2))

preserves both m and n by trace cyclicity. No matrix-unit decomposition is used. This includes type II₁ ambient factors with nontracial reference.

Under either sufficient hypothesis on each axis, pair recovery forces zero entropy drop and [1435 C](../phase-1435-reciprocal-scores/FINAL-MEMO.md) gives one common recovery for the entire disk. Necessity remains Schwarz monotonicity. Case B allows type III ambient algebras but does not cover type III generated scores. Case C still needs bounded invertibility. Next remove that density condition or isolate the obstruction. All gates OPEN.
