# Separating readout loss from the curvature deficit

## Record check

[Design AQ](DESIGN.md), [AD](CLASSICAL-LABEL.md), [AJ](WEIGHTED-GAP.md), [AN](ENERGY-RATE.md), [AP](FIXED-DEFICIT.md), [source log](bibliography/). Reopen 1828-42 under a fractional constraint. The finite moment realization emerged during the analysis. Priority open.

## Definitions

Use finite lists of finite-curvature normal velocities and a shared classical readout on an arbitrary accessible algebra. Write W for the sum of individual symmetric score variances, K for summed least entropy curvature, F for the actual classical Fisher trace, I for AD's rotation-labelled squared recovery error. Normalize W=1 by common rescaling. Distinguish

    L=1−F,        Γ=K−F=(K−1)+L.

L is the fraction lost relative to the sum of the separately available score informations on the input. Γ is measured in the same units but need not be a fraction in [0,1]. A lower bound on either loss is not a lower bound on retained information.

## EC1828AQ · PROVED · Exact upper envelope at prescribed K and F

For fixed finite K≥1 and 0≤F≤1, the supremum of I over all such models and measurements equals the following finite variational problem. It remains equal when the measurement must maximize F in a specified accessible algebra allowed to vary with the model. Full access is not required. Use at most five triples (u_i,x_i,y_i) with u_i≥0 finite and x_i,y_i real. All functions g,h,v below are AD's functions at u_i. Maximize in the sense of supremum

    Σ (x_i²−2h_i x_i y_i+v_i y_i²)

subject to

    Σ x_i²=1,    Σ g_i x_i²=K,    Σ x_i y_i=Σ y_i²=F.

### Upper reduction

On the real score space take the spectral resolution of the absolute half-log modular frequency. Compress this projection measure to the pair of columns (x,y) from AJ, summing over directions. This is a positive real two-by-two matrix measure. Relative to its trace measure split its measurable positive square root into columns. Thus integrals of the displayed quadratic monomials are represented by scalar pairs. Initially the last squared norm integrates to F−D. Append an atom (0,0,√D), restoring that constraint and increasing the objective by D≥0. The first four moments and the augmented objective are integrable by finite K, bounded h,v and Cauchy–Schwarz.

For clarity, normalize each nonzero pair to unit Euclidean length and absorb its squared length into the measure. Its mass is now 1+F. The five moment coordinates (x²,gx²,xy,y²,objective) lie in an affine space of dimension at most four since x²+y²=1. Their barycenter belongs to the convex hull, even for unbounded g. Indeed separation places it in the closed convex hull. If on a relative supporting hyperplane the nonnegative distance to the plane integrates to zero, so restrict to that plane and repeat in smaller dimension. In the relative interior a small enclosing simplex can be approximated by convex-hull vertices while still enclosing the point. Affine dependence eliminates redundant points from any finite combination until at most five remain. Absorb the masses back into the pairs.

### Converse with one binary record

For all indices with y_i≠0 orient both coordinates so y_i>0. Use qubit blocks with positive reference weights p_i summing to one on these indices, each with diagonal odds exp(2u_i). Let the prediction observable be √F X in every such block, X transverse Pauli. To match y_i exactly choose p_i=y_i²/F. Set the score in that block to x_i X/√p_i. Then the common binary measurement has posterior reports ±√F by Σx_i y_i=F. For indices with y_i=0 and x_i nonzero, append independent tensor qubits with the indicated odds and add x_i X on that tensor factor to the score. Their conditional means vanish. For F=0 use just these independent qubits and the trivial record. All scores are centered, and symmetric multiplication by the faithful reference defines a valid tangent. Block weights cancel from modular ratios within blocks. Independent centered columns are orthogonal even after modular multipliers, by the invariant product reference vectors. Thus all five coordinates are realized exactly. Reading the binary algebra is optimal within it. Two independent replicas with scores divided by √2 give two distinct questions with the same totals. This construction does not force a prescribed commutator.

## EC1828AR · PROVED · Exact small-loss slopes

Put C=C_* of AD. For J equal to Γ or L let G_J(ρ) be the infimum of C−I/Γ over the AQ class with J≥ρ>0. Then

    G_J(ρ)=s_J ρ+o(ρ)  as ρ↓0.

