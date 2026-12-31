# Exterior replacements and a remote trace budget

## Record check
[Design](DESIGN.md), [screen](bibliography/), [L](EQUALITY.md), [M](WEDGE.md), [O](INTERFERENCE.md), [AX](SPECTRAL-DONORS.md), [FV](SPECTRAL-SPREAD.md). M keeps the projected pair. O combines derivative orders on a paired plane. Here the replacements have no component at the donor, and the single-exterior rows use the Hermitian price. Numerical cutoffs chosen after inspecting the trace envelope. [Rational replay](checks/exterior_wedge.py), [output](experiments/exterior_wedge.txt). Priority OPEN.

## AP1827FW · PROVED · A trace envelope from four representatives

At the disk center, η=4/5, take the retained projection K and missed projection R=I−K. On a selected copy let P be the diagonal block of K and δ=Tr P<1. For either unit score direction this site may be assigned the following cost in an additive upper bound on information divided by η²:

    W₀(δ)=1/(1+2h/α+h²/ν),   h=4/δ−2,   α=43/25,   ν=(71/25)²,

with zero at δ=0. Use this on any subset of eligible sites, and the coupled first-order BM1826K majorant elsewhere. No independent decoding assumption is made.

### Exterior replacement

For local unit vector e put f=e−R(I−P)⁻¹e with the inverse applied locally before embedding. Then f is exterior to the site and Kf=Ke. Its Gram operator as e varies is

    G=(I−P)⁻¹−I.

This follows by expanding and using R²=R. On each of the two input branch planes choose an orthonormal basis diagonalizing the compression of G, absorbing wedge phases into the oriented tangent. Write a,b for the two squared exterior lengths on the branch differentiated in a given orientation. The exterior vectors are orthogonal.

Use M's oriented tangent on the opposite intact input. Independently replace either of the two derivative vectors by its exterior representative. These four rows agree on retained even tests by graded commutation with missed annihilation and alternation of derivatives. Their squared prices in M's oriented units are at most

    1, αa, αb, νab.

The unmodified term is a local intact swap entry. Each one-exterior row leaves a single in the wrong branch, with no local right action. Its Hermitian price is α by the signed transfer computation of O. The row with two exterior indices uses M's raw table and squared wedge length ab. The replay enumerates all 90 candidate rows on one donor and two spectators, checking the single-exterior reciprocal denominators and the raw double bound.

The one-exterior entries cannot meet their reverses in this list or another site's first-order list. At the donor their occupation difference removes two orbitals and adds a third. A reverse transfer from another donor changes just one bit here. The local derivative left in the pair and the input branch distinguish the entries within this donor. The double-exterior rows are kept raw on complex columns with real inner product. They have unique negative charge −2 at their donor, disjoint from local and single-transfer terms even after the latter's Hermitian projection. Opposite input pairs distinguish the two raw orientations. These charge arguments also separate them from BM1826K's ordinary transfers. Local terms are centered. Thus the costs can be added before minimizing.

For each orientation take coefficients proportional to the reciprocals of the four costs, summing to one. The resulting bound is 1/L with

    L=1+(1/a+1/b)/α+1/(νab).

Combine the two oriented real functionals with weights summing to two, since each alone represents half the tangent. The local unprojected entries are distinct ordered entries, even for the two opposite orientations. In units η² the bound is half the sum of squared weights divided by the respective L values. Minimizing gives 2/(L₁+L₂). If any exterior length vanishes its branch has a wholly missed orbital and the corresponding zero row already represents the tangent after doubling. This handles all singular branch compressions.

### Sharp reduction of this price to a trace

Write D₁,D₂ for the positive square roots of the two branch determinants ab. We claim

    D₁+D₂ ≤ δ/(2−δ).

Let V=√G, with singular values s₁≥s₂≥s₃≥s₄.

For each branch the trace of the compression of G is at least twice its determinant root. This loses control if one eigenvalue is large. To avoid that loss use an orthogonal splitting of the domain **inside each branch**. Let v be a top right singular vector of V. In each branch select a unit vector perpendicular to v, then its orthogonal partner. Write b₁,b₂ for the selected vectors and a₁,a₂ for their partners. For every τ>0, the area inequality and weighted arithmetic-geometric mean give

    2(D₁+D₂) ≤ τ Σ ||Va_i||² + τ⁻¹ Σ ||Vb_i||².

The a-plane contains v and the b-plane is orthogonal to it. Put g_i=s_i² and S=Σ g_i. When g₁≥S/2, minimizing in τ gives D₁+D₂≤√(g₁(S−g₁)), since the a-sum is at least g₁. Otherwise use D₁+D₂≤S/2.

Let p_i=g_i/(1+g_i) be the eigenvalues of P. If p₁≤δ/2 then S≤δ/(1−δ/2), proving the claim. Otherwise Σ_{i>1}g_i≤(δ−p₁)/(1−δ+p₁)<g₁. Hence the squared bound is at most

    p₁(δ−p₁)/[1−δ+p₁(δ−p₁)] ≤ δ²/(2−δ)²

