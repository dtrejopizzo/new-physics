# CLOSED · An explicit antipodal design and a certified interval
## Record check
[Screen](bibliography/). Reopen [1596 B–C](../phase-1596-skew-cycle/FINAL-MEMO.md) with the same exogenous pair model and no setting errors. The zero cosine and conservative interval are post-design. Priority OPEN.

## ES1597A · PROVED · Controls
In the real three-space use the unit vertices (1/2,1/√2,1/2), (1/2,1/√2,−1/2), (1,0,0). On each oriented edge i=0,1,2 take the normalized sum and difference frame of 1596 A and rotate it through

    −πi/3 ± arccos(C)/2,    |C|≤10⁻⁶.

Complete each frame to SO(6) and lift as in 1581 A. At C=0 the two disk responses are opposite on each edge. The signed extension uses S=√(1−C²)>0. The polynomial relation of 1596 B only divides by S, not C; it applies also at zero and negative C despite the positive-C hypothesis for the factor classification. In particular at zero the half sums M_i are the pilots P_i−I/3 and the half differences N_i satisfy Σ N_i=4Σ Y_i(z) P_i by substituting k(0). These six fixed settings suffice at relative drift cap π/4, as proved below. The interval concerns one common, known design parameter, not independent setting errors.

## ES1597B · PROVED · Locating the axis
Suppose a symmetrized Gram collision occurs at distinct disk points. Write η=|C|, u their normalized difference. The common killed residual divided by their distance is

    X=−N diag(Y_i(u)) Nᵀ + E,   ||E||op≤6η,

where N has columns the unit edge normals in the vertex span, chosen as normalized dual vectors of the opposite vertices. This follows from the corrected determinant term in 1596 B and ||D_i||op=1. The normal Gram has diagonal one and off-diagonal −1/3 by inversion of the vertex Gram. Thus the smallest singular value of N is 1/√3. The leading term has norm at least max |Y_i|/3 ≥1/(3√2), so X is nonzero. By 1594 A it has rank two in this three-space and every contributing rotation preserves its support and rotates it by ±π/4.

Take a unit null vector e in that three-space. The inequality ||diag(Y_i)Nᵀe||≤6√3 η implies min |Y_i|≤18η. Cyclically relabel so |Y₀|≤18η. The other two absolute values exceed .8 by the trine angles. Therefore the two remaining normal inner products have combined Euclidean norm ≤6√3 η/.8. Their Gram has smallest eigenvalue 2/3, so the sine of the angle to the remaining axis a₂ is ≤16η. Orient e toward a₂ and transport the coordinate basis by a minimal rotation carrying a₂ to e. Its distance from identity in operator norm is at most 18η by the half-angle formula.

## ES1597C · PROVED · Explicit comparison of normalized rows
Use the four contrast rows A,T,U,V of 1596 C at the common comparison scale R=max(||z||,||w||)>0. Write (x,y),(x',y') for normalized points, d for their distance, l=|λ−λ'| for the difference of nuisance ratios in [0,1/3]. Thus |y−y'|≤18ηd and |x−x'|≥.999d. In each model divide the Gram by K+L. The form on row vectors (p,2h,√2j) has weights (1−λ,λ,λ). Use a common transported basis from B. The limiting entries at zero cosine and axis a₂ needed here are

    AA=4/9,   AT=−a(λ)x,   AV=b(λ)y,
    UU=(4/9+4λ/3)y²+(8λ/3)x²,
    a(λ)=2/3−10λ/9,   b(λ)=2(1+λ)/3.

For clarity the following bounds control differences, so they cover arbitrarily close points. All row norms and first directional derivatives in the normalized disk variables are ≤3, both actual and limiting. Indeed projection onto the three weighted coordinates is a Frobenius contraction before applying the diagonal weights. The pilot difference A at zero has norm ≤2 (difference of a projector and an average of projectors, on three dimensions), with perturbation and derivative ≤4√2 η from the cosine terms. Each scaled N_i has norm and derivative ≤2√2 and its factor S changes by at most η. Conjugating to the transported basis costs at most 2·18η·3. Thus each row and its disk derivative differs from the limit by at most 130η; for the derivative of A the sharper 6η holds. Here R and the basis are held fixed for both evaluations.

Each actual entry differs from its limiting expression by an error of magnitude ≤780η, disk derivative ≤1560η and λ derivative ≤780η by the product rule. For AA the disk derivative is ≤36η. If the original Grams coincide, the divided Grams differ by a common factor τ. Comparing AA gives

    |τ−1| ≤ (36d+780l)η/(4/9−780η) ≤1800η(d+l).

Each divided entry has magnitude ≤9. Hence each of the displayed limiting expressions at the two triples differs by at most (1560+9·1800)η(d+l) ≤ .02(d+l). This estimate does not assume that the two nuisance ratios agree.

## ES1597D · PROVED · Excluding every secant
From AT and a≥8/27 we have

    .999(8/27)d ≤ (10/9)l+.02(d+l),

so d≤5l and l>0. From AV, using b≤1, both |y| and |y'| are bounded by (3/2)(.12+90η)<.181. One normalized point has unit norm, hence its absolute x exceeds .98. The AT mismatch is at most .12l≤.04, so the two x coordinates have the same sign and both have magnitude at least .37, since ((8/27)·.98−.04)/(2/3)>.37.

Order λ' > λ. If |x'|≤|x| then the AT mismatch is at least (10/9)·.37l, impossible. Thus |x'|>|x|. The increase in UU is at least

    (8/3)·.37² l − 2·18ηd > .12l

because the y² coefficient is increasing and at most one. This is the last contradiction. The compact separation argument of 1591 A gives uniform consistency. Combined with 1592 B this supplies an explicit minimum design. In particular the exactly opposite responses are allowed; the regular-cycle determinant test need not apply there. This does not certify any drift larger than π/4 or a small finite-sample risk.

## ES1597E · NUMERICAL · Checks
[Certificate](checks/local.py) checks the rational margins and zero-cosine moment equations. [Output](experiments/local.txt). Next determine a finite risk modulus or an obstruction above π/4. All gates OPEN.
