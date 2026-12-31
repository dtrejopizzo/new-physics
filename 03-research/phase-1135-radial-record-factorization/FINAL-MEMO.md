# CLOSED · Radial records on replicated rail spectra

## Record check

Reopen [1134-2](../phase-1134-centered-prefix-columns/FINAL-MEMO.md) without inverse weights. Combine the [1082](../phase-1082-coherent-purity-frontier/FINAL-MEMO.md) tetrahedral decision with a scalar quadratic estimate as in [1130A](../phase-1130-affine-posterior-sector/FINAL-MEMO.md). Here the three scores need not commute or have affine dimension one. [Checks](checks/) and [search](bibliography/) have separate scopes.

## RRF1135A · PROVED · Exact common-record value

In finite dimension suppose the mean is I₃ tensor W, W>0, and signed moments are c C_ij tensor A for i<j, where C_ij are symmetric matrix units, 0≤A≤W, c=1/8. Normalize neither the sector nor its trace. Set r=2c/√3 and

    X=2r ∫₀^∞ exp(−sW) A exp(−sW) ds.

Then 0≤X≤rI and WX+XW=2rA. For any report x in the three-dimensional cube let t=||x||. The operator c Σ x_ij C_ij is ≤rt I since on a unit vector z the squared length of the three expectations before c is ≤4 Σ_{i<j}|z_i|²|z_j|²≤4/3. Thus the exact deficit from the optimal explained payoff for a POVM E is

    ∫ Tr E(dx) [ I₃ tensor ((t−X)W(t−X))
       + 2(rt I₃ − c Σ x_ij C_ij) tensor A ].

Indeed expansion gives 3 Tr XWX minus the payoff. Both terms vanish on the following product effects. Measure X spectrally, and independently on the rails use vv*/4 for the four sign vectors v with product +1. These effects sum to identity. For eigenvalue t report x_ij=t v_i v_j/√3. The angular operator has eigenvector v at eigenvalue rt and the cube constraint holds. This proves optimality and characterizes equality by support in both kernels almost everywhere. Also

    Tr X = r Tr(W⁻¹ A) ≤ r rank A

by tracing the Sylvester equation against W⁻¹. The trace estimate will control false reports without a bound on the condition number. The rank argument applies also with a spectator tensor factor by inserting its positive weight in both W and A and taking X constant on it.

## RRF1135B · PROVED · Exact reduction of the dephased experiment

Use the equalized [1109](../phase-1109-false-tail-floor/FINAL-MEMO.md) matched preparation experiment with arbitrary [FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) orientation and dilute quasifree sea Tr G=o(1). Require the register B to reduce G. On first ports H+T suppose the collected odds are (I₃ tensor F₀) direct sum F_s, with head vectors e_i tensor h for one unit h. The extra summand consists solely of tails. All eigenvalues may vary freely subject to the collector and dilution. There is no small cyclic-space assumption.

Remove the O(δ²) selected diagonal as in [1111B](../phase-1111-correlated-head-cluster/FINAL-MEMO.md). The remaining dephased input has the same uniform independent register for every label. Hence the one-first and one-register sector reduces the dephased moments by separate number symmetry, and the register factor is a common one-particle output R_B≥c₀ I_B/D. This follows by conditioning on an incoming basis particle and using the odds update and uniform positive vacuum determinant as in [1132B](../phase-1132-sparse-tilt-obstruction/FINAL-MEMO.md).

Write F for the full first-port odds, d=det(I+F)⁻¹, n=(I+F₀)h and t₀=1−p⟨h,n⟩. For a unit incoming rail vector z the one-first output is exactly

    d [t₀ F + p zz* tensor nn*],

extending the tensor term by zero on spectators. This is the rank-one determinant update of 1133B. For absent first input the output is d F. Let a=3/4 be head mass and b=(n_env−M)/(4n_env) the unselected mass with n_env the FTS5 tail count. The head mean and signed inputs are a I₃/3 and ac C_ij/3 by the Jordan construction. The missing-first contribution has zero signed mass. By linearity the tensor sector has precisely the structure of A with

    A=dpa nn*/3,    W=d(b+a t₀)F₀ + A,

and the common R_B on both. The spectator sector has zero scores and optimal report zero. In particular the radial measurement is shared over every register mode even when their noise differs.

## RRF1135C · PROVED · Aperture cost

Let g=min spec G, h_def the truncated dephased payoff deficit, Q the POVM second moment of the report norm squared. Write X₀=I₃ tensor X extended by zero on spectators. Since W and the spectator mean dominate a constant times gI, A and B give on the one-one sector

    Tr ∫ (t−X₀ tensor I_B) E(dx) (t−X₀ tensor I_B) ≤ C D h_def/g.

Here E is the compressed POVM. The global deficit dominates the compressed one because the dephased blocks reduce. Embed V in this sector. By its first partial density P_T/D and rank A=1,

    Tr V*(X₀² tensor I_B)V / D ≤ 3 Tr X²/D² ≤ 3r²/D².

Applying the squared triangle inequality to the square roots of the effects gives q=Tr V* Q V/D ≤ O(h_def/g + D⁻²). By 1109D the coherent increment is O(t_sig √q)+o(t_sig), t_sig=δ/128. Optimizing against −h_def and restoring the selected diagonal gives an upper bound o(δ)+O(δ²/g). Positive linear contrast requires g=O(δ). Interpolation in 1109B and [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) imply R_edge=Ω(log(1/δ)), S=Ω(M). This is a necessary order for matched preparations only.

## RRF1135D · NO-GO · Necessity of the previous budgets

Take m=floor((M+3)/3), F₀ diagonal with entries 2^(−D−j), 1≤j≤m, h_j=1/√m. Assign odds D⁻² to register and leftover spectator modes. Trace dilution holds. The [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) interval realization applies as the minimum after conversion exceeds its initial leakage. Each triple eigenspace has head projection squared norm 1/m for every unit vector. Thus even with arbitrary choices in ties and o(M) deletions, exponentially many units of inverse weight remain (each surviving coordinate with j≥m/2 contributes at least 2^(2D+m)/m). The dyadic count is at least m. Moreover any reducing space containing the heads contains all triples by polynomial interpolation. Neither 1134, 1133 nor the small-cluster argument applies. Part C still holds. This refutes necessity of those proof budgets within the stated class.

## Next decision · OPEN

Does a comparable trace estimate survive unequal rail spectra where a common radial measurement need not attain the angular bound? Arbitrary register exchange, non-dilute backgrounds, hardware and priority remain open.
