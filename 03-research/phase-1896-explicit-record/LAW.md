# A computable delayed-record tolerance
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ST1895A–D](../phase-1895-stable-record/LAW.md), [BR1894D](../phase-1894-boundary-record/LAW.md). Reopen 1895-3 and 1895-4 by replacing the moment limit with a finite unital completely positive map.

## ER1896A · PROVED · A boundary margin
Keep ST1895 assumptions and task normalization. Let b≥0 have Euclidean norm one, B=Σ b_i and at least two positive entries. Define

    g = max_{i≠j} [b_i b_j (x_i−y_i)]²/(2B).

Then the exact boundary unrestricted optimum V obeys V≥1+g. Use the finite dual optimizer Y of BR1894D and uniform sign strings s. Write X_s=Σ s_i b_i X_i in the canonical factor, H_s={D₀,X_s}/2 and A_s=Y−H_s≥0. Then Tr A_s=V and the mean of Tr A_s(I+X_s) is V−1. Schatten Schwarz and (I+X_s)²=2(I+X_s) give

    mean ||A_s(I+X_s)||₁ ≤ √(2V(V−1)).

The coefficient of s_i s_j in this product is −b_i b_j (X_i D₀ X_j+X_j D₀ X_i)/2. Multiplying the bracket on the right by (X_i X_j)* gives X_i D₀ X_i−X_j D₀ X_j. Tracing down to slot i gives trace norm 2(x_i−y_i), since the other generator only applies a diagonal sign or identity there. Thus the coefficient has norm at least b_i b_j(x_i−y_i). Use V≤B by separate optimization to conclude.

## ER1896B · PROVED · Signed word isometry
Write e=√δ, N=2n, R=max exp(h_i/2), L=Σ 2 cosh(h_i/2). Define positive constants

    c₀=4(4+L+2R)/l₀²,   c_{k+1}=(2R c_k+4)/l₀,   F=N c_N.

Use actual Majorana symmetries G_{2i−1}=X_i and G_{2i}=i(E_i*−E_i). Each distinct anticommutator has state norm at most c₀ e by ST1895A. With any suffix of k generators the bound becomes c_k e. Indeed for the anticommutator times the preceding suffix, the operator norm is at most two. Replace the last generator by the corresponding linear combination of T_i,T_i* divided by l_i, at cost at most 4e/l₀ by ST1895A. Right multiplication by that combination costs at most 2R/l₀ in state norm. This proves the recurrence.

Index an orthonormal basis by subsets S of the N indices. Write U_S for the actual ordered product, and Wv=2^(−N/2) Σ |S⟩ tensor U_S v. This is an isometry. On the subset register define right and left signed toggles R_j,L_j by toggling j with sign (−1) to the power of the number of indices of S respectively greater or smaller than j. Each list consists of anticommuting symmetries by direct sign counting. With Ψ=WΩ,

    ||(R_j tensor I)Ψ−W G_j Ω|| ≤ F e,
    ||(L_j tensor I)Ψ−(I tensor G_j)Ψ|| ≤ F e.

Indeed sort the extra factor from the right or left in each component. At most N swaps cost c_N e each since prefixes are unitary and each suffix has length at most N. Repeated indices cancel exactly. Average the squared component bounds.

For a calibrated joint POVM M_s with margins η_i X_i, η_i≥0, the expectation of Σ_i b_i L_{2i−1} tensor η_i X_i on Ψ is at most one by decomposing into strings and using ||Σ b_i s_i L_{2i−1}||=1. The second estimate and η_i≤1 yield calibrated support at most 1+B F e.

## ER1896C · PROVED · Unrestricted lower bound
Represent the canonical matrix factor by the right toggles, writing E'_i=(R_{2i−1}+i R_{2i})/2. This is a faithful representation by the finite canonical relations. Let τ be its state on Ψ and Φ(A)=W*(A tensor I)W, an actual parent observable since it is a finite linear combination of products U_S* U_T. For ||A||≤1,

    |y_i τ(E'_i A)−x_i τ(A E'_i)| ≤ (F+1/l₀)e = d.

Indeed replace the outer generator acting on either vector by its actual counterpart using B (also for the adjoint). The remaining terms use D(E_i Φ(A)) and D(Φ(A) E_i). Replace l_i E_i by T_i on the outside at cost at most e per term before division. The intrinsic modular identity cancels the resulting weighted terms.

In ordinary tensor coordinates write the density of τ in slot i blocks [[P,Q],[Q*,S]] with E'_i=[[0,J],[0,0]] where J is the preceding sign string. The estimate gives ||y_i τ E'_i−x_i E'_i τ||₁≤d in density notation. Its top left block gives ||Q||₁≤d/x_i≤2d. Pinching all slots therefore costs at most 4nd by telescoping trace contractions. The upper right block gives ||y_i P J−x_i J S||₁≤d. On taking diagonal entries the remaining classical distribution differs from its reset at slot i to independent weights x_i,y_i by at most 2d in ℓ¹. These resets commute, hence

    ||τ−D₀||₁ ≤ 6nd.

Apply Φ to the optimal finite sign POVM. Each normalized component score differs from its canonical value by at most d+6nd: use ST1895B to replace the normalized functional by the symmetrized expectation, B to insert the right toggle, then the trace distance above. Thus unrestricted support is at least V−B(1+6n)d. Combining with A and B, the advantage is at least g/2 whenever

    δ ≤ [g / (2B(F+(1+6n)(F+1/l₀)))]².

This is sufficient, with no optimality claim. The constants depend on the slots but not the parent dimension. The bound pertains to the normalized delayed component tasks, not raw detector accuracy.

## ER1896D · NUMERICAL · Rational control
Take x₁=4/5, x₂=2/3, b=(3/5,4/5), l₀=1/2. These determine distinct interior frequencies for every fixed 0<ρ<1. Use R=2 and L≤5. The [script](checks/control.py) rounds the tolerance down to a power of ten and reports the [guarantee](experiments/control.txt). The small certified radius is a limitation of the estimate.
