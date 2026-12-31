# CLOSED · Six oblique preparations attain the endpoint
## Record check
[Screen](bibliography/). Reopen [1595 C](../phase-1595-moving-lines/FINAL-MEMO.md). Use the fixed-list exogenous pair model and private ordered-entry sampling of [1591](../phase-1591-three-drift/FINAL-MEMO.md), with gain products bounded below by .81² and no setting errors. The endpoint argument is post-design. Priority OPEN.

## SK1596A · PROVED · Regular cycle test
Take independent unit vertices a₀,a₁,a₂ in a real three-space W. On oriented edge i from a_i to a_{i+1} (indices modulo three), use the normalized sum p and normalized difference m in that order. Put c=a_i·a_{i+1}, s=√(1−c²) locally. Write P=ppᵀ+mmᵀ, D=ppᵀ−mmᵀ, F=pmᵀ+mpᵀ. The regular pair has response columns

    T±=P−I/3+2(d± D+f± F),
    d±=C X∓S Y,    f±=±S X+C Y,

where (X,Y) is an edge-dependent orthogonal transform of disk coordinates, C²+S²=1 and C,S positive (choose the shorter arc midpoint and label the pair). These are eight times the traceless densities. Both orientations of the initial frame are allowed. Assume nonzero c on every edge. All frames lift by 1581 A.

In linear dependence tests undo the trace subtraction by testing outside W. In the vertex outer-product basis the mixed coefficient is (2d±−c)/s². Eliminate it with weights k±=±(2d∓−c)/(4S). Their combination before trace subtraction is

    Y(P+cD)+(2C r²−cX)F,    r²=x²+y².

Here P+cD is the sum of the two vertex projectors and F their difference divided by s. Thus the remaining vertex coefficients times s are −U_i,V_i with U_i=cX−sY−2Cr² and V_i=cX+sY−2Cr². A nontrivial generic relation requires and suffices for ∏U_i=∏V_i identically, by the cyclic three-column determinant; each eliminated pair has a one-dimensional cancellation space generically. Each quadratic is irreducible over the reals since its leading form is definite. Unique factorization therefore pairs U_i with proportional V_j. Unit linear coefficient norms and negative quadratic signs force equality. No index can match itself. Thus the regular full-rank obstruction is avoided exactly for a three-cycle matching, including equal C around that cycle. Passing this test alone does not prove identification.

## SK1596B · PROVED · Localization of any small-C collision
Choose all c=1/2, so the vertex Gram has eigenvalues 2,1/2,1/2. Use X_i=x cos θ_i+y sin θ_i and Y_i=−x sin θ_i+y cos θ_i with θ_i=2πi/3. Take the same positive C on every edge and S=√(1−C²). Then U_i=V_{i−1}. The six weights k(z) above give a relation without additional multipliers since all s coincide. More strongly, writing T(w) for the matrix of columns,

    T(w) k(z) = Σ_i Y_i(z−w) P_i + 2C(y_z x_w−x_z y_w) Σ_i D_i.

Indeed the constant part k(0) contracts T(w) to −Σ Y_i(w)P_i by the relation's linear term. The bilinear F terms telescope since Σ F_i=0; the D terms give the displayed determinant. The trace term vanishes by Σ Y_i=0. A first attempt at C=S omitted the D terms and is withdrawn. That particular setting remains unverified.

Suppose collisions of symmetrized Grams exist along a sequence C decreasing to zero at cap π/4, at distinct points z,w possibly depending on C. Each form is positive semidefinite and kills the same displayed tensor by applying k(z) and k(w) to both Grams (the two residuals are opposites). Divide by ||z−w|| and take a subsequence with difference direction converging to u. The determinant term tends to zero since its absolute scalar is bounded by 2C after division. The limit is Σ Y_i(u)P_i=−Σ Y_i(u)n_i n_iᵀ in W for independent unit edge normals n_i. It is nonzero. Every killed tensor is orthogonally similar to its negative by [1594 A](../phase-1594-seven-triangle/FINAL-MEMO.md), since every constituent O satisfies R(O²)T=−T on it. Thus each sufficiently late residual has rank two, and so does the limit (nonzero, traceless and singular in W). Its determinant is −det[n₀,n₁,n₂]² ∏Y_i(u). Cyclically relabel so Y₀(u)=0. The support of the limit is perpendicular in W to a₂. Let e be the unit normal in W to each residual support, chosen to converge to a₂. This same e works on both sides. Every contributing relative rotation preserves that support and acts there by ±π/4 by 1594 A.

