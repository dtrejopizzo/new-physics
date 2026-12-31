# CLOSED · The classical junction without opposite pairs

## Record check

[961-2](../phase-961-paired-cone-frontier/FINAL-MEMO.md) used pairs for both branches. Here only a first moment is assumed. [958](../phase-958-cyclic-cubic-frontier/) supplies the sandwiched metric and [960](../phase-960-clipping-certificate/) the negative-part method. [Design](DESIGN.md), [sources](bibliography/). Priority open.

## ZTC1 · PROVED · Statement

Keep the finite spin game and worst root fidelity R of 956. Write the oriented axes n_j=c e+s v_j with unit v_j perpendicular to the unit e, positive c,s, c²+s²=1 and s/c≤1/3. Weights w_j are positive and sum to one. Assume only Σ w_j v_j=0. Then

    R(t)=[(1+t/c)^(3/2)+(1−t/c)^(3/2)]/4     for 0≤t≤c,
    R(t)≥1/√2 + 3(t−c)/(2√2 c)                for c≤t≤1.

The first formula is exact through the best early classical bias c. The right lower slope at the join is at least twice the left derivative 3√2/(8c). This does not assert a right derivative exists. The high branch of 961 remains an upper bound by the same Bell construction. The angular cutoff is sufficient, not certified optimal.

## ZTC2 · PROVED · Transverse control in the sandwiched norm

Use the reference density d=I/2 tensor h and metric k of CCF2. Write the optimal score as

    S=c Z tensor C+s (X tensor D+Y tensor E),
    C=Σ w_j U_j,  (D,E)=Σ w_j v_j U_j,

with Z along e and optimal sign symmetries U_j. Put δ=1−k(C,C). By centering U_j at C and applying the triangle inequality and weighted Cauchy–Schwarz in the direct sum of two k spaces,

    k(D,D)+k(E,E) ≤ Σ w_j k(U_j−C,U_j−C) ≤ δ.

Let Y₀=aI+bS with a,b≥0. Write l=bc and choose (a',l')=(a,l) if a≥l and ((a+l)/2,(a+l)/2) otherwise. The longitudinal affine function a'+l' x dominates a+l x on [−1,1], agrees at 1 and has value (a−l)_+ at −1. In particular a'≥l'≥l/2. Define the L₃ elements

    A=d^(1/6)(a'I+l' Z tensor C)d^(1/6),
    B=d^(1/6) bs(X tensor D+Y tensor E)d^(1/6),    T=d^(1/3).

Then 0≤A≤(a'+l')T and −bsT≤B≤bsT by convexity of the operator unit ball applied to the transverse score. Conjugating by Z fixes A and negates B. Thus odd words in B have zero trace. By Hölder duality the positive-part L₃ norm is order monotone: it is the supremum of the pairing with positive L_(3/2) elements of norm at most one, with equality by normalized squared positive part when nonzero. Consequently

    Tr[(d^(1/6) Y₀ d^(1/6))_+³]
       ≤ Tr(A+B)³ + Tr[(A+B)_-³]
       ≤ Tr A³ + 3(a'+l') Tr(T B²) + Tr B_-³.

Here A+B≥B. Pair −B≤bsT with B_-² to bound the last term by bs Tr(T B_-²)=bs Tr(T B²)/2 using Z symmetry. Direct expansion gives

    Tr(T B²)=(bs)² [k(D,D)+k(E,E)],
    Tr A³=a'³+3a'l'²(1−δ).

The transverse cost is absorbed by 3a'l'²δ because, when b>0,

    [3(a'+l')+bs/2] (bs)²/(3a'l'²)
       ≤ 2(bs/l')²+(bs/l')³/6 ≤ 8/9+4/81 < 1.

The case b=0 is immediate. This proves a sharp support bound of [(a+bc)³+(a−bc)_+³]/2 for the positive cubic, with equality on a tracial visible qubit with identical guesses along Z. It also covers a=0.

## ZTC3 · PROVED · Operational comparison

Apply the 960 positive-part Young bound from the common channel of 953. For t≤c choose a±bc=√((1±t/c)/4). The tangent matches the displayed low formula. For t≥c take a=0 and b=1/(√2 c), giving the stated line. The 961 Bell mixture below c and the two-phase mixture above c have the same signed norms at every azimuth. Thus their hidden permutations supply the same upper curves without pairing. At the join the squared value is exactly 1/2.

For any classical record and any conditional trusted Bloch vector the weighted mean absolute projection is bounded by its root mean square. By centering, the frame is c² eeᵀ+s² Σ w_j v_j v_jᵀ with largest eigenvalue c². A fair sign along e attains c. For instance use three equally weighted azimuths spaced by 120 degrees and c=12/13, s=5/13. No two are opposite. The exact junction is at 25/26 success. This is a prediction threshold, not an apparatus efficiency.

## ZTC4 · NO-GO · Uncentered drift

For nonzero transverse mean m the common all-positive guess direction along the normalized mean axis attains classical bias at least √(c²+s²||m||²)>c by correlating the trusted qubit with a fair sign. Also ARC1 with identical Gram vectors gives V≥c²+s²||m||². The squared low formula has quadratic coefficient 3/(16c²), whereas ARC2 gives 3/(16V), strictly smaller. Hence centering is necessary for this entire low curve at the stated c, as well as for the classical junction. It is not necessary for every possible recovery law.

Next decide whether a sharper transverse comparison matches the upper branch above c. The present line does not establish that equality. All global gates remain open.
