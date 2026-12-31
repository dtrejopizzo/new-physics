# A common sign obstruction for every finite number of directions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MT1866A–B](../phase-1866-many-threshold/LAW.md), [BE1865E](../phase-1865-binary-envelope/LAW.md), [FB1857A–B](../phase-1857-fixed-budget/BUDGET.md).

## CS1867A · PROVED · Positive products without a trace pairing
Use the faithful normal star, unrestricted quadratic reports and notation of MT1866A. For d=n+1≥2 fix M>0, T>M and 0<L<nM/d. Put m=M−L, r=√(L/(nm)), s=1+nr, H=ms²−M, k=T/(T+H), z=ks. Assume equality C=kH. Take the projective classifier e_j supplied by MT1866A and B_j=rI+(1−r)e_j. In the measurable algebra of the Haagerup core, with closed sums and products, write P and Q_j for the faithful common and bottom densities, A_j for the bottom score, ω_j=A_j A_j*=B_j Y B_j. Set

    D_j=z B_j⁻¹−I,   R_j=D_j ω_j,   R=Σ R_j.

By graph stationarity and the relative Tomita identities of BE1865E,

    (1−k) P A_j = D_j A_j Q_j.

Consequently

    W_j=P R_j*=(D_j A_j Q_j^(1/2))(D_j A_j Q_j^(1/2))*/(1−k) ≥ 0.

Thus W=Σ W_j=P R≥0 since R is Hermitian by the expansion in MT1866B. These products have grade two. We never take their Haagerup trace. No commutation of P with individual score densities is presumed.

## CS1867B · PROVED · The compressed sign
For e=e_j the same product has the expression

    e W_j e = (z−1) e P B_j Y e.

By MT1866B, gY=R+(1−r)²Σ_i e_i Y e_i where g=zs−(1+nr²)+(1−r)²>0. Substituting into the term r e P Y e gives

    e P B_j Y e = (r/g) e W e + b (e P e)(e Y e),
    b=1−r+r(1−r)²/g>0.

Suppose z<1. The left side is negative semidefinite, hence Hermitian. Thus the last product is Hermitian and negative semidefinite. This is impossible unless it vanishes. Indeed for positive measurable X,Z with XZ Hermitian, XZ=ZX in the measurable algebra. Multiplication by (I+X)⁻¹ on both sides shows that this bounded resolvent commutes algebraically with Z, hence also with (I+Z)⁻¹ by the same argument. The commuting bounded resolvents give strong commutation by spectral calculus. Their joint calculus makes XZ positive. Here X=e P e has support e by faithfulness (its kernel is that of P^(1/2)e), so XZ=0 forces Z=e Y e=0. This holds for every j, contradicting Y≠0 by positivity and Σ e_j=I.

## CS1867C · PROVED · Attainment classification
At z=1 the same compression gives e_j W_j e_j=0, hence e_j W_j=0. Alternatively the graph identity directly gives e_j P A_j=0. The common left support f of A_j from MT1866B then gives P f=0 by BE1865E, again impossible. Since z≤1 iff T≤m[2+(n−1)r], and scalar models attain above this threshold by FB1857B, equality with the harmonic upper bound is possible exactly above threshold. At maximal error the threshold equals M and scalar attainment applies throughout T>M. At zero error the loss vanishes.

This proof also recovers strict binary nonattainment without the spectral comparison in BE1865C. It rules out equality for each model. It does not give a positive uniform separation. For d≥3 below threshold, whether the bound is the supremum remains OPEN. The binary approximants already preclude a dimension-independent strict separation covering d=2.
