# Spectral transport and signed triangle corrections

## Record check
[Design](DESIGN.md), [screen](bibliography/), [DE–DG](INCIDENCE.md), [DH](MATCHING-CYCLE.md), [DI](RECIPROCAL.md), [DJ](DISTRIBUTED.md), [FI](ALL-PARTNER-QUADRATIC.md). Reopen full-site routing via the off-diagonal projection equation. The first attempted larger savings failed the six-row certificate. Independently maximizing incoming and outgoing traffic failed the last angular sign check. The final endpoint argument uses their reciprocal relation. An attempted .694 cap was too small for this bound. [Exact replay](checks/complementary_routes.py), [output](experiments/complementary_routes.txt). Priority OPEN.

## AP1827FJ · PROVED · Weighted triangle identity

Use the phase's rank-2N missed projection R. On one connected component write Q for its block diagonal by site and H=R−Q. In local eigenbases index only the fractional eigenvalues x_a of Q, counted with multiplicity. Let f be their count, h the multiplicity of one, r the component rank and n the number of sites. Zero and unit eigenvalues have no exterior entries since row a of H has squared norm b_a=x_a(1−x_a). Define the real signed sum over ordered triples of distinct sites, summing all fractional indices on those sites,

    τ = (1/2) Σ Re(H_ab H_bc H_ca) / [x_a(1−x_b)].

Then r=h+f/2−τ. In particular this signed weighted sum is independent of the local eigenbases and is a half-integer. With M=Σ b_a, a component contributing positive excess over its rank allocation must satisfy

    τ < h+f/2−n−.27 M.

This follows from DE after the identity. Thus a triangle-free component with h=0 and at most two fractional modes per site on average cannot supply a premium, even on a dense graph with large edge ranks. A triangle-free complete bipartite graph need not obey the earlier small total edge-rank test. For instance a rank-n/2 projector on n even sites with diagonal 1/2 and cross block one half times a dense unitary has n²/4 edges already on one local mode per site.

### Proof
On different sites the projection equation gives

    (x_a+x_b−1)H_ab = −(H²)_ab.

Write the sum of x_a−1/2 as an unordered edge sum weighted by |H_ab|² using the row norms. The multiplier on that edge is

    (x_a−1/2)/b_a + (x_b−1/2)/b_b
    = (x_a+x_b−1) [1/(x_a(1−x_b))+1/(x_b(1−x_a))]/2.

Substitute the projection equation, take real parts and collect both orders. No division by x_a+x_b−1 is needed. This gives −τ. The replay checks both signs on a nonuniform three-site line projection and its complement. Neither sign alone is evidence of information gain.

### Complementary modes
If (H²)_ij=0 on every nonzero site edge, as happens without triangles, only complementary fractional eigenvalues can communicate. The normalized map from the x space to the 1−x space given by H/√(x(1−x)) is unitary. Indeed H² is block diagonal by site since the projection equation also kills its off-site blocks on nonedges, and within a site it equals Q−Q². Thus unequal complementary multiplicities agree. At 1/2 the map is an involution with zero trace. The edge condition is stronger than τ=0.

## AP1827FK · PROVED · Unequal routing without a local omission

At the disk center, efficiency 4/5, take n active sites with 4 dividing n and n/4 wholly discarded copies. On the active sites assume the edge condition above, and at each site the ordered missed spectrum

    1 > x_i ≥ 62/63,   4/9 ≤ y_i ≤ 5/9,   0 < z_i ≤ 1/63,   0.

Require that on each site edge the middle channel and the extreme channels are not both used. This is automatic for rank-one edges by disjoint local eigenspaces. No common branch alignment, regular graph degree, prescribed matching, permutation or translation invariance is required. In particular there is no exactly missed orbital on any active site.

Then the active directional mean normalized by η² is below .69414 and

    J < (4/5) .69414 = .555312 < 5/9.

This is a sufficient exclusion for arbitrary batch multiples and collective decoding. Both the threshold and the gap are properties of this certificate.

