# When three local sensitivity tests force recovery of a whole electron code

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#reversibility-with-no-report-limit), [literature screen](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-389. Reopen 039-266 and 039-268 with a changed family of probes. The two original [GMR4 tests](RECOVERY.md) ask how well one stored electron can reveal small displacements in energy, momentum, delay and position under two different sets of weights. A sixth label lets irreversible filtering escape both tests. Here the number of labels can be any finite number. The extra control changes the reference state in the same transmitted space. It requires extra preparations.

## GNR1 · PROVED · What the environment can learn at an optimum

Use the finite signed rewards of GMR1, with nonsingular symmetric tangent product in every test. Each test t has its own base and full conjugation $J_t$ fixing that base and its optimal real tangent space. The same trace-preserving channel on the whole n-dimensional code precedes the choice of analyzer. All accessible systems are included in its finite output. Let $V$ be a Stinespring isometry with inaccessible environment E. For every Hermitian contraction B on E define $H=V^\dagger(I\otimes B)V$. Write $d_t(H)=\|H-J_t H J_t\|_F/2$. Then
$$
 d_t(H)\le 2\sqrt{2\Delta_t/\kappa_t}.
$$
Here $\Delta_t$ is the measured reward deficit and $\kappa_t$ the smallest Takagi value of the test as in GMR1. In particular a perfect test forces every H to be real in that frame.

**Proof.** Append the analyzer isometry with label components $V_l=(\sqrt{M_l}\otimes I)V$. This leaves H unchanged after summation. Use real frame coordinates with base first. In each component put $v_l=V_l\psi/\sqrt{m_l}$ when the mass is positive. Approximate $V_l$ by $W_l=v_l\Re(v_l^\dagger V_l)$ and set $W_l=0$ on dark components. The stacked map W is contractive since its real row matrix is the real part of a contraction. The squared Frobenius difference from the stacked isometry is n minus the squared norms of these real rows by real orthogonal projection. It is the quantity r in GMR1, at most $2\Delta_t/\kappa_t$. That trace identity uses no square completion of a basis and holds for rectangular label arrays as well. The environmental pullback via W is real symmetric since each row outer product is real and its coefficient is $\langle v_l,(I\otimes B)v_l\rangle$. The triangle inequality and the two operator norm bounds give the result since $d_t$ is distance to the real symmetric subspace.

## GNR2 · PROVED · An invariant criterion with a converse

Consider finitely many such tests in dimension $n>1$. Assume each admits an optimal real orthonormal analyzer basis with strictly positive base masses and strict slack in any score caps. These hypotheses can be removed for the sufficiency implication. The following statements are equivalent under the hypotheses.

1. Every common channel attaining every optimum with a separate analyzer for each test is reversible on the whole code.
2. The only Hermitian matrices fixed by all $H\mapsto J_t H J_t$ are real scalar multiples of I.

**Sufficiency.** By GNR1 the environment has input-independent expectations. In an environment basis the channel Kraus maps obey $K_i^\dagger K_j=\alpha_{ij} I$ by taking real and imaginary parts of matrix units. Diagonalize the positive matrix of coefficients by a Kraus change. The nonzero maps become scaled isometries with orthogonal ranges. Measure those ranges and undo the respective isometries. This recovers every state including its correlations with any reference. A reversible channel allows the ideal tests by recovery.

**Necessity.** Take a nonscalar common real Hermitian contraction H. Before the analyzer use the flagged instrument with two maps $A_\pm=\sqrt{(I\pm\epsilon H)/2}$, $0<\epsilon<1$. A copy of the flag in the environment has input-dependent probability. For an elementary irreversibility proof use equal plus and minus superpositions of eigenvectors with distinct eigenvalues. Their output trace distance equals the classical root fidelity of the two different flag laws, strictly below one by Cauchy–Schwarz. No channel can restore their original unit distance.

For each test measure its real optimal basis after the filter, retaining the flag. Every pulled-back row is real in that test frame. For small enough positive epsilon all base masses remain positive, and scores $c_{li}/m_l$ remain admissible by continuity from zero. The real rows resolve identity by completeness. Hence the real tangent matrix in GMR1 is an isometry and both loss terms vanish. This works with at most $2n$ words per test.

**Consequence.** Any two full conjugations admit a common real rank-one projector. Indeed $U=J_2J_1$ is unitary and $J_1 U J_1=U^\dagger$. Each eigenspace is stable under $J_1$ by antilinearity. Choose an orthonormal $J_1$-real eigenbasis there by real Gram–Schmidt. Its rays are also stable under $J_2$. Moreover any number of weight changes at a common base leaves its projector fixed. Thus with the stated slack neither two tests nor reweighting at the same base can certify recovery for arbitrary report counts. The fixed five-label theorem in GMR3 remains valid under its original restriction.