The same slopes hold for J=ρ exactly. Here is a scalar compact formula. Take the positive zero set Z of AJ's f, equivalently AD's maximizing frequencies. Define on Z

    b=(C−h)/(C−v),  m=b(1−b),  l=(1−b)²,  d=g−1+l.

For probability measures π on Z, use bars for means. Then

    s_Γ=(C−1) min (m̄/d̄)²,
    s_L=(C−1) min m̄²/(d̄ l̄).

All three functions are strictly positive there and Z is compact away from zero and infinity by AD. Both minima exist by the finite-dimensional convex hull of the continuous triple. At most four support points suffice by affine dependence. In particular s_L>s_Γ since d/l is uniformly greater than one on Z.

### Upper construction

Take a minimizing finite π. At its frequencies use pairs √(ε π_i)(1,b_i). Add a zero-frequency pair with x₀=√(1−ε), y₀=(x₀+√(x₀²+4ε m̄))/2. The latter cancels the excess Σ(x_i−y_i)y_i exactly. Thus AQ applies with

    L=ε l̄+(x₀−y₀)²,   Γ=ε d̄+(x₀−y₀)²,
    S=CΓ−I=(C−1)(x₀−y₀)²=(C−1)ε² m̄²+O(ε³).

The last identity uses the null vectors of AD's pencil at the contacts. Either J is locally invertible in ε by its positive derivative at zero. Setting J=ρ proves both upper bounds.

### Lower comparison

It suffices to consider AQ's five-atom models along sequences ρ↓0 with S/Γ=O(ρ), since the reduction preserves both losses and can only decrease S. By AJ, t=√(S/(C−1)) tends to zero, Γ≤Bt and hence Γ=O(ρ), S=O(ρ²). Also Γ≥J≥ρ. Write e_i=y_i−b_i x_i with b extended to all frequencies. AJ gives

    Σ e_i²=O(ρ²),     Σ f_i x_i²=O(ρ²).

Pass to a subsequence on which each frequency has a limit in [0,∞], padding by zero pairs. Away from indices tending to Z, the contributions of (g−1)x², (1−b)²x² and mx² are O(ρ²). Indeed their multipliers are bounded by a constant times f along those indices: at zero use AM's f expansion and 1−b=O(u²), at infinity f/g→C, and elsewhere use continuity. At indices tending to Z, Σ x_i²=O(ρ) since Γ≥Σ(g_i−1)x_i². Write ε for their total squared x mass. Since L=Σ(x_i−y_i)², Cauchy–Schwarz bounds the cross terms with e by O(ρ^(3/2)). Thus Γ and L equal the sums of d_i x_i² and l_i x_i² on these indices up to o(ρ). In particular ε is of order ρ. Passing to a further subsequence the normalized contact weights converge to a probability π on Z. Hence Γ=ε d̄+o(ρ), L=ε l̄+o(ρ).

Finally 0=Σ(x_i−y_i)y_i implies

    ε m̄+o(ρ)=Σ (2b_i−1)x_i e_i + Σ e_i² ≤ ||e||+O(ρ²).

As S≥(C−1)||e||², dividing by Γ J and using J≥ρ proves the lower bounds on S/(Γρ). This argument applies to every candidate subsequential lower limit.

## EC1828AS · PROVED · Optimal physical shifts retain linear order

For full-access Weyl shifts under AN's assumptions, allowing energy to grow, both floor gaps are Θ(ρ) as ρ↓0. AQ–AR supply the lower bounds. In AN's optimal two-mode family W=4V[(1−p)s²+p q²]∼4Vs². With normalized losses the rare-mode weight is asymptotic to s a²/q. Its contributions to Γ and L are respectively this weight times D_{−q} and (1−1/a)². The latter uses the orthogonal prediction projection for the joint spectral record. Low-mode contributions are O(s²) after normalization. Both leading coefficients are positive and the losses are analytic after removing the common powers of s. Inverting either at zero gives the exact prescribed small loss, with energy of order 1/ρ and S/Γ=O(ρ) by AN. This proves order only for full access. The exact slopes in AR allow restricted readout and do not imply those same prefactors for canonical shifts.