### Lifts
FJ gives active rank 3n/2, hence the padded half budget. Write u_i,v_i for leading and middle unit orbitals. The missed vectors R u_i/x_i and R v_i/y_i have local parts u_i,v_i. The first tail has squared norm (1−x_i)/x_i≤1/62 and lives outside all middle neighbors. The second tail has only v components. Write its coefficients as H'_{ij} with donor i. The squared row sum is Y_i=(1−y_i)/y_i and the squared column sum is 1/Y_i by complementarity and the normalized unitary. Since the y_i multiset is closed under complementation,

    4/5 ≤ Y_i ≤ 5/4,     mean Y_i = mean (Y_i+1/Y_i)/2 ∈ [1,41/40].

### Cost with unequal coefficients
Use DJ's fixed balanced solution and notation M,P,Q,L,S,R₂,E, α=43/25. The six-row correction at each ordered middle transfer is homogeneous in the two directions' coefficients. The first tails avoid the middle neighborhood, so the same orthogonality and factor-two error charge as in DJ apply. No correction combines a primary transfer with a middle transfer. Scale the certified saving and angular price together by 27/32, giving λ=.135 and A=(41/20)(27/32). This is valid by taking a convex combination with the uncorrected bound for the purpose of an upper estimate (the better certificate always suffices).

Put E₀=E−2αR₂ and O=E₀−αS. In BW notation the actual uncorrected secondary exterior price per unit mass is

    α S + 12α R₂ q_i² + s_i² O.

This follows directly from the real tilt 1+12q_i² and the ordinary terms proportional to s_i². Its change from row sum one is at most

    (Y_i−1)E₀ + 12α R₂ (Y_i−1)₊ q_i²
    + 4 O (1−Y_i)₊ (p_i²+q_i²+2l_i²)

by BW's determinant inequality. Here p_i,q_i,l_i are frame coordinates, distinct from the occupation probability. The DH savings on directed edges sum to a constant subtraction λS Y_i and angular costs A S(Y_i+1/Y_i) on p_i² and 4λ[(S+3R₂)Y_i+S/Y_i] on l_i². This uses the receiver tilt one, as in DJ. The signed angular coefficients therefore have respective upper bounds

    P + (41/20)AS + 4O/5,
    Q + 3αR₂ + 4O/5,
    L + max_Y {4λ[(S+3R₂)Y+S/Y]+8O(1−Y)₊}.

The last maximum is at one of the two endpoints by convexity. The original replay covers the first and third signs. The corrected second sign is certified in [FL](checks/shared_odds.py). Averaging the remaining constant gives at most M−λS+(E₀−λS)/40 < .69414. All estimates hold before using the rank normalization.

### Nonmatching example and boundary
Take four sites per side. On middle orbitals use the projection with diagonal blocks yI and (1−y)I and off-diagonal block √(y(1−y))U where y=4/9 and U is two copies of the normalized two-by-two Hadamard matrix. Pair the leading orbital at each site to the small orbital on the opposite side shifted by two positions modulo four, in both directions, using one missed vector with squared weights 62/63 and 1/63 per arrow. These eight vectors are orthogonal to one another and to the middle sector. Each site has two middle neighbors and one extreme neighbor, the latter carrying both arrows. The site graph is bipartite. The example has neither a middle matching nor unit squared row sums for the normalized middle lifts. The replay checks orthogonality of U, disjoint support and rank. The theorem leaves open edges carrying both types, triangle contributions, and unrestricted local spectra.

## AP1827FL · PROVED · Shared edges without spectral pairing

### Record check
[Design](DESIGN.md), [screen](bibliography/), FK above and [BW](FRAME.md). Priority OPEN. The raw balanced minimizer failed the angular sign test near 5/9. The imaginary shift, band threshold, slope and mesh were selected after exploration. A failed script assembly omitted initial definitions. The [final replay](checks/shared_odds.py) uses fractions throughout, including the tilt square. See [output](experiments/shared_odds.txt).

### Correction of 2026-12-30
The old BW text used 2k+k². Weighting (1±kq)² by 1/2±q gives 4k+k², hence 12 at k=2. BW's signed bound already used 12. DH's lower bound needs only mass at least one. DJ's old separate bound of three was false. The [joint estimate](DISTRIBUTED.md) absorbs the extra term using the ordinary cost. [DK](NEIGHBOR.md) now uses four on the real axis. FK's former Q+2αR₂+4O/5 test is superseded by Q+3αR₂+4O/5. FL checks these changes independently of the archived weaker tests. The conclusions survive.

### Statement
Keep FK's center, efficiency, padding and half budget. Allow arbitrary connections and local frames. Require only that the two largest missed eigenvalues satisfy

    x_i ≥ 300/301,   4/9 ≤ y_i ≤ 5/9.

