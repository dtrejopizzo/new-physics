# An exact ellipsoid for distinct-frequency marginals
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RD1892A–C](../phase-1892-restricted-doublet/LAW.md), [CS1891A](../phase-1891-compressed-spectrum/LAW.md), [CC1890A–C](../phase-1890-coherent-chain/LAW.md), [TC1889B](../phase-1889-tilted-chain/LAW.md). Reopen 1892-2 and 1892-3 for shared parents. Use the same strict binary budgets and scalar ρ,t. The number of observed doublets is independent of the two score labels.

## SF1893A · PROVED · Necessary joint cost
Prescribe finitely many distinct ξ_i in (0,log(1/ρ)). Each observable algebra is a unital M₂ with e₁₂ of flow frequency −ξ_i. Prescribe the state D and signed functional φ on each by diagonal state weights a_i,1−a_i in (0,1), zero signed diagonal and φ(e₁₂)=f_i complex. No cross products between algebras are prescribed. Define x_i+y_i=1 with exp(−ξ_i)=(y_i+ρx_i)/(x_i+ρy_i) and

    m_i=min{x_i(1−a_i), y_i a_i}.

The exact criterion in closure for a common faithful stationary parent satisfying CS1891A (1) is

    Σ |f_i|²/m_i ≤ 1.                                           (1)

For necessity let w_i be the squared norm of the common commutant vector ζ projected onto the pair of frequencies ±ξ_i. Their sum is at most one by orthogonality. The proof of RD1892A now gives negative-frequency squared mass x_i w_i and |f_i|²≤m_i w_i. Pass to limits by continuity. In particular two individually saturating distinct frequencies are impossible. Repeated frequencies need not pay twice, as duplicating an embedding shows.

## SF1893B · PROVED · Simultaneous realization
First set a_i=x_i. Write D=⊗ diag(x_i,y_i), P=⊗ diag(y_i+ρx_i,x_i+ρy_i), with the action by P^(is). Let E_i be the matrix unit e₁₂ in slot i preceded by diagonal sign matrices diag(1,−1) on all earlier slots, with identities elsewhere. Then E_i,E_i* generate a unital doublet and X_i=E_i+E_i* are pairwise anticommuting symmetries. Phases can be assigned by rotating each observed matrix unit. For real nonnegative l_i with Σ l_i²≤1 put

    C=Σ l_i X_i,   φ density = √D C √D,   Z=Σ t B_i l_i X_i,

where B_i=B(ξ_i) of CS1891B. Then C²=(Σ l_i²)I, so the halves of D±√D C √D are positive. Each term satisfies CS1891A (1) by the doublet calculation of CS1891C since all additional signs are diagonal and commute with D,P. Distinct flips have zero diagonal when multiplied, so the observed amplitudes are l_i√(x_i y_i) and signed diagonals vanish.

For arbitrary populations choose l_i=|f_i|/√m_i. Tensor independent resonant spectators as in RD1892B. Rotate each embedding separately inside its doublet tensor its own spectator. The embeddings need not commute, so no joint conjugation is required. Slicing multiplies each amplitude by a factor tending to √(m_i/(x_i y_i)) and realizes the prescribed populations exactly. Thus (1) is sufficient in closure, with fixed phases. The parent can also be tensored with an inert faithful type III spectator.

## SF1893C · PROVED · A common graph lift
The entire list in (1) can also be approached by actual faithful binary stars with C_loss→kh. This is a sufficiency statement for stars. Necessity in A assumes a compressed parent.

Use the chain of CC1890 with H'=H⊗D and the within-level reflection block (−1)^j Z at level j. Its interlevel block is sI with s=√(1−u²), u²=Σ t² B_i² l_i², since Z²=u²I. Use −(−1)^j Z on the matched target. Denote this symmetry by S. We check the seed pH'+qSH'S≥0 without assuming that Z commutes with D.

On one matched pair remove the positive scalar and apply congruence by diag(D^(−1/2),D^(−1/2)). With V=D^(−1/2) Z D^(1/2) and ignoring the harmless alternating sign, the matrix becomes

    p J + q W J W*,    J=diag(I,−ρI),    W=[[V,sI],[sI,−V]].

Here V²=u²I and VV*+V*V=d₀ I where

    d₀=Σ t² B_i² l_i² (x_i/y_i+y_i/x_i).

Indeed V+V* is a real sum of X_i with coefficients t B_i l_i/√(x_i y_i). Square and subtract 2u²I. In a singular value decomposition take paired left and right bases for V. In these same bases V* has diagonal entries u²/v for each singular value v>0 since V*=u²(V⁻¹)*. Thus v²+u⁴/v²=d₀. The top diagonal block is a function of VV*, the lower of VV*, and the off-diagonal is qs(V+ρV*). The right basis diagonalizes VV* as d₀I−V*V. Each resulting two-by-two block has first entry p+q(v²−ρs²)>0 and second entry −ρp+q(s²−ρu⁴/v²). Its determinant is

    (p−qρ)(q−pρ)−pq[(1+ρ²)u²+ρd₀]
    = pq t²(1+ρ)² (1−Σ l_i²) ≥ 0.

For the last equality use TC1889A and B_i²[(1+ρ²)+ρ(x_i/y_i+y_i/x_i)]=(1+ρ)². If u=0 the matrix is already diagonal. This proves positivity, including the boundary of (1).

The upper interlevel cancellation of CC1890B is unchanged because sI commutes with D. The diagonal level products are H_j tensor

    m(p−q)[D ∓ (−1)^j (ρDZ+ZD)/(t(1+ρ))].

Apply the scalar triangular corrections tensor these fixed matrices. After within-block similarity by P^(−1/2) on the left and P^(1/2) on the right, the bracket becomes D ∓ (−1)^j √D C √D by B. In particular all retained diagonal blocks are positive after similarity. The corrections have vanishing trace norms at fixed list size. The two independent column repairs of TC1889B restore exact classifier budgets and equal dual covariances. The tensor product of all slot sign matrices reverses Z and commutes with D,P. Combined with alternating level sign it exchanges labels as in CC1890B, allowing symmetric repairs.

Scale successive blocks by increasingly separated reference weights as in CC1890B. At each finite size choose separation so the summed error from strictly lower blocks in the pricing trace norms is below 1/n. Thus the scaled total tends to 2m(p−q) and ME1864Y pricing as in TC1889B gives the asserted harmonic approach. On the repeated internal matrix algebra the common score densities converge to (D ∓ √D C √D)/2 by the Hilbert–Schmidt estimate of RD1892C: only level zero contributes to the corrected diagonal sum. Use the same internal P on any padding. Finally tensor the finite spectator list by the commuting score and reference construction of RD1892C and apply B. A diagonal sequence suffices by choosing the chain error below 1/n for each spectator choice. No joint sharp measurement of the doublets is inferred.

## SF1893D · PROVED · Linear objectives
For any real nonnegative weights b_i the largest limiting Σ b_i |f_i| in the compressed class is √(Σ b_i² m_i) by Schwarz and B. For a weighted sum of separately optimized shifted equatorial contrasts insert b_i=2U times the priority weight times exp(−w_i ξ_i²) cosh(ξ_i/2), with w_i now the Gaussian width. This is a support formula for separately queried algebras. A common classical record would impose an additional compatibility constraint. The theorem leaves open whether all approaching stars obey (1) without a parent assumption.
