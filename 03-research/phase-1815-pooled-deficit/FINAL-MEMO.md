# CLOSED · Extensive Fisher loss and a sharp allocation regime

## Record check
[Design](DESIGN.md), [screen](bibliography/). [1417](../phase-1417-fixed-interferometer/FINAL-MEMO.md) already treats extensive loss on a different correlated train. Reopen [1814](../phase-1814-loss-flags/FINAL-MEMO.md) to sum its missing-mode tests for the independent aperture family. The sharp allocation regime and exact Gram coefficients are extensions after design. Priority OPEN.

## PD1815A · PROVED · Dual certificate for restriction

Take N copies of LF1814A, m≥2. In each copy the two disjoint m-rail determinants A,B have equal populations and real coherence x/2. The aperture restricts identical positive compact-band chiral packets on orthogonal rails, with vacuum loss of common transmission 0<η<1. At x=0 the state ρ is diagonal. A nonempty subset of j orbitals in one branch has weight η^j (1−η)^(m−j)/2 and vacuum has weight (1−η)^m per copy. The score S sums local swaps L between A and B, zero on all other local words. Put h=η^m/2 and r=η/(1−η). Full directional Fisher information is 2Nh. Rephasing gives the same conclusion separately for every diameter.

Allow any fixed passive pooling and vacuum extensions retaining k≤2mN modes, followed even by arbitrary collective measurement on those modes. The direction and state are gauge invariant, so average the effects over number rotations without changing the law. Use a finite outcome partition and let T be the sum of these pulled-back effects weighted by their classical scores at zero. The effects commute with annihilators of every orthogonal mode because they are even. For X=S−T,

    ||X||ρ² ≤ 2Nh−I,    ⟨Y,Z⟩ρ = Tr ρ Y*Z.

Indeed Tr ρ ST equals the classical Fisher information I since ρ commutes with S. The second moment of T is at most I by summing (score−T) effect (score−T) over outcomes. Arbitrary records follow by taking increasingly fine bins of the bounded conditional score (the original score lies in [−N,N]). Only a finite span of input and measured modes is needed.

There are d=2mN−k orthonormal signal modes missed by the retained plane, by dimension. For a missed annihilator b=Σ u_i a_i with unit coefficient vector, [X,b]=[S,b]. Write C_i=[S,a_i]=−a_i L on its copy, with the fermionic ordering understood. The latter identity holds on support, since annihilation leaves no intact word there. The C_i are orthogonal in state norm with squared norm h by the diagonal weights and the distinct holes after a swap. Therefore

    hd = ⟨Σ_ij P_ij G_ij, X⟩ρ,
    G_ij = C_i ρ a_j* ρ⁺ − a_j* C_i,

where ρ⁺ denotes the inverse on support and zero elsewhere, and P_ij=Σ_b u_i conjugate(u_j) is a rank d projection. This follows by cycling the trace in ⟨C_i,[X,a_j]⟩ρ. Annihilation preserves support, so the support projection inserted by the inverse removes no contribution. Creation in the second term must be allowed to leave support.

## PD1815B · PROVED · Gram law

For arbitrary complex coefficients H the squared norm of Σ H_ij G_ij divided by h is exactly the sum of

* |Tr H_bb|² for each individual m-orbital branch block b,
* (1+r)|H_ij|² for each ordered opposite-branch pair within one copy,
* (1+r/2−r²(1−η)^m/4)|H_ij|² for each ordered pair across distinct copies.

Here is a direct occupation proof. Within a copy the second term acts only on intact inputs. After the swap, refilling the hole gives the same swap on a given input for every diagonal index in that branch. Other same-branch creations vanish. Opposite-branch creations give distinct moved words for each fixed input. Each such transition has weight h. The first term acts only on a branch missing exactly j, fills it with weight ratio r, swaps and removes i from the opposite branch. Its squared contribution is r² h/r. Distinct transitions are orthogonal because the input determines the hole and the output determines the removed index. This term and the preceding intact transitions have disjoint input charges. Local contributions from distinct copies are orthogonal since each changes the local word.

Across copies the ordered charge change identifies donor and recipient. For fixed input the swapped donor hole and added recipient index distinguish every nonzero output. Odd anticommutation makes the two terms add in amplitude. The donor contributes h. In the recipient let q be the ratio of the raised word weight to the original one, zero if the raised word is outside support. Sum over words with j vacant. Their total weight is 1−η/2. The weighted sum of q is η/2 by deleting j from every occupied word. The weighted sum of q² is rη/2−r²(1−η)^m/4 because the nonzero ratio is r except when raising vacuum, where it is r/2. Expanding (1+q)² gives the stated factor. These transitions are orthogonal to the charge-preserving ones. This proves the formula without assuming independent classical output counts.

## PD1815C · PROVED · Cost and allocation

Cauchy–Schwarz on each block trace bounds the Gram form by h M ||H||²_F where M=max(m,1/(1−η)). Since ||P||²_F=d, the dual certificate gives

    Nη^m − I ≥ η^m (2mN−k)/(2M).

For d=0 use nonnegativity. Recorded random planes independent of the signal obey the averaged bound. Discarding fraction f of the modes costs at least fraction f min(1,m(1−η)) of full directional information. At η=.8, m=2 and half discarded, at least 20 percent is lost for every N. This is a floor on loss, not a predicted optimum.

If η≤1−1/m then I≤η^m k/(2m). For k divisible by 2m this is exact. Retain all rails of k/(2m) copies, ignore the rest and count both balanced outputs in every pair as in LF1814A. For other budgets rounding down loses less than one full copy of information relative to the bound. Consequently at every limiting retained fraction the optimal information fraction equals that fraction in this regime. This identifies an optimal allocation without asserting uniqueness.

The linear allocation law cannot hold for all η. At half budget, measuring m outputs on every copy gives N(η/(2−η))^m by LF1814C, beating concentration when η>2−2^(1/m). At η=.8 and m=2 it retains 25/36 of full information, while the upper bound is 4/5. The sharp intermediate frontier, within-batch feedback and nonvacuum background remain open.

## PD1815D · NUMERICAL · Independent check
[Code](checks/local.py) builds signed occupation transitions directly on two copies for m=2,3 at η=1/2,4/5 and checks every Gram entry, including zeros. The first trial incorrectly subtracted r(1−η)^m/2 for the vacuum correction and predicted 11/8 instead of 23/16 for indices (0,4) at m=2, η=1/2. Squaring the actual ratio gives the correction in B. [Final output](experiments/local.txt). No empirical or priority claim. Next test whether coherent pooling beats independent allocation in the high-transmission regime.