Then the active normalized mean is strictly below

    .6943 − (67/200)(mean y − 1/2).

Thus mean y≥1/2 implies J<.55544<5/9. The two remaining eigenvalues need no separate bounds. Rank fixes mean(x+y+z+w)=3/2, so the mean hypothesis is equivalent to mean(z+w)≤mean(1−x). It does not follow from rank alone.

### Proof
Use the local BM1826K upper relaxation from BW without the DH correction. For the FK lifts the exterior inner product is zero since ⟨Ru,Rv⟩=⟨u,Rv⟩=0 and the local parts are orthogonal. After charging both directions by the local envelope, exterior prices sum squared norms over all recipients, so this aggregate orthogonality removes mixed terms even on shared edges. Equivalently use the diagonal local relaxation directly, dropping the remaining directions. The two exterior multipliers are (1−x)/x and (1−y)/y. Increasing either increases a fixed trial cost by a nonnegative squared price.

Partition the y interval into 128 closed cells of length 1/1152. At left endpoint a use X=1/300 and Y=(1−a)/a. Replace the exterior part of BW's balanced C by

    X[αc²+m(d,v)] + Y[αb²+m(e,w)].

Solve its full five-variable quadratic including the unchanged local terms by positive-pivot elimination. On the imaginary axis only increase c by δ=.9(a−1/2)₊ and decrease b by δ. Stationarity gives the exact increment [5+α(X+Y)]δ². Use the updated C in the frozen multiplier. BW's Δ becomes (5/2)(c²+b²)+α(Xc²+Yb²)−C. Only the second row tilts, so the exterior angular increment is 12RαYb²q². Both ordinary exterior terms carry s². Thus the same determinant and absolute mixed-term bounds apply.

For every cell the replay checks positive Δ on both axes, strict negativity of all three summed angular coefficients and

    Σ_axes C/(1+2C) + (67/200)(a+1/1152−1/2) < .6943.

Monotonicity of the exterior costs and use of the right endpoint for the linear term cover the full cell. Sum over active sites and multiply by 4/5 for the padded result.

For a shared-edge example pair sites. On the two leading orbitals take the rank-one projection with diagonal (x,1−x) using the first site's leading and the second site's third coordinate, then reverse the sites on the unused coordinates. On the two middle coordinates take a projection with diagonal (y,1−y) of rank one. Set fourth coordinates to zero. Each block has rank three and both transfers use the same edge for interior parameters. This example verifies feasibility only.

## AP1827FM · PROVED · Harmonic credit for trailing missed modes

### Record check
[Design](DESIGN.md), [bibliography](bibliography/), FL, [four-row identity](RIGIDITY.md), [complementary tests](COMPLEMENT.md). Reopen FL when mean y is below half. The cap, tilt and constants were chosen after exploratory comparisons. [Rational replay](checks/harmonic_tail.py), [controls](experiments/harmonic_tail.txt). Priority OPEN.

### Statement
Use FL's experiment and leading band. Write u=min(1/36,2zw/(z+w)), taken as zero for z+w=0, at each site. The active mean satisfies

    F_active < .694 + (67/200)(1/2−mean y) − (3/4)mean u.

In particular if z≤1.9w and z+w≤.06 everywhere then J<.5552 without any mean restriction. Indeed 2r/(1+r)² decreases for r≥1 and exceeds .45 at 1.9. The cap is above .45 times .06. By rank, 1/2−mean y=mean(z+w+x−1)≤mean(z+w), and .75 times .45 exceeds .335.

### Proof
Keep FL's balanced coefficients, cells and frozen multiplier. On each axis add h times the untilted C tests on **all four** eigenvectors before multiplication. Use h=0 when u=0. By completeness the orbital matrix is hI, so the mixed pair and cross single blocks vanish (opposite branch entries are zero). Each diagonal orbital contributes h to the intact coefficient in BW units, giving P+4h. This contraction is basis independent, including complex complementary eigenvectors. The exterior price is diagonal by lift orthogonality as in FL. Use X,Y at the cell corner for the entire updated rows. The added exterior price there is

    2αh[Xc+Yb(1+2kq²)] + αh²[X+Y+2/u−2]

