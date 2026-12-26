# When the second interrogation makes a reference useful

## Record check

13 December 2026. The [preliminary decisions](DESIGN.md) distinguish the fair test, the biased comparison after a first screen and the subsequent test of feedback. Read the [register through 039-105](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [earlier channel comparison](../phase-009-information-disturbance/EQUIVALENCE.md), [decision and reference results](MEMORY.md), [FCX1–4](WORDS.md) and [prior work](bibliography/). This reopens 039-91 with a finite alternative to the local information score. Search terms included binary POVM discrimination, ancilla advantage, feedback, guessing, posterior and less noisy. Priority is open. Witnesses, priors, directions and tolerances were chosen after inspection.

**Question.** For the same two admissible calibration devices, can one ideal reference system strictly improve the chance of a correct binary decision with two calls, even when no reference of any size can do so with one call? The hypotheses concern the reader. They do not concern the sign of the electron covariance in the first two papers.

## FDB1 · PROVED · A one-call decision and an equality condition

Use the 038 table with all nine labels, including rejection. Fix either edge $k=2,5$ of FCX1. Use the **same** slope H along 120 degrees on both edges, with $a=.000393$ and $\sigma=1,-1$ respectively. In the packet coordinates of FCX1 let
$$
 E_j=A_j+sD_j+\sigma a H_j,\qquad E_j(z)=E_j+azH_j,\quad -1\le z\le1.
$$
On edge 2 the plus endpoint is outer, on edge 5 it is the center. This reverses the outer prior on edge 5. The two endpoints are known and the unknown one stays fixed. The interpolation lies in the original stationary class by FCX1. Work with metric $Q=\sum E_j$, $\sum H_j=0$. A bare probe is $WU v$ with $v^\dagger Qv=1$. A joint pure input has columns $WU R$ divided by $\sqrt{\mathrm{tr}(R^\dagger Q R)}$. The extra factor can be read after observing the word. No coherent link between calls is used.

For $\Pr(z=1)=(1+ab)/2$, $|ab|\le1$, put $L_j(b)=H_j+bE_j$. Subtraction of the prior-weighted likelihoods gives $aL_j$. Maximizing the sum of the larger probabilities gives success $(1+a g(b))/2$ for bare probes, where
$$
 g(b)=\max_{v^\dagger Qv=1}\sum_j|v^\dagger L_j(b)v|
 =\max_{s_j=\pm1}\lambda_{\max}\left(Q^{-1/2}\sum_j s_jL_j(b)Q^{-1/2}\right).
$$
A joint input R gives the same formula with
$$
 g_R(b)=\frac{\sum_j\|R^\dagger L_j(b)R\|_1}{\mathrm{tr}(R^\dagger Q R)} .
$$
Indeed the two unnormalized conditional memory states differ after weighting by $a(R^\dagger L_j R)^t$ divided by the denominator. The optimal binary effect takes the positive spectral space, since its diagonal entries in that basis lie between zero and one. Mixed strategies cannot improve the supremum since revealing their mixing variable can only help. Purification requires at most the input dimension in Schmidt rank. Both profiles are convex and 1-Lipschitz by the triangle inequality and normalization.

**Lemma.** If all but at most one $L_j$ are semidefinite with either sign, the best assisted and bare values agree. For every such word an optimal guess is independent of the auxiliary outcome. The sole remaining binary readout can be made before using the reader since it acts on a separate factor. Its result prepares an ensemble of bare inputs with weights independent of the device. Even disclosing this ensemble label cannot beat the best bare choice. This also proves the no-gain control for any separable input with a disclosed decomposition.

## FDB2 · NUMERICAL · Error budget for the two true measurements

From this phase run `python3 -I -S -B -W error checks/payoffs.py`. See the [program](checks/payoffs.py), [inputs](checks/) and [receipt](experiments/payoffs.txt). Bounds from the integer tests below first refer to rational matrices. The following transfer is needed because the gap is small. Family errors sum spectral norms. Capital letters denote the true effects when no rounding is specified.

* [QN2](../phase-032-three-packets/NINE.md) bounds the sum of absolute changes in each projected packet entry over the bright cells by $1.1\cdot10^{-11}$, including the reference. In [table.py](../phase-035-alphabet/checks/table.py) and the inverse map in [packing.py](checks/packing.py), adding the overlap back to the two affected cross terms uses the [rounded Gram row](../phase-035-alphabet/experiments/table.txt). The difference for each bright term is its first population times at most $\sqrt2\,10^{-12}/2$. Those populations sum to at most one. Allow $3\cdot10^{-12}$ per complex Gram entry against the true Gram. Complementing for rejection and summing over nine entries costs at most $9[2(1.1\cdot10^{-11}+.71\cdot10^{-12})+3\cdot10^{-12}]$. Thus $3.1\cdot10^{-10}$ suffices after grouping and rounding at 13 places. The two conjugate pairs give Gram norm error at most $6\cdot10^{-12}$ by the Frobenius norm.
* The ten-place score columns define the alternatives and are held fixed. Their row lengths are below seven. The direction error is below $10^{-12}$. The family of exact effects before the tilt has sum of norms at most three by trace. Thus directional first moment errors are below $2.4\cdot10^{-9}$ and joint second moment errors below $1.6\cdot10^{-8}$, including grouped rounding. As in FCX3 the inverse Gram norm is below 1.006, $\|Y\|<.082$, and the inverse difference identity gives $\|\delta Y\|<2.5\cdot10^{-9}$.
* Write $p=3.1\cdot10^{-10},c=2.4\cdot10^{-9},l=2.5\cdot10^{-9}$. Telescoping FCX1 gives slope error below $(c+.082p+3.001l)/.3958$ before final rounding. For noise use
$$
 \frac{1.6\cdot10^{-8}+2[2(.082c+21.01l)+.082^2p+2(.082)(3.001)l]}{.3958^2}.
$$
  Including the 14-place lift and 13-place decision rounding gives $\sum\|\delta H_j\|<3\cdot10^{-8}$ and $\sum\|\delta D_j\|<1.6\cdot10^{-6}$. Since $s=.000053$ and $|x|\le2a$, the effect error is below $5\cdot10^{-10}$ and the Q error below $10^{-10}$.
* The rational tests give $Q>.9949I$, $E_j>.000024 I$, $\pm H_j<2.21E_j$ at the tested points. With the preceding errors the ratios remain below 2.26 throughout, by interpolation and the positive floor. The true Q has norm below 1.006 since $W^2\preceq(1+2s)I$ by the two contractions in [FCN1–2](COHERENT.md) and $G\preceq1.005I$. For a unit Frobenius R, $\sum\|R^\dagger\delta M_jR\|_1\le\sum\|\delta M_j\|$. Divide by the two respective normalizations and use the true absolute slope sum at most 2.26. The normalized law and slope errors are below $10^{-9}$ and $3.2\cdot10^{-8}$. These bounds include arbitrary word-dependent readouts by trace contraction. They apply to bare probes as one-column inputs.

In particular the one-call profile changes by less than $3.2\cdot10^{-8}+|b|10^{-9}$. For two calls at fair priors use the product form in FDB4. Expanding each product before optimizing gives a uniform error at most
$$
 2[3.2\cdot10^{-8}(1+10^{-9})+2.26\cdot10^{-9}]<10^{-7}.
$$
This avoids dividing by a rare first probability in the transfer. The rational comparison allows every decision rule, including the same fixed branch choices as in the physical law.

## FDB3 · CONDITIONAL · One call, two different priors

In the specified stationary model, all eight bright slopes have signs $(-,+,-,+,-,+,+,-)$ with rational signed margins above $.003I$. The effect and slope guards preserve their signs even for $|b|\le .002$. Thus FDB1 gives **exact equality of the optima** at equal prior on both edges. The true common coefficient lies between .69889 and .69890 by the bare witness and the sign enumeration below. In particular it exceeds .69889 while the specific FCX3 input PURIFY stays below .491 even with reoptimized binary readout. The [quadratic and information comparison](ORDER.md) goes the other way for that same input.

For $b=.95$, the plus probability is .500186675. The following bounds precede transfer.

| Edge | Bare ceiling | Assisted witness floor |
|---|---:|---:|
| 2 | 1.013049117 | 1.013940130 |
| 5 | 1.012748488 | 1.013676303 |

The explicit BIASED matrix and its optimal conditional signs beat every bare strategy by more than .0008 in coefficient on each true pair, hence by more than $1.57\cdot10^{-7}$ in success probability. The coefficient gap is positive for $|b-.95|\le .00039$ by the two Lipschitz bounds. An asymmetric prior changes the choice of measurement even on a single edge.

## FDB4 · PROVED · Exact reduction with classical feedback

Let $e_j=v^\dagger E_jv,h_j=v^\dagger H_jv$ for the first call. At equal prior, word j has probability $e_j$ and yields posterior parameter $b=h_j/e_j$. For independent resets and arbitrary bare feedback the optimal two-call coefficient is
$$
 G_2=\max_{v^\dagger Qv=1}\sum_j e_j g(h_j/e_j).
$$
Indeed half the difference of joint likelihoods for normalized second-call law and slope $e'_{l|j},h'_{l|j}$ equals $a(h_j e'_{l|j}+e_j h'_{l|j})$. The quadratic terms cancel. Summing absolute values gives the formula. Revealing all seeds first removes any benefit of randomized policies. The same formula with $g_{R_j}$ gives the coefficient of a specified first probe and specified second inputs with optimized final decisions.

## FDB5 · NUMERICAL · A uniform upper certificate and a feasible policy on edge 2

For each first word use the interval in design_nodes. Positive definite tests of $H_j-lE_j$ and $uE_j-H_j$ prove coverage of all attainable ratios by $[l,u]$. The nine intervals use 898 knots in total, in units of $10^{-8}$. At each knot t enumerate all 512 signs. For each pencil test $wQ-\sum s_j L_j(t)>0$ by the three complex leading principal minors. Integer bisection gives an upward bound at resolution $10^{-10}$. Convexity bounds g on every adjacent interval by the line through the two upper endpoints. For each such line $\alpha+\beta b$ above its interval the corresponding matrix in PRICES satisfies
$$
 D^{\rm price}_j\succeq\alpha E_j+\beta H_j.
$$
These nine matrices are independent of the first state. The code checks every inequality in real block form and their sum strictly below $.90340190 Q$. This bounds the continuous optimum, including first states missed by the exploratory search.

For a lower bound take V and the nine entries of SECOND from the program. Complex amplitudes are interleaved in units of $10^{-8}$, prices in $10^{-12}$. After zero-based bright word 5 alone use a two-column joint amplitude, keeping its qubit until the second word. Other branches use bare probes. For a two-dimensional Hermitian block M the trace norm is $|\mathrm{tr}M|$ for nonnegative determinant, otherwise $\sqrt{(\mathrm{tr}M)^2-4\det M}$. Integer square roots enclose the latter at 15 places. The resulting coefficient exceeds .90340260.

## FDB6 · CONDITIONAL · A strict advantage on the second call

Under FDB1–4 and independent reset on edge 2 the bare optimum is below .9034020 and the specified assisted policy exceeds .9034025 after transfer. Multiplication by $a/2$ gives a **strict success advantage above $9.825\cdot10^{-11}$**. This is a guaranteed difference, not an estimate of the best assisted gap. One additional qubit on just one branch suffices. No quantum system connects the calls. The first word changes the prior for the second choice. Discarding the reference or revealing a separable decomposition returns to the bare class. Missing trials and rejection must be included.

This is an existence result for trusted probes of specified devices in the abstract drift class. The accuracy of physical controls needed to resolve the small gap has not been demonstrated. The detector is assumed resettable and the alternatives known. This comparison grants an additional resource outside the [training problem](CRITERION.md). [Identifiability](IDENTIFICATION.md) still rules out inferring an electron constituent from a gain alone.

## Search and failed bounds

Exploratory Python 3.9.6 and NumPy 2.0.2, binary64. A scan from −2 to 2 in .01 steps used leading sign eigenvectors and a second component from an orthogonal residual with 80 geometric trial weights from $10^{-6}$ to .5. A variable reused in an early opposing-decision trial invalidated that run. The corrected run reset the first input. The two-call search iterated the leading eigenvector of a supporting objective at the current ratios, including complex starts with seed 1 and a uniform start. A curvature estimate near .91851 and a normalized scalar Schur cost near 1.12 failed to certify the required upper bound. The successful search kept a separate matrix for each word. Starting from supporting planes, whiten the perpendicular complement by the residual spectral gap, update the largest positive Schur residual up to 30 times, and buffer the candidate along the first vector and its complement. The retained grid grows by 1.18 from .0001 on either side of each fitted ratio. These choices and their rounded matrices are fixed in the checker. Only exact tests and explicit transfer enter the conclusion.
