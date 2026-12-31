# CLOSED · Arbitrary independent many-body backgrounds obey quadratic loss

## Record check

[753](../phase-753-quadratic-sea-law/FINAL-MEMO.md) uses Slater mixtures. [751](../phase-751-background-budget/FINAL-MEMO.md) leaves occupation growing as inverse transmission open. The post-design strengthening below sums over the missing detector before bounding any individual pair. This removes the occupation budget entirely. [Search limits](bibliography/README.md), [check](checks/car.py), [receipt](experiments/car.txt). Priority open.

## CARL1 · PROVED · A deletion identity and a uniform bound

Take one electron in the continuous disk of phase 749 on x=0, |y|<1, independent of an arbitrary many-body state on the orthogonal background. Use a finite passive bank with all individual means blind to y, and independent pure losses of transmission at most q, 0<q<1. Then the complete classical record satisfies

    I(y) ≤ min(q, 4q²/(1−q))/(1−y²).

No bound on the number of counters or background occupation is needed. The signal and background may each be continuum modes, with only the bank finite in each experiment.

### Reduction

As in [752](../phase-752-sea-loss-order/FINAL-MEMO.md), restrict the background to the finite span of the row projections, add vacuum and complete to a full unitary with equal endpoint moduli on every output. This completion uses only signal blindness. Grant equal q and simulate smaller transmissions afterward. The count effects preserve total number. Since the signal has exactly one particle, dephasing background number sectors leaves every probability unchanged, including for a paired background. Reveal a pure-state decomposition in each sector independent of y. Thus work in a finite full output basis with arbitrary normalized n-particle background ψ and normalized endpoint signal vector u satisfying a(u)ψ=0. The two endpoint vectors share coordinate moduli. The physical endpoint state is a†(u)ψ. The reduction does not include active particle-hole mixing in the receiver.

### Count amplitudes

For an ordered subset S of m distinct outputs let A_S annihilate those modes in sequence, with A_empty=I. Define B_S=||A_S ψ||² and

    V_S = A_S a†(u)ψ − (−1)^m a†(u) A_S ψ
        = Σ_{i∈S} ε(S,i) u_i A_{S minus i} ψ,

where ε is the alternating deletion sign from moving creation through annihilators. All vectors in the sum are annihilated by a(u), since annihilators anticommute. Thus V_S is orthogonal to the creation term and that term has squared norm B_S. The exact probability of seeing S after thinning is

    p_u(S)=f_m (B_S+||V_S||²),   f_m=q^m(1−q)^(n+1−m),    0≤m≤n+1.

Indeed summing over ideal sets containing S gives the annihilation norm and exactly n+1−m other particles must be lost. Summing unweighted squared norms over sets of size m counts each ideal occupation string binomially. Subtracting the two particle sectors gives

    Σ_{|S|=m} ||V_S||² = choose(n+1,m)−choose(n,m)=choose(n,m−1),

with out-of-range binomials zero.

### Remove one index before applying CAR

Set D_S=Σ_{i∈S}|u_i|² B_{S minus i} and E_S=||V_S||²−D_S. The array M(S)=f_m(B_S+D_S) is common to the endpoints. It need not be normalized. For i in S put J=S minus i. The sum of all terms of V_S except the i term is ±a_i V_J: order the annihilations with i last and use the defining commutation identity. Reordering only changes the overall sign. Therefore E_S is the sum of the inner products of each i term with that remainder. Weighted Cauchy–Schwarz gives

    |E_S|²/D_S ≤ Σ_{i∈S} |⟨A_J ψ, a_i V_J⟩|²/B_J.

Zero denominators contribute zero, since the associated vectors vanish. Now hold J fixed and sum over all missing i. The sum of squared inner products is at most B_J ||V_J||²: it is the squared norm of the coefficient vector of a linear or conjugate-linear functional on one-particle space, and ||a(h)||≤||h|| by CAR. This step avoids a factor equal to the number of particles. Hence

    Σ_{|S|=m} |E_S|²/D_S ≤ choose(n,m−2).

Rationalizing square roots and bounding their squared sum denominator below by M yields

    Σ_S (√p_u(S)−√M(S))² ≤ Σ_m f_m choose(n,m−2)
       = q²(1−q^n)/(1−q) ≤ q²/(1−q).

This includes n=0 with zero distance. Triangle inequality between endpoint square-root vectors and the affine Fisher comparison of QSL2 give the claimed quadratic term. The q term follows by commuting loss to the input and revealing signal survival as in BGB1. Forgetting the auxiliary records can only decrease Fisher information by conditional score contraction. Fresh trials with between-shot feedback obey the sum of the conditional bounds. Independent parameter-free noise and post-capture occupation dephasing cannot improve the bound.

## CARL2 · NO-GO · Background interactions alone cannot restore linear scaling

Even a q-dependent coherent background with unbounded accessible occupation cannot achieve order q at the disk center under these assumptions. For the class optimized over backgrounds and passive banks, [BGB2](../phase-751-background-budget/FINAL-MEMO.md) provides a continuum finite-aperture lower bound .44 q², proving matching order. There is no uniform lower bound for each background: vacuum is blind. No sharp constant, active paired receiver theorem, or universal bound for signal-background scattering is implied.

The exact check uses ψ=(3 c∧e₅+4 conjugate(c)∧e₆)/5 with c=(1,i,−1,−i)/2 on the first four coordinates. The two determinants differ in both occupied orbitals, so the one-body spectrum on their span is 9/25 twice and 16/25 twice, by vanishing single-body cross terms. A pure Slater has projection covariance. A pure state admits no nontrivial convex decomposition into distinct densities by positivity on its orthogonal complement. This test genuinely lies outside the previous convex class. It checks the weighted bound and binomial identities at three transmissions, independently of the general proof.

Next break independence by letting the injected particle scatter coherently before counting. Require individual blindness after scattering and price the number of particles whose occupations can change. An interacting background prepared independently is a different resource from an interaction that encodes the unknown phase.