as an upper bound since 1/z+1/w≤2/u. The overlap on the second orbital is the branch average of the linear tilt. The ordinary tests are orthogonal to C in the exterior envelope.

In the two-axis mean, suppress denominator (1+2C)² on each axis. BW's completed square changes by at most

    −2gh + [8+α(X+Y−2)+2α/u]h² + 4kb(2+αY)h q²,
    g=4C−α(Xc+Yb).

Indeed the square term changes by 4h(P−1)+8h² and the linear term by −8Ch. Put U=1/36, B=2α+U[8+α(X+Y−2)] and h=ug/B. The constant change is at most −ug²/B since the bracket multiplying U is positive. This extends directly to zero u. Bound h in the angular term by H=Ug/B. Use zero imaginary tilt and real tilt

    k=[4C/b−4αY−4(2+αY)H/b]/(1+2αY).

This minimizes the real quadratic majorant in k. BW's quartic cancellation holds for arbitrary k. The replay checks positive b,c,g and nonnegative k, positive determinant gaps and negative total angular coefficients in all 128 cells. It verifies Σ g²/[B(1+2C)²]>.75 and FL's right-endpoint intercept below .694. Summation proves the result.

### Matched controls
On 36 active sites use four independent Fourier projections on the site index with ranks (36,16,1,1) or (36,16,2,0), adding nine discarded sites. Each diagonal equals rank/36 by constant modulus. Both have identical leading data and total trailing mass. The first gives active upper bound 3113/4500 below 25/36. The second gives 12827/18000 above it. The latter is a failure of this estimate only. At w=0 the identity correction would require a derivative in a direction with zero missed weight. A one-direction substitute must price its uncancelled local nuisance.

## AP1827FN · PROVED · Single endpoint correction for flag recipients

### Record check
[Design](DESIGN.md), [screen](bibliography/), FM, [REGULAR](REGULAR.md), [ROUTING](ROUTING.md), [TRAFFIC](TRAFFIC.md), [UNEQUAL](UNEQUAL.md). Priority OPEN. The planned single trailing C test had a weak overlap for the second aligned partner. After inspecting this mismatch we changed method to correct the exterior rows. Trial scalar angular savings failed the pivot tests. Charging flag recipients the full uncorrected price at fraction 17/80 gave an upper estimate above 25/36. The first matrix scratch scripts had incomplete solver extraction and variable shadowing. The [final replay](checks/single_endpoint.py) checks the matrix comparisons and both local solves [exactly](experiments/single_endpoint.txt).

### Statement
At FM's center, efficiency and padding assume the active missed blocks have orthonormal eigenvectors

    u=(a+c)/√2 with eigenvalue 1,   v=(b+e)/√2 with eigenvalue y≥4/9,

in site-dependent branch bases (a,b) and (c,e). Allow any remaining eigenvalues and eigenvectors consistent with projection and budget. Then the active normalized directional mean is below .69366 and J<.554928. This includes both FM Fourier controls with these leading frames, even with arbitrary local rotations of the last two coordinates. No Fourier invariance is needed.

### Proof
Keep only the exact u constraint and the derivative along Rv/y. The latter has local part v and exterior squared length (1−y)/y≤5/4. Every exterior transfer therefore has a partner donor. Split receivers into individual flag and partner orbitals. For partner receivers use the six-row calculation in REGULAR with artificial positive price 1/10000. Both endpoints have exact flag constraints, so adding this price only increases the minimum residual norm. Let G,K be its diagonal and reciprocal three-row blocks in D,V,C order. As there, K+I/200 positive implies the two-direction majorant with identical blocks G+K+I/100. Indeed the difference diagonalizes into I/100 and 2K+I/100.

For a flag receiver there is no reverse donor in that charge sector. Correct only at the partner donor using the same exact flag constraint. At the receiving site exchange the two orbitals within each branch to put the receiving orbital at index 5 in the zero-based two-site enumeration (also exchange branches if needed). The center weights are invariant and no receiver constraint is used. Fermionic permutation signs act unitarily on the occupation basis. Thus the three-row cost B is the forward principal block of the same regularized Gram with only first-endpoint corrections. The replay computes it by restricting the row loop to endpoint zero before the inverse.

In original coordinates each correction preserves the specified individual partner change at the donor, with zero total flag change there. The receiver change is on the single specified orbital. For two partner endpoints both individual partner changes are fixed. These charges separate different transfers up to reversal and separate them from the local terms. In particular reversing a partner-to-flag hop would require a flag donor, absent because u is exactly missed. No exterior correction error occurs. This justifies adding the bounds even when trailing eigenvectors mix the two groups.

