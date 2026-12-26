# A third coordinate from two electronic counters

## Record check

Read [the protocol](DESIGN.md), the [route index](../../05-meta-and-planning/ROUTES-INDEX.md), [005 capture](../phase-005-detector-response/CAPTURE.md), [007 mixed states](../phase-007-finite-reference/INSTRUMENT.md), [independent test](INDEPENDENT.md) and [source review](bibliography/). In 005-6 only the two y inputs were required. We keep their priors, the fixed aperture, one incident trial at a time, a fresh ideal sea, the same coherent clock, four unconditional words and equal transmission. Here training probes and possible unknown preparations span the two full-line rails. An identical-state ensemble is required for inversion. No arbitrary wave packet is inferred.

## ID1 · PROVED · The rank obstruction

Use $G$ for the isometry of gates into the aperture (extend by zero), $H_s$ for the full-line two-rail isometry of phase 005 and $P_F$ for the background projector. Set
$$
 T=G^*H_s,\quad A=G^*P_F G,\quad H=TT^*,\qquad
 0\le A+H\le I.
$$
The last inequality uses disjoint occupied and signal subspaces. Everything below after compression is bounded and finite dimensional. Let $P_{1,2}=(I\pm n\cdot\sigma)/2$ on the capture plane. A basis is specified up to output phases, swapping counters sends $n$ to $-n$. Write $\operatorname{adj}$ for the adjugate. By the determinant identity for a rank-one update, the word effects are
$$
 E_{11}=\eta^2(\det(A)I+T^*\operatorname{adj}(A)T),\qquad
 U_j=\eta(\operatorname{tr}(P_j A)I+T^*P_jT),
$$
$$
 E_{10}=U_1-E_{11},\quad E_{01}=U_2-E_{11},\quad E_{00}=I-U_1-U_2+E_{11}.
$$
Indeed a pure extra electron with vector c has two-mode covariance $\eta(A+Tcc^*T^*)$. The two-count law is its determinant by the Slater rule, each single marginal is a diagonal entry. The above effects therefore hold on every pure input, hence on mixtures by affinity. Inserting the mixed covariance inside the determinant would add a spurious quadratic term. For each pure input the covariance lies between zero and $\eta I$, so both-count and neither-count probabilities are nonnegative determinants. A single-only word has probability at least $1-\eta$ times its marginal since the determinant is bounded above by the product of the diagonals. The operators are positive and sum to I.

Write $E_i=w_iI+d_i\cdot\sigma$, so $p_i(r)=w_i+d_i\cdot r$ on the Bloch ball. Write a and h for the vector parts of A and H. For $0<\eta<1$ the measurement determines the entire rail density matrix from its probability law exactly when
$$
 \det H>0,\qquad n\cdot(a\times h)\ne 0. \tag{1}
$$
If T is singular all the signal terms are proportional to a fixed effect. Otherwise the real span of the effects is the span of $I,T^*T,T^*(n\cdot\sigma)T,T^*AT$ since $\operatorname{adj}(A)=\operatorname{tr}(A)I-A$. Invertible congruence by $T^{-1}$ gives $H^{-1},I,n\cdot\sigma,A$. The vector part of $H^{-1}$ is $-h/\det H$. Full dimension is equivalent to (1). A missing traceless direction yields identical laws for two antipodes. Conversely full dimension gives an inverse. In particular a scalar background or a background commuting with H fails for every basis, even with nonzero occupation. Whenever $[A,H]\ne0$ and T is invertible, only a great circle of readout axes fails. The two marginal means alone always leave a missing direction.

For the quantitative determinant, marginal normal and explicit inverse see [independent derivation](INDEPENDENT.md). The cross product witnesses the geometry of **compressed** operators. No commutator of arrival time and energy is used.

## ID2 · PROVED · A sharp test for every basis on one plane

The merged three-word record keeps 11, 00 and the sum $S=E_{10}+E_{01}=wI+u\cdot\sigma$. These effects are basis independent. Write
$$
 E_{10}-E_{01}=(g\cdot n)I+(Kn)\cdot\sigma
 =\eta[\operatorname{tr}((n\cdot\sigma)A)I+T^*(n\cdot\sigma)T].