by δ<1. This proves the claim without a commutation assumption.

Since 1/a+1/b≥2/D on each branch, convexity of both reciprocal powers gives (L₁+L₂)/2≥1+2h/α+h²/ν. Equality in the trace reduction occurs for P equal to δ/2 times the projection on two balanced plus modes, one per paired orbital index. Both branch compressions of G are then scalar with eigenvalue 1/h. Such a contraction is a diagonal block of a projection by pairing each eigenvector with an external orbital in a rank-one projection. This establishes sharpness of the reduction of the assigned prices only. It does not prove that the SLD information reaches them.

## AP1827FX · PROVED · Two consequences

### Funding the active excess

Extend FV by allowing a separate remote class with δ≤.55 per site. Replace the central aggregate condition by

    Σ_central (s−u) ≤ Σ_remote δ.

The same J≤1/2+A/9−b/2000 holds. Indeed W₀(δ)/δ is increasing through one since the derivative of its reciprocal is 1−4/α+4/ν−16/(νδ²)<0. At .55 the ratio is below .172. The local FU allocation H is at least δ/4 and the mixing charge B≤δ. Thus .068δ for central excess and B/2000 still fit after the FW cost. All other FV terms are unchanged, including arbitrary branch overlap.

### Directional neighborhood

For N divisible by three fix any independent equality plane from L, with 2N/3 balanced triples and N/3 omitted copies. For every retained signal projection at operator-norm distance at most .36 from that plane and every unit direction,

    I/η² ≤ 5N/9 − .004 Σ_remote δ.

Here remote denotes the originally omitted sites. This improves the sufficient radius .20 of M. The radius is not asserted optimal.

Indeed the missed active spectrum has x≥1−.13 and y,z,w≤.13 by testing the initial missed line and its orthogonal complement, since .36²≤.13. The remote trace is at most .52, with FW ratio below .166. On active sites use [BE](BLIND-PLANE.md) with the loss at least D/(2+D), D the sum of q/(1.72+.78q) over missed eigenvalues q. For t≤1 concavity gives D≥t/(1.72+.78t). Thus the loss is at least t/(3.44+2.56t), whose secant slope to t=1 is at most 3.44/[6(3.44+2.56·.87)]<.17.

At t=1+s≥1 move trailing mass to the largest entry until it reaches one. This only decreases D. Hence D≥.4+s/(1.72+.78·.13). The corresponding loss above 1/6 per unit s is at least (5/6)/[2.4(1.72+.78·.13)+.39]>.17. Together the active loss is at least 1/6+.17(t−1). Sum using Σ_active(t−1)=Σ_remote δ from rank. The sign is strict for positive remote mass. At zero remote mass L gives the previous equality characterization. The comparison concerns directional information and does not guarantee simultaneous attainment.

## AP1827FY · PROVED · General branch replacement law

### Record check
[Design](DESIGN.md), [screen](bibliography/), [O–Q](INTERFERENCE.md), [M](WEDGE.md), [AX](SPECTRAL-DONORS.md), FW. Combine single and double replacements in different metrics. This comparison uses only donors of this construction across the bank. The [replay](checks/branch_volume.py) checks row prices, the paired reduction, and the scalar support line in [exact arithmetic](experiments/branch_volume.txt). Priority OPEN.

### Statement

Use FW's experiment on arbitrary sites, including singular Q=R_local. For each of the two branch planes E (also denoting its orthogonal projection), in annihilation coefficient coordinates set

    α=43/25,   β=71/25,   w_p(q)=q/[p+(5−p)q],
    f(s)=s/(1−5s),   T_p(E)=f(E w_p(Q) E | E).

Define the dimensionless number

    L(E)=1+Tr T_α(E)+det T_β(E).

For every unit direction the normalized SLD information is bounded by the mean over sites of

    2/[L(E₁)+L(E₂)].

At a pole the cost is zero. All terms are invariant under independent branch basis changes. This improves AX's assigned price strictly whenever its denominator is finite and at least one determinant is positive. It does not assert an exact physical optimum.

### Replacement metric

For a derivative vector e in E, replace it by e−m where m is missed and its projection on E equals e. The replacement lies in the opposite branch plus exterior orbitals. Give the two parts squared weights 5 and p respectively. Let S be the map from missed vectors to their E projection. Their replacement cost is the quadratic form

    H=5 P_opposite + p P_exterior

compressed to the missed space, since the E component cancels. If H has a kernel, a nonzero missed orbital lies within E. Choosing it as one derivative annihilates the oriented tangent on retained tests and suffices by itself. Otherwise the inverse of the minimum cost form on ran S is S H⁻¹ S*, extended by zero outside ran S. This follows by applying the minimum norm preimage formula to S H⁻¹ᐟ². The minimizing replacements depend linearly on e.