With I the three-dimensional identity, the replay checks by positive pivots

    W = G+K+I/20 > B,    W > 0.

Use W also for the partner recipients since it dominates their majorant. Summing over receiver components now costs at most (5/4)W per partner derivative, independent of the allocation between groups. This enlargement restores the local symmetries of AF, with no requirement that the original trailing directions respect them.

Explicitly use AF at x=1 and y=4/9 with W replacing the entire partner matrix. At exact x the constraints eliminate c₁=d₂−a, e'₁=f−d₁ and e'₂=b+c₂ in AF coordinates. The remaining triple is

    (d₁−a−c₂, (f−d₂−b−c₂)/2, f−d₁−b−d₂+a).

The replay maximizes the resulting quadratic with inverse penalty (2/5)W⁻¹ on this triple. Independently it minimizes BW's balanced C with exterior term (5/4)(e,w,b) W (e,w,b)ᵀ in BW coordinates. Both axes give identical primal and dual values individually. Their mean is below .693653. The result bounds information, without asserting attainability. Unbalanced leading frames remain open.

## AP1827FO · PROVED · Mixed endpoint corrections without exact omissions

### Record check
[Design](DESIGN.md), [screen](bibliography/), [CD](FULL-TRIPLES.md), [AK](ROUTING.md), [AQ](GRADED.md), [DK](NEIGHBOR.md), FN above. Correction of scope, 2026-12-30. The FM rank-three Fourier test already falls under CD for arbitrary orientations because one orbital is wholly missed locally. FN supplies an alternative certificate. Its unbalanced exact case was incorrectly identified as an outstanding physical comparison. The genuine extension here drops exact omission. Matrix shifts and thresholds were chosen after scanning. The same scalar shift search at inverse leakage 300 exceeded 25/36. [Exact replay](checks/mixed_endpoint.py), [output](experiments/mixed_endpoint.txt). Priority OPEN.

### Statement
Keep FN's model, padding and balanced local eigenvectors u,v. Replace their eigenvalues by x_i≥350/351 and y_i>0 with

    mean_i (1−y_i)/y_i ≤ 5/4.

Allow arbitrary trailing spectra and orientations on their complement and unrestricted intersite routing. Then the active mean is below .69423 and J<.555384<5/9.

### Proof
Use Ru_i/x_i and Rv_i/y_i. Their local components are u_i,v_i and their exterior squared lengths are X_i≤1/350 and Y_i=(1−y_i)/y_i. Apply BW with common coefficients, no tilt and s=1. Both types of donor can now occur on the same transfer. Work with the occupation basis of REGULAR, grouping Hermitian entries up to simultaneous reversal.

For partner-to-partner transfers correct at both ends as in FN. For flag-to-flag use the uncorrected six rows. For mixed transfers orient the partner donor first and retain **both** directions in FN's one-endpoint Gram. Exchange the orbitals in each branch at the flag recipient so that the flag becomes the enumerated partner. This also sends its reverse D,V,C rows to the enumerated reverse rows: annihilation transforms covariantly and the two intact wedges both acquire the same minus sign, so the swapped row retains its relative sign. The flag recipient has no correction in this relabelled calculation. The correcting donor still uses a+c. The unlifted blocks are orthogonal by the individual transferred orbital changes and the other group's conserved count, as in AK. In particular, a swapped donor exchanges the other group's orbitals, preserving their total. Local terms have no intersite charge.

Charge every correction label a penalty ρ=20/350 times its squared state test norm before dividing by the intact weight. To justify this, replacing a+c by √2 Ru_i/x_i adds a tail of squared length 2X_i. Group all odd tests at correcting site i. Their norms add in squares across transfers because the changed partner at i and the changed orbital at the other site j distinguish the rows, with reverse contributions already combined. AQ costs at most 10X_i times this sum. In the error terms the partner changes at i and total flag change there is ±1. If the tail hits a third site, i is the sole changed even-parity endpoint and j and the third site are odd. If it hits j, both sites have even parity change and i still changes both group counts. Neither case meets a nominal exterior term (two odd sites only) or a local term (both group counts preserved). Here the local BW rows at balance remove and restore within the same group, even for C. The tail cannot hit i. Thus any occupation difference identifies at most two correcting sites, including when j has no remaining change. Cauchy costs a factor two across sites as in DK. This proves the penalty independently of traffic multiplicities.

