# CLOSED · A common information functional through changes of rank

## Record check

[786](../phase-786-mask-information/FINAL-MEMO.md) MSI5 refutes the floor-free subset formula. [782](../phase-782-survivor-frontier/FINAL-MEMO.md) supplies the adaptive query model and [779](../phase-779-local-pair-minimax/FINAL-MEMO.md) its continuum loss. Instead of another mask subclass retain the full first harmonic of the output state. [Search limits](bibliography/README.md), [checks](checks/harmonic.py), [receipt](experiments/harmonic.txt). The subalgebra identity and finite-menu calibration argument were added during analysis. No priority claim. This functional uses the signal derivatives as well as the midpoint.

## HIN1 · PROVED · Exact variational identity on a von Neumann algebra

Let M be a von Neumann algebra with normal states

    ω_θ = m + x cos θ + y sin θ

for every angle, with hermitian normal functionals x,y and midpoint state m. Write z=(x,y), z_v=v·z for real unit v. Positivity is equivalent to |z(E)|≤m(E) on all positive E (Euclidean length), together with normalization. For any accessible unital von Neumann subalgebra A define the real matrix G_A by

    vᵀ G_A v = sup_{H=H* in A} [2 z_v(H) − m(H²)]
             = sup_{finite POVM in A} sum_i z_v(E_i)² / m(E_i).

Zero cells contribute zero. The same equalities hold for arbitrary real v by scaling. Indeed for a positive operator valued partition and real coefficients t_i, H=sum t_i E_i satisfies H²≤sum t_i² E_i by expanding sum (t_i−H) E_i (t_i−H). Optimizing t_i proves one direction. Conversely approximate bounded self-adjoint H in norm by finite spectral sums in A. This proves equality even with only projective partitions on the right. In particular 0≤G_A≤I as quadratic forms.

Complete the bounded self-adjoint part in the real preparation inner product m((HK+KH)/2) modulo norm zero. For unit v, scaling H in the variational identity proves |z_v(H)|≤√m(H²). The continuous representatives L_x,L_y in this Hilbert space exist by Riesz representation and are centered since the signals annihilate the identity. Let P_A project onto the closed real observable space of A. Completing the square proves G_A is the Gram matrix of P_A L_x,P_A L_y. Thus

    vᵀ(G_M−G_A)v = ||(1−P_A)L_v||².

Equality for both quadratures holds exactly when both scores lie in the closed accessible space. This requires neither trace, faithful m nor bounded representatives. It applies also to type III algebras. Centering H gives the preparation bound |z_v(H)|²≤Var_m(H) vᵀG_A v, with equality for positive variances and nonzero score precisely at collinearity of the centered vector and projected score. This concerns a prescribed signal family and does not derive universal canonical uncertainty.

For one shared classical record E the retained matrix is G_E=sum z(E_i)z(E_i)ᵀ/m(E_i)≤G_A. The loss in direction v is exactly the sum of the squared approximation error ||P_A L_v−H||² and the positive noise m(sum t_i² E_i−H²), taking t_i=z_v(E_i)/m(E_i) or zero on null cells. This follows by expansion. Both terms must vanish for equality. In particular optimizing the two directions separately need not yield one jointly optimal record. For the qubit circle m=I/2 and derivatives X/2,Y/2 in density notation, G_M=I by the Pauli basis, whereas Tr G_E≤1 by positivity. An X measurement attains that trace. This is an exact incompatibility deficit for the specified quadratic objective.

## HIN2 · PROVED · Rank-uniform finite output law

Use the independent-attempt SVF1 model with arbitrary memory only downstream, classical settings and no protected pre-loss coupling. Allow any fixed, known, phase-independent channel and any family of permitted pre-loss programs a. All downstream sample states here are finite dimensional, including classical flags. The common offset average removes all but the coherence between 0011 and 1100, so each output has HIN1 form for relative phase θ. For the lower bound average offsets independently. For the upper bound actively randomize a common phase and add a chosen relative shift before the program. In the slot model these are changes of rail phase conventions: conjugate the entire control by the diagonal input phase and undo the final basis change in the measurement. Slot loss, mixed fills and independent resets are covariant, term norms and slew are unchanged. For other channels this ability to shift and twirl is an explicit hypothesis.

Set B=sup_a λ_max(G_a). In finite dimensions if m has eigenvalues p_i then

    vᵀG_a v = sum_{i,j:p_i+p_j>0} 2 |(z_v)_{ij}|²/(p_i+p_j).

Indeed ±z_v≤m implies zero rows and columns on its kernel (apply positivity to m±z_v). The self-adjoint solution of (mL+Lm)/2=z_v on the support has entries 2(z_v)_{ij}/(p_i+p_j), zero elsewhere. Completing the variational square proves the formula. For a direct sum over reported patterns, these matrices add using the unnormalized blocks. This retains small eigenvalues rather than replacing them by a common floor.

For the continuum Hölder problem the sharp order uniformly in all ranks is

    min(1, (NB)^(−2β/(2β+1)) + 1/(NB h²)),

with value of order one for B=0. This is a variational characterization. It does not compute the best control under every hardware constraint.

