# A coherent spectator read after the two charges

## Record check

12 December 2026. Read [entry](../../README.md), [rules](../../GUIDELINES.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [routes through 024-18](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), [design](DESIGN.md), [prior decision](../phase-024-delayed-axis/FINAL-MEMO.md), [DT1–DT7](../phase-024-delayed-axis/TEMPORAL.md), [DI1–DI3](../phase-024-delayed-axis/INTERNAL.md), [ID1–ID5](../phase-009-information-disturbance/COINCIDENCES.md) and the [passive realization](../phase-005-detector-response/CAPTURE.md). Project and context searches covered entangled probes, classical preparation flags, steering, two-rail mixtures, occupation controls and restricted measurements. This activates 024-14 and 024-17 by allowing a separately charged resource, one neutral two-level spectator with conditional readout. The orbital marginal, rail rotations, measurement order, reoptimization on C and count budgets below are additional choices. The rotations were specified before the comparison. The numerical controls were selected after inspecting the geometry.

**CITED.** Targeted arXiv, journal and Nature searches on that date included measurement discrimination, one-way channel and subchannel discrimination, steering, entanglement assistance, qubit POVMs and conditional measurements. [Piani and Watrous, Theorem 1](https://arxiv.org/pdf/1406.0530#page=4) optimize the advantage over instruments under one-way measurements. [Sedlák and Ziman, (10), §IV and Example 5](https://arxiv.org/pdf/1408.0934#page=3) compare entangled and simple probes for measurement discrimination. [Miková et al., p. 1](https://arxiv.org/pdf/1408.0940#page=1) describe using an outcome to select the partner measurement. Compare the [steering experiment](https://www.nature.com/articles/s41534-018-0067-1) at search-result level only, with full-text access unsuccessful. The arXiv checks covered the indicated passages. The conditional protocol and steering resource have precedents. Our restrictions fix the rail dynamics, incident marginal, charge detector and common delayed answer list. See the [phase review](bibliography/) and [device comparison](../phase-005-detector-response/bibliography/) for further scope. No new device or patent claim. Exhaustive priority for the combined constrained test is unresolved.

## WT1 · PROVED · An operation sign on the temporal code

Use one spin-resolved chiral channel with linear dispersion, zero-temperature filled negative-frequency sea, a shared clock and one fresh excess electron. In the positive Fourier convention of [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), the full-line rail spectra at aperture duration T are
$$
 \sqrt T\,\mathbf1_{[-1,1]}(q)\cos(\pi j q/2),
 \qquad q=\nu T-21/20,\qquad j=1,3.
$$
Write the orthonormal rails in this order, with Pauli matrices $\sigma_X,\sigma_Y,\sigma_Z$ and $(\sigma_Y)_{12}=-i$. All operators on the code and detector are bounded on their entire spaces. Each trial has marginal $I_2/2$ on the rails. Keep a neutral two-level spectator, ideally degenerate and isolated, or keep perfect classical information about any ensemble of this marginal. No part of the unknown transformation acts on that record.

Choose a fair sign s and an independent axis $i=X,Y$ with probabilities $p,1-p$. Apply **once** on the signal
$$
 U_{i,s}=\exp(-i s\theta\sigma_i/2),\qquad 0\le\theta\le\pi .
$$
The numerical case has $p=1/2,\ \theta=\pi/2$. Extend by identity on the orthogonal complement on the line. This is a number-preserving orbital unitary leaving the occupied sea unchanged. At the numerical step the carrier state $+Z$ would go to $-sY$ or $sX$, respectively, giving precisely the two pairs of DT1 up to sign. For Y-polarized output the time–energy covariance sign is the one in Paper 02 §7. With the **actual mixed marginal** no unconditional orbital sign is present. The task asks for a sign of a coherent transformation on a temporal code. It does not assign an unknown electron two sharp time and energy readings. No time operator on semibounded energy is invoked.

Every code state, even conditional on a preparation flag, has excess mean energy $21 h_{\rm P}/(20T)$ with Planck constant $h_{\rm P}$, since all spectra remain even about the carrier. The two-rail rotation need not commute with energy and requires active, phase-coherent source control before the aperture. The exact band-limited model has temporal tails on the full line. An implementation can select among predetermined source states related by these ideal rotations, provided the transformation is local on the signal, independent of the flag, and no sign or axis leaks. There is no claim of finite-duration synthesis of an arbitrary incoming packet. This external encoding is supplied equally to all rivals.

Take the aperture and two initially empty capture levels of DT1, each with transmission $\eta=4/5$ into storage and complementary vacuum loss. Use one plane and one basis per trial, record both occupations and read out the spectator **conditional on that word**. Send at most k classical reports before the true axis is disclosed. No later access to the spectator, raw word or flag is allowed. All four words $11,10,01,00$ contribute. In particular 00 is observable and does not represent an independent erasure. A further independent whole-record erasure with fair guessing would multiply all advantages below by its retention probability.

In the orbital basis the word effects have the form $E_w=m_w I_2+d_w\cdot\sigma$. To recover them from the passive receiver let $G$ be the isometry of gate profiles, $J$ the two rails restricted to the aperture, $A$ the aperture compression of the sea, $B=G^*AG$ and $T_g=G^*J$. Then $0\le B+T_gT_g^*\le I_2$. Use inner products linear on the right. In the measured basis let $P_j$ project onto output j. By [ID1](../phase-009-information-disturbance/COINCIDENCES.md),
$$
 E_{11}=\eta^2(\det B\,I_2+T_g^*\operatorname{adj}(B)T_g),
 \qquad F_j=\eta(\operatorname{tr}(P_j B)I_2+T_g^*P_j T_g).
$$
The other effects are $F_1-E_{11}, F_2-E_{11}, I_2-F_1-F_2+E_{11}$ in order. Indeed the pure orbital c gives the determinant of $\eta(B+T_gcc^*T_g^*)$ for 11, and diagonal entries for the individual occupations. The rank-one update gives the displayed effects, positive and normalized by the pure-state laws. Mixtures and entangled inputs follow by linearity. Inserting a mixed covariance into the pure Slater determinant can give an incorrect law. After tracing out the whole orbital apparatus the unnormalized spectator state depends only on the word effect, since every joint probability with a spectator effect has that product effect. No choice of an unobserved orbital instrument enters.

## WT2 · PROVED · Radius of a sum versus sum of radii

Let $\mathcal H$ be any nonempty menu of at most k vectors
$$
 h=(p s_X,(1-p)s_Y,0),\qquad s_X,s_Y\in\{-1,+1\}.
$$
Each vector codes the two later answers. At zero prior weight duplicate answers may be collapsed. Random decoder choices cannot improve success, by linearity for each report. Use the same menu for every word and preparation. Form
$$
 V_w=\{d_w\times h:h\in\mathcal H\},\qquad
 R(V)=\min_{z\in\mathbb R^3}\max_{v\in V}|v-z|.
$$
For fixed orbital effects and menu, with $P$ the optimized success per incident, the exact values are
$$
 \boxed{\begin{aligned}
 2P_{\rm classical}-1&=\sin\theta\ R\left(\sum_w V_w\right),\\
 2P_{\rm coherent}-1&=\sin\theta\ \sum_w R(V_w).
 \end{aligned}} \tag{1}
$$
The set sum takes one point from each word independently. Maximize each line over the finite list of allowed menus to obtain the optimum at k reports. The no-record value is $1/2$ since the marginal is unchanged. One report also gives $1/2$.

**Classical derivation.** For an orbital state of Bloch vector r the sign half-difference at word w for axis i is $\sin\theta\, r\cdot(d_w\times e_i)$ by the three-dimensional rotation formula. The best advantage conditional on the flag is therefore $\sin\theta\max_{v\in\sum_w V_w} r\cdot v$. Average over arbitrary probability distributions on $|r|\le1$ with mean zero. For any finite V and any z the average support function is at most $\max_{v\in V}|v-z|$, by subtracting $r\cdot z$. At a minimum-ball center the center lies in the convex hull of the contact points. Otherwise a separating direction moves it closer to all contacts while the other finitely many points stay inside. Write the center as a convex combination of at most four contacts by affine elimination in three dimensions. Choose the corresponding unit directions $(v-z)/R(V)$ with those probabilities. They have mean zero and attain the bound. Zero radius is immediate. With at most two classical flags the exact replacement for R is half the diameter. The two nonzero vectors must be opposite in direction with equal weighted lengths, each at most $1/2$. Use equal weights on opposite unit vectors parallel to a diameter.

**Coherent derivation.** Prepare $|\Phi\rangle=(|1\rangle|0\rangle_A+|3\rangle|1\rangle_A)/\sqrt2$, with the first labels referring to the two orbital rails. Every extension of this orbital marginal is obtained by a trace-preserving channel on the spectator. Purify the extension and use its two orthonormal Schmidt partners as an isometric image of the original spectator basis, then discard the extra system. Pulling word-conditioned measurements back through this channel proves optimality of using the pure pair. For the Bell preparation the unnormalized conditional state is $(U_{i,s}^* E_w U_{i,s})^\top/2$. The sign half-difference, including the word probability, is
$$
 \frac{\sin\theta}{2}\left[(d_w\times e_i)\cdot\sigma\right]^\top .
$$
Write each conditional spectator effect as $\gamma_h[I_2+(r_h\cdot\sigma)^\top]$. Positivity and normalization mean $\gamma_h\ge0,\ \sum_h\gamma_h=1,\ |r_h|\le1,\ \sum_h\gamma_h r_h=0$ independently for each word. Its contribution to advantage is $\sin\theta\,\gamma_h r_h\cdot(d_w\times h)$. Apply the same contact construction per word. The transpose is a convention for the analyzed directions and requires no transposition operation on a state. Only the common answer is reported.

**Equality and small alphabets.** The containing ball with center the sum of the separate centers has radius at most the sum of the radii. When that sum is positive equality in (1) for $\sin\theta>0$ requires and suffices that the common unit directions of contacts of all positive-radius sets have zero in their convex hull. Necessity follows by contact and equality in the triangle inequality at this candidate center. Sufficiency follows by using those directions as classical flags. With four answers the sets are centrally symmetric. Their radii equal the longest vector lengths, and one common maximizing line suffices and is necessary. Two classical flags always suffice for the four-answer classical optimum. The coherent optimum uses a binary projective measurement per word along a longest vector, reporting that corner or its opposite. For two answers it suffices to try the two opposite pairs in (1). An adjacent pair has half difference equal to the average of two corners, and the triangle inequality bounds its value by the average for their opposite pairs. Three answers give triangles for the individual words. In particular early knowledge of a single axis gives opposite points per word, so a coherent advantage over all flags need not require delayed disclosure.

## WT3 · PROVED · Allowing the classical flag to select a basis

Keep the physical plane fixed and allow all constant unitary rotations of its two counters. With a common pole and both quadratures, [ID3](../phase-009-information-disturbance/COINCIDENCES.md) shows that the joint command cost and vector peaks are unchanged by this choice. Write
$$
 D=d_{11},\quad E=d_{00},\quad u=-D-E,\quad a=D-E,\quad
 \delta=\eta^2|\det T_g|^2.
$$
In a reference frame of the outputs write $\eta T_g\sigma_i T_g^*=a_i I_2+\ell_i\cdot\sigma$ for all three coordinates. Let K have rows $\ell_i^\top$. A unit vector n specifies the eigenbasis of $n\cdot\sigma$ in descending order. Then
$$
 d_{10}=(u+Kn)/2,\qquad d_{01}=(u-Kn)/2,\qquad
 KK^\top=\delta I_3+aa^\top=:H .
$$
The trace identities and taking determinants for every real linear combination of the three Pauli matrices prove these formulas exactly as in [DT1](../phase-024-delayed-axis/TEMPORAL.md). In particular 11 and 00 do not change with the basis.

Grant the classical rival the whole four-answer menu. The optimum over bases still uses one fixed basis even if the rival may condition it on the full flag. Each conditional input and basis gives at most the best support over unit r and bases. The maximizing input and its antipode with equal weights attain this bound by negating answers at the antipode. Even a perfect continuous classical label cannot improve it.

For a choice of four corners $h_D,h_1,h_2,h_E$ in the word order, set
$$
 b=D\times h_D+E\times h_E+u\times\frac{h_1+h_2}{2},\qquad
 v=\frac{h_1-h_2}{2}.
$$
The vector whose length is optimized in the classical formula is $b+(Kn)\times v$. Its length is bounded by
$$
 |b|+\sqrt{\delta |v|^2+|a\times v|^2}. \tag{2}
$$
Indeed for $v\ne0$ project K onto the plane orthogonal to v. Its squared operator norm there is $\delta+|\operatorname{proj}_{v^\perp}a|^2$ by the identity for H. The zero case is direct. This bound need not always be sharp.

For the balanced test take $v=(1/2,1/2,0)$, $h_D=h_1=v$ and $h_2=h_E=-v$. Then $b=a\times v$. Write
$$
 w=a-\frac{a\cdot v}{|v|^2}v,\qquad
 n_*=\frac{K^\top w}{\sqrt{w^\top H w}},\qquad
 y_*=Kn_*=\frac{Hw}{\sqrt{w^\top H w}}. \tag{3}
$$
For $w\ne0$ the projection of $y_*$ perpendicular to v is parallel to w with positive scale and has maximum length, so (2) is attained. Use the equal mixture of antipodal preparations along $a\times v$ and its negative. For the positive preparation report $v$ on any first occupation and $-v$ otherwise. Reverse this rule for its antipode. Thus only one occupation bit and two final reports are needed by this rival. The numerical test checks that no other choice in (2) beats it.

For fixed menu the coherent expression in (1) is continuous in n and attains its maximum. A sphere net with Euclidean covering error $\epsilon$ suffices to approximate that maximum with error at most $\sin\theta\,\epsilon\sqrt{\delta+|a|^2}\max_h|h|$ in advantage. Each set radius changes by at most the maximum motion of corresponding points, and only the two single words move. The test below instead compares at exactly the classically optimal basis and allows the rival to vary its basis without limit **within this plane**.

## WT4 · NUMERICAL · The calibrated C plane

Use the last two 160-sine profiles of [005](../phase-005-detector-response/experiments/wide.txt), with [the Gram correction](../phase-005-detector-response/PULSES.md) and the reflected timing of [DR13](../phase-005-detector-response/ELECTRONIC-TEST.md). The [audit](checks/temporal.py) uses the direct-coordinate X,Y,Z components from the first four word rows of [ID4](../phase-009-information-disturbance/experiments/plane.txt) and its $P_Y$ printed as “maximum p”. As in DT4, $\delta=(2P_Y-1+D_Y+E_Y)^2-a_Y^2$, since $D_Y,E_Y<0$ there. All initial intervals have width $10^{-19}$. The audit uses rational endpoint arithmetic, integer square roots with grid $10^{-36}$ and no random search. For the three-report case it uses the half-longest side of an obtuse or right triangle, otherwise the product of the sides divided by four times area. These follow from the minimum-ball contact condition. Reflecting both gates sends every word vector to $R d_w$ with $R=\operatorname{diag}(1,-1,1)$. Relabeling the corners by $h\mapsto Rh$ sends each cross product to $-R(d_w\times h)$ and preserves all radii. Use this transformed direction also for the prepared flags and transposed spectator effects. This is a change of programmed axes.

**Classical optimum over all bases.** At $p=1/2,\ \theta=\pi/2$ the 256 choices in (2) have four maximizers from (3), swapping the two counters and negating all decisions. The next upper bound on success is 0.72852609794912. Therefore (3) gives the sharp classical optimum on this plane for every $k\ge2$. The [receipt](experiments/temporal.txt) encloses the following probabilities. Each displayed lower endpoint has width $10^{-14}$.

| Capture basis | Classical k=4 | Coherent k=2 | Coherent k=3 | Coherent k=4 |
|---|---:|---:|---:|---:|
| Original C | 0.65034217349032 | 0.68139140474923 | 0.68146586045272 | 0.68397834108894 |
| Classical optimizer (3) | 0.72911964885811 | 0.73099857477603 | 0.73103235971615 | 0.73283263379906 |

Even the **binary** coherent readout on the second row beats the best four-answer classical protocol on the whole plane by more than 0.00187. With four answers the gain exceeds 0.00371. This is an achieved coherent score at the classical optimizer. No claim that it optimizes the coherent basis is needed. The larger original-basis gap 0.03363 would be misleading if the rival could rotate the basis. A separate bound applies **at every common basis**. Keeping just 11 and 00 in the difference of the two radii formulas gives a lower bound by subadditivity of radius. This already gives a success gap above 0.00230766 at four reports, independent of n.

For a calibrated white-noise mixture $\xi|\Phi\rangle\langle\Phi|+(1-\xi)I_4/4$ the word-conditioned differences scale by $\xi$. At (3) the four-answer success exceeds the classical ceiling precisely above a visibility in $[0.98405298741690,0.98405298741691]$. This threshold applies to that noise model and setting only.

## WT5 · PROVED · Controls that remove the gain

- **Classical flags and steering.** Any separable extension can be simulated by a preparation flag identifying a product component, followed by simulated conditional spectator outcomes. More generally, suppose the spectator effects for all possible words steer the input rails into subnormalized states $\sum_\lambda p_\lambda P(h|w,\lambda)\rho_\lambda$ with one ensemble independent of w. By commuting the spectator effects through the local rail dynamics and taking the joint probabilities, the same flag simulation works. Integrals replace sums for continuous flags. Thus a violation with trusted operations excludes such a common hidden ensemble. This conclusion requires the specified separation of signal dynamics and spectator.
- **Reading too soon.** A spectator measured once independently of the word gives exactly a classical preparation ensemble, irrespective of whether the measurement is physically performed before or after the local drive. A collection of word-dependent measurements obtained by classical processing of one common spectator POVM has the same limitation. Conversely the Bell state and a common spectator POVM can prepare any such ensemble, by taking effects $2p_j\rho_j^\top$ for components $\rho_j$ of probabilities $p_j$. Completely dephasing the spectator into a fixed basis also leaves only classical preparation information. Losing it altogether gives fair guessing.
- **Discarding the conditional setting.** For a binary orbital record the two word vectors are opposite, so the four-answer classical and coherent values coincide. The same holds for collinear vectors by (1). At the classically optimal basis, physically merge words by first occupation **before** setting the spectator analyzer. This keeps the full classical optimum but rules out any improvement from the coherent record, even though the full two-bit readout permits one.
- **Freeing the orbital analyzer.** If the orbital stage instead allows any qubit POVM followed by conditional spectator measurements, then at four answers $2P_{\rm coherent}-1\le\sin\theta\sqrt{p^2+(1-p)^2}$ since $|d_w|\le m_w$ and $\sum m_w=1$. An arbitrary projective orbital basis perpendicular to one weighted corner attains it, and the classical rival ties by the binary-record argument. This additional freedom changes the apparatus. Direct coherent measurement of both quantum systems together would change it again. The separation in WT4 requires the actual passive orbital stage.
- **Known axis.** With an axis specified in advance and arbitrary orbital projective measurements, the same bound becomes $\sin\theta$, attainable without a coherent spectator. At zero sine or with only one report both comparisons give chance. For positive sine and at least two reports on a fixed multiword apparatus the equality test is instead collinearity of the nonzero $d_w\times e_i$ for that known axis, from (1). No general absence of a memory gain follows from early disclosure alone.

## WT6 · CONDITIONAL · A temporal count test

Use $T=100$ ps, source band 0.5–20.5 GHz above the edge in energy divided by Planck's constant, common pole 112 GHz, joint command RMS ceiling 2 and vector coupling and command peak allowances 3.857 and 14.384 in the [dimensionless units](../phase-005-detector-response/ELECTRONIC-TEST.md). The physical amplitudes are multiplied by $10^5$ in inverse square root seconds. Apply the direct-frame rotation (3) before conjugate reflection of **both** gates. The price follows from the rotated reflected commands. The background, source coherence, measurement phase, reset and loss require separate calibration. Entangled preparation and a coherent spectator surviving the full occupation readout latency are extra resources. The frame cost does not price that memory, its adaptive readout or source control. The memory must be distinguishable from the measured electron degrees of freedom and isolated from the charge dynamics. A spin-resolved channel by itself supplies no such memory. No hardware implementation or data are assumed.

For the four-report test in physical coordinates choose a corner maximizing $|d_w\times h|$ per word. Use the two effects $(I_2\pm(\widehat{d_w\times h}\cdot\sigma)^\top)/2$ on the spectator, reporting $h,-h$ respectively. A zero length can be guessed arbitrarily. Discard the raw word after this step. Repeat with a classical antipodal flag and the same programmed basis, and with the binary merge of WT5. Also randomize the spectator independently as a null. Verify on separate standards the four conditional orbital laws, charge resolution, switch timing, cross-talk, absence of flag-dependent drives, preparation fidelity and ground-state populations. The orbital word distribution on the mixed marginal must be the same across signs and axes. A passing marginal check alone cannot certify the correlations.

Take $2\,000\,000$ independent incidents on the coherent setting, equally split among the four signed inputs and blinded in random order. Record the success fraction, including 00 and 11. Its mean is the physical balanced success. The two-sided Hoeffding failure probability for sampling error above 0.0012 is at most $2\exp[-2(2\,000\,000)(0.0012)^2]<0.0064$. Require an independently established bound 0.00030 on the absolute success offset for that rule and uniformly for the physical classical comparison over C. For example a uniform TV bound that size on each conditional final response law given the signed input suffices. Claim a crossing only if the measured success less 0.0012 exceeds $0.72911964885812+0.00030$. The nominal gap exceeds twice the combined allowance $0.00150$, so on coverage the predicted setting clears the line even with adverse offsets. This bound concerns the primary test. Independent control runs with the same counts can be included by a union bound over the prespecified comparisons. With no uniform calibration the threshold addresses only the ideal classical model. Correlated trials require a new uncertainty budget. This is a prediction about a specific correlation-assisted temporal decision, with no change in single-electron preparation uncertainty.
