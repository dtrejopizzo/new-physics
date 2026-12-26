# Two coherence signs from the same two captured occupations

## Record check

12 December 2026. Read [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 023-20](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), [last decision](../phase-023-reference-limits/FINAL-MEMO.md), [design](DESIGN.md), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [004](../phase-004-global-modes/FINAL-MEMO.md), [005](../phase-005-detector-response/FINAL-MEMO.md) and [009](../phase-009-information-disturbance/COINCIDENCES.md). Project and context searches covered delayed choice, postmeasurement information, signs, passive capture, activation, real planes, word effects and basis rotation. The timing changes 023-20. Two decoders on one word record change the single contrast of 004-1 and the estimation constraint of 009-7. The real sign, tilted prior, priced plane, relaxed receiver and count test below are additional choices made during analysis. The tilted prior was selected after comparing the decoder branches.

**CITED.** Targeted arXiv, journal and Nature searches on that date used postmeasurement information, fixed cardinality, qubit discrimination, joint compatibility, Slater determinant counting, electron wave packets, coherence and tomography. [Carmeli, Heinosaari and Toigo, Theorem 1](https://arxiv.org/pdf/1804.09693#page=5) identify the equality criterion for unrestricted posterior discrimination. [Qubit discrimination, Corollary 1 and (23)](https://arxiv.org/pdf/2109.03581#page=4) allow an unused label at the unrestricted optimum for two binary qubit ensembles. DT4 restricts the physically available qubit POVMs. DT5 allows an arbitrary measurement **after** a channel into four Fock dimensions. See [Hassler et al., §II](https://arxiv.org/pdf/0802.0143#page=2) for determinant counting and [the electrical tomography experiment](https://www.nature.com/articles/s41467-019-11369-5) for a distinct many-trial objective. Passage checks for the arXiv texts, abstract-level comparison for tomography. See [phase bibliography](bibliography/) and [prior hardware review](../phase-005-detector-response/bibliography/) for context. This extends the decision rule on existing hardware assumptions. No new apparatus, patent or priority claim. An exhaustive search for the constrained optimum is deferred.

## DT1 · PROVED · Change of experiment and compatible scores

Use Paper 02 §§2, 7 and 9. One spin-resolved chiral channel with linear dispersion has the ideal filled negative-frequency sea. The Fourier sign on the line is positive, with ordinary frequency in Hz. For aperture duration T let $q=\nu T-21/20$ and $A_j(q)=\mathbf1_{[-1,1]}(q)\cos(\pi j q/2)$, $j=1,3$. Choose a sign $s=\pm1$ uniformly within either axis and send **one** fresh extra electron with spectrum
$$
 \sqrt{T/2}\,(A_1+s z_i A_3),\qquad z_X=1,\quad z_Y=i.
$$
Here the imaginary unit in $z_Y$ is independent of the axis index. Use axis probabilities $p_X=p,\ p_Y=1-p$. The signs are encoded in two orthogonal full-line rails above the sea with common mean excess energy $21h_{\rm P}/(20T)$ by evenness, where $h_{\rm P}$ is Planck's constant. All four orbitals have the same spectral support up to null sets. The Y pair is exactly the matched pair of Paper 02 with symmetrized time–energy covariance $-s\,3h_{\rm P}/(8\pi)$. Only Y has the asserted two blind densities. Already the frequency densities differ for X and its covariance is zero by reality in frequency. Time here concerns propagation through a clocked aperture. There is no assumption of a self-adjoint time conjugate to semibounded energy.

Fix a single capture plane and basis, then report at most k labels before learning i. No system survives to be measured again. Use two empty storage levels, the incident field, an external phase and time reference as in Paper 02, common loss to vacuum with transmission $\eta=4/5$ **per mode**, and the two final occupations. The four words in order are $11,10,01,00$. The empty word generally carries information and counts towards the reporting budget if kept distinct. This differs from independently erasing the whole record in the oscillator model. If a separate independent failure is imposed afterwards with probability r, it adds a random guess and multiplies every $2P_{\rm success}-1$ below by $1-r$. No extra erasure is used here.

Write $G:\mathbb C^2\to L^2(I)$ for an isometric gate frame, $I=(-T/2,T/2)$, $J$ for the two normalized rails restricted to I and $A$ for the compressed sea as in Paper 02. Set $B=G^*A G$, $T_g=G^*J$. All compressed operators are bounded on their stated spaces and inner products are linear on the right. Then $B+T_g T_g^*\le I_2$. Use Pauli matrices in the rail order 1,3 with $(\sigma_Y)_{12}=-i$. At the two poles of axis i the output covariances are
$$
 M_{i,\pm}=\eta\left[B+T_g(I_2\pm\sigma_i)T_g^*/2\right].
$$
Their word laws are $(\det M,M_{11}-\det M,M_{22}-\det M,\det(I_2-M))$ in the measured basis. This is Wick's rule for the pure extra electron over the sea, followed by vacuum loss. It gives nonnegative normalized probabilities including both false captures and misses. For mixtures average these laws. Applying the determinant directly to an averaged covariance can give the wrong answer.

For a given word write its half difference in probabilities between the two signs along i as $d_{w,i}$. Abbreviate
$$
 D_i=d_{11,i},\quad E_i=d_{00,i},\quad
 a_i=D_i-E_i,\quad u_i=-D_i-E_i,\quad c_i=|D_i|+|E_i| .
$$
Expand $S_i=\eta T_g\sigma_i T_g^*=a_i I_2+\ell_i\cdot\sigma$ in the original output frame. Indeed $\operatorname{tr}S_i/2=D_i-E_i$ by the word law. A basis choice is equivalent to taking $P_{1,2}=(I_2\pm n\cdot\sigma)/2$ for any unit vector n. The half differences for the two single-only words are
$$
 d_{10,i}=(u_i+\ell_i\cdot n)/2,\qquad d_{01,i}=(u_i-\ell_i\cdot n)/2 .
$$
Thus the exact simultaneous uncompressed TV pair for one setting, using the best sign for each axis, is
$$
 V_i(n)=c_i+\max(|u_i|,|\ell_i\cdot n|),\qquad
 [\ell_i\cdot\ell_j]_{i,j=X,Y}=\delta I_2+aa^\top,\quad
 \delta=\eta^2|\det T_g|^2 . \tag{1}
$$
The first identity is [ID2](../phase-009-information-disturbance/COINCIDENCES.md) applied twice. For the second take the determinant of $\sum_i t_i S_i$ for every real t. This gives $(a\cdot t)^2-|\sum_i t_i\ell_i|^2=-\delta |t|^2$. In particular all allowed pairs of projections $z_i=\ell_i\cdot n$ fill the ellipse $z^\top H^+z\le1$ in the range of $H=\delta I_2+aa^\top$, with $+$ denoting the pseudoinverse. The least squared norm solving the projection equations is that quadratic form and a perpendicular component can fill the unit norm. This also covers rank loss. No mixing of recorded settings is required.

## DT2 · PROVED · Exact optimum and hardware recovery on each plane

Assign a sign pair $h_w\in\{\pm1\}^2$ to each word with at most k distinct pairs. Put $t_i=p_i(h_{10,i}-h_{01,i})/2$. The optimum on this plane is
$$
 \boxed{2P_k-1=\max_h\left\{
 \sum_i p_i\left[D_i h_{11,i}+E_i h_{00,i}
       +u_i(h_{10,i}+h_{01,i})/2\right]
 +\sqrt{\delta |t|^2+(a\cdot t)^2}\right\}.} \tag{2}
$$
Indeed success for fixed decisions is $(1+\sum_{i,w}p_i h_{w,i} d_{w,i})/2$. A randomized encoder and decoder cannot improve the optimum. Holding either fixed, the other enters linearly on a product of simplices so can be replaced by a deterministic optimum in turn. The remaining n term is the support of (1). Choose n along $\sum_i t_i\ell_i$, arbitrary if zero, and use eigenvectors of $n\cdot\sigma$ in descending order as the gate rotation. This proves attainment. There are only 256 assignments before symmetries. One label gives one half. Beyond four nothing improves. With a known axis and $k\ge2$ this recovers the eigenbasis occupation rule of [G1](../phase-004-global-modes/GLOBAL-THEOREM.md). With a fixed prewired basis omit the maximization over n and use the signed linear term itself.

On either exact Y-optimal plane of [G8](../phase-004-global-modes/SPECTRAL-CHECK.md), take the graph frame $G=([e,v]+X)(I_2+X^*X)^{-1/2}$ from [G3](../phase-004-global-modes/GLOBAL-THEOREM.md), or its conjugate reflection. Here X in the graph denotes the optimizing map. Then
$$
 \delta=\frac{\eta^2 d^2}{\det(I_2+X^*X)},\qquad d^2=\det(J^*J).
$$
This follows since the graph columns added to the frame are orthogonal to the rails. Together with (2) and DT1 this gives the exact value there for every prior and k. Conjugate reflection reverses the Y labels and preserves the X labels, hence both planes give equal optimized values. The known Y optimum is [enclosed at 0.66873421236863](../phase-004-global-modes/experiments/certificate.txt). The ideal profiles are bounded but can wind arbitrarily rapidly near the edges. Passive realization uses the inverse of Paper 02 §9 including its internal Hamiltonian. Finite priced controls below are different.

## DT3 · PROVED · A gap surviving reoptimization of the capture plane

Let $m_i=|\ell_i|$, and $t_i',-w_i$ be the ordered eigenvalues of $S_i$. They have the indicated weak signs, $t_i'w_i=\delta$, $m_i=(t_i'+w_i)/2$ and both magnitudes are at most $\eta$. In their eigenbasis, expansion about the covariance midpoint gives
$$
 2D_i=t_i' (M_{\rm mid})_{22}-w_i(M_{\rm mid})_{11}
 \in[-\eta w_i,\eta t_i'] .
$$
Therefore
$$
 m_i-|u_i|=\min(t_i'-2D_i,w_i+2D_i)
 \ge(1-\eta)\min(t_i',w_i)\ge (1-\eta)\delta/\eta .
$$
The separately optimized advantages are $V_i^*=c_i+m_i$. For $\delta>0$ their maximizing axes cannot coincide by (1). At $\delta=0$ all $\ell_i$ are collinear or zero, so one basis suffices with four reports. Compression to fewer reports may still cost success.

Write $p_{\min}=\min(p,1-p)$ and $\kappa=(1-\eta)/\eta=1/4$. If on either axis the single-only words receive the same decision, the weighted loss in advantage is at least $p_{\min}\kappa\delta$. Otherwise the loss is at least
$$
 p_{\min}(m_X+m_Y-\max_\pm|\ell_X\pm\ell_Y|)
 \ge p_{\min}\frac{\delta}{2\eta}.
$$
For the first inequality extract the common weight and bound the rest by the individual optima. For the second use $m_Xm_Y\ge\delta+|a_Xa_Y|$ by squaring, then rationalize and use $m_i\le\eta$. Hence even the better branch loses at least $p_{\min}\kappa\delta$.

Now allow **any** family of planes with all bases available, the same family when the axis is known. Let $W_i=\sup V_i^*$ over that family. Suppose $W_Y\ge\eta d+g$ for a known $g>0$. In the Y case $t_Y',w_Y\le b=\eta d$ by compressing the aperture difference. By G1
$$
 V_Y^*\le \max(t_Y',w_Y)+\eta\min(t_Y',w_Y)
       \le b+\eta\delta/b .
$$
The last bound follows because $x+\eta\delta/x$ increases on $x\ge\sqrt\delta$ for positive x. The zero case is direct. The weighted loss relative to the separately optimized advantages is therefore at least $p_{\min}\max(\kappa\delta,g-\delta/d)$ for each plane. Minimizing this lower bound and converting to success gives
$$
 \boxed{\frac{1+\sum_i p_i W_i}{2}-\sup_{\rm planes}P_k
 \ \ge\ \frac{p_{\min}}{2}\,\frac{\kappa g}{1/d+\kappa}.} \tag{3}
$$
The separately informed benchmark uses two reports per chosen axis. The common receiver can have any number of reports. A positive gap holds for every nontrivial axis prior. The proof needs neither attainment nor a finite-dimensional aperture truncation.

## DT4 · NUMERICAL · Four labels can actually be necessary

Use the 160-sine [trial C](../phase-005-detector-response/experiments/wide.txt), last pair, with the exact Gram correction and reflected timing of [DR10–DR13](../phase-005-detector-response/ELECTRONIC-TEST.md). This plane is a calibrated witness within the priced model. No global optimization of that plane is assumed. The [audit](checks/temporal.py), run from this phase with `python3 -I -S -B -W error checks/temporal.py`, takes the X and Y components of 11 and 00 from the direct C block of [ID4](../phase-009-information-disturbance/experiments/plane.txt) and its “maximum p” interval $P_Y$. By the [original calculation](../phase-009-information-disturbance/checks/plane.py), $m_Y=2P_Y-1-c_Y$. Thus $\delta=m_Y^2-a_Y^2$ lies in $[0.07089860980626,0.07089860980627]$. No rotation angles need fitting. The sign pairs below give X first in direct-frame coordinates, ordered $11,10,01,00$. **For the actual reflected control, reflect both optimized gates and negate the Y decision in every pair.**

| X probability | k | Direct decisions | Optimal success on this plane |
|---:|---:|---|---:|
| 1/2 | 2 | `+- -+ +- +-` | 0.61452436104211 |
| 1/2 | 3 or 4 | `-- -+ +- +-` | 0.61895245705643 |
| 4/5 | 2 | `-+ -+ +- +-` | 0.62402198146885 |
| 4/5 | 3 | `-- -+ +- +-` | 0.62854511565858 |
| 4/5 | 4 | `-- -+ ++ +-` | 0.63183188605016 |

Entries are lower endpoints with width $10^{-14}$. The [receipt](experiments/temporal.txt) uses exact rational intervals, integer square roots padded to a grid $10^{-24}$, and all assignments modulo swapping 10 and 01. The maximizing assignment beats every other retained assignment strictly at each tested prior and k. Separate optimization on the same plane gives 0.65770569593299 and 0.65175531237558 respectively to the same enclosure convention. Thus the last label gains over 0.00328 at the tilted prior. At uniform prior three suffice, and two lose over 0.00442. This is a change of optimal decision alphabet on one plane. Four labels need not be necessary on a different plane.

Using $g=2P_Y-1-\eta d$ with the [G7 d interval](../phase-004-global-modes/experiments/certificate.txt), the factor $\kappa g/(1/d+\kappa)$ in (3) exceeds 0.0028. Thus for every family admitting the priced C plane the global gap exceeds $0.0014 p_{\min}$ in success at positive weights, even with reoptimized gates. The same lower bound applies to the Y-optimal plane alone since its Y value is larger. This implication uses the numerical inputs with the analytic DT3 inequality.

## DT5 · PROVED using DT4 · A larger detector class changes one answer

As a control, grant **arbitrary** POVMs on the two already captured modes at fixed C. Sector dephasing leaves all four states unchanged. The empty and double sectors are scalars. Optimize their decisions independently when up to four reports are permitted. On the one-particle block the two differences are $u_i I_2+\ell_i\cdot\sigma$ by the Fock formula of Paper 02. For a sign pair $s$ put
$$
 A_s=\sum_i p_i s_i u_i,\qquad b_s=\sum_i p_i s_i\ell_i .
$$
The best one-particle contribution to advantage is
$$
 \min_{\gamma,z}\{\gamma:\ \gamma-A_s\ge |b_s-z|\ \text{for all }s\}.
$$
Indeed maximize $\frac12\sum_s\operatorname{tr}M_s(A_s I_2+b_s\cdot\sigma)$ over effects summing to identity. The dual majorant is $\gamma I_2+z\cdot\sigma$. Strict feasibility holds on both sides, using $I_2/4$ per outcome and a large scalar majorant. Finite-dimensional semidefinite duality gives equality and attainment.

For a projective competitor using two pairs write their coefficients as $(A_0\pm a',b_0\pm b')$, $L=|b'|>|a'|$. Its optimized contribution is $A_0+L$. A dual certificate at that value must have
$$
 z=b_0+(a'/L)b' .
$$
The distances to $b_0\pm b'$ must sum to at least $2L$ and their bounds sum to exactly $2L$, fixing the point on the segment. Use the two assignments that optimize (2) at $k=4$, one per prior in DT4. For $p=1/2$ the pairs on the one-particle sector are $(+,-),(-,+)$ and the remaining $(+,+)$ constraint fails by over $0.031$ in the dual inequality. Hence the larger measurement class gives a **strict** gain there. This violation certifies strict improvement without quantifying the gain.

For $p=4/5$ the pairs are $(+,+),(-,+)$. Both remaining constraints have slack above $0.0019$ by [the last lines of the audit](experiments/temporal.txt), using (1) to evaluate the vector norms. Thus even the enlarged optimum equals the last row of DT4. Complementarity forces both unused one-particle effects to vanish in that block and both active pairs to occur because each active kernel is one-dimensional. The other two pairs $(-,-),(+,-)$ are forced respectively by the strict signs on 11 and 00. All four answers are required even with an arbitrary measurement on the captured modes. This concerns the four-dimensional output after physical capture. Granting arbitrary measurements directly on the input qubit removes that restriction.

## DT6 · PROVED · Reoptimizing the planes at a price

**Ideal aperture.** For the actual zero-temperature sea and unrestricted orthonormal gates, the supremum of (2) has a finite approximation with an explicit truncation error. In the [G6a representation](../phase-004-global-modes/SPECTRAL-CHECK.md) the aperture is $L^2(0,1)$ and A is multiplication by $\lambda$. Divide it into N equal intervals. In each interval retain the two restricted signal columns and two further orthonormal vectors in their orthogonal complement. This uses at most $4N$ dimensions. For any frame G keep its projection onto the two local signals and replace the orthogonal remainder in each interval by two columns in the reserved complement with exactly the same local Gram matrix, using its positive square root. The resulting isometry preserves $T_g$ and the compression of multiplication by the midpoint step function. Since the true multiplier differs from this step function by at most $1/(2N)$, the true compressed B changes by at most $1/N$ in operator norm. No approximation of the input rails was made here. Each physical word probability changes by at most $2\eta/N$ by the two-by-two determinant bound of [ID5a](../phase-009-information-disturbance/COINCIDENCES.md). Every success probability therefore changes by at most $4\eta/N$ by total variation. The optimized finite value with the **true** compressed multiplier is a lower bound, and adding $4\eta/N$ bounds the full supremum.

For implementation choose local polynomials to complete the signal spans by Gram–Schmidt. The signals remain independent on every open interval by analyticity in the interior. In the logit variable their Fourier integrals before division by the nonzero weight extend to a strip by exponential decay of the transformed bounded profiles. Thus an interval relation would hold on the entire line, contradicting rail independence. Polynomial candidates can be searched by certifying strictly positive Gram determinants. The [G6b polynomial construction](../phase-004-global-modes/SPECTRAL-CHECK.md) gives converging global $L^2$ errors, valid also for each restriction. Integrals of finite powers of the logit against polynomials can be cut away from the ends with explicit vanishing tails by integrating powers of $|\log\lambda|$ or $|\log(1-\lambda)|$ there. A rational entry grid and polar correction give finite nets of the resulting frames. Rounding within Frobenius distance $\epsilon/2<1$ before correction suffices for operator error $\epsilon$ by the singular value bound. Telescoping covariances as in [DR8](../phase-005-detector-response/THRESHOLDS.md) costs at most $12\eta\epsilon$ in success, uniformly over the finite decoders. Even if the inverse transformed frame is unbounded, smooth compactly supported gates with polar correction approximate it in $L^2$, at the same error rule. Equivalently enumerate smooth sine frames until a lower witness reaches the desired tolerance below the certified upper bound. This establishes recovery in the ideal supremum sense, without inferring attainment from the grids.

**One common pole.** For the priced model use [DR1–DR3](../phase-005-detector-response/CAPTURE.md) at dimensionless time in $(0,1)$, with $G$ given by two columns in $H^1_0$. Write $C_{\rm drv}=\int|b'|^2$ for the derivative cost of the inverse coupling b. With zero internal Hamiltonian, pole frequency f in Hz and command RMS ceiling U, require
$$
 C_{\rm drv}\le H=(2\pi fT)^2(U^2-2\log5).
$$
The inverse maps a constant basis change to a constant unitary rotation of the complete command vector. Thus (2) prices every optimized basis at the original joint RMS and vector peak norms. This would need rechecking for unequal poles or separate component caps. No additional downstream mixer, ancillary electron, free index or memory is used.

For every feasible H let $P_k(H)$ be the maximum of (2) under this constraint, with no extra peak cap. It exists by [DR5](../phase-005-detector-response/THRESHOLDS.md) compactness, a uniform embedding bound on the gates, weak lower semicontinuity of the cost and continuity of the finite decoder maximum. More explicitly use the rounded, interpolated, polar-corrected frames Q of DR8 steps 1–4 with the stated errors $E_h,D_C(h)$ tending to zero and mesh $h\downarrow0$. Keep Q when its lower cost endpoint is at most $H+D_C(h)$, using upper rounding of that threshold. The maximum of the upper success endpoints on these frames, plus $12\eta E_h$, converges from above after taking running minima. The error covers any fixed basis and decoder and hence the maximum. Conversely every sequence of grid maximizers has a uniformly converging subsequence with weak $H^1$ convergence, cost at most H in the limit and the limiting score. Every such limit attains the optimum. A retained finite mesh winner may overspend, by at most the price relaxation plus rounding. The construction gives an exact limit and a recovery statement at the hard budget, without a general finite error bar for the limit waveform.

For strictly feasible frames the analogous best verified lower endpoints converge to $\sup_{H'<H}P_k(H')$ by the same approximation. Thus the bounds close at all left continuity points, with at most countably many exceptions by monotonicity. There is a useful guaranteed range. If C is admitted, $k\ge2$ and $p\le0.03$, a Y-only policy on C gives advantage at least $(1-p)0.33524$. Any plane invariant under ordinary complex conjugation gives at most $(1-p)0.30240+p$ by [EP4](../phase-005-detector-response/ENDPOINT.md) and the trivial X bound one. The former is strictly higher throughout this range. A maximizer on the cost boundary therefore cannot be a local minimum of $C_{\rm drv}$, since [DR6](../phase-005-detector-response/THRESHOLDS.md) forces such a minimum to be real in a suitable basis. Arbitrarily close strictly cheaper frames exist and continuity closes both bounds. This last argument does not certify left continuity at the two DT4 priors. The global grids were not evaluated.

## DT7 · CONDITIONAL · One electronic test of the fourth report

Use the reflected C plane at $T=100$ ps, a common 112 GHz pole and the priced command from [005](../phase-005-detector-response/ELECTRONIC-TEST.md). Use the same clock, fresh sea, coherent source, reset and terminal charge readout. Joint RMS at most 2 and vector peak allowances 3.857 for coupling and 14.384 for command suffice under the stated inverse model. Controls require both quadratures with the calibrated response. Coupling and equivalent command in inverse square root seconds equal their dimensionless values times $10^5$. The source band is 0.5–20.5 GHz above the edge in energy divided by Planck's constant.

At $p=4/5$, take the **direct** basis along $-\ell_X$ by DT2, then conjugate-reflect both gates. In this physical basis the four reports in word order are $( -,+),(-,-),(+,-),(+,+)$. Guess X positive exactly when the **first level is empty**. For Y guess positive on even total charge. Freeze the settings and record before disclosing the axis. Blinding must prevent drive leakage of the input or axis. Dephasing the two rails uniformly before readout should give one half, since both signs become the same mixture. Reversing Y at the source should reverse its contrast. Verify all four conditional probabilities on separate calibration data, including misses, thermal leakage, extra particles, drift and count confusion. The time and energy marginal control of Paper 02 applies to Y only.

Use $10^6$ independent trials per signed preparation in blinded randomized order and weight the four empirical success fractions by $p_i/2$. Under independent sampling the probability of a sampling error over 0.0012 is at most
$$
 2\exp[-2(10^6)(0.0012)^2/0.34]<0.00043
$$
by Hoeffding, since the four squared weights sum to 0.34. Require a separate systematic bound of 0.00020 in success on the tested rule and, to compare to an entire physical three-label family, uniformly over its allowed bases. A per-preparation TV bound of that size suffices. Declare a crossing only if the measured lower sampling endpoint exceeds $0.62854511565859+0.00020$. The predicted margin above 0.00328 exceeds twice the combined allowance 0.00140, giving power under these hypotheses. Without a uniform hardware bound this tests only the specified model benchmark. Serial dependence requires a different sampling bound. No data are available. The test does not compare a four-report plane against every reoptimized three-report plane.