**Converse.** Each effect gives probability p=m_i+a_i cos(θ−φ_i) with 0≤a_i≤m_i. Its square root has squared derivative at most a_i²/(2m_i), since sin² u≤2(1+(a_i/m_i) cos u). This Lipschitz bound extends across zeros by continuity on each interval. Summing over a finite POVM gives squared distance of probability square roots at most d² Tr(G_a)/2≤B d² for angle change d.

For completeness this controls purification distance as well. For positive definite densities ρ,σ put C=ρ^(−1/2)(ρ^(1/2) σ ρ^(1/2))^(1/2)ρ^(−1/2). Then CρC=σ. Measuring its spectral projections gives classical affinity Tr ρC. Vectorizing √ρ and C√ρ gives purifications with that same real overlap. For singular outputs mix both with the same small maximally mixed weight. Every classical square-root distance can only decrease by concavity of geometric mean. Take a convergent subsequence of the finite-dimensional purifications as the weight vanishes. Thus the real overlap deficit is ≤B d²/2. This uses no lower eigenvalue cutoff in the bound. The SVF2 conditional overlap argument then applies to classical adaptive settings with downstream quantum memory. For measurable choices one can equivalently use canonical vectorizations aligned by polar decomposition with support projections and measurable Gram–Schmidt completion on the kernels. LPM4's sinusoid and tent tests with budget NB give the asserted lower order.

**Attainment.** For B>0 choose a program and finite partition with directional value ≥B/2. Write w_i=(x(E_i)+i y(E_i))/m_i, zero on null cells, and K=sum m_i |w_i|². Then B/2≤K≤2B. Shift by uniform φ among four quarter turns, observe i and return 2 w_i exp(−iφ). Its mean is K exp(iθ) by summing the two harmonics and its second moment is 4K. After division by K the second moment is at most 8/B. The LPM2 chain of local ratios with nearest-unit projection gives the upper rate exactly as in SVF4. Thus even one repeated partition with programmed phase shifts suffices in order. If B=0 all averaged outputs are constant, and two distinct smooth fields suffice for the constant lower bound.

## HIN3 · PROVED · Paid calibration for a fixed finite receiver menu

Suppose a finite menu of programs and finite POVMs is specified independently of unknown stationary channel parameters. Assume uniform common twirling and quarter shifts are available and equal-endpoint pilots can be prepared. Use B_menu=max K over this menu in the classical-record model. HIN2's converse applies with B_menu because each actual record's trace is K. The following design learns the best scale within constants depending on total menu size. It gives no uniform cost for searching an unknown continuum of programs.

Spend half the trials divided evenly between menu entries and four pilot shifts at θ=0. For each entry form the empirical row probabilities p̂_{φi}. Use their average m̂_i and ŵ_i=sum exp(iφ) p̂_{φi}/(2m̂_i), zero on empty cells. The population formula gives w_i. Set K̂=sum m̂_i |ŵ_i|². If H² is the sum of squared root differences across all rows and entries, E H²≤C/N by the histogram inequality in MSI4, with rounding absorbed for N larger than a fixed menu constant.

For one cell write u=(√p_{φi})_φ and similarly û. Then √m_i=||u||/2 and √m_i w_i=sum exp(iφ) u_φ²/||u||. This last map is 3-Lipschitz: use the larger norm as common denominator, bound the numerator difference by (||u||+||û||)||u−û|| and the remaining normalization term by ||u−û||. Extend at zero. Since |ŵ_i|≤2, this gives

    |√K̂−√K|≤3H,    sum m_i |ŵ_i−w_i|²≤16H².

Select the largest K̂. Unless H exceeds a sufficiently small constant times √B_menu, the selected K and K̂ are comparable to B_menu. On fresh data the estimated-weight output has mean g exp(iθ), g=sum m_i ŵ_i conjugate(w_i), with |g−K|≤4H√K by Cauchy–Schwarz. Its second moment is ≤C K, and |arg g|≤C H/√K. Unlike a positive scalar gain this residual phase cannot simply be ignored.

Use the same chosen record on each oriented edge. The LPM2 path length is at most ceil(1/h)+1. Dividing theoretically by g restores the oracle proof, while omitting this division rotates the projected product by at most the path length times |arg g|. Zero products can be charged the diameter bound on that event since their normalized error before projection is one. By the squared triangle inequality the added expected cost is O(1/(NB_menu h²)). The exceptional pilot event costs O(1/(NB_menu)) by Markov. Use the clipped diameter bound for tiny budgets. This proves matching order including the common calibration error accumulated along the path.

## HIN4 · PROVED · Singular stress test

For a binary dark event with probability m+c cos θ, m=(ε+r²)/2, c=r²/2, 0<r≤1/2 and 0≤ε≤1/2, the score energy is c²/[m(1−m)]. It is between one quarter and one times r⁴/max(ε,r²) by substitution. At zero background its order is r² even though the squared harmonic alone is order r⁴. In SVF3 the same calculation applies with a and c of order r² and the reset floor from NSF3. Hence the metric accounts for the MSI5 counterexample without a discontinuous change of definition. The receipt checks only scalar identities and finite angular comparisons.

Next determine whether an explicit control menu can approximate the harmonic optimum uniformly through singular hidden masks. HIN1 is a subalgebra identity and HIN2 a finite-output decision result. Neither is a universal physical uncertainty law or a hardware validation.
