# A fixed-law criterion for beating passive alignment
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DB2434](../phase-2434-differential-bypass/LAW.md) for fixed correlated phase laws. The criterion concerns the rate of the entire continuum experiment, with a finite variational test.

## PC2435A · CONDITIONAL · Experiment
Keep DB2434A's single diagonal pulse, four selected signal modes, one vacuum orbital, arbitrary preassigned passive input and output rotations, clean passive alternatives and matched pilots. Assume a fixed known iid joint law of (ξ,χ,η) on that box. Write X=Nb², q=4s/(8s+3), V=X^(−q), and U as in FM2424E. Work along any sequence X→∞ with U=o(V), for example FM2424F's s=1/8 sequence. The comparison is minimax squared pairing orbit risk against passive order V. Such a regime requires s<1/4. It is not a fixed-visibility claim.

## PC2435B · PROVED · Finite variational test
For each normalized output determinant w on the five orbitals let E be the averaged pulled-back two-particle projector. If w_i are its orthogonal components LL,LR,RR,CL,CR, then E=Σ_ij G_ij w_i w_j* with G=E_noise[zz*] and
    z=(i exp(iξ),1,i exp(−iξ),exp(i(χ+η)),exp(i(χ−η))).
For any orthonormal four-frame h,p,j,r in the same space, abbreviate exterior products by juxtaposition. Define
    K=⟨hp,E jr⟩,   L=⟨hj,E hj⟩+⟨hr,E hr⟩,
    S=sup |K|²/L
over all frames and w, with 0/0 zero and positive/0 infinite. These use only G. The theorem is that risk is o(V) exactly when S is infinite. Finite S gives order V. A single frame with zero L and nonzero K suffices for order U. Infinitude alone is not claimed to imply order U.

## PC2435C · PROVED · Necessity survives compression
Suppose S finite. After any input loading the projected incident vectors for the star center, partner and two clique indices need not be orthogonal. For arbitrary vectors h,p,j,r of norm ≤1 the same definitions obey
    |K|² ≤ C(1+S)L.
Here are details. Normalize h first since both sides scale quadratically, omitting h=0. Subtract h components from j,r, writing the results j₀,r₀. The difference jr−j₀r₀ is a sum of hj,hr with coefficients bounded by one. Its E-seminorm is ≤√(2L). Since E is a positive contraction this changes K by at most that amount. Apply a two-column unitary to j₀,r₀ to diagonalize their Gram matrix. This preserves L and changes the wedge only by a unit scalar. Write the resulting columns as aJ,bR with J,R orthonormal in h-perp and a,b≤√2. If either is zero the remaining transfer vanishes. Split p into components along h,J,R and their orthogonal complement. After multiplication by ab, the J,R contributions to the transfer are bounded in modulus by b√L and a√L respectively by positive Cauchy. The final term is bounded by
    ab √(S(⟨hJ,E hJ⟩+⟨hR,E hR⟩)) ≤ √(2SL)
using the normalized complementary component. Squaring the sum proves the claim.

Use the AP2423 sign lower family. For one cross transfer map the incident star partner subspace and opposite clique one-body subspace into the five slots by the input partial isometry, denoting the maps by P,Q and the mapped star center by h. Their norms are at most one and ranks at most four. Isotropy of the independent random directions gives the expected squared transfer amplitude as
    (DL_c)⁻¹ Σ_{i,l<n} |⟨h(Pe_i), E (Qf_l)(Qf_n)⟩|²,
where L_c is clique dimension in pair coordinates and the basis vectors range over the two incident one-body spaces. This is a squared Hilbert–Schmidt norm divided by DL_c, so choose right singular bases even if the original signs were real. At most four indices per space remain. The preceding bound controls the sum by C'(1+S) Σ_l ⟨h(Qf_l),E h(Qf_l)⟩. The latter sum without the constant, divided by 64m, is a baseline contribution from split singles, m being the clique one-body dimension. The reverse transfer is identical with rails exchanged. Thus the mean cell chi-square is O((1+S)b²t⁴/D^(3/2)) including both signs of the Hermitian perturbation. Empty, single, higher and clean passive records obey DB2434E's bounds without the residual denominator. AP2423C testing now gives order at least V for fixed S. Passive counting supplies the upper bound.

## PC2435D · PROVED · Sufficiency without an attained optimizer
Fix any frame with K nonzero. Load the random star and clique probes into hp and jr, use the selected determinant indicator and JX2428D's five phases. Divide by K to restore the cross mean. The phase-averaged split effect is bounded by twice the partner split projector plus 2L times the distinguished split projector: apply squared triangle to the square root of the positive effect and bound the latter compression by its trace. Thus by DB2434B and SN2425B the projected second moment is at most
    C(D+L D^(3/2))/|K|²
with C independent of the frame. The unchanged estimates of AP2423E and HS2422F yield the upper bound
    C' [U + (X |K|²)^(−2s/(4s+1)) + (L/(X |K|²))^q]
by imposing the two extra cutoffs in SN2425B with contrast |K| and split coefficient L. If L=0 omit the second cutoff. For fixed K the middle term is o(V) because 2s/(4s+1)>q. Thus limsup of minimax risk divided by V is at most C'(L/|K|²)^q for every such frame. Infinite S makes this zero, without exchanging a noisy optimizer with a limit. For L=0 the middle term is also O(U) by comparison with the hidden-support term. The arbitrary retained-effect bound proves matching order U.

## PC2435E · PROVED · A checkable obstruction
If G is positive definite, S is finite. Indeed the projected mass along any fixed pair vector y is ≥λ_min(G) Σ_i |⟨y,w_i⟩|² and ≤5 times that sum. Apply DB2434D's passive torus product argument with the star projection onto hp, clique projection onto jr and mixed projection onto span(hj,hr). Thus the product of the two coefficient energies is bounded by a universal constant times the mixed energy. Positive Cauchy gives S≤C/λ_min(G). This implication does not classify every singular G.

## PC2435F · PROVED · Identical marginal noise laws, different rates
Choose c=1/20, a=1/50. Let ξ be uniform on [−a,a], η independently fair on ±a and χ marginally fair on c±a. In the first law χ is independent of both. DB2434D's argument gives positive definite G: averaging the independent χ yields factor 1−cos a>0, the three ξ functions are linearly independent on the interval and the two η functions have Gram minimum 1−cos(2a)>0. Hence the first law has order V.

In the second law put χ=c−η. Then CL phase is fixed at c. Choose h=L↑, j=R↑, p=(R↓+C)/√2, r=(R↓−C)/√2. Measure the output determinant
    (h+j)/√2 ∧ (R↓+exp(−ic) C)/√2.
The pulled-back h part is hp/√2, so L=0. The jr amplitude is (i exp(−iξ)−exp(−2iη))/(2√2). Consequently |K|≥(√2−3a)/4 by the chord bound. Order U follows. This example matches the three individual distributions of ξ,χ,η, not the distributions of the two physical combinations χ±η. No change of detector budget or state class was made. The strict comparison is between optimized procedures for two noise laws, not an assertion that every input benefits.

## PC2435G · NUMERICAL · Controls
[Exact controls](checks/control.py) verify the torus minor inequality and the locked-phase algebra on rational grids. The theorem does not establish experimental feasibility, novelty or a universal uncertainty principle.