## SK1596C · PROVED · Uniform exclusion, including coalescing points
Use transverse axes b,m perpendicular to e varying continuously near the limit, tending respectively to the normalized projection of a₀+a₁ perpendicular to a₂ and to a₀−a₁. For a coefficient-sum-zero combination of the columns let p be its ee entry, h its be entry divided by √2 and j its me entry. The tensor is traceless and supported in W. Its measured bilinear form on such combinations is

    K pp' + 4L hh' + 2L jj',
    K=average g(1/2+t²),    L=average g t/√2,

where g is the gain product and t=eᵀOe≥1/√2. Indeed the traceless transverse block is killed after symmetrization, the scalar block contributes pp'/2 and the axial block contributes t²pp'. Mixed entries rotate by ±π/4 on the transverse side, giving the stated symmetric part. K≥2L and both are bounded away from zero. Write λ=L/(K+L) in [0,1/3].

Let M_i,N_i be half sum and half difference on edge i. Put R=max(||z||,||w||)>0. Test the Gram on four combinations

    A=M₀−(M₁+M₂)/2,    T=(N₁−N₂)/(2√3 R),
    U=N₀/R,             V=(N₁+N₂)/(2R).

The common rescaling is for comparison only. Evaluate at the normalized point (x,y)=z/R or w/R. Dependence extends smoothly to R=0 because every N is linear in the disk point. Divide the Gram by its AA entry to remove K+L. At C=0 and e=a₂ the (p,h,j) rows are

    A=(−2/3,1/3,0),    T=(x,x/3,−y/√3),
    U=(−2y/3,−2y/3,2x/√3),    V=(−y,y,−x/√3).

These follow by inserting a₀=(1/2,1/√2,1/2), a₁=(1/2,1/√2,−1/2), a₂=(1,0,0) in (e,b,m) coordinates. The AA entry is 4(K+L)/9. Thus the normalized map and its first derivatives in (x,y,λ) converge uniformly on the compact disk times [0,1/3] to the limiting map, independently of R. This follows from polynomial dependence of the rows and a denominator uniformly separated from zero.

For clarity multiply this limiting normalized map by 4/9. Its AT, AU, AV entries are respectively

    (−2/3+10λ/9)x,   (4/9−4λ/3)y,   (2/3+2λ/3)y.

The last two recover y and λy by an invertible linear map. If y≠0 this recovers λ and x smoothly. At y=0 the UU and TT entries are 8λx²/3 and (1−5λ/9)x². They recover x² and λx², and AT fixes the sign since its coefficient is strictly negative. The differential there is injective when x≠0: a zero differential forces dy=0, then d(x²)=d(λx²)=0. Thus the limit is injective away from the origin, separates nonzero points from the origin, and has injective derivative at every nonzero point.

Pass to limits of both normalized parameter triples. At least one limiting point has norm one. Equality therefore forces identical limiting triples. Divide their map difference by the distance between the triples (positive since z≠w). Passing to a converging unit secant direction and integrating the derivative along the segment gives a unit vector in the limiting derivative kernel, impossible. This proves that for every sufficiently small fixed C>0 no collision exists. Compact separation as in 1591 A gives uniform consistency. Combined with 1592 B, the unrestricted fixed-list minimum at π/4 is exactly six. The proof gives no numerical C cutoff, finite risk guarantee or extension beyond π/4.

## SK1596D · NUMERICAL · Controls
[Checks](checks/local.py) verify the moving relation, its determinant correction and the limiting coefficients in exact arithmetic. [Output](experiments/local.txt). Next quantify an explicit safe phase interval and check robustness above the endpoint. All gates OPEN.
