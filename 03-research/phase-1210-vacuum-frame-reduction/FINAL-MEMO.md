# CLOSED · Uniform vacuum-bank reduction

## Record check

[Design](DESIGN.md), [screen](bibliography/), [six-port law](../phase-1209-blind-network-gap/FINAL-MEMO.md), [related fixed supply obstruction](../phase-1164-fixed-array-fisher-gap/FINAL-MEMO.md). Keep BN1209's matched four-mode background and fixed charge, ideal readout and uniform directional reward. Add arbitrarily many empty inputs without occupied auxiliaries. Optimize all decoders separately for each network. Late independent randomization does not improve the average optimum.

## VF1210A · PROVED · Compact reduction

An arbitrary passive receiver restricted to the six occupied input coordinates is a Parseval row frame, since its columns are orthonormal. Conversely extend these columns to a unitary with vacuum inputs. Blindness splits the rows into L,R with respective signal support 0,1. Write K for the four-dimensional ancillary Gram contribution of L. The full two side Grams are

    G_L = diag(1,0,K),     G_R = diag(0,1,I−K),     0≤K≤I.

Indeed the signal cross terms with each ancillary column vanish separately by global orthogonality and disjoint support. Each row is a scalar times a unit row x in its five-dimensional side. Place its squared norm as mass at x. Conversely arbitrary positive measures μ_L,μ_R on the two unit spheres with these second moments are a compact relaxation. Total mass is six, and weak compactness follows from bounded mass on compact metric spaces and closed moment constraints. Equivalently choose a convergent subsequence of integrals on a countable dense set of continuous functions, then represent the positive limit functional by its measure.

Given three unit rows let u,v be their alternating three-row minors on the input columns comprising one signal and two ancillas, as in BN1209. Put f=|uρv*|. This bounded continuous kernel is symmetric, vanishes with repeated or proportional rows, and vanishes on triples from one side. For μ=μ_L+μ_R the optimized score is

    H = (1/12) ∫ f(x,y,z) dμ(x)dμ(y)dμ(z).

For atomic frames this follows by grouping six orderings of each occupied triple, with each weight entering once after the cross product. Continuity under weak convergence follows by uniform approximation with sums of products of continuous functions on compact spaces. Background optimization also attains a maximum in this relaxation by finite-dimensional compactness (the convex hull of Slater projectors is compact by finite-dimensional convexity). The optimal value equals the unrestricted port supremum by the next argument.

## VF1210B · PROVED · Exact frame preservation and O(1/m) error

For either background class let V_n be the best score with at most n total outputs, and V the relaxed optimum. For every integer m≥2,

    (1−1/m)V ≤ V_{50m} ≤ V ≤ 1/(2√2).

In particular V−V_{50m}≤1/(2√2 m). This is an analytic enclosure, with no numerical global optimization claimed.

First approximate each side measure weakly by finite measures preserving its exact side Gram. Partition the sphere into finitely many cells of diameter at most ε. In each nonzero cell the normalized Gram is in the convex hull of the unit projectors on its compact closure. Replace by a finite convex combination there, preserving mass by trace. The convex hull fact follows by linear separation and compactness (affine dependence reduces combinations to at most 25 trace-one Hermitian matrices in dimension five). Uniform continuity gives weak convergence as ε decreases. Thus all finite approximants preserve blindness and have a physical unitary completion.

For a finite side hold its directions fixed and split its weight vector into a mixture of weight vectors with the same Gram and at most 25 nonzero entries each. If there are more, their projectors are linearly dependent over the reals. The dependence sums to zero by trace. Move in both signs to the first zero weight and express the original vector as the segment average with appropriate probabilities. Recurse on smaller supports. This preserves the original measure in expectation.

Average m independent draws of these sparse measures per side, independently between sides. Each realization is feasible with ≤50m rows. In the integral every nonzero term uses two rows on one side and one on the other. The two same-side draw indices are distinct in fraction 1−1/m of the expansion. Those terms have exactly the original expectation by independence. All remaining terms are nonnegative. Some realization therefore attains the lower guarantee. Take limits using continuity and compactness of finite isometries padded by zero rows. The upper ceiling follows from BN1209's charge-block Cauchy inequality, since two ancillary particles still have only three possible left counts even after embedding into many ports.

## VF1210C · NO-GO · Sector trace norms alone cannot prove the Gaussian gap

Introduce mutually orthogonal left orbitals a,b₁,b₂ and right orbitals c,d₁,d₂. Embed the four incident ancillary orbitals as

    (a+c)/√2, (b₁+d₁)/√2, (a−c)/√2, (b₂+d₂)/√2.

These are orthonormal, using two extra vacuum dimensions. Mix the determinants of the first and last pairs with equal probability. This is a matched convex Gaussian background with input one-body matrix I/2. In each determinant the left-count 2,1,0 components have norms 1/2,1/√2,1/2 respectively by expansion. In each sector the two components from different determinants are orthogonal because of the distinct b or d labels. Consequently each adjacent block has two singular values 1/(4√2), so the sum of adjacent trace norms is 1/√2. The relaxed sector bound reaches the absolute coherent ceiling already on this free mixture. This is not a saturation result for output counting. Simultaneous attainability requires the same two side frames for all three-particle minors.

## OPEN

Resolve whether compatible minor measurements can achieve the relaxed score for this mixture or bound their loss uniformly over K. The known Gaussian lower bound remains 1/4 and the coherent lower bound 1/3. No strict separation for arbitrary vacuum extensions follows yet. The compact reduction does not include filled auxiliaries or adversarial channel drift.
