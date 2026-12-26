# When do two optimal displacement tests certify a quantum memory?

## Record check

13 December 2026. See the [design](../03-research/phase-039-training-cost/DESIGN.md#full-two-row-constraint-and-a-mixed-output-test), [subsequent control choice](../03-research/phase-039-training-cost/DESIGN.md#passive-transfer-and-a-finite-memory-control), [context](../01-context/), [register through 039-257](../05-meta-and-planning/ROUTES-INDEX.md), [priority notes](../03-research/phase-039-training-cost/bibliography/), [goal](../05-meta-and-planning/05-GOAL.md), the [phase 006 counterexample](../03-research/phase-006-modular-reconstruction/TRANSFER-TEST.md), [022 contraction](../03-research/phase-022-positive-kernels/TANGENT.md) and [GDT1–8](CROSS-TANGENTS.md). Reopen 039-243 with a fixed noisy channel before the final measurement. The output can be mixed. GDT3 considered what quantum information remains **after** a classical label. Here the choice of analyzer is made **after** a common channel but **before** issuing any labels. No closed classical record can be remeasured.

The decision concerns a conditional five-dimensional code. The pole, success flag, postprocessing, alphabet, timing and score bounds are resources. The application uses the same four displaced directions as GDT4. The final finite-sample control uses additional, specified superpositions. The [separate capture model](POLE.md) explains how to load a memory and how blank words affect the accounting.

## GMR1 · PROVED · A channel at the minimum report count

Let the transmitted space be $\mathbb C\psi\oplus\mathcal T$, $\|\psi\|=1$, $\dim_{\mathbb C}\mathcal T=d$, $n=d+1$. A fixed trace-preserving quantum channel $\mathcal N$ takes this code to a finite accessible system of arbitrary dimension. This includes any retained classical flags. The choice of test is hidden from the channel. Everything available for the later choice passes through this output. No initial correlated decoder memory is free. Each test t admits its own POVM on the output, at most n reported labels and real scores. Scores are chosen in advance but can depend on the direction being scored. Work in conditional units on the transmitted branch.

Let $Z=[\sqrt{w_i}\,e_i]$ with unit tangent directions $e_i\in\mathcal T$ and positive weights that can depend on the test. For the pulled-back effects $F_l=\mathcal N^*(M_l)$, masses $m_l=\langle\psi,F_l\psi\rangle$ and $c_{li}=\Re\langle\psi,F_l e_i\rangle$, use the finite reward
$$
 X=\sum_{li}w_i(2c_{li} b_{li}-m_l b_{li}^2).
$$
All terms can be obtained by polarization from probabilities on the base and the two normalized superpositions $(\psi\pm e_i)/\sqrt2$. In GDT6's incident convention use its inverse-filter preparations and divide the reward by p. A scored failure port changes this convention as in GCP1. Only on positive-mass labels with the maximizing scores does X equal the corresponding regular quarter-Fisher sum. At zero mass all cross terms vanish. This definition precludes assigning singular information to a dark output.

Assume $ZZ^t$ nonsingular and factor it as $U\Sigma U^t$, with U unitary and diagonal $\Sigma>0$ as in GDT1. Write $\kappa=\min\Sigma_{jj}$, $L=U\mathbb R^d$ and define the real space $\widehat L=\mathbb R\psi\oplus L$. Its choice is intrinsic. The conjugation with fixed space L has matrix $U U^t$ acting on conjugated coordinates, the unitary polar factor of $ZZ^t$. The full-channel optimum and loss are
$$
 X_*=(\|Z\|_F^2+\operatorname{tr}\Sigma)/2,\qquad \Delta=X_*-X\ge0.
$$
For the ideal code and any prescribed uniform masses the optimum is attained with n labels and $|b_{li}|\le\sqrt d$ using a real orthonormal basis of $\widehat L$ with positive base amplitudes $1/\sqrt n$. Indeed the normalized tangent components have magnitude at most $\sqrt{1-1/n}$ at each label. A unitary identification of $\widehat L$ with $\mathbb R^n$ can send $\psi$ to the uniform vector. This bound is exactly two in the electron example.

**Rigidity with an error estimate.** Let V have rows $\langle\psi,F_l\,\cdot\,\rangle/\sqrt{m_l}$ on $\mathcal T$, taking zero for missing and dark labels and padding to n. Put $q=(\sqrt{m_l})_l$. Then $V^\dagger V\preceq I$, $q^t V=0$ by the POVM inequality. Completing squares gives $X\le\|\Re(VZ)\|_F^2$. For $VU=M+iN$ in real coordinates,
$$
 X_*-\|\Re(VZ)\|_F^2=
 \tfrac12\operatorname{tr}[(I-V^\dagger V)(ZZ^\dagger+U\Sigma U^\dagger)]
 +\operatorname{tr}(N\Sigma N^t).
$$
Expand the square as in GDT1. Both terms are nonnegative. Consequently
$$
 r=\operatorname{tr}(I-M^t M)
 =\operatorname{tr}(I-V^\dagger V)+\|N\|_F^2\le 2\Delta/\kappa.
$$
The real square matrix $B=[q,M]$ is contractive. Choose a polar orthogonal completion O with the same first column q, by completing the polar factor of M in $q^\perp$. Its rows represent an orthonormal code basis $a_l\in\widehat L$. In these coordinates each $F_l$ at positive mass dominates the outer product of the adjoint of the row $[q_l,(VU)_l]$ with itself by Cauchy–Schwarz. For dark labels the zero row works. Hence
$$
 \sum_l(1-\langle a_l,F_l a_l\rangle)
 \le\sum_l(1-(B O^t)_{ll}^2)
 \le 2(n-\operatorname{tr}|B|)\le 2r .
$$
The last step uses $1-s\le1-s^2$ on the singular values. At equality of the reward with $X_*$ we have $r=0$, all n masses are positive since B is orthogonal with any zero-mass row zero by construction, and the pulled-back effects are exactly the projectors on this basis. With fewer than n labels $r\ge1$. The argument uses the **number of labels at the end of the analyzer**. Extra internal outcomes summed before scoring are allowed.

## GMR2 · PROVED · One recovery works for both discovered bases

For any orthonormal code basis $a_l$, suppose an output POVM identifies the equally likely basis inputs with average error $\epsilon$. The single recovery
$$
 \mathcal R(Y)=\mathcal N^*(S^{-1/2}Y S^{-1/2}),\qquad S=\mathcal N(I),
$$
on the support of S, followed by the ideal basis measurement gives error at most $2\epsilon$. The inverse is on the support. Send the complementary trace to a fixed code state to complete the channel. It is trace preserving because $\operatorname{tr}\mathcal N^*(Z)=\operatorname{tr}(SZ)$. It is independent of the basis. This is the transpose recovery and the square-root measurement inequality of [Barnum and Knill](https://arxiv.org/pdf/quant-ph/0004088v2#page=11).

For a direct proof put $\rho_l=\mathcal N(|a_l\rangle\langle a_l|)$. Hilbert–Schmidt Cauchy–Schwarz applied to $S^{-1/4}\rho_l S^{-1/4}$ and $S^{1/4}M_l S^{1/4}$ jointly in l gives
$$
 n^2(1-\epsilon)^2\le
 \Big(\sum_l\operatorname{tr}\rho_l S^{-1/2}\rho_l S^{-1/2}\Big)
 \Big(\sum_l\operatorname{tr}M_l S^{1/2}M_l S^{1/2}\Big).
$$
The second factor is at most $\operatorname{tr} S=n$ since $M_l\le I$. The first equals n times the recovered success. This proves the estimate also at singular S.

In particular for Kraus operators $T_j$ of $\mathcal R\mathcal N$ and $\mathcal D_a$ the algebra of diagonal matrices in the discovered basis, GMR1 gives
$$
 \sum_j\operatorname{dist}_F(T_j,\mathcal D_a)^2
 =\sum_l(1-\langle a_l,\mathcal R\mathcal N(|a_l\rangle\langle a_l|)a_l\rangle)
 \le 4r\le 8\Delta/\kappa .
$$
The equality follows by summing off-diagonal squared matrix entries and using trace preservation. This reduces questions about unknown measurements after a noisy channel to one linear comparison in the original code.

## GMR3 · PROVED · Exact two-test criterion and stability

For two weight choices let $J_1,J_2$ be the conjugations on the tangent space with fixed real spaces $L_1,L_2$. Define
$$
 \sigma=\min_{x\in L_1,\ \|x\|=1}\|(I-J_2)x\|/2 .
$$
This is the sine of the smallest real principal angle, using the real inner product $\Re\langle\,\cdot\,,\,\cdot\,\rangle$. It is positive exactly when $L_1\cap L_2=\{0\}$. Let $F_e$ be the entanglement fidelity of the maximally mixed code state through $\mathcal R\mathcal N$, equivalently its normalized Choi state's overlap with the maximally entangled vector.

**Theorem.** Assume the two symmetric products are nonsingular and the GMR1 score cap is at least $\sqrt d$. At most n labels are allowed for each test. When $\sigma>0$ a channel attains both ideal rewards with separate measurements if and only if it is perfectly reversible on the entire code. When $\sigma=0$ some irreversible channel attains both. If test one has all base masses at least $m_0>0$, then for $\sigma>0$
$$
 1-F_e\ \le\ \frac8n\left(1+\frac{2}{m_0\sigma^2}\right)
 \left(\frac{\Delta_1}{\kappa_1}+\frac{\Delta_2}{\kappa_2}\right).                 \tag{1}
$$
The mass threshold is observable on the base. The exact claim does not require it as an additional promise. The bound becomes uninformative for small gaps or small masses. No efficient implementation of the transpose recovery is inferred.

**Proof.** For a Hermitian matrix H let $D_t$ be its orthogonal diagonal projection in each discovered basis and $h_t=\|H-D_t\|_F$. Since $D_t$ has real diagonal, $x_t=(I-|\psi\rangle\langle\psi|)D_t\psi\in L_t$. Then
$$
 \sigma\|x_1\|\le\|x_1-x_2\|\le h_1+h_2.
$$
The norm squared of $x_1$ is the variance of the diagonal entries of $D_1$ with probabilities $m_l$. It bounds $m_0\min_c\|D_1-c I\|_F^2$ from below. Thus
$$
 \operatorname{dist}_F(H,\mathbb C I)^2\le h_1^2+(h_1+h_2)^2/(m_0\sigma^2).
$$
Apply the resulting bound by $(1+2/(m_0\sigma^2))(h_1^2+h_2^2)$ to both Hermitian parts of each $T_j$, since the diagonal projections commute with adjoints. Finally
$$
 1-F_e=1-\sum_j|\operatorname{tr}T_j|^2/n^2
 =n^{-1}\sum_j\operatorname{dist}_F(T_j,\mathbb C I)^2 ,
$$
by the maximally entangled vector formula. GMR2 proves (1). At zero deficits GMR1 gives positive masses so every recovered Kraus operator is scalar. Conversely perfect recovery followed by the two ideal analyzers attains both optima.

For $\sigma=0$ take any common unit real tangent x. The vector $a=(\psi+\sqrt d\,x)/\sqrt n$ is the first row of a uniform-mass real basis in **either** space. Complete each basis by rotating the remaining rows so that all overlaps with $\psi$ are $1/\sqrt n$. Dephase between a and its orthogonal complement before choosing the test. Both basis measurements are unchanged, yet coherence between the two blocks is lost, as seen on opposite equal superpositions from the two blocks. This proves necessity for a guarantee over all channels.

The criterion respects common changes of mode coordinates, exchanged labels, known phases aligned at the base and simultaneous complex conjugation. The correlations between the tangent directions matter. The two weights are changed deliberately, rather than absorbed into a parameter change. A single optimum alone is always compatible with a channel that measures its optimal basis and stores a classical word.

## GMR4 · NUMERICAL · The two tests for the same pulse

Keep the [GDT4 pulse](CROSS-TANGENTS.md), the four individually normalized directions in order E, P, delay and negative position translation, and GDT6 finite preparations. The two tests weight them by $(10,10,1,1)$ and $(1,1,10,10)$. On the dephased common real four-space their symmetric products are $D_1=10R-S$ and $D_2=R-10S$, for the sums R and S of the two unit amplitude and two unit phase projectors respectively. In this paragraph S denotes the phase form, independent of the operator in GMR2. Let $P_t$ be the positive spectral projection of $D_t$. Then $L_t=P_t\mathbb R^4+i(I-P_t)\mathbb R^4$. The conjugations have matrices $2P_t-I$ acting on conjugated vectors. On $L_1$, $(I-J_2)x/2=(P_1-P_2)\bar x$. Consequently a lower bound on the smallest singular value of $P_1-P_2$ suffices.

The [rational check](recovery.py) and [receipt](recovery.txt) give $\kappa_1>.00082,\ \kappa_2>.009,\ \sigma>.70$. At $m_0=.19$ the coefficient multiplying the sum of normalized deficits in (1) is below 36. The conditional optimum intervals are
$$
 20.210005138<X_{1*}<20.210005139,\qquad
 20.228767945<X_{2*}<20.228767946 .
$$
Divide each incident total by the common base transmission p after applying the signed GDT6 normalization. Rejection at the pole has fixed zero reward. These are sensitivity sums with chosen weights. They are neither probabilities nor the GCP1 unheralded benchmark.

**Verification.** With the unnormalized real tangent Gram A from GDT4, the matrix of $D_t$ in those four nonorthogonal tangent coordinates is $\operatorname{diag}(\pm w_i/A_{ii})A$. It is self-adjoint for the A metric. Isolate four simple roots by sign brackets and 80 bisections using rational determinants. Form a polynomial for each positive projector by Lagrange interpolation at the four left endpoints, values one for positive and zero for negative. The intervals have width below $10^{-20}$ and separation above .001 within $[-20,20]$. The polynomial derivative there is at most $6(40)^2/(.001)^3$. The spectral theorem bounds the projector error in the physical norm by $10^{-6}$ for each. For H the computed difference, the check $H^t A H-.71^2 A\succ0$ by leading minors proves the asserted separation after both allowances. Choice of ten followed floating pilots at several ratios. Equal weights in both tests give zero separation.

**Classical control.** Any common device measuring once and preparing an output from its classical word can be granted the complete word for both tests. Pull both scoring schemes back to that word and optimize each score separately. Since the same four directions occur in both, their weights add. GDT2 bounds the sum by $11 X_{\rm late}<29.120881768$ compared with the unrestricted two-choice sum above 40.438773083. This ceiling is attained to the stated rounding by the equal-weight basis with five labels. A stochastic re-encoding cannot improve the quadratic reward because it only randomizes the scores. The large classical gap and the small conditioning constant in (1) test different claims.

## GMR5 · NO-GO · A sixth useful word can hide irreversible filtering

In the five-mode code add one reported word. Before choosing the test use the flagged instrument with Kraus operators
$$
 A_0=s|\psi\rangle\langle\psi|+\Pi_{\mathcal T},\qquad
 A_1=\sqrt{1-s^2}|\psi\rangle\langle\psi|,\qquad s=.9 .
$$
Keep the outcome as an orthogonal classical flag. On branch one send the extra word with zero score. On branch zero use an ideal uniform optimal basis and multiply all its scores by $1/s$. Each such mass on the original base is multiplied by $s^2$ and each cross term by s, so all four rewards of that analyzer are preserved. Nevertheless the trace distance of $(\psi\pm x)/\sqrt2$ for any unit tangent x falls from one to s. No channel can reverse this loss on both states by trace-distance contraction.

The cap two can be respected for either test. Rotate the four real centered basis columns uniformly at random while keeping the uniform base column fixed. Each of the 20 ideal scores for a fixed test has magnitude distributed as $2r|u_1|$ with $0\le r\le1$ and u uniform on the real unit three-sphere. Here r is the norm of the real projected tangent and the row length in the centered space is $2/\sqrt5$. The signed first-coordinate density is $2\sqrt{1-x^2}/\pi$ by spherical slices. Therefore the chance any magnitude exceeds $2s$ is at most
$$
 20\,\frac{8\sqrt2}{3\pi}(1-s)^{3/2}<1 .
$$
Choose a successful rotation separately for each test. Thus both optimal finite scores with six useful words fail to certify reversibility, even with bounded scores and a fixed channel. This counterexample uses an extra observation **inside** the transmitted branch. It is independent of the pole rejection.

## GMR6 · PROVED · A better conditioned memory test using the same mode space

The small $\kappa$ in the original four-shift experiment limits robust certification. For a separate control take a real orthonormal frame $t_i$ of the dephased transmitted tangent span in GDT4. Use two tests on $e_i=t_i$ and $e_i=i t_i$ with unit weights. This changes the preparations. Both use the same five coherent modes and give X at most four. Let $B=(b_{li})$ have five rows indexed by $l=0,\dots,4$. In column pairs take $\sqrt2\cos(2\pi jl/5)$ and $\sqrt2\sin(2\pi jl/5)$ for $j=1,2$. Summing fifth roots gives $B^t B=5I_4$, $BB^t=5I_5-\mathbf1\mathbf1^t$. Fix these scores in advance for both tests. The corresponding ideal bases are
$$
 a_l=(\psi+\sum_i b_{li}t_i)/\sqrt5,\qquad
 d_l=(\psi+i\sum_i b_{li}t_i)/\sqrt5 .
$$
Assume an output word among the five for every trial on the transmitted code. Randomizing blanks into the five words is permitted. Here no lower bound on any base mass is needed. For any two output measurements under the common-channel assumptions of GMR1,
$$
 \boxed{F_e(\mathcal R\mathcal N)\ge1-[(4-X_a)+(4-X_d)].}                 \tag{2}
$$

**Proof.** For either test expand
$$
 4-X=\sum_{l,i}\|F_l^{1/2}(e_i-b_{li}\psi)\|^2 .
$$
At a fixed l the four vectors have Gram $I+b_l b_l^t$ for column $b_l$ formed from row l, and are orthogonal to the corresponding ideal basis vector. Their outer products therefore sum to at least the projection off this vector. Thus $4-X$ bounds the sum of ideal basis errors of the pulled-back measurement. The ideal basis projectors attain equality at zero error. GMR2 bounds the sum of errors after the same recovery by twice this deficit.

The overlap matrix of the two sets of rank-one projectors in Hilbert–Schmidt space is
$$
 |\langle a_l,d_j\rangle|^2=(15\,1_{l=j}+2)/25 .
$$
On the two traceless diagonal subspaces the cross norm is $3/5$. The sum of their orthogonal projections has operator norm at most $1+3/5$. Indeed the map adding a vector from each subspace has squared norm at most that number by Cauchy–Schwarz on the cross term. Its product with its adjoint is the projection sum. On traceless matrices the two squared distances to the diagonal spaces therefore sum to at least $2/5$ of squared Frobenius norm. Remove the scalar part of each Kraus operator and sum as in GMR3. This gives (2). This argument uses the actual overlap matrix. These bases are not mutually unbiased.

Any channel factoring through a quantum register of dimension at most k and an arbitrary ordinary classical record with no other correlated memory admits Kraus operators of rank at most k. Compose the two sets of operators at each classical branch. This rank property persists after recovery. Since $|\operatorname{tr}T_j|^2\le k\|T_j\|_F^2$ by singular-value Cauchy–Schwarz, $F_e\le k/5$. In particular
$$
 X_a+X_d>7.8
$$
excludes every such realization with $k\le4$. The dimension is the quantum dimension of the **intermediate information carrier**, potentially a distributed system. It cannot locate a microscopic constituent. No claim is made here that 7.8 is tight for every implementation of the smaller register.

## GMR7 · CONDITIONAL · An incident-electron test with no discarded failures

Use the same energy scale and positive guide as [GDT4](CROSS-TANGENTS.md). For each of the eight directions across the two tests and each sign, let $z=(\psi\pm e_i)/\sqrt2$. Prepare $K^{-1}z/\|K^{-1}z\|$ on the incident rail. The **known ideal** transmission $p_z=1/\|K^{-1}z\|^2$ lies in $[.8,1]$ on the GDT band. The common channel must receive only the transmitted code, with a fixed ancillary state. Upon pole failure assume the returned label has zero conditional mean score in that group, for example by uniform randomization of the blank. Calibrate this property independently on vacuum. Access to a setting-dependent lost waveform or an arbitrary unaccounted vacuum score invalidates this test. The [unrestricted blank comparison](POLE.md) describes a different game.

Use one assigned analyzer per test. Require the **same channel through storage** for both choices and no earlier information about the analyzer setting except that in the allowed input state. Reveal the setting only after that storage step. Do not reveal the sign or direction to the reader. With label l score the incident attempt by $\pm b_{li}/p_z$. Sum the 16 group means and subtract eight. The expected statistic equals $X_a+X_d$ in the ideal comparison. Indeed the two transmitted probabilities for each direction differ by $2c_{li}$ and the full base penalty per test is four since every row has squared norm four. The normalization is fixed in advance. Trials on which the incoming particle was lost, or which have no recorded count, remain in the denominator and are scored by the specified rule.

**A model attaining a strict separation.** Load the five levels in **one fixed basis** by [GCP2–5](POLE.md), before disclosure. Store with no other dynamics until the analyzer is selected. Apply the corresponding one-body unitary on those levels and count occupations, assigning zero or multiple occupations an independent uniform word. In the sea-free scalar transfer comparison the response on the code is the ideal chosen basis measurement with probability $q=.998$ and a uniform word otherwise. Since the signed linear part is scaled by q, the sum is $16q-8=7.968$. A vacuum input returns a uniform word. The GCP5 bound applies after any storage rotation since it preserves the background trace. The same holds under the explicit [thermal assumptions](THERMAL.md) of GCP10. The bounds use the same spectral support and a fixed span of dimension five, so changing to these sixteen normalized preparations has no additional aperture cost.

**Price of the delayed choice.** This realization additionally requires coherent storage, routing the setting and a controlled Hermitian five-by-five internal Hamiltonian. Assume perfect isolation of the stored levels after capture. For each required unitary choose a Hermitian logarithm H with $e^{-iH}$ equal to that unitary and $\|H\|\le\pi$ by the spectral theorem. In dimensionless elapsed time $0\le s\le2\pi$ apply $H(1-\cos s)/(2\pi)$ and zero outside. Its integral is H, all time slices commute, peak norm is at most one and derivative peak at most one half. With the same componentwise first-order pole convention as GCP4 the command has operator norm at most $1+\theta/2$ in units $E_0$ by adding $\theta$ times this derivative. This costs 100 ps of isolated rotation for $E_0=h_{\rm Planck}/(100\,{\rm ps})$ in addition to the GCP8 collection interval, any switching latency, charge readout and reset. It prices a matrix-valued control separately from coupling the levels to the rail. Neither controllability of an actual device nor its coherence time has been measured.

**Decision fixed after theoretical inspection.** Require independent launches, identical response within each setting, concealed randomized preparation order, calibrated incident controls, one reset and matched reference per attempt, and at most .0001 TV discrepancy per group relative to the respective ideal comparison. This **total** discrepancy includes source, branch, storage, randomization and readout errors. For the proposed model this includes the finite-start and sea errors, bounded by .00000085 even under GCP10. The lower memory comparator also needs an independently constrained, input-independent blank law with the stated score means. A failure of any calibration adds its own error probability.

Take 250,000 incidents per group, four million incidents and four million reference attempts per protocol. Each range is at most $2\sqrt2/.8$, hence the bias is below .00566 and the sum of squared ranges at most 200. Compare the statistic to 7.90. Its expectation is at most $7.8+.00566$ for the smaller-memory class, at least $7.968-.00566$ for the proposed scalar-transfer example. The margin is greater than .062 either way. By the independent bounded-variable bound proved in GDT7 each one-sided error is below
$$
 \exp[-2(250000)(.062)^2/200]<.000068.
$$
This compares the specified operating models. A high result rejects the joint smaller-memory and calibration hypothesis. A low result tests the proposed realization. No actual shots were collected. This is a known-receiver validation experiment. It does not solve the separate 039 worst-case calibration problem.

## Reproduction and scope

Run `python3 -I -S -B -W error recovery.py` from this folder. The [program](recovery.py) checks the digest of [cross.py](cross.py), recomputes its exact polynomial moments, uses rational bisections and Sylvester tests, and bounds the finite tail by reciprocating a positive exponential series. The [receipt](recovery.txt) prints support enclosures in billionths. Python 3.9.6, standard library, no sampling. The additional simplex, cap and setting choices were made after inspecting the original tangent gaps. No empirical data or assumed scientific priority.

The exact recovery result uses several analyzers at different times on independent copies of a **common** channel, specified preparations and a minimum final report count. It does not infer arbitrary state reconstruction from observing a single classical label. Restricting the output alphabet matters even at equality, as does specifying what system is accessible when the choice is made. Neither the local reduction nor the robust control establishes a universal uncertainty principle.

## GMR8 · CONDITIONAL · Remove the zero-mean vacuum assumption

**Extension after inspecting GCP1.** The earlier source-off studies in [013](../03-research/phase-013-charged-record/SOURCE-OFF.md) and the [route index](../05-meta-and-planning/ROUTES-INDEX.md) distinguish empty readout from a forced rejection. Ask whether the memory decision survives an arbitrary response on the vacuum. Retain a fixed vacuum input state to the common channel, independent of the chosen signed control. The reader may respond to it differently in the two settings. No purity or zero mean is needed for that response. Require that switching off the source reproduces that vacuum input including the same ancillary state. For each setting add a concealed source-off group, drawing the same five labels.

For that setting set $d_i=1/p_{i+}-1/p_{i-}$, and give each source-off label l score $-\sum_i b_{li}d_i$. Add its sample mean to the GMR7 statistic. Indeed the ratio of failure to transmission is $1/p_z-1$, so this cancels the **entire** vacuum contribution to the signed means, independent of the distribution over labels. The recovered target remains (2). No inference uses a postselected transmitted sample.

Let $D=(K^{-1})^\dagger K^{-1}$ on the incident band in the common spectral representation. It has spectrum in $[1,5/4]$, and $d_i=2\Re\langle e_i,D\psi\rangle$. Subtract $9I/8$ before applying Bessel to get $\|d\|\le1/4$. Every row of the score matrix has norm two, so each extra score is in $[-1/2,1/2]$. With 250,000 trials in each of 18 groups this costs four million signal incidents, 500,000 source-off trials and a matched reference per trial. Total squared ranges are at most 202 and the .0001 error per group costs below .00586. At the same 7.90 threshold the margin remains above .062 on both sides and
$$
 e^{-2(250000)(.062)^2/202}<.000074 .
$$
The [verifier](../05-meta-and-planning/verify.py) checks this rational comparison. This relaxes the blank-score rule only. A leaking waveform, a vacuum distribution correlated with the sign, different response when a source command is removed or a second retained system violates the assumptions. The control gives no free access to the loss arm. In [the thermal swap model](THERMAL.md), skip the swap on source-off trials. The same projection onto the common active vacuum used in GCP9 compares **all** groups with the ideal blank and an identical inactive environment. All these charges must fit inside the stated total discrepancy.

**13 December 2026, sharper comparison.** [GMD1–5](DIMENSION.md) now give the exact maximum for GMR6 with k-dimensional intermediate storage and arbitrary classical flags. The earlier 7.8 ceiling remains valid. The 7.90 decision with 250,000 trials per group is retained as the original sufficient schedule. Use GMD5 for a shorter test with the GMR8 source-off controls.
