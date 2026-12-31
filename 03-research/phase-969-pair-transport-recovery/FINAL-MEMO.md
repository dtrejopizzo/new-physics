# CLOSED · A transport bound for arbitrary spin memories

## Record check

[968-2](../phase-968-cyclic-asymmetric-memory/FINAL-MEMO.md) used distinguished Bell outcomes. Here only the pair theorem of [961](../phase-961-paired-cone-frontier/) and the query-independent channel of [953](../phase-953-general-modular-recovery/) enter the lower bound. [Design](DESIGN.md), [sources](bibliography/). No compression, reflection or spectral ansatz for the signal. Priority open.

## PTR1 · PROVED · A direct certificate to perfect prediction

Use the fixed faithful memory model with tracial trusted spin and arbitrary unital accessible memory inclusion. Write g_i for the optimal prediction biases along n_i, t=Σ w_i g_i and f for the root fidelity of the same 953 recovery for this member. Use finitely many positive weights summing to one. Suppose

    d_ij=(1−n_i·n_j)/2 ≤ 1/3.

This includes the narrow cones below. Define Π(w) as the nonnegative matrices with both marginals w, and D=max_{π in Π(w)} Σ π_ij d_ij. For D>0 and t≥√(1−D),

    f ≥ h((1−t²)/D),     h(z)=(1−q)^(3/2)+q^(3/2),
    q=(1−√(1−z))/2,      0≤z≤1.

In particular the lower bound reaches one for perfect prediction. No information about the physical dimension enters.

Proof. Any two different directions form a symmetric pair around their bisector with squared sine d_ij. For z in [0,1] and f≤h(z) the exact pair bound gives

    (g_i+g_j)/2 ≤ √(1−z d_ij).

Indeed the high branch is increasing, starts at root 1/√2 and has this inverse. Lower pair scores already satisfy the inequality. Identical directions need only g_i≤1. Averaging under a maximizing coupling and using concavity of the square root gives t≤√(1−zD). If f<1/√2 the pair inequalities are strict for d_ij>0 at z=1, excluding even the threshold. Otherwise take z=h^(-1)(f) and use monotonic decrease of h. The argument holds separately for every member with the same recovery map, so it passes to common worst guarantees.

## PTR2 · PROVED · Exact optimization of the equal-weight pair tests

Before Jensen the exact ceiling on t under the displayed pair constraints alone is

    C(z)=min_{π in Π(w)} Σ π_ij √(1−z d_ij).

Finite linear programming duality gives potentials a_i,b_j maximizing Σ w_i(a_i+b_i) with a_i+b_j at most the indicated cost. Symmetry allows averaging the potentials to g_i=(a_i+b_i)/2. The diagonal constraints give g_i≤1. Any negative entry can be raised to zero without violating a constraint since all costs are at least √(2/3)>1/2. Thus the dual is exactly the relaxed score problem. This is a statement about scalar inequalities, not simultaneous attainability on one state. C is continuous by compactness, and strictly decreasing when D>0 because an optimizer at positive z must put positive mass off zero distances. At zero choose any positive-distance coupling. Hence for t≥C(1) the improved certificate is h(C^(-1)(t)). Direct pair tests also exclude f<1/√2 at t=C(1): an optimal coupling there has positive-distance mass.

## PTR3 · PROVED · Universal centered-cone coefficient

Write n_i=c e+s v_i, with c²+s²=1, 0<s²≤1/3 and transverse unit vectors of mean zero. Combine identical directions. Then

    3s²/4 ≤ D ≤ s².

The upper endpoint occurs exactly when the weights match at every antipode. For the lower endpoint put M=Σ w_i v_i v_iᵀ in the transverse plane. The coupling π_ij=w_i w_j(1−v_i·v_j) has the required marginals by centering. Its mean distance is s²(1+Tr M²)/2 by expansion, at least 3s²/4 since M has trace one.

Equality requires M=I/2 and optimality of this coupling. It is strictly positive off the diagonal. With four distinct points a,b,c,d on the circle, two-sided rectangle variations among off-diagonal entries require (a−b)·(c−d)=0 and the analogous identities for every permutation. In particular d is the orthocenter of triangle abc since d−a is perpendicular to b−c and likewise for the other vertices. Thus d=a+b+c by the unit norms and uniqueness of the orthocenter. Exchanging c,d forces c=d, impossible. With at most three points, centering and isotropy make the columns √w_i (1,√2 v_i) an orthonormal basis in dimension three since their outer products sum to identity. This forces equal weights and mutual dot products −1/2. Conversely this trine has every nonzero distance equal to 3s²/4 and a zero-diagonal coupling, proving equality.

Consequently every centered list has a certified high branch from bias √(1−3s²/4) through one. Its upper comparison from the common Bell family is h((1−t²)/s²) at t≥c. These are bounds on the worst frontier, not on every state's maximum fidelity from above. For antipodally balanced lists they coincide. For the 24/25,7/25 trine the lower certificate starts at success (1+√2353/50)/2, above the classical junction 49/50.

## PTR4 · NO-GO · Pairwise data alone leave a strict gap

For an equal trine write d=3s²/4. The relaxed optimum has constant g_i=√(1−zd), with C(z)=√(1−zd). Even adding all weighted two-question worst-frontier inequalities on these three directions cannot lower this ceiling at root budget h(z). For any chosen pair separately take its bisector as Z and the two-phase mixture of PCF4 with proportions 1−q,q. Both signs attain exactly this bias and the hidden permutations give worst optimal root at most h(z), independently of their relative weights. Irrational proportions follow by approximation from higher bias. These pair-specific constructions need not agree as a three-question family.

For 0<z<1 and this t the proposed cone value h((1−t²)/s²)=h(3z/4) is strictly greater than h(z). Thus even exact pairwise frontier constraints on the original list alone cannot establish that proposal. This does not exhibit a physical frontier violation. It identifies a missing simultaneous constraint. Next use a genuinely three-question witness, testing compatibility of near-extremal pair representations. All program gates remain open.
