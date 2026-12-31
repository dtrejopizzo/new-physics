# CLOSED · Reciprocal conditional fringes

## Record check

[618-1](../phase-618-collision-contrast/FINAL-MEMO.md) reopens with both readout orientations. [091](../phase-091-paired-mixture-witness/FINAL-MEMO.md) supplies GW1. [Search limits](bibliography/README.md). Population uniqueness, the product-axis converse and shot thresholds were added after design. [Check](checks/fringes.py) and [receipt](experiments/fringes.txt) verify rational inequalities only. No novelty claim for stabilizer or Bell fidelity witnesses.

## RCF1 · PROVED · No ideal estimation penalty

Use the balanced two-electron CCT1 family with unknown fixed α,β and signed collision phase θ. Independently choose either orientation with equal probability. Read one rail pair in Z (occupation difference) and the other at a recorded uniform equatorial angle t (difference after rotation). Within either setting all occupations commute. Keep the entire outcome.

When reading B in Z, the conditional A phase is α+jθ with j the B bit. The reverse phase is β+iθ. In each orientation the conditional angular score has unit squared norm by CCT2. Projecting the θ score off the respective intercept replaces j or i by its centered value. The two intercept scores live on disjoint settings, so their elimination gives 1/4 per input pair, attaining the unrestricted ideal bound of CCT2 at every θ. This is for one collision parameter. It does not assert the same conclusion for a whole star of interactions.

In the ideal population limit the record even identifies the pure input against arbitrary density matrices. The count totals enforce one particle per party, since a positive state with no mass on a sector has zero cross blocks there. Conditional equatorial means and the fair tag probability fix each edge of the four-word square to its true complex coherence of modulus 1/4. Positivity bounds its modulus by half the corresponding diagonal sum, also 1/4. Equality forces equal diagonal entries and collinear Gram vectors on each edge. Connectivity forces rank one and fixes all entries. A pure state in the convex Gaussian hull must itself be Gaussian by extremality and compactness in four modes. GW1's pure Pfaffian identity at number two would then require c00 c11=c01 c10. Thus every θ outside 2πZ excludes that hull in the ideal population model. At θ=0 the source is a product Slater state.

## RCF2 · PROVED · Unconditional finite-contrast witness

Let X,Y,Z be the local Pauli differences, extended by zero on empty and double sectors. Define

    W=|⟨(X+iY)⊗Z⟩| + |⟨Z⊗(X+iY)⟩|.

For any common convex mixture of parity-invariant Gaussian states, including anomalous pairing, W≤1. Indeed maximize the sum of two real correlations over equatorial directions U,V separately. The products U⊗Z and Z⊗V commute on the code since they anticommute locally twice. Their sum vanishes off code and has eigenvalues 2,0,0,−2 on code: the joint sign projections have trace one by Pauli orthogonality. The double positive eigenvector is maximally entangled since its projection has both partial traces I/2 by the same expansion. GW1 applies after passive local basis changes, bounding its unconditional weight by 1/2. Dropping the negative eigenvalue gives the result. A product of a U eigenstate and a Z eigenstate attains one.

In CCT1 each modulus equals |sin(θ/2)| by subtracting conditional phasors with equal weights. Uniform independent transmission p multiplies both by p². The random variable 2 exp(it) times the two differences' product estimates each complex correlation in its orientation, including zeros. This test requires a common captured state before independent settings and trusted quadratic rotations and counts. It is sufficient only, unlike the population argument.

## RCF3 · CONDITIONAL · Same data with finite collision and gates

Use the [CCT3](../phase-618-collision-contrast/FINAL-MEMO.md) finite strip, taper, fixed phases, vacuum leads and deterministic preparation. Let p≥(19/20)(1−1/256²) be common single-particle transmission for the infinite-strip comparison. Actual record distance is below 1/2000 in each orientation. Thus each witness modulus changes by at most 4/2000 by bounded complex expectation. Both tag probabilities including coincidences exceed 0.45 per orientation. Use 100000 independent two-electron trials, with no further pilot. This counts pairs, not individual electrons.

If either orientation occurs fewer than 40000 times report inconclusive. For the first 40000 trials per orientation use every outcome for W. Its four real components have errors ≤0.05 except with probability ≤8 exp(−12.5) by Hoeffding on [−2,2]. The sum of modulus errors is below 0.15. Reject for empirical W>1.15. This controls false rejection for stationary independent Gaussian mixtures. When |sin(θ/2)|≥3/4 the comparison lower bound 2(p²·3/4−4/2000) exceeds 1.30. Hence rejection follows on the same event.

For angle estimation use the first 20000 coincidences per tag from those 40000 trials, abstaining on any shortage. Each orientation gives the CCT3 argument difference with error below 0.22 radians. The joint failure bound including assignment, witness, quota and component errors is

    2 exp(−2000)+8 exp(−12.5)+4 exp(−200)+16 exp(−12.25)<1/5000.

One may pre-generate independent streams for each orientation and extend each tag subsequence before bounding errors, so no inference conditions on meeting a quota. This is a joint finite-window power and accuracy guarantee, not exact Fisher saturation after loss. The Gaussian test never selects coincidences.

## RCF4 · NO-GO · Universal product-axis saturation leaves a local model

Restrict to fixed randomized local projective rail bases, one at each site per trial, with the basis pair recorded. Suppose the ideal efficient bound is attained for every α,β,θ. The residual horizontal derivative used in CCT2 is i(Z⊗Z)ψ/4. Since efficient information is bounded above by the information along this residual direction and then by 1/4, equality forces each rank-one outcome vector h to obey

    Re(conjugate(⟨h,ψ⟩) ⟨h,(Z⊗Z)ψ⟩)=0.

This follows by equality in the real score bound and holds trivially at zero overlap. Apply first on a countable dense parameter set and intersect the full-measure sets of basis pairs. Continuity gives the identity everywhere for almost every pair. Equivalently, squared overlaps with even and odd parts agree. The even cross harmonic has frequency α+β+θ and the odd one α−β. Their coefficients must separately vanish, forcing h00 h11=h01 h10=0. Product structure then fixes one party to a Z eigenvector. Equal diagonal sums force the other party to be equatorial. Orthogonal complements give the same basis types.

The resulting settings admit a local hidden variable model. Sample independent fair bits for the two Z responses. At an equatorial A setting sample the quantum conditional fringe using the hidden B bit and a private uniform seed, and reciprocally for B. Every allowed pair law is reproduced with no access to the remote setting. More generally the two disjoint families of setting pairs can be simulated by first sampling each Z marginal and then conditional responses. Thus Gaussian exclusion and Bell nonlocality are different targets. The converse does not cover jointly entangling readout, adaptive phase localization or a small sacrifice in efficiency.

## OPEN

Quantify the unavoidable loss in uniform efficient information for a prescribed Bell violation with independent local settings. Test whether many-body access changes this tradeoff outside local product bases.