For completeness put H₀=H+5S*S. If C maps missed vectors to their four local components then CC*=Q and H₀=pI+(5−p)C*C. Hence S H₀⁻¹ S*=E w_p(Q) E on E. The inverse update for H₀−5S*S gives S H⁻¹ S*=T_p(E). The only possible pole requires a missed vector in E, since w_p≤1/5 with equality only at one. Both metrics have the same feasible range.

### Joint use of the derivatives

For the oriented input in the opposite branch use an orthonormal derivative basis e₁,e₂ in E diagonalizing T_α, with the wedge phase absorbed into the tangent. The unchanged pair has raw unit cost. Replacing only e_i by its minimizing vector at p=α costs at most the reciprocal of eigenvalue i. Indeed the local mixed wedge costs five by M and a wrong-branch single transfer costs α after Hermitian projection as in FW. Omit zero-eigenvalue choices.

For the double replacement use the two minimizing images at p=β of the **same** basis, provided both directions are feasible. No simultaneous diagonalization is needed. The Gram is T_β⁻¹ in that basis. Its determinant is the squared exterior area in the replacement metric. This pays 25 for two opposite-branch local indices, 5β for one local and one exterior index, and β² for two exterior indices. These are exactly the required upper prices from M, including the joint diagonal orientation overlap of 8 added to 17. Thus the double row costs at most 1/det T_β. If the common range has dimension below two the row is absent.

The cost sum holds on the full complex columns with real inner product. The unchanged and local mixed entries keep two or one derivative indices in E respectively, while the double row keeps none. The raw local rows are disjoint except for M's priced diagonal overlap. The projected single-exterior rows have three changed donor bits. They cannot coincide up to reversal with an ordinary single-bit transfer, or with a different projected single row because the opposite input pair and remaining E orbital are specified by those bits. The double replacements with one exterior index are kept raw: their negative charge site and opposite-branch local derivative index determine the donor and orientation. Reversed ordinary transfers are then distinct ordered entries. Two exterior indices have donor charge −2. All local terms are centered. This accounts for cross terms before the scalar optimization.

Within each orientation weight the identical tangent representatives in proportion to their reciprocal prices, giving cost at most 1/L(E). The two real orientations combine as in FW with total weight two, yielding the stated expression. In particular, for O's two matched plus eigenvalues x,y, the eigenvalues of T_p in either branch are q/[5q+2p(1−q)] for q=x,y. The determinant exactly recovers O's third reciprocal, including its failure family Q. The determinant is a gain in the certificate, not evidence for a physical gain.

## AP1827FZ · PROVED · A bank-wide spectral condition

Use FY at half budget and let m denote the mean of w_α over all 4N eigenvalues of the local missed compressions. Then

    m ≥ 1377925/10539594  implies  J ≤ 1561804226198707/2822662345528132 < .554 < 5/9.

The same conclusion holds per normalized direction. In particular every spectrum in [.17,.83] suffices. The mean condition does not require this window site by site.

### Proof

Write c=α/β. Since H_β≤H_α/c, inverse order gives T_β≥c T_α and therefore det T_β≥c² det T_α, also for singular feasible ranges by continuity. For eigenvalues s,t of the α compression before applying f, the resulting lower price is

    1+f(s)+f(t)+c² f(s)f(t).

With r=1−5s and v=1−5t its variable terms are (1/5−c²/25)(1/r+1/v)+c²/(25rv). At fixed sum these are minimized at equality. The equal-coordinate value is convex in their mean by convexity of the reciprocal and reciprocal square. Average over the two branches at each site, obtaining a local upper bound g(z)=z²/H(z), where z is one minus five times the local mean of w_α and

    H(z)=z²+(2/5)z(1−z)+(c²/25)(1−z)².

This includes z=0 by continuity. No global concavity of g is assumed. Put m₀=1377925/10539594 and r₀=1−5m₀. The tangent a+bz at r₀ has a,b>0. Exactly,

    (a+bz)H(z)−z² = (z−r₀)²[(3/5+c²/25)bz + aH(0)/r₀²].

The replay checks both signs and the cubic identity at four distinct rational points. Thus averaging the tangent bounds J by a+b(1−5m). Substitution at m₀ gives the fraction claimed. Concavity of w_α and mean eigenvalue 1/2 give the window claim by the endpoint chord.

### Controls and limits

The scalar comparison at 1/6 and 5/6 falls short. The .17 cutoff was chosen after this test. On the two-copy dilation of AX with endpoints .17 and .83 both the AX row bound and the [BB floor](JOINT-FLOOR.md) exceed 5/9, whereas FZ excludes a premium. The dilation is already covered by the older doubled-spectrum theorem. It separates these specific certificates only. For general spectra FY needs no matched pairs, and FZ gives a necessary restriction on the full bank. Neither addresses every intermediate compression.
