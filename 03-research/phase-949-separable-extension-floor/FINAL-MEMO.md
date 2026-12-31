# CLOSED · An order certificate beyond classical assignments

## Record check

[948](../phase-948-coherent-filter-recovery/FINAL-MEMO.md) left hidden assignments open. [945](../phase-945-centralizer-fidelity/FINAL-MEMO.md) provides the target B and converse. [947](../phase-947-modular-lift-angle/FINAL-MEMO.md) supplies the lift defect. [Design](DESIGN.md), [search](bibliography/). The channel here need not preserve the full reference. No priority claim.

## SEF1 · PROVED · A common channel from the reduction inequality

Let A be the trusted tracial qubit, B a visible qubit and E any hidden von Neumann algebra. The inclusion retains B in B tensor E. Take any family of normal states ρ on A,B,E with fixed memory marginal σ_BE as in 944. Write γ=ρ_AB, ν=σ_E. Suppose for each member

    ρ ≤ Tr_AB tensor ν

as positive functionals, with unnormalized matrix trace. This is the reduction inequality across AB versus E. It holds for every separable extension across that cut since each normalized AB density is at most identity, then by summation and predual norm closure. It therefore includes arbitrary classical slots. In finite matrices it also holds whenever the partial transpose on AB is positive. Indeed the reduction map Y ↦ Tr(Y)I−Y is transpose followed by the completely positive map with Kraus matrices e_ij−e_ji for i<j, as expansion on units verifies. No separability across A versus B is imposed.

The deterministic recovery appends ν independently, leaving B unchanged. This uses a fixed marginal, never the unknown γ as a classical input. Its root fidelity obeys

    f(ρ,γ tensor ν) ≥ Tr γ^(3/2) ≥ B(t)

for every balanced orthogonal delayed bias at least t. First take X=√γ tensor 1. For each positive effect H, ρ(X H X)≤(γ tensor ν)(H) by the reduction inequality. Cauchy–Schwarz on finite POVMs as in MFC1 gives the first bound by summing |ρ(H X)|. This proof requires no density for E.

For the second bound the two signed B matrices have trace zero because A is tracial. Each optimal sign can be chosen as a traceless Pauli even when the matrix vanishes. For the score S=(X_A tensor U+Z_A tensor V)/2 the eigenvalues are x,y,−y,−x with x²+y²=1 by TQRF2 (UV has conjugate eigenvalues and S anticommutes with Y_A). Set d_i to the diagonal of γ in this basis and z_i to the eigenvalues. By scalar Jensen on the spectral decomposition, Tr γ^(3/2)≥Σ d_i^(3/2). Apply the CRF1 tangent at v_i=a+bz_i. The CRF2 convexity of the paired positive cubic bounds Σ(v_i)_+³ by its value at (1,0,0,−1). Since Σd_i z_i≥t, this gives exactly B(t). No tracial B marginal or common sign settings are needed.

Thus beating the floor downwards in this architecture requires failure of the reduction inequality. In particular finite hidden systems require negative partial transpose across AB versus E. This is a necessary condition only. For domination by C times the displayed reference the same proof gives B(t)/√C by scaling X.

## SEF2 · PROVED · Sharp even at strictly positive lift defect

For 0<t<1 the worst best common squared fidelity over these instances equals B(t)² even when every member must have positive lift defect and no preserving expectation exists. The statement is an infimum, with no fixed positive lower bound on the defect.

Choose rational Bell proportions p from CRF1 with bias b>t tending to t and p_2=p_3. Use Bell signs for X and −Y on the trusted side paired with X and Y on the visible side, so the opposite extreme vectors are Φ± and the two middle vectors Ψ±. This is a fixed rotation of the trusted axes. Assign Bell vectors to uniform hidden slots in all permutations as in CRF3. Apply to B the paired diagonal instrument of CFR1 at constant strength s=t/b, retaining its outcome as another hidden label. Equivalently in each slot replace each Bell vector by its two normalized filtered versions of equal weight. Every family member has the same faithful memory marginal because all Bell vectors have tracial B marginal. The averaged filter leaves diagonal entries unchanged and multiplies off-diagonals by s. Thus the restricted state is common to all assignments with both equatorial biases sb=t. It has nonzero 00 to 11 coherence, so its positive square root cannot be block diagonal in B. The two conditional rows for the hidden label differ because s<1. MLA2 therefore gives strictly positive defect and excludes a preserving expectation. Rotation of A through a continuous phase orbit can be added to the family without changing the bias norms, marginal or defect. The converse only needs phase zero.

For any common channel on the filtered instance, simulate its input from the unfiltered one by applying the averaged filter. Forget its output filter label. The root fidelity against each original target is at least the filtered root fidelity minus √(2−2√((1+s)/2)). Indeed after discarding that label the filtered target has overlap (1+s)/2 with the original pure Bell vector in every slot. Their root fidelity is √((1+s)/2) by the slot formula, and the chord bound of MLA1 applies to every POVM. By CRF3 the worst original root fidelity cannot exceed B(b). Sending b down to t proves the matching upper bound by continuity. Rational proportions are obtained by rational approximation of the CRF1 parameter from above. The construction also survives a common hidden type III product spectator by simulation and discarding.

## SEF3 · PROVED · Remaining obstruction

The order hypothesis is substantive even with faithful memory. Take a Bell pair between A and a hidden qubit with B independent tracial. Then ρ has top eigenvalue 1/2 and the dominating reference also has eigenvalue 1/2, so this tempting example actually satisfies the inequality. Instead take a maximally entangled vector between AB and a four-dimensional E, mixed with white noise of weight ε in (0,1). The memory is faithful and ν=I/4. The top eigenvalue 1−15ε/16 exceeds 1/4 for ε<4/5. To reach strictly positive scores mix this faithful state with a small fraction h of Φ_AB tensor I_E/4. Its bias is h and the strict violation persists for sufficiently small h by continuity. This is not a counterexample to optimal recovery.

Next test coherent hidden extensions violating reduction with a fixed faithful memory and delayed bias. The unrestricted gap of 944–945 remains open. No statement about achievable electronic detector controls follows.