$$
Take T invertible and $0<\eta<1$. Both single-only effects have positive central weight in every basis by the preceding bound. Thus $w>\|g\|$. Omit identically zero effects. Let $F_0$ denote the central Fisher matrix of the merged law, of rank at most two since the three vector parts sum to zero. For the two original antipodes on axis y, set $c=|y^Td_{11}|+|y^Td_{00}|$ and $\ell=K^Ty$. Then
$$
 2p(n)-1=c+\max\{|y^Tu|,|\ell^Tn|\},\quad
 F(n)=F_0+\frac{Bnn^TB^T}{n^TVn},
 \quad B=\sqrt w(K-ug^T/w),\quad V=w^2I-gg^T>0. \tag{2}
$$
The first formula sums the absolute vector projections, using $|x+z|+|x-z|=2\max(|x|,|z|)$. For the second, sum the two outer products of $(u\pm Kn)/2$ divided by $(w\pm g^Tn)/2$ and subtract $uu^T/w$. Each entry of F refers to one incident electron at the maximally mixed preparation.

For a required success $p_0$ let $L=2p_0-1-c$. If $L\le |y^Tu|$ the restriction is void. Otherwise impose $n^TQn\ge0$ for $Q=\ell\ell^T-L^2 I$. The cap is empty for $L>\|\ell\|$. With eigenvalues in descending order, $0\le\lambda_{\min}(F)\le\lambda_2(F_0)$ by minimizing on the two-dimensional space perpendicular to Bn. If the upper endpoint is zero the problem is settled. Otherwise for $0<z<\lambda_2(F_0)$ put
$$
 D=zI-F_0,\qquad M=B^T\operatorname{adj}(D) B-\det(D)V .
$$
Then $F(n)\succeq zI$ exactly when $n^TMn\ge0$. Indeed D has two negative eigenvalues and positive determinant. Subtracting the positive rank-one term leaves at least two negative eigenvalues. The determinant is nonpositive exactly when the third is nonpositive. Multiplication by $n^TVn$ gives the stated sign by determinant expansion.

An exact test maximizes $\operatorname{tr}(MX)$ over real symmetric $X\succeq0$ of trace one with $\operatorname{tr}(QX)\ge0$ when required. Nonnegative maximum is necessary and sufficient. A maximum exists at an extreme point by compactness in finite dimensions. If its rank were at least two, symmetric perturbations supported on its range have dimension at least three. A nonzero such perturbation can preserve both traces. Small changes of either sign preserve positivity, contradicting extremality. Thus $X=nn^T$. A dual certificate $M+tQ\prec0$, $t\ge0$, excludes the target without computing an optimizer. Bisection and compactness settle the endpoint as a limit when the cap is nonempty. For a strict rather than weak success constraint use the union of closed caps at rational higher thresholds. These results concern one fixed basis on every trial. Randomly varying the basis with label retention defines a different receiver.

## ID3 · PROVED · Physical price of the basis

Use the [DR1–DR2 inverse](../phase-005-detector-response/CAPTURE.md) with common pole and both complex controls available. For gate row $G'=GU$, where U is a constant unitary, the capture column transforms as $R'=U^*R$ (here primes denote a different design). The inverse solution becomes $W'=U^*WU$, $b'=U^*b$, $u'=U^*u$ by substitution and uniqueness. Thus joint command RMS, pointwise vector peaks, derivative cost, boundary conditions and pole are identical. No unpriced downstream mixer is needed in this model. This argument fails for unequal poles, separate component limits or an unavailable relative phase.

For $n_z>-1$, take the first column of U to be
$(\sqrt{(1+n_z)/2},(n_x+i n_y)/\sqrt{2(1+n_z)})^T$ and the second its orthogonal partner $(-\bar U_{21},\bar U_{11})^T$. Use the exchanged basis at the south pole. For physical trial C apply conjugate reflection to **both rotated gates**, equivalently use $\bar U$ on the reflected gates. The sea and rail overlaps conjugate as in [the time check](INDEPENDENT.md). This reflects the input y coordinate and exchanges sign labels. It preserves all singular values and the two optimized scores. The price used below is the reflected price.

## ID4 · NUMERICAL · Fixed controls and optimization certificate

[Program](checks/plane.py) and [outward bounds](experiments/plane.txt). Use the 160 integer pairs per gate of trial C in [the 005 output](../phase-005-detector-response/experiments/wide.txt). Units, Gram correction, sine projection on exact rail profiles, Si tails and the $10^{-30}$ profile budget follow [DR10](../phase-005-detector-response/PULSES.md). Only the **gates** have a finite expansion. The background is the continuum compression. Scale $10^{340}$ for interval endpoints. The code obtains the four effects, checks positivity and the determinant identity and brackets the least eigenvalue by Sylvester's criterion, requiring a negative leading minor on rejected bisection steps. The independent [direct check](INDEPENDENT.md) uses principal-value time quadrature for C. No Monte Carlo draws.

