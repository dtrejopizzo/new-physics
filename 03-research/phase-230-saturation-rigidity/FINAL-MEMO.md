# CLOSED · Equality rigidity and a uniform joint price

## Record check

[229-1](../phase-229-joint-deficit/FINAL-MEMO.md) reopens at its formal scalar saturator. Keep the ideal ACP1 trial and all JDP1 notation. The first result tests the actual dual unitary. The uniform result separately couples inequalities from [EZE1](../phase-227-entangled-exclusion/FINAL-MEMO.md) and [CDP1](../phase-228-decoder-deficit/FINAL-MEMO.md). [Literature](bibliography/). Priority OPEN.

## SRG1 · PROVED · Exact isotropy is impossible at positive deficit

If δ>0 then λ>0. Indeed λ=0 forces M=δI by JDP1. Hence for every unit n the two product pairings at (n,n) and (−n,−n) average to one. Each is at most one so both attain one. For every pure state r of the late reference the qubit compression U(r)=〈r|U|r〉 must therefore have an off-diagonal entry of modulus one in some orthonormal basis: the doubled pairing with the traceless moment is bounded by the largest such entry by the nilpotent convex decomposition of JFD2 in [224](../phase-224-joint-flag-decoding/INTERIM.md). Transposing Bloch directions does not restrict the pure states. A contraction with such an entry has both diagonal entries zero by row and column norms. Therefore Tr_message U=0 by polarization.

Write U=Σ σ_i tensor B_i for the three Pauli matrices. Both unitarity identities imply B_i* B_j=B_j* B_i and B_i B_j*=B_j B_i* for every distinct pair, by comparing Pauli coefficients. The three B_i have common left and right singular bases with possibly signed diagonal entries. To see this, diagonalize a nonzero B_i by left and right unitaries to diag(x,y), x≥y≥0. For any other transformed matrix C, the off-diagonal equations are x C12=y conjugate(C21) and y C12=x conjugate(C21). If x>y both entries vanish. A possible free phase on a zero diagonal position can be fixed by the first nonzero entry there, after which the pair equations make all others real there. If x=y>0 the other matrices are Hermitian and commute, hence admit a common eigenbasis.

Thus U sends each reference basis vector r_j to a fixed output vector l_j with a unitary on the message, since its two diagonal blocks in these bases must be unitary. The compression at r_j has norm |〈r_j,l_j〉|. Equality requires l_j parallel to r_j. Now U is controlled in one reference basis, so U_n vanishes for both transverse directions. This contradicts M=δI. In particular neither the scalar price saturator of JDP3 nor any other λ=0 candidate with positive δ is physically admissible. This argument alone supplies no lower bound uniform as δ tends to zero.

## SRG2 · PROVED · A simultaneous sender constraint

We claim e≥0.087−0.2λ. It suffices to consider 0≤λ<0.435. Put A=1−λ. Every axis has c(n)≥Aδ by positivity and the trace of the JDP1 slack matrix. In the sender frame of JDP2 keep the same two receiver components a,d throughout. Set

    u=(1−|a|−|d|)/δ,   v=|d|/δ.

Then u+(1−g)v≤1 by 1−δ=fa+gd. The two axis choices of JDP2 can both be applied, regardless of g. Killing the last two imaginary variations gives Cauchy-Schwarz cost at most 2√ε √(1−a²). Killing the polar direction and the third imaginary variation gives the second bound below, retaining the actual signed-frame price uδ instead of replacing it by δ:

    A² ≤ 8e(u+v),      A ≤ √(8eu)+(1−g)u.

Indeed 1−a²≤2δ(u+v). The axes need not coincide. If λ≥0.434 the claimed lower bound is at most 0.0002. For g≤3/4 use u+v≤4 to get e≥A²/32. Otherwise the second inequality gives e≥(A−1/4)²/8. Both suffice.

For 0≤λ≤0.434 put y=√(8eu)/A. Necessarily u>0. If y≥1 then e≥A²/8>0.087−0.2λ by expanding the square. If y<1 then (1−g)u≥A(1−y), so v≤(1−u)u/[A(1−y)]. Substitution in the first inequality gives

    1 ≤ y² [1+(1−u)/(A(1−y))],
    u y² ≤ y²−A(1−y)²(1+y).

The right side is positive. Therefore the claimed price follows from positivity of

    A² y⁴ − 8(0.087−0.2λ)[y²−A(1−y)²(1+y)].

The [exact certificate](checks/rigidity.py) checks this polynomial on [0,0.434] times [0,1]. After rescaling the first interval to unit length it converts monomials of degree i to degree-n Bernstein coefficients binom(k,i)/binom(n,i) at index k (by the binomial factorial moment). Midpoint averaging on alternate coordinates restricts the Bernstein representation to half rectangles by binomial expansion. All coefficients are positive on each of 13 terminal rectangles, sufficient by the nonnegative partition of unity. Exploratory constants preceded certification. Initial subdivision attempts on [0,1] and [0,1/2] in λ hit the depth limit: at y=0 beyond 0.435 the multiplied polynomial need not be positive even though the price bound is vacuous. The separate analytic case above removes that artifact.

## SRG3 · PROVED · Uniform operational exclusion

Retain the unabridged variation bound of CDP1 in the receiver frame. It is at most min(2,4(δ−h)/(1−h)) when h<1. For z=h/δ this is at most (4−2z)δ: use the second bound for δ≤1/(2−z), and the first above it. At h=1 the trivial bound two suffices since δ≥1. Consequently

    1−λ ≤ z+√(8z−4z²).

The right side is concave on [0,1] and equals one at z*=1−2/√5 with derivative five. Its tangent gives z≥z*−λ/5>0.105−0.2λ. Together with SRG2,

    m(e+z)+kλ ≥ 0.192 m + (k−0.4 m)λ.

At b≥0.2219 the coefficient of λ is positive by direct substitution and monotonicity. Below this range use JDP3. The JDP1 excess bound now excludes any improvement through the unique root of 3k−p=0.192m. Here k=2b², p=1/4+k² and m=1/2−p. The left side minus right side increases strictly on [0,1/2] in k. The [rational receipt](experiments/rigidity.txt) locates the root in b strictly between 0.225990441854 and 0.225990441855. Bypass attains the optimal score throughout the exclusion range. This is a sufficient endpoint, not a proof of gain immediately above it.

## Next dependency · OPEN

SRG1 suggests seeking quantitative stability of common singular bases for nearly traceless message compressions. A useful estimate must remain informative at δ approaching zero. Neither experimental realization nor priority is inferred.