Let G,K denote the two corrected partner blocks at this price, B the entire six-row mixed Gram with the first endpoint corrected, and M₀ the uncorrected direct plus reciprocal matrix. Put

    W = G+K+.029 I,     U = M₀+.001 I.

The replay checks W dominates G±K, U dominates both uncorrected signs, and diag(W,U) dominates B by positive pivots. Real symmetric order extends to complex coefficients with reverse conjugation. Thus every partner donor costs W and every flag donor costs U per squared receiver component. This majorization precedes summing over recipients, so no orthogonality of different lift tails is required.

In BW notation the exterior part of balanced C averaged over sites is therefore bounded by

    (d,v,c) U (d,v,c)ᵀ/350 + (5/4)(e,w,b) W (e,w,b)ᵀ.

Indeed each axis uses the same coefficients at every site in its local branch convention, and rotating the two score axes preserves the sum of squares. Positivity allows the two stated upper bounds on mean lengths. For each axis minimize this quadratic plus BW's local cost and use the common multiplier 2/(1+2C). The exact pivot solves give Σ C/(1+2C)<.69423. The padded comparison follows.

### Full-site control
On 36 active sites choose local basis u,v and two complementary directions w,z. Miss the 36 orthonormal vectors √(350/351)u_i+√(1/351)z_{i+1} cyclically, plus Fourier subspaces of ranks 16 and 2 on the v and w groups. Omit nine additional sites. Rank is 90 on 45 copies. Every active missed spectrum is (350/351,4/9,1/18,1/351). No eigenvalue is zero or one. CD is inapplicable and the FM harmonic credit alone is insufficient. The example is a feasibility check, not a measured information value.

## AP1827FP · PROVED · Arbitrary second imbalance

### Record check
[Design](DESIGN.md), [screen](bibliography/), FO and [BW](FRAME.md). The tilt and rounded margin follow inspection of the quadratic. [Exact check](checks/angular_endpoint.py), [output](experiments/angular_endpoint.txt). Priority OPEN.

### Statement and proof
Use FO with y_i≥4/9 at every active site. Keep the first eigenvector balanced. Replace the second by A b+B e in the orbital notation of FN with A,B nonnegative by local phases and A²+B²=1. Thus the branch components of the two eigenvectors remain orthogonal. Put q=A²−1/2. Then

    F_active < .69423 − .1169 mean_i q_i².

Indeed FO's charge separation and endpoint matrices use only the first flag and the group of each transfer. They persist unchanged. Increase each exterior length price to its sitewise upper bound before expanding. In BW coordinates p=l=0, s=2AB and s²=1−4q². Use FO's balanced scalars and multiplier with BW's second tilt k. In scalar notation the two partner donor triples, after removing a common sign or phase per triple, are

    (s e A, s w A, b B(1−kq)),   (s e B, s w B, b A(1+kq)).

Indeed the swapped row takes its coefficient from the opposite orbital but its input sign from the same intact branch as the ordinary row. The crossed products in W thus scale by s·2AB=s². Only the pure b square scales by 1+(4k+k²)q². The flag matrix U has zero ordinary-to-swapped entries. Write R=(5/4)W₃₃ and Δ=(5/2)(c²+b²)+U₃₃c²/350+Rb²−C with C the corresponding FO balanced price.

BW's completed square cancels the quartic. With r=1 for real and zero for imaginary put M=8r e²−2(1−r)(e²+w²). Bounding s²M by max(0,M) leaves the following upper coefficient on q² in the mean, summed over axes,

    [4Δ−10b²+max(0,M)+(k²/2+(4k+k²)R)b²−4kCb]/(1+2C)².

Use k=r(4C/b−4R)/(1+2R). Exact summation yields less than −.1169. All expressions extend to A or B zero without division by either. This is a stronger upper estimate relative to a fixed intercept, not a comparison between attained informations.

## AP1827FQ · PROVED · Overlap inside either branch