The criterion is invariant under simultaneous unitary coordinate changes. It constrains loss of information through the common channel. It does not assert that a single classical measurement achieves all the scores.

## GNR3 · NUMERICAL · Spectrum of the two original electron tests

Use the [GDT4 band and pole](CROSS-TANGENTS.md) and [GMR4 weights](RECOVERY.md). On the tangent space $U=(2Q-I)(2P-I)$ for the real positive spectral projections P,Q in the first and second tests. On the base it is identity. Let $a=\mathrm{tr}(PQ)$ and $b=\mathrm{tr}((PQ)^2)$. The two eigenvalues of PQP on the range of P are $(a\pm\sqrt{2b-a^2})/2$. The [rational calculation](third.py) gives one in (.132,.133) and the other in (.487,.489). It imports the reviewed GMR4 projectors in the physical Gram metric. Each error is below $10^{-6}$, so the product error is at most $e=10^{-6}(2+10^{-6})$ and the two trace errors at most $4e,4e(2+e)$. See the [receipt](third.txt).

For each eigenvector x of PQP of unit length and eigenvalue h, pair it with $(Qx-hx)/\sqrt{h(1-h)}$. These pairs are orthonormal by the projection identities. On each plane U has eigenvalues $2h-1\pm2i\sqrt{h(1-h)}$. Thus all five eigenvalues are simple with minimum chord gap above .70 by their real parts between planes and their imaginary parts within each plane. Strict score slack at cap two for each original test follows from the simplex construction in GMR5 before attenuation.

## GNR4 · PROVED · One additional control is sufficient and minimal here

Use the $J_1$-real eigenbasis above with first vector the original base $\psi$. Write C for entrywise conjugation and F for the unitary Fourier matrix $F_{jk}=\exp(2\pi i jk/5)/\sqrt5$, indices zero through four. Take $J_3=FC$, a conjugation since F is symmetric unitary. Any H fixed by the first two conjugations commutes with U, hence is diagonal. If also fixed by the third it commutes with F. Every Fourier entry is nonzero, forcing every diagonal entry equal. GNR2 applies.

Set $w=F\psi$, $a=1/\sqrt5$. Choose third base and first tangent
$$
 v=i(\psi-w)/\sqrt{2(1-a)},\qquad t_1=(\psi+w)/\sqrt{2(1+a)}.
$$
They are orthonormal and fixed by $J_3$, which exchanges $\psi,w$. Complete by real Gram–Schmidt in its fixed space to three further unit tangents. Use all four tangents with unit weights. The symmetric product in these coordinates is I. The optimum is four, with the real simplex scores of GMR6 bounded by $\sqrt2<2$. All states remain in the same five-dimensional transmitted band. This control is a coherent pulse synthesis requirement, not a third weighting of the original displacements.

**Stability.** Put $b_t=2\sqrt{2\Delta_t/\kappa_t}$. For any environmental observable as in GNR1 write H as diagonal D plus off-diagonal R in the U basis. Then
$$
 \|R\|_F\le 2(b_1+b_2)/.70,\qquad
 \|H-\mathrm{tr}(H)I/5\|_F^2\le \|R\|_F^2+2(b_3+\|R\|_F)^2.
$$
Indeed the first two residuals bound $\|[H,U]\|_F$ by their sum with factor two. Divide each off-diagonal entry by its spectral separation. The centered diagonal is orthogonal to its Fourier conjugate since the latter has zero diagonal. Hence $d_3(D)=\|D-\mathrm{tr}(D)I/5\|_F/\sqrt2$. Use the triangle inequality. The square root of the right side bounds the trace distance between environment outputs on any two code states by trace duality. This estimate can exceed one at practical errors because the first two gaps are small. Exact rigidity alone does not give a useful laboratory tolerance.

## GNR5 · CONDITIONAL · A finite experiment against the hidden filter

For the GMR5 filter $s=.9$ even an unlimited finite reader has $X_3<3.863$. In fact the unit-weight deficit is the sum over directions and labels of the squared norms of the measurement amplitudes on $t_i-b_{li}v$ as in GMR6. The flagged output is a direct sum, so every effect can be evaluated separately on each flag. The lost-base flag alone on direction one costs at least
$$
 (1-s^2)|\langle\psi,t_1\rangle|^2=.19(1+1/\sqrt5)/2
