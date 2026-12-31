# CLOSED · Coherence and the environmental eigenvalue floor

## Record check

[1081 NRM1–2](../phase-1081-noisy-record-margin/FINAL-MEMO.md) bounded loss at fixed floor and constructed a tetrahedral record. [1078 SMT2](../phase-1078-shared-modular-transfer/FINAL-MEMO.md) gives the unrestricted linear bound. Here the floor may shrink with the defect budget. [Search](bibliography/) incomplete. [Checks](checks/) test rational instances. Priority OPEN.

## CPF1 · PROVED · Joint order

Keep NRM1's finite tensor inclusion, tracial system marginal, r labels in [−1,1], faithful mean, and zero separate loss. Write α for a required lower bound on the environment marginal eigenvalues, not the actual minimum. For k=2 environment levels and r=3, the supremum of J(N)−J(M) under complete defect ε≤δ has order

    min(δ, δ²/α),       0<α≤1/4, 0<δ≤1.

The constants are absolute. The upper bound is uniform in system dimension. The lower bound uses dimension three with the same restricted experiment throughout.

Proof of upper bound. Use NRM1's dual Y, full-record slack integral R, Hermitian part G, product mean W₀ and g₀=Tr W₀ G. There Tr W₀ R R*≤5r g₀. Taking ordinary trace before estimating the Hermitian part gives

    Tr G² ≤ Tr R R* ≤ 5rd g₀/α.

Since W≤(k/d)I and W₀≤I/d, the commutator estimate of NRM1 applied to the system unitary average gives

    −Tr W G ≤ −g₀ + 4 ε √(5r(k+1)g₀/α) ≤ 20r(k+1) ε²/α.

This saves one power of the floor. Independently SMT2 and J≤r give a bound 2Kr ε with K there. Both estimates cover arbitrary joint POVMs.

## CPF2 · PROVED · Fixed accessible experiment and small defect

Use p=max(α,δ/4), t=δ/16, so p≤1/4 and t≤p/4. Write C_ij for the symmetric pair of matrix units on three rails, C=C_23. In environment block order take

    W = [ (1−p)I   t C ; t C   p I ] /3,       S_ij=c C_ij, c=1/8

with identical scores on both blocks. The marginals are I/3 and diag(1−p,p). Let W₀ be W without its off-diagonal blocks. Then (3/4)W₀≤W≤(5/4)W₀ by t/√(p(1−p))≤1/4. Use NRM2's eight subnormalized sign states (W+Σ u_ij {W,S_ij}/2)/8. After conjugation by W₀^(-1/2) each Jordan term has norm ≤5c/4 because W₀ commutes with the scores. Thus 3/4−15c/4>0 ensures faithfulness. The common Jordan scores give L=0. Restriction gives exactly NRM2's tracial sign experiment for all parameters.

For every reference ratio s>0 write G_s=L_W+sR_W in Hilbert–Schmidt coordinates. The [graph polarizer](../phase-1075-coherent-scale-obstruction/FINAL-MEMO.md) is 2s G_s^(-1) R_W−I. On an accessible input X repeated in both blocks subtract the accessible approximation (s−1)X/(1+s). The residual graph norm is

    2s/(1+s) ||G_s^(-1/2) [X,W]||_HS.

Here ||X||_HS below refers to the single three-dimensional copy. The commutator is off-block with norm at most 2√2 t ||X||_HS/3. The inverse quadratic form is at most 4/3 times its W₀ counterpart by order inversion. On off-block entries the latter has eigenvalues at most 3/min(1,s), because the two weights sum to 1/3. Divide by input graph norm √((1+s)/3) ||X||_HS. The resulting ratio is at most

    8√(2/3) t s / ((1+s)^(3/2) √min(1,s)) ≤ 8t ≤ δ.

This proves the complete bound by [1074 QMR1](../phase-1074-qubit-resolvent/FINAL-MEMO.md), without assuming a fixed reference spectrum.

## CPF3 · PROVED · A coherent extension and exact control

Let v run over the four sign triples of product +1. The restricted winning effects are vv*/4 with reports x_ij=(2c/3)v_i v_j. Their payoff is P=4c²/3. For h=t/(4p) form the joint rank-one effects with vectors

    (v ⊕ h e₁)/2.

Add lower-block effects (1−h²) vv*/4 with the same reports, and lower-block effect h²(I−e₁e₁*) with zero report. Positivity and normalization follow from Σv=0 and Σvv*=4I. This is one fixed measurement per design, independent of the sign label.

For H=Σ {S_ij,X_ij}−Q as in NRM1 the top block payoff is P. In the bottom the scaled tetrahedron contributes (1−h²)P. The added first moments vanish since Σ v_i v_j=0, and the added second moment is h² P e₁e₁*. Thus bottom payoff is P−4h²P/3. The upper-right first moment for pair ij is (2c/3)h e_l e₁* with l the complementary index, because v_i v_j=v_l. The upper-right second moment vanishes. Multiplying by the scores leaves upper-right payoff (2c²/3)h C. The full payoff minus P is exactly

    (8 c²/9)(t h−2p h²) = c² t²/(9p)
      ≥ (c²/2304) min(δ,δ²/α).

This fixed decoder suffices for the lower bound. No claim of its global optimality is needed. Dephasing the environment in every input removes the off-block terms and leaves the restricted experiment tensored with a fixed state. Slicing then simulates every full record in N. The same is true for block-diagonal measurements on the original states. Thus the advantage requires access to coherence in this basis, without certifying nonclassicality against all alternative models.

## Limits and next decision

The crossover is for a floor constraint, not an assertion about every state at fixed purity. The near-pure example remains faithful for each positive budget. Exactly pure environments force product support. Determine the sharp envelope at prescribed minimum p, particularly p much smaller than δ², where positivity and bounded label preparation may improve the bound. This finite measurement test does not certify continuum hardware or close any pillar.

## CPF4 · PROVED · Post-design resolution at prescribed purity

The preceding question can be settled with the same construction. For k=2, r=3, prescribed smaller eigenvalue 0<p≤1/4 and ε≤δ≤1 the worst gap has order

    min(δ²/p, δ, √p).

For the additional upper bound diagonalize the environment marginal. The two positive diagonal blocks sum to I/d and the lower block has trace p, so their combined trace-norm distance to the product blocks is ≤4p. The off-diagonal block has trace norm ≤√(p(1−p)) by factoring through the two block rows of √W and Hilbert–Schmidt Cauchy–Schwarz. Therefore ||W−W₀||₁≤4p+2√p. Since ||H||≤3r and the product payoff is at most the restricted optimum, this suffices. The other bounds follow from CPF1 with α=p.

For the lower bound now set t=min(δ,√p)/16 and h=min(1,t/(4p)). Only the relative bound t/√(p(1−p))≤1/4 was needed in CPF2. The same effects are positive. For t≤4p the gain is c²t²/(9p), and otherwise it is at least 4c²t/9. Together these give at least (c²/2304) min(δ²/p,δ,√p), using p≤1. Thus approaching a pure environment ultimately suppresses even the optimal worst-case gain. Next test dependence on growing environment dimension and spectral multiplicity.
