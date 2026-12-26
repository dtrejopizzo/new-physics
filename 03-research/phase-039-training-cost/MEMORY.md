# When a quantum record improves detector calibration

## Record check

13 December 2026. See the [attainability decision](DESIGN.md), [register through 039-75](../../05-meta-and-planning/ROUTES-INDEX.md), [prior test of records](../phase-025-coherent-record/MEMORY.md), [identification limit](IDENTIFICATION.md), [context](../../01-context/) and [priority comparison](bibliography/MEMORY-PRIORITY.md). The fixed-table study suggested that the best input for a relaxed upper bound might be mixed. The question here is whether a pure unassisted input must attain that bound. A second check uses [informationally complete measurements](DESIGNS.md). This control explicitly prices a retained quantum system, an extra resource outside the phase's training class. All results below concern a single local parameter, a single call and trusted preparation and readout, unless expressly extended. No experimental data or priority claim.

## FCM1 · CITED · Precisely which assertion is being tested

Das et al., *Nature Communications* (2026), [article](https://doi.org/10.1038/s41467-026-68529-7), [published supplement](../../00-references/training-cost/41467_2026_68529_MOESM1_ESM.pdf), pp. 4–5, (SM.II.9)–(SM.II.11), pp. 6–8, Lemmas 2–3, Theorem 4, (SM.II.20) and Corollary 1. The text claims general equality of the extension and the optimal classical information without a reference in single-parameter detector estimation. This citation establishes what was stated. Use the block SDP (SM.II.11) for the normalization, consistent with the maximum eigenvalue in (SM.II.20). The corresponding [preprint v2](../../00-references/oriented-calibration/2512.20091v2.pdf), pp. 18–19, and its [earlier use](../phase-010-oriented-calibration/bibliography/DETECTOR-REVIEW.md) should be distinguished. The bare probe optimization remains meaningful. The test concerns its proposed equality to the extension.

## FCM2 · PROVED · A two-level counterexample

Take one real parameter $-1<\theta<1$. A detector chooses one of two mutually unbiased axes with equal probability and reports both the axis and a noisy sign. On two orbital modes let $Z=\mathrm{diag}(1,-1)$, $X=|0\rangle\langle1|+|1\rangle\langle0|$. These labels are Pauli matrices, unrelated to the canonical position operator. Its four effects are
$$
 E_{a,s}=(I+s\theta a)/4,\qquad a\in\{X,Z\},\quad s=\pm1 .
$$
The effects are positive definite, sum to identity and are distinct for nonzero visibility. Only the visibility is unknown. Equivalently the sign of an ideal measurement flips with probability $(1-\theta)/2$. The chosen axis is learned only at output. Revealing it before preparation changes the task.

For any state with Bloch components $r_a$ the probabilities are $(1+s\theta r_a)/4$. Adding squared slopes divided by these probabilities gives
$$
 F=\frac12\sum_a\frac{r_a^2}{1-\theta^2r_a^2}
 \le\frac{r_X^2+r_Z^2}{2(1-\theta^2)}
 \le\frac{1}{2(1-\theta^2)} .
$$
At nonzero visibility equality requires an eigenstate of either axis, and either suffices. At zero any pure state in their real plane suffices. Randomizing and recording the preparation averages these informations. Forgetting the label cannot increase them by Cauchy–Schwarz. This also bounds separable inputs with an accessible auxiliary system by revealing the pure product decomposition, since each conditional auxiliary state is parameter independent.

Use instead $(|00\rangle+|11\rangle)/\sqrt2$, retaining the second two-level system. Given $(a,s)$, measure $a^t$ there with output $b=\pm1$. The joint probability is $(1+sb\theta)/8$. The product $sb$ reveals the flip and carries $1/(1-\theta^2)$ information. Every protocol can be simulated given the independent flip by running the fixed ideal measurement and applying it, so no protocol can do better. Explicitly, the score after parameter-independent processing is the conditional mean of the original score by differentiating the finite mixture. Total variance bounds the information and equality requires the score to be determined by the output. This also proves that independent flip records suffice to simulate any adaptive sequence of these memoryless calls.

At $\theta=1/2$ the exact optima are $2/3$ and $4/3$. In the SDP below the choice $X_j=\dot E_j$ gives $\sum_j\dot E_j E_j^{-1}\dot E_j=I/(1-\theta^2)$ by adding the two signs for each axis. FCM3 proves this upper bound is tight for the assisted arm. The equality claimed in FCM1 therefore fails under the stated one-parameter interpretation. The direct probabilities establish the separation independently of the SDP proof.

## FCM3 · PROVED · What the extension optimizes

Let $E_j>0$ be a differentiable finite POVM in finite dimension, $H_j=\dot E_j$ at the design point. All derivatives hold the chosen preparation and readout fixed. Put
$$
 D(X)=\sum_j X_j^\dagger E_j^{-1}X_j,\qquad X_j+X_j^\dagger=2H_j,
 \qquad J=\min_X\lambda_{\max}(D(X)).
$$
This is the Schur complement of (SM.II.11). Write $F_*(\sigma)$ for the maximum information when the detector input has density $\sigma$ and its purification is accessible. We show
$$
 F_*(\sigma)=\min_X\mathrm{tr}(\sigma D(X)),\qquad
 J=\max_\sigma F_*(\sigma),\qquad
 F_{\rm bare}^{\max}=\max_{\mathrm{rank}\,\sigma=1} F_*(\sigma).
$$

Factor $\sigma=RR^\dagger$ with R of full column rank on the chosen reference. Use amplitudes $R_{ab}$ in the product basis. Conditional unnormalized reference matrices and derivatives are the transposes of $A_j=R^\dagger E_j R$ and $B_j=R^\dagger H_j R$. On this support $A_j>0$. Define Hermitian $T_j$ by $A_jT_j+T_j A_j=2B_j$. In an eigenbasis of A the solution divides twice the entry of B by the sum of the two eigenvalues. For arbitrary Hermitian readouts $S_j^t$ the information from their spectral measures is at least
$$
 \sum_j [2\mathrm{tr}(B_j S_j)-\mathrm{tr}(A_j S_j^2)].
$$
This follows on each outcome with probability p, slope b and readout z from $(b-pz)^2/p\ge0$. At $S=T$ equality holds by the defining equation. No POVM improves this value. For an effect K with transpose absorbed, $b=\Re\mathrm{tr}(K A_j T_j)$ and Cauchy–Schwarz gives $b^2\le \mathrm{tr}(K A_j)\mathrm{tr}(K T_j A_j T_j)$. Sum or integrate against the trace measure. Mixed inputs with further inaccessible systems cannot improve the purification optimum.

For each feasible X, subtract the variational expression from $\mathrm{tr}(\sigma D(X))$. The difference is
$$
 \sum_j\|E_j^{-1/2}X_jR-E_j^{1/2}RS_j\|_{\mathrm{HS}}^2 .
$$
At $S=T$ choose $X_j=H_j+K_j$, prescribing $K_jR=E_jRT_j-H_jR$. This is consistent since R is injective and $R^\dagger K_jR=A_jT_j-B_j$ is skew-Hermitian. Extend the skew operator from the column space by taking the other off-diagonal block to be minus the adjoint of the prescribed one and the complementary diagonal block zero. This proves the first formula including singular $\sigma$. A pure marginal needs a one-dimensional reference, and bare classical information is convex in the input by the same square inequality. This proves the last formula.

For completeness the middle formula follows directly by convex separation. The upper set of Hermitian matrices $Y\succeq D(X)$ for some feasible X is convex by the square and closed since bounded trace of D bounds each X in finite dimension. The minimum J is attained by the same coercivity. For any real $b<J$, separate $bI$ from the closed convex upper set by the normal from the point to its nearest member (differentiate squared distance along each segment). This normal has nonnegative pairing with every positive semidefinite direction because the set is upper. Normalize its positive trace to obtain a density with $\inf_X\mathrm{tr}(\sigma D(X))>b$. Pass to a convergent subsequence as b tends up to J. Each fixed X respects the limiting weak inequality. The reverse bound uses any minimizing X. This proves the exchange without assuming a pure optimizer.

## FCM4 · NO-GO · A pure maximizer need not survive minimization

For fixed X the functional of the state is linear. After the exchange in (SM.II.20) it is the pointwise infimum of linear functionals and hence concave. It can be strictly larger at a mixed state than at **every** pure state, as FCM2 shows at $I/2$. The pure-state construction of Lemma 3 handles only the latter states. Equality to the bare optimum holds exactly when the concave maximum has a rank-one optimizer. For a fixed common eigenbasis of all effects and slopes, even a reference is simulated by first sampling the basis index and retaining its conditional state, followed by the classical detector on that index. Revealing the index gives an average of the corresponding bare informations. A best basis vector therefore suffices in this commuting control.

## FCM5 · PROVED · Common versus conditional decompositions

There is a useful operational criterion for equality. For a fixed $\sigma$, write $f_j(x)=(x^\dagger H_j x)^2/(x^\dagger E_j x)$ on subnormalized vectors, with zero at zero. A classical preparation record allows one common decomposition $\sum_l x_l x_l^\dagger=\sigma$ and gives $\sum_{j,l} f_j(x_l)$. A purification allows a different decomposition **for each reported j** and gives $\sum_j\max_{\{x_{jl}\}}\sum_l f_j(x_{jl})$. Indeed reference effects $(v_l v_l^\dagger)^t$ resolving the identity give $x_l=R v_l$. Conversely all decompositions arise this way by applying the left inverse of R on the support. Refinement cannot decrease information. The spectral readouts in FCM3 attain the maxima. A common decomposition attaining all terms at a maximizing $\sigma$ forces some normalized member to reach J by averaging. A pure maximizer trivially provides such a decomposition. This gives a test invariant under simultaneous unitary changes of basis and invertible relabelings. Parameter rescaling multiplies every information by the same squared Jacobian. It is a local detector criterion, with no inference about canonical spreads.

## FCM6 · CONDITIONAL · Spin as the second degree of freedom

In an ideal one-electron space take two orthogonal orbital wave packets and a spin doublet. Prepare $(|0,\uparrow\rangle+|1,\downarrow\rangle)/\sqrt2$. Implement the random orbital analyzer coherently as a routing into sign ports. Preserve spin through the routing and through an independent classical error on the orbital sign record. Record the spin along the reported axis before destructive collection. The joint effects then factor exactly as in FCM2. This realization requires spin preservation, a late choice of spin basis or a coherent controlled analyzer, and both recorded signs. Absorbing the electron and discarding its spin removes that record. The ordinary LF4 calibration trials do not provide it.

Two discriminating controls keep equal orbital populations. Fully dephasing in the indicated product basis gives perfect correlations on Z before a flip and none on X, hence the bare optimum. Removing the spin record gives zero information for this particular maximally mixed orbital marginal. With independent symmetric spin readout contrast $\lambda$ known and constant on both axes, the product mean is $\lambda\theta$ and the information is $\lambda^2/(1-\lambda^2\theta^2)$. This protocol beats even the ideal bare optimum exactly when $\lambda^2>1/(2-\theta^2)$, or $|\lambda|>2/\sqrt7$ at $\theta=1/2$. Unknown contrast is confounded with visibility and needs a separately charged calibration. A direct trial should check the axis-conditioned joint counts, both controls, the assumed flip independence, resets and all losses. A discrepancy would first test these assumptions.

The complete law is already predicted by spin and two motional modes. By [ZE2](../../02-foundations/INTERNAL-RECORDS.md) and [FCI2](IDENTIFICATION.md), an additional constituent with unchanged accessible probabilities is unidentifiable. A compositeness test needs a competing dynamics and an independently resolvable signature beyond the calibrated elementary and apparatus models. No statement here recovers sharp position and momentum or identifies a new degree of freedom.

## FCM7 · PROVED · One electron and a late choice of orbital question

The [finite spin decision](DESIGN.md) reopens 039-78 and 039-82 with a different payoff. Compare [Berta, Coles and Wehner, preprint v2](../../00-references/training-cost/1302.5902v2.pdf), pp. 1–2, for the complementary guessing game and the maximally entangled strategy. Compare the [earlier delayed decision](../phase-025-coherent-record/MEMORY.md) and [discrimination precedents](bibliography/MEMORY-PRIORITY.md). These are variations of known games. The endpoint advantage has prior precedents.

Use the FCM2 axes. They ask which of two orthogonal packets is occupied (Z), or which sign of their balanced coherent superposition is occupied (X). Here occupation means the result of a specified projective test on a single particle. In the first game reveal the random axis and withhold the orbital sign completely. Predict the ideal sign using the available record. In the second game disclose the noisy sign too and ask which of two detector visibilities $\theta_0,\theta_1$ produced it, with equal priors. Write $\delta=|\theta_1-\theta_0|$. One common preparation is chosen before the axis. No access to the output particle is allowed except for the priced spin system. Each game uses one measurement setting per trial.

For a pure joint input with two-level signal marginal $\rho$, write its Bloch vector as $r m$ with $\|m\|=1$, $0\le r\le1$. Every such marginal can be purified with one spin doublet. For either axis a put
$$
 L_a=\|\sqrt\rho\,a\,\sqrt\rho\|_1=\sqrt{1-r^2+r^2 m_a^2}.
$$
Indeed the sandwiched matrix has trace $rm_a$ and determinant $-(1-r^2)/4$, so its eigenvalues have opposite signs or one vanishes. The result is invariant under transpose on the reference support. The two conditional spin blocks for the ideal signs given a differ by this matrix up to transpose. For any binary decision, maximize the trace pairing of their difference with one effect between zero and identity. Diagonalizing shows that the positive spectral projector maximizes it. Hence the success conditional on a is $(1+L_a)/2$. For the visibility game, the corresponding difference of the two entire outputs is block diagonal in $(a,s)$ with signed blocks $\pm(\delta/4)(\sqrt\rho\,a\,\sqrt\rho)^t$. With equal priors the same decision rule gives one half plus a quarter of their total trace norm.

Thus the optima at fixed r, after choosing the orientation, are
$$
 P_{\rm sign}=\frac12+\frac12\sqrt{1-r^2/2},\qquad
 P_{\rm visibility}=\frac12+\frac{\delta}{4}\sqrt{1-r^2/2}.
$$
The average of $L_X,L_Z$ is at most the square root of the average of their squares, with $m_X^2+m_Z^2\le1$. For $r>0$ equality for the sign and for distinct visibilities requires and is attained by $m_X^2=m_Z^2=1/2$. At zero r every orientation works. For the bare experiment maximize over pure signal preparations ($r=1$) by convexity of optimal decision success, also allowing a recorded randomized choice. At $r=0$ the assisted protocol reaches the absolute upper bound in both problems. Access to any larger extension cannot improve either bound by the purification argument in FCM3.

| Equal-prior decision, one use | Best bare or separable record | Ideal entangled spin |
|---|---:|---:|
| Predict the withheld ideal sign after learning the axis | $(2+\sqrt2)/4$, about 85.36% | 100% |
| Identify visibility 1/4 versus 3/4 | $1/2+\sqrt2/16$, about 58.84% | $5/8$, 62.50% |

The bare column optimizes over the preparation. For the **same** maximally mixed orbital marginal, discarding the spin and keeping no flag gives 50% in both games. Dephasing the Bell input in the packet basis gives a perfect Z record and no X record, hence 75% and 56.25% respectively. An independent symmetric spin error with known contrast $\lambda$ replaces 1 by $|\lambda|$ in the gains above one half for the maximally entangled readout. The assisted protocol beats the optimized bare column exactly for $|\lambda|>1/\sqrt2$ in either game with nonzero separation. This threshold differs from FCM6 because the loss differs. Neither game returns the results of both projective tests on one electron. The spin readout itself depends on which test was chosen.

## FCM8 · PROVED · A different optimal orientation for local calibration

For the same pure joint inputs the optimal *local* detector Fisher information at fixed r is
$$
 F_{\max}(r)=\frac{1-r^2/2}{1-\theta^2}.
$$
To show this, use the conditional two-block calculation of [FCY4](DESIGNS.md). Its rank-one identity is per label and requires no design moments. Here the four projectors are the opposite eigenstates of X and Z with weights $1/4$. Their first moment is $I/2$, so the same mixture has endpoint bit probability $(1+\theta)/2$. Adding the opposite signs gives relative loss from the bit information of
$$
 \frac{r^2}{2}\sum_{a=X,Z}\frac{1-m_a^2}{1-\theta^2 r^2m_a^2}.
$$
Each summand is at least $1-m_a^2$, and these sum to at least one. Choosing m along either axis attains the resulting minimum. For $r>0$ and $\theta\ne0$ equality requires that choice. At zero visibility all in-plane orientations attain it, and at $r=0$ all orientations do. Therefore at nonzero visibility and nonzero r the two single-trial decision optima and the local calibration optimum require different orientations. The Fisher metric does not rank all preparations correctly for the other losses. No universal advantage can be assigned to one orientation independently of the task.

## FCM9 · CONDITIONAL · A blinded sign test in a fixed block

Follow the [finite control design](DESIGN.md). In each trial prepare one electron before the independent fair choice of Z or X. The trusted analyzer records an ideal orbital sign in a sealed register. Give only the setting to the spin analyzer, require it to commit a binary guess and then open the sign for grading. Separate the channels so that the orbital port cannot leak into the guess by timing, routing, charge or other coupling. Verify the assumed product effects independently. A destructive sign measurement that destroys access to spin before the conditional readout does not implement this experiment. A local delayed readout can instead commute the two operations as long as the product effects and isolation are maintained.

Define the null by separability of the orbital signal from the accessible guessing system **conditional on every prior history** at the instant of choosing the setting. This includes randomized preparations, arbitrary prior classical feedback and choosing a reference measurement based on the setting. Reveal any separable decomposition to the guesser to upper-bound its success by $b=(2+\sqrt2)/4$ from FCM7. Even conditioning on all previous successes, the chance of one more is at most b. Thus the probability of n consecutive successes in one fixed block is at most $b^n$, attained by independent bare diagonal orientations and corresponding guesses.

For this rule 19 is the smallest fixed n giving a one-sided probability below .05. Indeed
$$
 ((2+1.41421)/4)^{18}>.0578,\qquad
 ((2+1.41422)/4)^{19}<.04937,
$$
by integer multiplication and $1.41421^2<2<1.41422^2$. Declare success only on 19 out of 19, with no restarting or postselection. In the independent ideal Bell experiment this occurs with certainty. At known independent spin contrast .9 and perfect orbital readout the power decreases to $.95^{19}$ between .3773 and .3774. All unscored, missed and late responses count as failures. The 19-use rule has little slack for systematic errors. Imperfect axis probabilities or a different orbital POVM require a fresh null bound. Failure does not establish separability.

The rule tests the stated accessible-record model. A violation can be explained by a spin–orbital correlation within the elementary description. An uncontrolled leak can also violate the model. This is neither a device-independent witness nor a constituent test. No trial was performed.