$$
because the base component is purely imaginary, the tangent component real and every score real. This prediction separates the specific irreversible filter from the reference receiver even if the first two tests are indistinguishable.

For a predeclared comparison take the five GMR6 simplex words with row norm two. Use its [incident-electron protocol](RECOVERY.md) on the eight signed states $z=(v\pm t_i)/\sqrt2$ with inputs proportional to $K^{-1}z$, known transmissions $p_z\ge.8$ and zero mean blank scores. Keep every incident trial. Sum the eight sample means of $\pm b_{li}/p_z$ and subtract four. The signed probabilities give exactly the reward since the squared row norm is four. The reader must be common to the eight groups, with hidden signs and directions. At scalar capture .998 followed by uniform assignment on failure the predicted mean is $8(.998)-4=3.984$. This uses the same ideal five-level storage, finite rotation and pole assumptions as GMR7. Vacuum, reset, background and source transfer require separate calibration.

With independent launches, fixed normalization and per-group incident-law TV error at most .0001 the bias is at most $8(2)(1.415)(1.25)(.0001)$. Cut at 3.924. Both margins exceed .056. The sum of squared single-group ranges is at most $8(2\sqrt2/.8)^2=100$. At 200,000 launches per group Hoeffding gives each wrong-side probability below .000004. [Reproduce](third.py) with `python3 -I -S -B 02-foundations/third.py`. These 1,600,000 signal attempts exclude calibration, references and the first two tests. This binary comparison cannot certify arbitrary-channel reversibility at that count. No measured data, priority or universal uncertainty law is claimed.

**OPEN.** Can three controls with experimentally resolvable deficits bound recoverability tightly for all channels while retaining sensitivity to the four physical displacements?

## GNR6 · PROVED · A linear recovery guarantee without a label limit

