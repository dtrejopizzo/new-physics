# Exact allocation and a converse for score discrimination
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SO1855A–D](../phase-1855-score-overlap/OVERLAP.md). Reopen 1855-2 through 4 by preserving the full quadratic objective before optimizing branch reports. The upper estimate uses the bottom score mass, without a lower spectral cutoff.

## SA1856A · PROVED · Axis reduction
Use the notation of SO1855 with label algebra included in B. More generally take a faithful diagonal normal state σ on matrices over any von Neumann algebra B, indexed by 0,…,d. Hermitian normal tangent m_j sees only blocks 0j and j0. Assume finite separate Fisher optima I_j. Put C=ΣI_j−F for the shared classical Fisher trace F. The following reduction is for unconstrained quadratic reports.

There is an optimal measurement with reports on the union of coordinate axes and each branch j supported only on ports 0,j. Indeed for a POVM with real vector reports t write ρ=|t| and n=t/ρ, using the first unit vector at zero. For each effect element G retain its 0,j principal block, conjugate it by diag(±n_j,1), halve it and embed it on ports 0,j. Use both signs with report ±ρ along axis j. For general records integrate the resulting bounded measurable matrix coefficients against the POVM. Positivity follows by simple approximation. Off-diagonals cancel between signs, each bottom diagonal is retained once and the common diagonal sums with weights Σ n_j²=1. Thus the result is normalized.

The summed quadratic cost is unchanged since σ is diagonal. The linear reward is unchanged since ρ n_j=t_j and m_j sees only its own edge. This proves equality of the reported gains, without claiming equality of the output distributions. Apply this to an attaining posterior record from [TD1851B](../phase-1851-transition-duality/DUAL.md), applicable by the separate square bounds and real Riesz argument of [ES1852C](../phase-1852-entropy-star/STAR.md). The transformed gain already equals F. The operation changes the measuring apparatus and need not be a classical postprocessing. It need not preserve individual error budgets or a componentwise report cap.

## SA1856B · PROVED · Exact operator allocation
Represent σ by its separate column vectors c,b_j as in SO1855B (use a common standard form). Write a_j,d_j for the ideal off-diagonal score columns on bottom j and top respectively. They are limits of x b_j and x* c along a common bounded-operator approximating sequence per j, without requiring uniform operator norm. Indeed removing other entries preserves the linear reward and drops their squared column costs. Completing the square in the real closure gives I_j=||a_j||²+||d_j||².

Then C is exactly the infimum over B-valued POVMs E_j and bounded y_j in B of

    Σ_j [ ⟨a_j,(1−E_j)a_j⟩ + ||y_j b_j−√E_j a_j||²
                         + ||y_j* √E_j c−d_j||² ].                  (1)

For achievability embed the top by the isometry with components √E_j. Measure the disjoint Hermitian pairs with upper blocks y_j. Expanding the error on all columns gives (1). For the converse use finite records approaching F and A. In branch j the effects sum to diag(E_j,1). They factor as this diagonal square root sandwiching a POVM on its support. Indeed each effect is dominated by the sum and defines a bounded positive form on the range of its square root, extending by continuity. The resulting contraction belongs to the corner algebra by commutant invariance. The contractions sum to the support and may be completed on the kernel at report zero. The normalized second moment dominates the squared first moment by the POVM Schwarz inequality. Replacing the first moment by its off-diagonal part leaves the linear term unchanged and drops the diagonal square costs in the diagonal state. Its upper block is y_j. Thus the corresponding disjoint spectral measurement is at least as good. Taking the limit proves equality.

Equivalently take invertible E_j only and set X_j=√E_j y_j. The objective becomes

    Σ_j [ ||X_j b_j−a_j||² + ||X_j* c−d_j||²
                + ⟨X_j b_j,(E_j⁻¹−1)X_j b_j⟩ ].                 (2)

Indeed mix any allocation with the uniform one and keep y fixed in (1) for norm convergence. The combined bottom quadratic is convex jointly by the supremum formula for ⟨v,E⁻¹v⟩ over test vectors z of 2 Re⟨z,v⟩−⟨z,Ez⟩. This is an infimum statement for bounded blocks. A gives actual record attainment separately.