| Basis of the C plane | Sign success | Weakest central Fisher eigenvalue | Central inverse norm | Maximum logical entanglement fidelity |
|---|---:|---:|---:|---:|
| Original C | 0.667623001862 | 0.000165713747 | 77.6821 | 0.88980207 |
| Reserve | 0.667197459163 | 0.000587528046 | 41.2559 | 0.89003595 |
| Edge | 0.66680153702472 | 0.000819342660 | 34.9355 | 0.89015972 |

The last column describes a separate possible qubit implementation of the effects. The inverse norm uses the central multinomial weighting. The measured object is a three-component logical state. The worst central information factor relative to C is 3.54544 for Reserve and 4.94433 for Edge. These are neither gains in bits nor factors on sign success.

For Reserve normalize $(0,-8,100)$. For Edge normalize $(50787893235,-11071349491829,99385223454091)$. In exploratory binary64 arithmetic, parametrize the boundary by an angle about $\ell$, sample at 0.01 radian intervals then refine by powers of ten around the best angle. A small inward offset of $10^{-12}$ in the axial cosine allows rounding. The multiplier was estimated by stationarity in the transverse tangent direction. This post-inspection search selects witnesses only. The final proof of the bracket needs just the two integer triples and the multiplier. A development run stopped on a dimension error in the inertia test. It was corrected to take the first two leading minors of the full three-dimensional matrix. Small determinants are printed rescaled to avoid a rounded zero.

For the exact [half-gain threshold](../phase-005-detector-response/THRESHOLDS.md), about 0.66680153702458454, Edge beats even the outward upper threshold 0.666801537024585. For the relaxed threshold 0.666801537024584 and $z=0.000819342661$, $t=0.0033267288667$, the three leading minors of $-M-tQ$ exceed $0.000236$, $2.53\times10^{-8}$ and $1.62\times10^{-22}$. Thus the supremum, even under a strict crossing requirement, lies between 0.000819342659 and 0.000819342661. This certificate covers the continuum of bases on C. No optimization over other capture planes, hidden settings, general POVMs or stochastic controls enters it.

## ID5 · CONDITIONAL · Electronic test and tolerances

Assume the [DR13 calibration](../phase-005-detector-response/ELECTRONIC-TEST.md) at 100 ps, 112 GHz, $4/5$ transmission, shared clock, joint RMS at most 2, vector peaks allowed to 3.857 and 14.384, fresh preparation and reset. Keep 00 and double counts. Preselect C and Reserve. Edge's margin of about $1.34\times10^{-13}$ is too small for the following test. Guess minus exactly on 10 for both reflected settings. Blind the randomized input identities. Confirm the six cardinal responses and their common centre, response phase, charge resolution, leakage outside the two rails, temperature, drift and preparation mixtures with separate standards. A systematic error bound must include these effects and lost or falsely duplicated events.

For a concrete sufficient sampling design use $10^8$ independent repetitions **per preparation** for each of six cardinal inputs and the two marginal-blind probes at each of two settings. Across 64 word frequencies the probability of any sampling error exceeding 0.00021 is at most $128\exp[-2(10^8)(0.00021)^2]<0.019$ by Hoeffding and a union bound. Require an independent bound of 0.00010 per probability on systematic offsets, or enlarge the intervals. A total error of 0.00031 on the two y probabilities of word 10 keeps Reserve above the half-gain line under ideal predictions. To report a measured crossing require the lower confidence endpoint itself to clear the line. If the actual frequencies fall too close to the threshold, report inconclusive. This count assumes no serial correlations and specifies no cycle rate.

For inversion let $\widehat D$ have all four estimated gradient rows and $\widehat W$ the diagonal of estimated central weights from averaging one cardinal pair. With error at most $\epsilon$ per cell each row entry and each weight is within $\epsilon$. For nominal weights $w_i>\epsilon$ and nominal gradients $d_i$, the operator difference in whitened gradients is bounded by the Frobenius bound
$$
 b^2=\sum_i\left(\frac{\sqrt3\epsilon}{\sqrt{w_i-\epsilon}}+
 \frac{\|d_i\|\epsilon}{2(w_i-\epsilon)^{3/2}}\right)^2 .
