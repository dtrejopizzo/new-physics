# Support versus purity in calibrated trine readout
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1939 A–C](../phase-1939-frame-separation/LAW.md). Reopen 1939-3. Take real unit trine vectors u_i with sum zero, projectors P_i, p=2/3, 0<e≤2/15. The accessible algebra is M₂ tensor A, with common normal ancillary state τ. Use full capture and the 1939 guessing game, equivalently reconstruction of the **flagged** targets. Total attacks are positive submeasures bounded by the original record whose total is ≤eI on this entire algebra. No additional calibrated ancillary space is free. Write S=p(1−2e/3) for the local optimum and V for the supremal worst success under total attacks.

## MA1940A · PROVED · One unused direction suffices
First take A=B(H) with a separable auxiliary Hilbert space. Suppose τ has a nonzero kernel. Let w_j be an orthonormal basis of its support with eigenvalues λ_j>0 summing to one. Pick a unit vector z orthogonal to the joint populated subspace Q=ℂ² tensor supp τ. Use effects |f_ij⟩⟨f_ij| with

    f_ij = √p u_i ⊗ w_j + √((1−p)λ_j) z.

Their sum is the projection onto Q plus |z⟩⟨z| by the frame identity and Σu_i=0. For countably many j the same computation holds by monotone strong summation, grouping triples. Complete by the unused projection. Report i and use uniform fallback. The extra projection never clicks on these inputs. Every deleted subeffect is a scalar fraction a_ij of its original ray. For each i evaluate total domination on the unit vector

    h_i = √p u_i ⊗ (Σ_j √λ_j w_j) + √(1−p) z.

Its squared overlap with f_ij is λ_j. Consequently Σ_j λ_j a_ij≤e. This is precisely the needed budget because the correct probabilities on input i are pλ_j. Wrong deletions only help. Hence V=S with attainment by 1939's local upper bound. The converse there remains valid for countable or continuous labels.

This receiver preserves the refined labels through the loss stage. Merging equal guesses before deletion need not work. A projective implementation of the same compressed effects pP_i tensor I on Q would need at least 3r dimensions for support rank r finite: each of three orthogonal projections must have rank at least r by compression. The refinement needs just 2r+1 joint dimensions. For example r=3 in auxiliary dimension four permits the refinement but not that projective implementation.

## MA1940B · PROVED · Faithfulness precludes attainment
For an arbitrary record and decoder let X_i=∫x_i dG be its three guess effects. Use p_i,q_i,J_i,D₀ of 1939 A. In particular

    D₀=Σ_i τ(⟨u_i^⊥,X_i u_i^⊥⟩),   Σ J_i≤3D₀.

If αX_i≤eI for all i and 0≤α<1/4, the three separate scalar attacks αx_i give, for guaranteed success s,

    s ≤ p(1−2α/3) − (1−4α)D₀/3.

Indeed with b_i=1−α+αq_i the 1939 argument gives sΣ1/b_i≤2−(1−4α)D₀/(1−α). Use Σ1/b_i≥3/(1−2α/3) for the first term and ≤3/(1−α) for the subtracted term. This proof prices private randomization without identifying its outcome.

Taking α=e forces D₀=0 at equality. If τ is faithful, the complementary diagonal blocks vanish by positivity and faithfulness, hence the off-diagonals vanish by Schwarz. Thus X_i=P_i tensor B_i. From ΣX_i=I obtain B_i=pI by applying the matrix functional with density H_i=(4P_i−I)/3, since Tr H_i P_j is the Kronecker delta. Now α=3e/2≤1/5 is admissible, giving s≤p(1−e)<S. Contradiction. This excludes attainment even for faithful normal states of type III algebras.

## MA1940C · PROVED · Quantitative finite-dimensional dichotomy
For finite H with least eigenvalue m (including zero),

    min{m/16128,4e/45} ≤ S−V ≤ mS.

For m>0 each complementary diagonal block has norm at most D₀/m. Write b=√(D₀/m). When b≤1/48 the off-diagonal blocks have norm ≤b by positivity and X_i≤I. Subtracting P_i tensor B_i with B_i the occupied diagonal block leaves norm ≤b+b²≤2b. Summing the three errors and applying H_i (trace norm 4/3) gives ‖B_i−pI‖≤8b. Using the full error 10b would be too large at 1/48. Instead the direct sum error bound b+b² gives

    ‖X_i−pI‖ need not be small, but ‖X_i‖≤p+5(b+b²)≤5/6.

Indeed each B_i deviates by at most 4(b+b²). Thus α=6e/5 in B yields gap ≥4e/45. For b>1/48 take α=e and use (1−4e)/3≥1/7, giving gap ≥m/16128. For the upper bound remove the least populated direction and apply A to the normalized remainder. Actual probabilities mix that law with weight 1−m and the discarded component with weight m, under every common attack. For m=1 the upper bound is trivial. For m=0 apply A directly. Thus for fixed e the penalty is of order m near zero, uniformly in finite dimension. No exact interior value is asserted.

The type I classification follows. A nonzero kernel gives attainment. A faithful finite state gives strict separation. On an infinite separable H a faithful state has eigenvalues tending to zero. Removing one arbitrarily small eigenvalue as above gives V=S without attainment. Equal purity need not imply the same answer: spectra (1/2,1/2,0) and (2/3,1/6,1/6) both have purity 1/2 but only the first attains S.

## MA1940D · PROVED · Properly infinite accessible auxiliaries
Suppose A has two isometries v,w with orthogonal ranges. Then V=S for every normal τ. Indeed q_n=vⁿww* (v*)ⁿ are mutually orthogonal projections, so τ(q_n)→0. Put a=1−q_n. The partial isometry vⁿwa embeds a into q_n. Thus in M₂ tensor A the input corner I₂ tensor a can be enlarged by one orthogonal copy of a inside I₂ tensor q_n. The resulting three copies have matrix units obtained from the two input coordinates and this partial isometry (use the first coordinate for the third copy). Rotate them by the scalar orthogonal matrix with rows (√p u_iᵀ,√(1−p)); row norms are one and distinct rows have inner product zero. Its coordinate projections compress on the input corner to pP_i tensor a. Assign the residual projection to any one outcome. Every deleted subeffect of a projective outcome is ≤e times that projection by compression of the total constraint.

On τ_a(X)=τ(aXa)/τ(a) the projective readout therefore achieves at least S. For the original τ the success changes by at most 2√τ(q_n)+τ(q_n) by splitting off the two discarded terms with state Schwarz and normalizing. The bound applies to each attacked success effect after slicing by P_i. Take n large. This proves the supremum assertion without requiring a density matrix. If the support projection of τ embeds into its complement via a partial isometry the same construction on the support gives exact attainment. For faithful τ part B excludes it. No general necessity of the embedding for nonfaithful states is claimed.

## MA1940E · NUMERICAL · Checks and scope
[Script](checks/control.py), [output](experiments/control.txt). Exact scalar checks cover purity, budget constants and nonuniform weights. The proof uses full calibration even on directions never populated by the signals. A physically restricted calibration family, a hardware implementation, and the optimal penalty at fixed full spectrum remain open.
