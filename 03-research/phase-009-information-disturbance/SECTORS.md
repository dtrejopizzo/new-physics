# Three number preparations calibrate the geometry of two counters

## Record check

Read [the extension protocol](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [word effects](COINCIDENCES.md), [qubit frontier](FRONTIER.md), the [counter review](bibliography/TOMOGRAPHY-REVIEW.md) and [occupation screen](bibliography/MOMENTS-REVIEW.md). The calibration ensemble changes. The one-electron decision ensemble stays fixed. Unlike 007-1 we use occupations of two signal rails, without additional reference tags. The test concerns knowledge of the effects before selecting a task. No measurement data are available.

**CITED ID14a.** Direct precedents in the [source catalogue](../../00-references/occupation-calibration/) include the exact pattern determinant (Launay et al., preprint v5, Proposition 1), Gaussian operator identities (Bravyi, preprint v2, Theorem 1), equal determinants of parity blocks for unitary matchgates (Jozsa and Miyake, preprint v2, p. 2), count-distribution overlap (Averin and Sukhorukov, preprint v2, p. 2) and measurement ranges up to symmetry (Dall'Arno et al., preprint v3, Theorem 2). These ingredients have substantial precedent. No claim of priority. Closest of all, [Jozsa, Miyake and Strelchuk, preprint v3, M1 on p. 3](../../00-references/occupation-calibration/1311.3046v3.pdf) gives exactly the block-determinant relation with number conservation. See [Dierckx et al., preprint v1, Proposition 6, p. 15](../../00-references/occupation-calibration/0709.1061v1.pdf) on dual quasifree maps. The algebraic identity itself is treated as known.

## ID14 · PROVED · A determinant across charge sectors

Initialize a fixed, gauge-invariant quasifree background independently of two orthonormal, initially vacant signal modes. Use one passive number-conserving linear network including any loss ports. Count a finite orthonormal list of output occupations, ignoring any other fixed ports. The apparatus, unused ports and counting rule stay the same for all preparations. Assume the **full pattern** on the counted list is available. Empty signal, a pure one-particle input c, and both occupied give restricted covariance matrices
$$
 K,\qquad K+Tcc^*T^*,\qquad K+TT^*.
$$
Here T already includes transmission. These are contractions because the input rail subspace and the initialized background occupy orthogonal blocks. Counting may follow a continuum scattering map. Only the finite compressions enter the proof. Thermal gauge-invariant quasifree backgrounds on the independent block are allowed. Pairing and unknown correlations with the signal are outside the hypothesis.

For pattern j denote the zero- and two-input probabilities by $p_j^0,p_j^2$, and the one-input qubit effect by $E_j=w_j I+d_j\cdot\sigma$. Then
$$
 \boxed{\det E_j=p_j^0p_j^2.} \tag{5}
$$
**Proof.** Let L be the diagonal indicator of holes in j and $s=(-1)^{\operatorname{tr}L}$. The probability at covariance M is $s\det(M-L)$. Indeed inclusion-exclusion over holes gives the alternating sum of principal minors containing all occupied indices, since joint occupations of a quasifree state are the corresponding minors. Expanding the selected diagonal entries gives exactly that sum. Put $D=K-L$. If D is invertible set $a=s\det D$ and $B=T^*D^{-1}T$. By the determinant lemma
$$
 p_j^0=a,\qquad p_j(c)=a(1+c^*Bc),\qquad p_j^2=a\det(I+B).
$$
Thus $E_j=a(I+B)$ by polarization and (5) follows. For singular D use $E_j=s(\det(D)I+T^*\operatorname{adj}(D)T)$ by the rank-one identity. Both sides are polynomials in the matrix entries and their conjugates. Approximate D by invertible Hermitian matrices, which need not describe physical preparations, to extend the identity. This includes forbidden patterns and unit transmission. The same proof for k initially vacant rails gives $\det E_j^{(1)}=(p_j^0)^{k-1}p_j^k$ for $k\ge2$ using the single-particle code and all k rails filled.

**Corollary.** For two rails and any finite counted list, [ID10](FRONTIER.md) becomes
$$
 F_e^{\max}=\tfrac12\left(1+\sum_j\sqrt{p_j^0p_j^2}\right).
$$
The sum is the classical Bhattacharyya coefficient. It is one exactly when the two distributions agree by equality in Cauchy–Schwarz. In that case each single-particle effect is scalar since $\sum w_j=1$ and $\sqrt{\det E_j}\le w_j$ with equality precisely for scalar effects. Conversely scalar effects give coefficient one. At disjoint support every nonzero effect is rank one and the ceiling is $1/2$. This predicts a **ceiling over implementations** with the given effects. A classical overlap does not certify the quantum state left by this network.

If the mixed one-electron input is also available, $w_j$ is measured directly, and
$$
 \|d_j\|^2=w_j^2-p_j^0p_j^2,\quad
 \operatorname{tr}F=1-\sum_{j:w_j>0}p_j^0p_j^2/w_j .
$$
The mixed input is the equal classical mixture of orthogonal rail states. Substitution of $I/2$ into the covariance determinant would calculate a different state with variable particle number.

## ID15 · PROVED · Recovering every angle for two counters

Use the three distributions in the preceding corollary. Write $a,b,c,d$ for the four gradient vectors in order 11, 10, 01, 00. All their squared lengths follow from (5). For a set of words S let
$$
 h(S)=\left(\sum_{i\in S}w_i\right)^2-
 \left(\sum_{i\in S}p_i^0\right)\left(\sum_{i\in S}p_i^2\right).
$$
Both marginal click events are full patterns on a **reduced list of counters**, so (5) applies again. Thus $\|a+b\|^2=h(\{11,10\})$ and $\|a+c\|^2=h(\{11,01\})$. Polarization gives $a\cdot b,a\cdot c$. Completeness gives $d=-a-b-c$, hence
$$
 2b\cdot c=\|d\|^2-\|a\|^2-\|b\|^2-\|c\|^2-2a\cdot b-2a\cdot c .
$$
This gives the entire Gram matrix even at rank loss. Any two lists with that Gram are carried to one another by an orthogonal transformation. Indeed the linear map carrying one set of generators to the other preserves the squared norm of every combination, so it descends to their spans and extends by orthogonal completion. Weighted by $1/\sqrt{w_iw_j}$ after deleting zero weights, the Gram has the nonzero eigenvalues of the central Fisher matrix, by the singular-value decomposition of the whitened gradient matrix. Pad to three axes with zeros. For a rotation-invariant task such as worst-direction reconstruction these calibration data suffice. A count experiment has a physical signal orientation. The symmetry of the calibration inputs does not fix it.

## ID16 · NO-GO · Two tempting extensions

**Arbitrary grouping.** Count the two rails perfectly in the input basis, then retain only total count. The one-count effect is I on the single-particle code, with determinant one. Its empty and double probabilities both vanish. Even a number-preserving network fails the grouped claim. Detector misclassification, unresolved loss flags, random mixing of settings and postselection need their own model.

**Oriented scores.** An arbitrary unitary before the two inputs preserves all three calibration states. With a perfect basis counter one orientation distinguishes the chosen antipodes perfectly and a perpendicular one gives only chance. Both may use equal-duration, equal-amplitude rotations of angle $\pi/2$, one about the measured axis and one perpendicular, in a model with freely oriented drives. Complex conjugation of all modes and the initialized state preserves all three distributions and reverses one Bloch coordinate. At full rank this reflection cannot be a proper rotation. Calibration up to $O(3)$ is the general conclusion. A known basis phase and a polarized calibration are needed to relate the response to a physical covariance sign.

## ID17 · NUMERICAL · Trial C sector predictions

[Outward program](checks/plane.py), [output](experiments/plane.txt) and [independent single-particle control](INDEPENDENT.md). The program forms four pure occupied-subset compressions, averages the two single-particle laws, reconstructs the leading three-by-three Gram only from the three distributions, and compares every entry to the effect gradients. It checks (5) word by word and encloses the determinant away from zero. The two reflected settings have the same sector data as their direct versions. Table values are rounded for the **original C basis**, keeping the sea in every row.

| Signal preparation | 11 | 10 | 01 | 00 |
|---|---:|---:|---:|---:|
| No extra electron | 0.00197206 | 0.22391394 | 0.03247453 | 0.74163948 |
| One electron, equal rail mixture | 0.06840642 | 0.36298943 | 0.13927310 | 0.42933104 |
| Both rails occupied | 0.20573940 | 0.43116632 | 0.17517307 | 0.18792121 |

The leading gradient Gram determinant lies between $7.97720\times10^{-9}$ and $7.97722\times10^{-9}$. The Fisher trace is about 0.362633063 and the logical fidelity ceiling about 0.889802068. A positive determinant here is a mathematical property of the ideal probabilities. Cancellation in this small volume makes a practical inferred rank sensitive to calibration.

## ID18 · CONDITIONAL · Falsification without a returned qubit

With identical [C settings](COINCIDENCES.md), interleave the three calibration preparations with an independently randomized set of six cardinal probes. Preparing two extras means filling the **two distinct** orthogonal full-line orbitals on top of the same sea. It requires a qualified additional injector and independent checks of occupancy, indistinguishability, interactions, thermal background and reset. These are extra runs. No two-particle shot enters the one-particle score. The mixed state can use a blinded equal random choice of rails.

Infer the four lengths and two marginal lengths from the number records before comparing with the polarized gradients. For every word, compare $w_i^2-\sum_\alpha[(p_i(+\alpha)-p_i(-\alpha))/2]^2$ to $p_i^0p_i^2$. If each input probability is within $\epsilon$ of its true value in absolute error, an error bound on the residual is $10\epsilon$ by the unit-interval product bound and three squared signed components of modulus at most one. For a marginal formed by adding two word frequencies replace $\epsilon$ by $2\epsilon$. For n independent shots in each of nine preparations the sampling part of the simultaneous error is at most $\sqrt{\log(72/\delta)/(2n)}$ with failure probability at most $\delta$, by Hoeffding and a union bound over 36 cells. Enlarge by validated systematic errors. A stronger interval implementation must propagate raw cell intervals jointly before reporting a positive rank. A residual outside the envelope would exclude this calibrated passive quasifree counting model, subject to the preparation and readout assumptions. Agreement does not prove unique microscopic dynamics.

## ID19 · NO-GO · Number conservation alone fails

For a diagnostic beyond ID16, mix each rail equally with one independent-of-signal auxiliary port and count one output of each pair. Correlate the two auxiliary occupancies by the equal mixture of both empty and both filled. It is gauge invariant. It fails the quasifree test since the double probability is one half while the diagonal one-body kernel is $I/2$. For word 11, the empty auxiliary component gives zero for zero or one extra and $1/4$ for two. The filled auxiliary component has restricted covariance $(I+X)/2$ for a pure occupied-subspace projector X on the signal rails. Its 11 probabilities are $1/4,1/2,1$ respectively. Hence $p^0=1/8$, $p^2=5/8$, $E=I/4$ and $\det E=1/16\ne5/64$. This background is a classical mixture of two allowed Gaussian preparations. Hidden fluctuations can therefore break the sector identity even without interactions.

## ID20 · PROVED · A binary score still accessible to the three calibrations

**CITED ID20a.** This optimization is a qubit reduction of [Oreshkov et al., preprint v3, equation (10)](https://arxiv.org/pdf/1103.2365v3#page=4). The extra calibration problem is how to access its arguments.

Let $\mathcal G$ be the recovered four-word Gram. Maximizing over **all** antipodal input axes with the same receiver gives
$$
 p_{\mathrm{best\ axis}}=\tfrac12+
 \max_{S\subseteq\{11,10,01,00\}}
 \sqrt{\mathbf1_S^T\mathcal G\mathbf1_S}.
$$
For a fixed y, the success excess over chance is half the sum of absolute projections. Since they sum to zero this equals the largest subset sum of projections. Interchange the two maxima and align y with the subset gradient, or use any y when every gradient vanishes. An optimal axis cannot be physically named from these unpolarized probes alone. This formula does not replace the required fixed pair by a more favorable one.
