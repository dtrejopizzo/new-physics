# A uniform information cost of passive readout
## Correction · 2027-01-01
[PS2529A–B](../phase-2529-paid-scores/LAW.md) supersedes the weight-only tangent for the eighth-order comparison. Impose t₄=0 as well as t₂=0 by moving the interior atoms. Two A exchanges fit at eight and the additional block then has zero derivative. The coefficient and bounds are unchanged under the unknown-law model.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [PG2521](../phase-2521-passive-gap/LAW.md), [PG1456A](../phase-1456-passive-gap/FINAL-MEMO.md). The branch reduction carries over. The replacement inequality below uses the disjoint CC and BB A strings and a positive diagonal penalty absent from a bare compactness argument.

## AB2522A · CONDITIONAL · Readout
Keep the iid nominal source, fixed s, one eight-rail bundle and the unit mean tangent of PG2521B with q=−1, t₁=−m₁ and t₂=0. Allow arbitrary finite vacuum and fixed Slater inputs independent of the unknowns, mixtures with known randomization, passive one-body unitaries, resolved individual occupations and classical feedback. Refine each branch down to final occupation words, exposing discarded modes and settings. Refinement increases or preserves directional Fisher information by Cauchy. As in PG1456A, pulling a determinant back through a passive unitary preserves wedges. Empty occupation projects each factor to the orbital complement. Occupied projection contracts then wedges back that orbital. Contraction preserves a single wedge by choosing a basis with at most one overlapping factor. Contracting all input ancilla orbitals and projecting onto system modes therefore gives a possibly unnormalized determinant, or zero. Fresh ancillary inputs on a fixed branch can be placed at its beginning. Thus the eight-particle effects have vectors v resolving identity on the entire system eight-particle space, even outside source support. No bound on branch count or ancilla dimension enters. Coherent joint processing of different bundles is excluded.

## AB2522B · PROVED · A frame constraint
Work at positive survival η<1 with eight-sector matrices divided by η⁸. In each PG2521C block B let X be CC and Y_j be BB A_j. Let d_j be the real coefficient of i in the X,Y_j derivative (here d denotes an entry, not a harmonic index). Other derivative entries vanish apart from adjoints. For each orbital a of A_j and row x of X put
    U=X−x+a,    V=Y_j−a+x.
U has a complete C, a three-orbital C and a single A orbital. It fixes the pair, species, j, x and a uniquely. Its scaled weight is
    p=w³(1−η)⁴ p₀⁵
from losing one C and three A orbitals with the five other rails empty. U is isolated: partial strings have no transitions and flipping the single complete C to B cannot be balanced by vacuum to A. Thus these noise rows are diagonal, have zero derivative and never overlap any other block's noise. V need not be supported.

Write v_T for the amplitude of a word. Row expansion of the a row of Y_j in the X basis gives
    |v_X v_Yj| ≤ Σ_x |v_U v_V|.
This follows by Cramer's rule and continuity at a singular minor. Average over all four choices of a. Define P_v as the scaled probability from B alone, N_v=p Σ_{j,a,x}|v_U|² and D_v the derivative of P_v. The derivative is bounded by 2Σ_j |d_j v_X v_Yj|. Hence for any real scores t_v,
    |Σ_v t_v D_v|² ≤ H_B Σ_v t_v² N_v,    H_B=8 Σ_j d_j²/p.
Indeed the averaged triangle bound has factor 2/4. Apply Cauchy to √p |t_v v_U| and |d_j v_V|/√p. For every indexed V, Σ_v |v_V|²=1 by completeness, counting 32 terms per j even when V lies outside support. This last identity prevents rare branches with very large unsupported minors from avoiding the penalty.

## AB2522C · PROVED · Combining the two constraints
Let C_B be the scaled block score norm from the exact finite-η Sylvester equation. Then
    |Σ_v t_v D_v|² ≤ C_B Σ_v t_v² P_v
by effectwise score Cauchy and completeness on the block. Choose t_v=D_v/(P_v+N_v), zero at zero denominator. The left side in both bounds is the square of F_B=Σ_v D_v²/(P_v+N_v). Add the bounds after dividing by their constants. This gives
    F_B ≤ C_B H_B/(C_B+H_B)
with zero understood for a vanishing derivative. For the full record, Cauchy for the sum of block derivatives with denominators P_v+N_v gives at most Σ_B F_B, since unused probability is nonnegative and the noise sets are disjoint. Separating denominators here is an upper bound on the original record. It does not grant independent physical measurements of X and Y.

## AB2522D · NO-GO · Uniform leading separation
Lower sectors carry zero along this tangent and higher ones cost O(η⁹) uniformly by PG2521B. Efficient information minimizes over nuisance additions, so this one tangent suffices for an upper bound. Taking the limit of the finite block constants gives
    limsup_{η→0} sup_passive Jμ,record / η⁸ ≤ Σ_k n_k F_k H_k/(F_k+H_k),
where n=(24,64,24), F_k=F_k(−1) from PG2521C, and H_k=8 Σ_j D_Xj²/w³ with its limiting real skew entries. Every positive F_k contributes strictly less than itself. The bound holds for networks changing with η, since only source constants enter. Classical adaptation across independent bundles also obeys the per-bundle bound by conditioning on the past: conditional scores have mean zero so their variances add. The efficient single-parameter spectral readout of PG2521C escapes the determinant restriction. The inequality gives no non-Gaussianity certification from one outcome distribution and no assertion about an interacting medium.

## AB2522E · NUMERICAL · Rational certificate
[Control](checks/control.py) extends the PG2521 rational system and enumerates all 21,504 distinct U strings. At tan(s/2)=1/10 the upper coefficient is at most 1.570705 and the fractional deficit relative to the unrestricted coefficient is at least 0.082041 by direct rational division before rounding. See [output](experiments/control.txt). These are asymptotic local information bounds. Neither the exact passive optimum nor a measured success probability follows. Priority open.