## SA1856C · PROVED · Universal converse
Put M=Σ||a_j||² and L=min_E Σ⟨a_j,(1−E_j)a_j⟩. For d≥2,

    L ≤ C ≤ (√(M−L)+√((d−1)L))² − M ≤ 2√((d−1)ML)+(d−2)L.

The lower bound is immediate from (1). For each fixed invertible allocation, use the ideal approximating sequences in (2). This eliminates both residuals and leaves Σ⟨a_j,(E_j⁻¹−1)a_j⟩. For an optimal classifier P choose E_j=β1+(α−β)P_j where α+(d−1)β=1 and α,β>0. Functional calculus and the scalar chord bound give E_j⁻¹≤P_j/α+(1−P_j)/β. Thus C≤(M−L)/α+L/β−M. Minimize by allocating α and (d−1)β in proportion to √(M−L) and √((d−1)L), using a limit for zero weights. If M=0 both losses vanish. For d=1 both are zero by definition.

In particular C=0 iff L=0 for **every** coupling of the star labels. This is a score-vector criterion. The stronger input modular projection identification in [1854](../phase-1854-synchronized-support/SYNC.md) still requires its support hypotheses. For M>0 the converse is dimension dependent in the number of directions only, with no trace, port dimension or minimum eigenvalue parameter. In the entropy model M≤Σ D_Aj, giving a usable replacement scale.

## SA1856D · PROVED · No better uniform power even for synchronized labels
Take three classical atoms with reference s uniform and alternatives

    r₁=(ε, 2/3−ε, 1/3),    r₂=(1/2, 1/3, 1/6),     0<ε<1/12.

Use synchronized uniform u and v=1−u. All entries are faithful and total entropy is bounded by 2 log 3. Only atom one has both directions active. There put p=u/3, q_j=v r_j(1). By SO1855C the separate gains and bottom masses at this atom are

    I_j=u(r_j(1)−1/3)²/(p+q_j),     B_j=I_j q_j/(p+q_j).

Thus M is bounded above and bounded away from zero by integrating B₂ on [1/3,2/3]. Since I₁≤1/3 and q₁≤ε, L=∫ min(B₁,B₂) du ≤ (1/3)∫ min(1,3ε/u) du = ε(1+log(1/(3ε))).

On that interior interval B₁≥c ε and B₂≥c for an absolute c>0 by the displayed fractions (p≥1/9, p+q_j≤1 and both absolute changes ≥1/6). For any allocation w to port one and 1−w to port two the exact local loss is

    B₁ (1−w)(p+q₁)/(pw+q₁) + B₂ w(p+q₂)/(p(1−w)+q₂).

If w≥√ε the second term is at least c√ε. Otherwise 1−w≥1/2 and pw+q₁≤2√ε so the first is at least c√ε/36. Integration gives C≥c√ε/108. Therefore C/M cannot be bounded by K(L/M)^γ for any γ>1/2 with fixed finite K even for two directions. This establishes the optimal power, leaving the best coefficient and possible logarithmic refinement for this specific coupling open. No priority or experimental claim is made.

## SA1856E · PROVED · Sharp envelope for general stars
For fixed d≥2, M>0 and 0<L≤M(1−1/d), the first upper bound in C is the exact supremum among general stars. The range follows from the uniform classifier. Use scalar ports with common mass P=1/(1+dτ), bottom masses Q_j=τP and desired bottom weights B₁=M−L, B_j=L/(d−1) for j>1. Choose twice the real upper velocity D_j=(P+Q_j)√(B_j/Q_j). The diagonal state is faithful for τ>0, so sufficiently small affine perturbations are legitimate local models. SO1855C gives the prescribed weights, classifier error L and exact loss

    min_{w in simplex} Σ B_j [(1+τ)/(w_j+τ)−1].

Whenever w_j=(1+dτ)√B_j/Σ√B_i−τ are nonnegative, which holds for small enough τ, they minimize by Schwarz. The value tends to (Σ√B_j)²−M, the bound in C. For L=0 equality is automatic. In particular the leading coefficient 2√(d−1) in the normalized small-loss regime is sharp in the general class. Here separate Fisher gains diverge as τ decreases. This argument does not assert coefficient sharpness for entropy stars with a fixed total entropy budget.