$$
This follows by the mean-value theorem and rowwise triangle inequalities. Singular values change by at most b by the variational definition. Use the same bound centred on measured data for confidence intervals. At $\epsilon=0.00031$ even replacing each $\|d_i\|$ by $w_i$ gives $b<0.0037$ for each design (use lower weights 0.068, 0.361, 0.139, 0.429). This separates the nominal weakest singular values near 0.01287 and 0.02424. Test gradient rank directly and require separated confidence intervals before inferring an improvement.

For the decisive coincidence control use the reflected normal to the two marginal gradients from [the independent calculation](INDEPENDENT.md), fixed on calibration data before held-out probes. At C the two one-counter differences vanish while the absolute difference on 11 is about 0.005018. At Reserve the predicted magnitude is 0.009453 on its own normal. Independent counter models with identical marginals predict zero. Bound residual marginal differences and correlated electronics with randomized delays, empty-rail controls and detector cross-talk calibration. Removing the filled continuum mathematically kills the effect. Producing a sea-free physical control would require a different prepared background. A discrepancy after controls would reject the specified effective model. An agreement alone cannot identify the microscopic cause or establish survival of the incident qubit.

## ID5a · PROVED · Tighter control of the coincidence test

For one pure probe and a quasifree two-mode output, any individual word probability is a signed determinant of $M-L$ with L the diagonal hole indicator, as in [ID14](SECTORS.md). Along a segment of covariance contractions $-I\le M-L\le I$. Its two-by-two adjugate has eigenvalues exchanged and trace norm at most two. Integrating the determinant derivative along the segment, including singular points, gives a word error at most $2b_0$ for covariance uncertainty $b_0$ in operator norm. Add any independent worst-case readout probability error r. The [DR13](../phase-005-detector-response/ELECTRONIC-TEST.md) values $b_0=0.00002$, $r=0.00005$ give 0.00009 per word, leaving 0.00001 of the ID5 budget. Apply this to each pure component before mixing.

Let $a=p_{11}+p_{10}$, $b=p_{11}+p_{01}$ and $c=p_{11}-ab$. If the measured $\hat a+\hat b+4\epsilon\le1$, then $a+b\le1$ along the entire uncertainty segment. The 1-norm of the gradient of c in those three cells is $|1-a-b|+b+a=1$. For two blind-axis inputs, independent counts conditional on each input would consequently give $|\Delta\hat c|\le2\epsilon=0.00062$. This also works when the marginal means differ slightly. Under the ideal model with matched marginals the predicted magnitude is the full 11 difference. A correlated electronic background can mimic it.

For a conservative powered crossing test rather than only a confidence bound, $5\times10^8$ independent shots per setting and input with sampling tolerance 0.000094 give $128\exp[-2(5\times10^8)(0.000094)^2]<0.019$. Twice the combined tolerance is 0.000388, below Reserve's predicted margin 0.00039592. Under the model this covers both worst-case deviation from the prediction and the interval around the measurement. Realistic acquisition duration and control drift remain open.

For the physical success of Reserve itself, pooling the two sign cells gives a cheaper test at $n=10^8$ per sign. Use the same preassigned decoder and independent Bernoulli correctness indicators. The two-sided tail for error above 0.00014 is at most $2\exp[-4n(0.00014)^2]<0.000788$. With the systematic bound on the difference between nominal and physical success, the lower sampling endpoint is then at least $p_{\rm nominal}-0.00010-2(0.00014)>p_0$. The union with the earlier frequency test has failure probability below 0.020. Here the estimated parameter is actual physical performance including readout. A bias-corrected estimate of an ideal device would require a separate allowance.

A tighter simultaneous inversion test uses the nominal diagonal $W_0$ and $\hat s=\sigma_{\min}(W_0^{-1/2}\widehat D)$. Put $q=\epsilon\sqrt{3\sum 1/w_{i0}}$ and $t=\max_i(|\hat w_i-w_{i0}|+\epsilon)/w_{i0}$. When $t<1$, nominal whitening perturbs each gradient matrix in norm by at most q, and $(1-t)W_0\le W\le(1+t)W_0$. Thus the true weakest singular value is in
$$
 [(\hat s-q)_+/\sqrt{1+t},\,(\hat s+q)/\sqrt{1-t}].
$$
If every measured probability is also within $\epsilon=0.00031$ of its nominal prediction, then $|\hat s-s_0|\le q<0.002791$ and $t<0.00912$ for each basis by the stated minimum weights. Since $s_{0,\rm Reserve}>0.02423897$ and $s_{0,\rm C}<0.01287299$, the lower Reserve endpoint exceeds 0.01857 and the upper C endpoint is below 0.01854. Check the measured interval criteria directly when those nominal conditions fail.