### Record check
[Design](DESIGN.md), [screen](bibliography/), [BW](FRAME.md), [AQ](GRADED.md), [DK](NEIGHBOR.md), FO and FP. Dropping all negative angular corrections lost the overlap sign. The retained fraction and leakage threshold were chosen after inspection. A malformed control vector failed normalization and was replaced by a unit vector. [Exact replay](checks/overlap_endpoint.py), [output](experiments/overlap_endpoint.txt). Priority OPEN.

### Statement

Keep the center, efficiency, padding and balanced first eigenvector of FO. Require x≥35000/35001 and y≥4/9 at every active site. The second eigenvector can be any unit vector orthogonal to the first. In the physical branch order of FN, phase choices as in BW put the vectors in the form

    u=(1,0,1,0)/√2,    v=(t,A,−t,B),    f=2t²,    q=t²+A²−1/2,

with t,A,B real nonnegative. Indeed the components along the first branch columns are opposite by orthogonality, and the two unused basis phases are free. Then

    F_active < .69333 − .005 mean f − .02 mean q²,
    J < .554664 < 5/9.

No condition on the last two eigenvectors or routing is needed. FO's full-site control works with 350 replaced by 35000 and its denominator 351 by 35001. Independent site unitaries fixing u rotate the remaining three vectors to realize any allowed v while preserving rank and local spectra.

### Interference charge

Use X=1/35000, Y=5/4 as upper exterior lengths squared. In FO's transfer calculation collect the two donor rows at each physical orbital before applying the matrix majorant. Both rows may now feed a flag donor. The exterior parts of Ru/x and Rv/y are orthogonal in aggregate by FL. Since the respective charges U,W depend only on donor group, all mixed exterior terms between these two rows vanish upon summing over recipients. Increase each squared length to its upper bound by positivity.

The nominal transfer separation and error multiplicity argument of FO survives, except that a tail returning to the other endpoint may now meet a local residual. Indeed the correcting site changes both group counts by one in absolute value. This can meet only the local part changing groups. Write L for that part and Z for the total error. Use

    ||L+Z||² ≤ (1+1/99)||L||² + 100||Z||².

The error remains orthogonal to nominal transfers by FO's parity argument. Thus the artificial price 2000X=20/350 suffices, keeping exactly FO's matrices. This step precedes optimizing the correction labels.

Only the second derivative contributes to L. Split both its orbital and its odd test into flag and partner parts. Only opposite groups contribute. Each test part has squared weight in intact units at most its orbital mass times

    e²+w²+b²(1+k/2)²

in the scalar notation of BW. This uses orthogonal signed rows, s≤1 and the tilt bound, with the swap preserving the group. By AQ the two crossed terms together cost at most 20 f(1−f) times this expression, using squared triangle factor two and derivative factor five. The multiplier and normalization of DK give a total extra mean charge at most f E/99 per site with

    E=Σ 20[e²+w²+b²(1+k/2)²]/(1+2C)².

### Angular calculation

Solve FO at the revised X. Use FP's k, R and Δ with X replacing 1/350. Now l²=f/4 and s=2AB, so s²=(1−f)²−4q². Write D=U−W and m=(e,w,0)D(e,w,0)ᵀ. The secondary exterior cost before multiplying by Y is

    s² (e,w,b)W(e,w,b)ᵀ + W₃₃ b²[1+(4k+k²)q²−s²]
    + f[s²m+D₃₃ b²(1+k²q²)].

To see this, take FP's two triples with A,B and W, then another pair with t,−t and U. The latter has zero ordinary-to-swapped cross price. The partner cross term still scales by s·2AB=s². The flag tilt squares sum with equal weights, cancelling their linear terms.

Let brackets denote summation over axes after division by (1+2C)². Use Q from FP's final displayed coefficient with updated parameters. Put J₀ equal to BW's angular J on each axis. BW's completed square and 1−s²=2f−f²+4q² give the following upper change from balance including interference,

    Q q² + f[a₀+a₁ f+a₂ s²+a₃ q²+E/99],
    a₀=[2Δ−5cb+Y D₃₃ b²],    a₁=[−Δ],
    a₂=[J₀/4+Y m],           a₃=[Y D₃₃ b² k²].

With h=.012 the replay verifies a₂≤−h, a₁+2h<0, a₀−h+E/99<−.005 and Q+max(0,a₃+4h)<−.02. Substitute s²≥1−2f−4q² and use f≤1. The balanced intercept is below .69333. This proves the stated estimate even at zero determinant. It does not show an attained angular loss.