**Record check.** Follow [039-393](../05-meta-and-planning/ROUTES-INDEX.md) with the [fidelity design](../03-research/phase-039-training-cost/DESIGN.md#from-real-test-frames-to-corrected-fidelity). Preserve all GNR1 assumptions. Use the normalized maximally entangled state on the code and an untouched reference. Its overlap probability after the channel and a recovery defines $F_e$. The recovery is unrestricted and need not be the GMR2 transpose map.

Define an invariant of the full test frames
$$
 \lambda=\min_{\mathrm{tr}H=0,\ H=H^\dagger,\ \|H\|_F=1}
 \sum_t d_t(H)^2 .
$$
Compactness gives $\lambda>0$ exactly in the scalar case of GNR2. For some recovery,
$$
 1-F_e\ \le\ \frac{8(n-1)}{\lambda}\sum_t\frac{\Delta_t}{\kappa_t}. \tag{1}
$$
This is uniform over all finite output and environmental dimensions. It allows arbitrarily small nonzero outcome probabilities.

**Proof.** Write $\rho$ for the normalized state of reference and environment after the isometry, $\tau=\mathrm{tr}_{R}\rho$ and $\sigma=I/n\otimes\tau$. Work on the support of $\tau$. For a positive environment matrix S with eigenvalues $s_a$ use
$$
 Q_S(Y)=\sum_{ijab}\frac{2|Y_{ia,jb}|^2}{s_a+s_b}
 =\sup_{L=L^\dagger}\{2\mathrm{tr}(LY)-\mathrm{tr}[(I\otimes S)L^2]\}
$$
for Hermitian Y supported there, omitting zero denominators. This follows by completing the square. In particular $Q_{\sum S_l}(\sum Y_l)\le\sum Q_{S_l}(Y_l)$, including singular summands. Let $O_t$ be the projection onto the antisymmetric part under matrix transposition in the corresponding reference frame (use the complex conjugate of the code basis in the maximally entangled identification). On Hermitian reference matrices this is the imaginary part including its factor i. The frame inequality extends by complex linearity to arbitrary matrices by taking Hermitian and skew parts. Apply it to each reference matrix of environment indices a,b. Conjugating the frames preserves the same gap. Thus
$$
 \lambda Q_\tau(\rho-\sigma)\le\sum_t Q_\tau(O_t\rho).
$$

For one test resolve $\rho=\sum_l C_l$ into unnormalized reference and environment states after its analyzer, tracing out the accessible output. This decomposition can vary with the test. Write $S_l=\mathrm{tr}_R C_l$. For each l rotate the real reference basis to put the real row used in GNR1 along axis zero, using any axis for a zero row. This preserves the transposition. The total mass away from those axes is at most $r/n$, by the squared residual estimate in GNR1 and the normalization of the entangled input.

Drop l temporarily. The reference blocks of C obey
$$
 \sum_{ab}|(C_{ij})_{ab}|^2/s_b\le \mathrm{tr}\,C_{ii}
$$
in the eigenbasis of S since $C_{ij}S^+ C_{ji}\le C_{ii}$ by positivity of the two-block minor and $C_{jj}\le S$ for $i\ne j$. Transposition is an isometry for this weighted norm. Its odd projection kills all diagonal reference blocks and contracts the remaining norm. For each unordered pair orient i away from zero. Both orders together cost at most $4\mathrm{tr}\, C_{ii}$ by the displayed inequality and Hermiticity. Charging each tail axis at most $n-1$ times and summing the labels by the variational inequality gives
$$
 Q_\tau(O_t\rho)\le4(n-1)r/n\le8(n-1)\Delta_t/(n\kappa_t).
$$

To finish, put $T=\sigma^{-1/2}(\sqrt\sigma\,\rho\sqrt\sigma)^{1/2}\sigma^{-1/2}$ on the common supporting space. Then $T\sigma T=\rho$. Measuring in an eigenbasis of T gives probabilities p for $\rho$ and q for $\sigma$ with root overlap $\sum\sqrt{pq}=\mathrm{tr}(\sigma T)=f$. Hence
$$
 1-f^2\le2(1-f)=\sum(\sqrt p-\sqrt q)^2
 \le\sum(p-q)^2/q\le n Q_\tau(\rho-\sigma).
$$
The last inequality chooses diagonal trial operators for the variational expression with weight $\sigma$. The purification of $\rho$ can be mapped on its accessible purifying system by an isometry, adding ancillas, to overlap f with a purification of $\sigma$ containing the target maximally entangled pair. Indeed maximizing the purification overlap gives $\|\sqrt\rho\sqrt\sigma\|_1=f$ by polar decomposition of the two amplitude matrices. Discarding the ancillary purifier gives a recovery with $F_e\ge f^2$. This proves (1).

**Rate control.** Mix an ideal channel with a flagged erasure of probability p, returning one zero-score word on erasure. Each deficit equals $p X_{t*}$ for the ideal scores on the good branch. Even optimal recovery gives $F_e=1-p+p/n^2$ since the erased reference is maximally mixed and uncorrelated. Thus the linear order cannot be improved to little-o uniformly. The coefficient in (1) is not claimed sharp.

## GNR7 · CONDITIONAL · How demanding is the three-test certificate?

In GNR4 replace $b_t$ by actual distances $d_t$. For unit traceless H the off-diagonal norm is at most $2\sqrt2\sqrt{d_1^2+d_2^2}/.70$ and the diagonal norm at most $\sqrt2(d_3+\|R\|_F)$. The two-row coefficient matrix has squared Frobenius norm $24/.70^2+2<51$. Thus $\lambda>1/51$ and
$$
 1-F_e\le1632(\Delta_1/.00082+\Delta_2/.009+\Delta_3).
$$
A normalized deficit sum below .00012 would force fidelity above .8 and exclude processing through four quantum dimensions plus classical storage by GMR6. Even the third control alone contributes .016 to this sum for the .998 scalar benchmark with the stated analyzer. Consequently **this sufficient certificate is vacuous** at that setting. The 1.6 million comparison concerns a specific alternative. It supplies no generic fidelity guarantee at that noise. The weak constants motivate a tighter experimental design.

## GNR8 · PROVED · Direct dimension bound with arbitrary finite reports

**Record check.** [Direct design](../03-research/phase-039-training-cost/DESIGN.md#direct-memory-dimension-control), [GMD](DIMENSION.md), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-396. Replace the small-gap displacement tests by auxiliary orthonormal controls on the same coherent span. Keep the third analyzer. No cap on the finite number of words. The score vectors may be chosen by the reader before seeing data.

For each conjugation choose a fixed real unit base and orthonormal real tangents completing its fixed space. Use unit weights. For sampling weights summing to one let $\bar\lambda$ be the gap of GNR6 with a weighted average replacing the sum. If the channel factors through k quantum dimensions plus classical information, the mean reward satisfies
$$
 \bar X\le n-1-\tfrac12\bar\lambda(n-k). \tag{2}
$$
In fact this holds whenever some Kraus representation has every map of rank at most k. All quantum degrees of freedom correlated with the source and accessible to the reader must count.

**Proof.** For every Kraus branch K put $E=K^\dagger K$. Refine each analyzer effect into rows, appending K to obtain a matrix A of amplitudes with $A^\dagger A=E$ in the current real basis. Rephase every row so its base entry is real. The exact squared-residual identity of GMR6, summed over branches, gives the deficit. Real scores cannot remove the imaginary part of any tangent entry. Thus the branch costs at least $u=\|\Im A\|_F^2$.

Write $S=\sqrt E$, $m=\mathrm{tr}E$ and omit zero branches. Then
$$
 m-2u=\Re\mathrm{tr}(A^\dagger\bar A)
 \le\|S\bar S\|_1\le\sqrt{m\,\mathrm{tr}(S\bar S)} .
$$
The first bound follows by polar factorization of A and trace duality. For the second choose a unitary attaining the trace norm in $\mathrm{tr}(U S\bar S)$. Apply Frobenius Cauchy–Schwarz to the product of $\sqrt{\bar S}U\sqrt S$ and $\sqrt S\sqrt{\bar S}$. The first squared norm is at most m by Cauchy–Schwarz on $U S U^\dagger,\bar S$. The second equals $\mathrm{tr}(S\bar S)$. By the arithmetic mean bound on the square root,
$$
 u\ge(m-\mathrm{tr}(S\bar S))/4=d_t(S)^2/2 .
$$
Average, subtract the scalar part of S and use $(\mathrm{tr} S)^2\le k m$. Summing over branches gives (2) since $\sum m=n$. This argument also integrates over classical records. Refinement is only used for a lower bound on the loss, without requiring access to Kraus labels.

**Ten frames in five modes.** Use the eigenbasis from GNR4 and $\omega=\exp(2\pi i/5)$, $D=\mathrm{diag}(\omega^j)$. Let
$$
 W_{jk}=i\omega^{2j^2+jk+k^2}/\sqrt5,\quad j,k=0,\ldots,4 .
$$
W is unitary by the Fourier sum. Completing the square modulo five gives $WW^t=F$ since $\sum_k\omega^{2k^2}=1+2\omega^2+2\omega^3=-\sqrt5$ and $2(j^2+l^2)-2(j+l)^2=jl$ modulo five. For each $r=0,\ldots,4$ use both $D^r C$ and $W D^r C W^\dagger$. The second family at zero is exactly GNR4. In each other frame the columns of $D^{3r}$ or $W D^{3r}$ respectively are a real basis, because six equals one modulo five. Choose the first column as base.

Averaging the five maps $H\mapsto J H J$ of the first family gives the diagonal projection on Hermitian H by cancellation of the phases. The second average is the W-basis diagonal projection. Their traceless diagonal ranges are orthogonal because all $|W_{jk}|^2=1/5$. Each odd squared distance equals half the squared norm minus half the inner product with the reflected matrix. Hence the uniform ten-frame gap is exactly $1/4$, attained on a traceless diagonal. With only the first family the gap is zero and a diagonal flagged filter from GNR2 is invisible to all five optima with score slack.

**Prediction.** Every four-dimensional bottleneck plus classical record gives $\bar X\le3.875$. A five-level ideal memory attains four by the corresponding real simplex bases. This bound on the smaller memory is sufficient for discrimination. It is not established as its exact optimum. The original two physical displacement tests remain independently scored. They do not enter the ten-frame average.

## GNR9 · CONDITIONAL · Signal cost at .998 capture

Use the same signed incident procedure as GNR5 per frame. Report an arbitrary finite number of words each assigned a fixed real score vector of Euclidean norm two, including randomized blank assignments with zero mean on vacuum. This restriction keeps the base penalty exactly four without extra launches. The upper bound above allows even more general scores. Hide the sign, tangent and source label from the receiver, reveal only the analyzer choice after common storage, randomize trial order and assume independent stationary launches. All 80 preparation groups use the same pole and logical span. The ten settings require separate pulse calibration and controlled rotations. Scalar capture .998 with the simplex analyzers predicts 3.984.

Use the uniform average and cut at 3.93. Per-group incident TV error at most .0001 contributes at most $8(4/.8)(.0001)=.004$. Each side retains margin at least .05. Each group has incident score range at most five and weight magnitude one tenth. At 50,000 launches per group Hoeffding gives either one-sided error at most $\exp[-2(50000)(.05)^2/20]<.000004$. This is **four million signal attempts**, excluding references, vacuum checks and calibration. A high score excludes the specified four-dimensional bottleneck. It cannot certify unit fidelity, a spatial location of the memory, or electron constituents.
