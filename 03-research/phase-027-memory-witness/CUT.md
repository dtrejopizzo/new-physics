# The information carried by an imperfectly reset apparatus

## Record check

12 December 2026. [Design](DESIGN.md), [joint counterexample ZE5](../../02-foundations/INTERNAL-RECORDS.md), the full [route log](../../05-meta-and-planning/ROUTES-INDEX.md) through 026-22 and the [inherited question](../../01-context/RESEARCH-BRIEF.md) were checked for dimension, spin, unassisted guessing, shared entanglement, hidden records, leakage and side information. The reset calibration below supplies the missing condition of 026-20 and 026-22. Web checks included dimension witnesses, almost qudits, higher-dimensional signals, dense coding, state discrimination and optical phase codes. See [source review](bibliography/). This is a communication test distinct from both sign experiments.

## YD1 · CITED · The benchmark

[Pauwels et al., p. 5, (8)](https://arxiv.org/pdf/2405.07231#page=5) give the almost-dimension upper curve below for leakage in the increasing range. The paper discusses tightness and shared randomness immediately afterwards. [Nair et al., p. 6, (27)–(28)](https://arxiv.org/pdf/1206.0673#page=6) already give the square-root sum in symmetric phase discrimination. These are close antecedents of both sides of this calculation. No priority claim is made.

## YD2 · PROVED · A support test, with no assumption of independent leakage

Let $N>d\ge1$ be integers. A private uniform label $x$ is supplied after fixing the past and any shared classical seed. At a single specified time all accessible quantum information that could depend on the preparation is in a separable Hilbert space $K$. Include accessible registers held elsewhere that could be correlated with this preparation, even if their own marginals are constant. No other path from the sender to the decision is available. Reference states attached independently after this point, fixed channels and adaptive receiver operations ending in one of N guesses pull back to a POVM $M_x$ on K by the adjoint of their channel. Include null reports via an actual guess. No postselection.

Fix a rank-d projection P, $Q=I-P$. States are positive trace class of trace one. Define
$$
 e=N^{-1}\sum_x{\rm tr}(Q\rho_x),\qquad S=N^{-1}\sum_x{\rm tr}(M_x\rho_x),\quad r=d/N .
$$
For every nonnegative price $\lambda$,
$$
 S-\lambda e\ \le\ g_\lambda(r),\qquad
 g_\lambda(t)=\tfrac12(1-\lambda+\sqrt{(1-\lambda)^2+4\lambda t}).
$$
The same affine inequality holds with e and S averaged over seeds or trial histories, including when the nominal subspace is calibrated separately for each known setting and has rank at most d.

**Proof.** Dilate the POVM by the isometry $V\psi=\bigoplus_y\sqrt{M_y}\psi$. For each pure input $\psi_x$ choose a unit vector $u_x$ along its correct component in the xth summand, or any unit vector there if the component vanishes. These vectors are orthonormal. Put $P'=VPV^\dagger$ and $t_x=\|P'u_x\|^2$. Bessel's inequality gives $\sum_x t_x\le d$. On the span of the two normalized projections of $u_x$ the matrix of
$$
 |u_x\rangle\langle u_x|-\lambda(I-P')
$$
has diagonal $t_x,1-t_x-\lambda$ and off-diagonal $\sqrt{t_x(1-t_x)}$. Its top eigenvalue is $g_\lambda(t_x)$, also bounding the orthogonal complement and the one-component endpoints by continuity or direct inspection. Evaluation on $V\psi_x$ gives success minus price. Concavity and monotonicity of g give the result. A spectral mixture of pure encodings costs the mean by linearity with the same POVM. The proof does not assume finite rank for Q. For $\lambda>0$ equality needs trace saturation, equal $t_x=r$ and top eigenspace support in this argument almost surely. For zero price equality means perfect decoding.

**Envelope.** For an upper budget $e\le b$ the sharp ceiling when $\dim K\ge N$ is
$$
 F_r(b)=
 \begin{cases}
 (\sqrt{r(1-b)}+\sqrt{(1-r)b})^2,&0\le b\le 1-r,\\
 1,&1-r\le b\le1 .
 \end{cases}
$$
For interior b substitute $\lambda=1-2r+\sqrt{r(1-r)}(1-2b)/\sqrt{b(1-b)}$ in the affine bound. At zero leakage let the price tend to infinity. Above threshold take zero price. To attain, choose d basis vectors in P and $N-d$ in Q. Set $a=\min(b,1-r)$ and encode x by phases $\exp(2\pi i jx/N)$ on rows $j=0,\ldots,N-1$ with respective amplitudes $\sqrt{(1-a)/d}$ and $\sqrt{a/(N-d)}$. Read in the corresponding normalized Fourier basis. The geometric series gives orthogonality and the diagonal Born probability is the displayed square. Complete unused directions arbitrarily. At zero leakage the effects on P must be supported on the respective input's unit eigenspaces for equality in the rank bound. At unit success the supports for the messages must be pairwise orthogonal, since each effect is identity on its assigned support and zero on the others. The bound is still valid when the available space is smaller.

## YD3 · PROVED · A finite external calibration despite correlations

For the three-message null take
$$
 K=\mathbb C^2\otimes O\otimes B,\qquad
 P=I_2\otimes|\phi\rangle\langle\phi|\otimes|0\rangle\langle0|.
$$
O includes the common orbital and timing wave packet. B comprises all other accessible carriers except independent receiver resources. It may contain entangled pairs, a charged remnant, histories or a detector register. Emission failure or extra particles may instead be put in a flagged orthogonal sector, rejected in the joint reset test and charged in full. The numerical protocol assumes one carrier at the cut. Charges other than those of the two designated spin states must not secretly enlarge P. Take all tests to be identity on any internal states of the incident particle. This last stipulation matters when assessing power under an alternative.

Write $e_O,e_B$ for the two external reset failure probabilities. Their projectors commute and
$$
 I-P\ \preceq\ (I-P_O)+(I-P_B),\qquad
 e\le e_O+e_B .
$$
Indeed the difference is the product of the two failure projectors. Equality requires zero simultaneous failures. A separate coordinate test per pure external factor also suffices by induction. No factorization of $\rho_x$ enters. A mixed marginal test generally fails by ZE5. A physically trusted discard and replacement of B by an independent state is another option provided no side output returns and no relevant degree was omitted. In the exact case tracing out freshly attached mixed states leaves the same bound.

For $d=2,N=3,\lambda=3$ the supporting line has intercept $\sqrt3-1$. A measured **mean** leakage of at most 0.01 permits up to $F_{2/3}(0.01)$, about 0.75714, before any erasure. Arbitrary coherent departures need to be counted even at small probabilities. The term of order $\sqrt b$ follows from the cross term in the exact formula. [The experiment](TEST.md) uses the affine bound at a single preselected price to avoid any post hoc choice or division by a noisy denominator.

## YD4 · NO-GO · The localization ambiguity survives a perfect score

If one untested external factor of dimension three can be transported and addressed freely with the same charges as a putative third level, place the entire internal three-dimensional code there. Leave the spin fixed and the tested coordinates unchanged. Conjugate any finite controlled instruments and readout by this isometric relabeling on the code and extend on its orthogonal complement by any trace-preserving instrument, for example pinching first and giving a default report outside the code. One can choose an invariant complement when the code projection commutes with charge. Induction over the conditional branches gives identical record probabilities including every reset flag. The same construction works with one external bit plus spin by embedding into their four-dimensional space if its charge representation contains the entire code representation. This changes the trust boundary. It violates the assumption that B is exhausted by the reset or certified isolation.

Even perfect isolation of the listed external modes cannot decide between microscopic theories that implement the same three-level operations. [ZE2 and ZE4](../../02-foundations/INTERNAL-RECORDS.md) still apply. A violation would demand a search for an omitted mode, side communication, failure of calibration, or dynamics beyond the tested model. A signal specific to constituents needs a further microscopic prediction.
