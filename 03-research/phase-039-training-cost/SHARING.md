# Simultaneous cost of a dedicated rejection message

## Record check

13 December 2026. Read the [continuation design](DESIGN.md), [register through 039-41](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [score projection](PRICE.md), [QN1](../phase-032-three-packets/NINE.md), [XME1–2](../phase-037-marginal-error/EIGHT.md), [JXA1–2](../phase-038-common-accuracy/CERTIFICATE.md) and [literature comparison](bibliography/). Searched for conditional scores after quantization, minimum variance duals, common subspaces, compressed Fisher matrices and measurement simulation. This reopens 039-28 and 039-30 with a full-rank list of events and a compulsory rejection message. The new constraint is that the centered rejection indicator must belong to the **same** small function space as all event probabilities. The test state, finite list, numerical guards and validation count were selected after inspection.

## Definitions and scope

Use one fixed raw POVM M on a finite-dimensional signal span. The unknown in the calibration problem remains a measurement. The variance in this memo concerns the score on one fresh signal, conditional on a fixed encoder and learned rule. Take a faithful probe $\rho_*$ and a real basis $H_1,\dots,H_D$ of the traceless Hermitian perturbations on the signal span. All operators here are finite matrices. Let
$$
 p_i=\mathrm{tr}(M_i\rho_*),\quad Q_{ij}=\mathrm{tr}(M_iH_j),\quad
 U=\mathrm{diag}(p)^{-1}Q,\quad J=U^t\mathrm{diag}(p)U .
$$
Delete any zero-probability rows, whose effects must vanish. Assume J invertible. The real columns of U are centered functions in $L^2(p)$, with adjoint $U^*d=Q^td$. For a real raw score d write $d^\circ=d-\mathbb E_p d$ and $y=Q^td$. Its response to the signal is the full list y plus its mean. Variance ignores the constant. For an event rule $u\in[0,1]^9$ on transmitted words and a stochastic encoder S, $d=Su$. This d averages over the encoder coin at fixed raw cell. The variance of the **word** score u under $S^tp$ is at least the variance of d by conditional expectation. Neither variance is a preparation uncertainty or the variance of a final simulated yes/no draw.

## FCD1 · PROVED · The unavoidable residual

The efficient raw centered score for response y is $d_0(y)=UJ^{-1}y$. It has variance $y^tJ^{-1}y$, since $U^*U=J$. Any other centered score with the same response differs by a vector orthogonal to the range of U. This is the finite dual-frame calculation in [FCR4](bibliography/). Let $P=UJ^{-1}U^*$ and write
$$
 g=\mathbf1_{\mathrm{reject}}-p_R,\qquad
 r=U^*g=Q_{R,:}^t,\qquad
 b=(I-P)g,\qquad \eta=\|b\|_p^2=p_R(1-p_R)-r^tJ^{-1}r .
$$
There is a single raw rejection cell R and $0<p_R<1$. Assume $D=8$ and exactly eight possible bright messages plus a dedicated rejection word. The formulas below work for arbitrary D with D bright messages.

Suppose a list of rules has responses $y_j$ spanning $\mathbb R^D$. The space of centered functions of the form $Su$ has dimension at most D, since S preserves constants. It contains g by the dedicated rejection convention. Since the responses span, its dimension is exactly D and $U^*$ restricted to it is bijective. In particular $r\ne0$. For any coefficients with $\sum_j\alpha_j y_j=r$, uniqueness implies
$$
 g=\sum_j\alpha_j d_j^\circ,\qquad b=\sum_j\alpha_j (I-P)d_j^\circ .
$$
Thus at least one event incurs the following excess, even for **stochastic** assignments,
$$
 \boxed{\quad
 \max_j\{\mathrm{Var}_p(d_j)-y_j^tJ^{-1}y_j\}
 \ \ge\ \eta/\lambda^2,\qquad
 \lambda=\min_{\sum_j\alpha_j y_j=r}\sum_j|\alpha_j|.
 \quad} \tag{1}
$$
Indeed each excess is the squared norm of its residual. Apply the triangle inequality with minimizing coefficients. Existence for a finite list follows by compactness of a bounded coefficient ball. The same lower bound holds with word variance on the left. This avoids the invalid substitution of observed Fisher information in [FCS3](PRICE.md).

## FCD2 · PROVED · Exact optimum with real scores

Consider real scores with prescribed means and responses and no box or positivity constraints on their values. The encoder is still stochastic with a dedicated rejection. The loss here is the largest **raw conditional** excess of (1). For a full spanning list and $r\ne0$, the right side of (1) is exactly the minimum.

To see this, the symmetric convex hull $C=\mathrm{conv}\{\pm y_j\}$ is a full-dimensional compact body. Its gauge at r is $\lambda$ by the coefficient definition. A supporting plane at $r/\lambda$ gives a linear functional $\ell$ with $\ell(r)=1$ and $\max_j|\ell(y_j)|=1/\lambda$. Define
$$
 d(y)=UJ^{-1}y+\ell(y)b .
$$
This centered linear section has response y and satisfies $d(r)=g$. Its largest excess equals $\eta/\lambda^2$. Its D-dimensional image contains g, so restriction of that image to the bright cells, modulo constants there, has dimension at most $D-1$. Choose a basis $v_1,\ldots,v_k$ of these restricted classes. The D bright columns can be $1/D+\epsilon v_i$ for the k chosen columns, $1/D$ for unused columns and $1/D-\epsilon\sum_i v_i$ for the last column. Choose $\epsilon>0$ sufficiently small for nonnegativity on the finite raw set. Their sum is one. Their real span contains every required bright restriction. Complete by the dedicated rejection column and choose the desired constants. This constructs one encoder for the whole list. In the independent square case the optimal residuals on columns with nonzero coefficients are $\mathrm{sign}(\alpha_j)b/\lambda$ by equality in the two norm bounds when $\eta>0$.

The section argument extends to any bounded spanning family using the closed symmetric convex hull and its gauge, with supremum in place of maximum. The lower bound follows by continuity of the common linear inverse applied to approximating combinations. For event probabilities of a continuous POVM the linear combinations defining signed word kernels are countably additive since there are only finitely many operator coordinates. They can have negative parts. The proof supplies neither bounded word probabilities nor equality for the variance of a random word. No physical sufficiency claim uses that relaxation.

This excess is invariant under an invertible real coordinate change in the perturbations, simultaneous unitary conjugation of the measurement and input family, bright cell permutation, and proportional splitting of a bright cell with inherited responses. The range projection or its isometric copy is unchanged, and the same coefficients represent r. In particular the dependence is on the measurement, its reserved outcome, the probe state and the requested responses together.

## FCD3 · PROVED · Controls and a failure of a dimension-only inference

A single bright score can be encoded by a linear rescaling into two word probabilities and an affine real decoder. More generally, if the requested response span has dimension at most $D-1$, take the efficient scores and include g separately. The preceding construction uses at most D bright words and has zero conditional excess. With $D+1$ bright words there is room for the efficient scores of a full spanning list and g. With $D+1$ free words and no dedicated rejection, apply the small-perturbation construction to the entire raw set to encode the D efficient directions. The same zero excess follows. Thus the restriction to D bright words becomes decisive when the requested directions fill the signal space and the rejection has an orthogonal residual. A pure count of output values omits this distinction.

A projection argument alone predicts the loss of some bright score, since there are only seven centered bright dimensions. It need not predict a loss for an expensive, specified direction. The sharper obstruction is the identity on the whole response list. A zero signed excess for a restricted list leaves open its implementation by positive word kernels.

## FCD4 · NUMERICAL · Eight events on the LF4 packet family

Use the nominal measurement at 100 ps. The state has packet mixture weights $(.01,.495,.495)$ in order $f,g_T,g_X$. The eight perturbations are the [QN1](../phase-032-three-packets/NINE.md) slopes. Each has trace norm at most 2.02 by its two normalized packets and the overlap correction. Use six common E or positive P masks and the time window $[50,150)$ ps from [XME1](../phase-037-marginal-error/EIGHT.md). The eighth event is the X window of [FCB5](LOWER.md), even blocks 2 through 14. Allow the six masks to come from the energy request, so that the two desired Fourier laws are used without requiring identical spectral decoders. Keeping either Fourier event with the six masks gives only seven directions. Adding both spans eight, as certified below. This is a comparison of these event lists. Neither entire physical request is assumed seven-dimensional.

[share.py](checks/share.py) checks the [037 receipt](../phase-037-marginal-error/experiments/eight.txt) and recomputes the X row from [ACS1](../phase-035-alphabet/SPECTRA.md) by summing even polynomial coefficients divided by degree plus one, times $2/D_X$. Use the three diagonal integrals to form differences with the f component. Subtract that component times the six full-band means from the off-diagonal integrals as in XME2. The amplitude and width allowances there and in FCB5 cost below $10^{-10}$ in each term, the printed overlap correction below $10^{-10}$ and decimal rounding at most $5\cdot10^{-10}$. Allow $10^{-8}$ per ideal entry for all eight rows.

For the synthetic response, set $\hat h_{ij}=\hat Q_{ij}/\hat p_i$ rounded to eight decimals. The computed magnitudes are below 21. Form
$$
 K=\hat h^t\hat Q+\hat Q^t\hat h-\hat h^t\mathrm{diag}(\hat p)\hat h .
$$
With true p and Q at these same coefficients the expression is below J in positive order by completing squares. Each column one-norm error is below $2.3\cdot10^{-9}$ by [ALT2](../phase-035-alphabet/ASSIGNMENT.md), with weight at most two for p. The entry errors are below $(42+2\cdot441)2.3\cdot10^{-9}$. Include an extra row and column for r and $p_R(1-p_R)$, whose errors have the same allowance. The operator norm of the error of this nine-dimensional array is below .00005. The positive-pivot test gives
$$
 \begin{pmatrix}K&\hat r\\\hat r^t&\hat p_R(1-\hat p_R)-.136\end{pmatrix}-.00005 I\succ0 .
$$
Hence J is invertible and $\eta>.136$ by the Schur complement. The nominal rejection probability is approximately .585301.

Let $\widehat Y$ have columns .08 times the eight printed event rows transposed. The mixed contribution is scalar on the signal space. The inverse has induced one-norm below 63.431510, with $\|\widehat Y^{-1}\hat r\|_1$ approximately 16.279. For a rule with event errors at most e, its actual response matrix Y differs in one-norm by at most $8(2.02e+.08\cdot10^{-8})$. This follows by evaluating the effect error on each traceless direction. The inverse perturbation product is below one both for zero error and $e=.00005$. Thus Y has full rank. In (1),
$$
 \lambda\le\frac{\|\widehat Y^{-1}\hat r\|_1+8(2.3\cdot10^{-9})\|\widehat Y^{-1}\|_1}
 {1-8(2.02e+.08\cdot10^{-8})\|\widehat Y^{-1}\|_1}.
$$
The [receipt](experiments/share.txt) gives respective upper bounds 16.278724 and 17.158124. The corresponding guaranteed excesses exceed .000513213 and .000461954 in squared probability units.

## FCD5 · CONDITIONAL · A measurement on the nine-word interface

Assume successful .00005 calibration **on the nominal raw detector**. Apply (1) to the achieved responses. The word variances obey a test that requires no access to raw outcomes. In the above event order let
$$
 10^6 v=(1721,1476,1291,1380,5422,3179,7262,6814).
$$
Then
$$
 \max_j\{\mathrm{Var}_{S^tp}(u_j)-v_j\}>.00037 .
$$

For the benchmark let $U_+=\mathrm{round}_9(K)+.0005 I$ with rounding to nine decimal places. To show $J\preceq U_+$, each true and synthetic score has magnitude below 101. For true scores this follows from positivity, $2|M_{ij}|\le M_{ii}+M_{jj}$ in packet coordinates, the mixture weights and the trace corrections. In detail a population difference is bounded by $\max(p_f,p_T,p_X)$ per cell, at most 100 times the mixture. For a coherence joining f to another packet the diagonal coefficient on f is at most $1+2|m_X|<1.008$, and all other coefficients are at most 1. The TX correction on f is below .002. For any Euclidean unit direction in eight coordinates the optimizing score thus has magnitude at most $\sqrt8(101)$. Transfer the variational formula for J to the synthetic law at this fixed score. The upper error is at most $8(202+2\cdot101^2)2.3\cdot10^{-9}$ plus $10^{-8}$ covering rounding of K and the synthetic optimizer. This is below .0005.

The verifier checks $U_+\succ .32I$, evaluates $\widehat y_j^t U_+^{-1}\widehat y_j$ and rounds down in millionths to v. Each unrounded value is below .0074. The square root changes by less than .00051 when replacing the printed target by the achieved column, using $\sqrt8(2.02e+.08\cdot10^{-8})/\sqrt{.32}$. Therefore the raw variance benchmark for the achieved column is at least $v_j-2(.087)(.00051)$. The stated result follows from the lower excess .00046195 and the conditional variance inequality.

**Falsification protocol.** Freeze the decoder and its eight conditional word probabilities. Prepare the indicated mixture independently on 20,000,000 further launches, each with its own reference attempt. Include rejection. Pair consecutive labels and for each event take the mean of $(u_j(L)-u_j(L'))^2/2$ over ten million pairs. This unbiased estimate lies in $[0,1/2]$ termwise. Conditional on any successful frozen rule, seeing all eight estimated variances at most $v_j+.00012$ has probability below $\exp(-8\cdot10^7(.00025)^2)=e^{-5}<.00674$ by the bounded-variable proof of FCL2 scaled to this range. It suffices to apply that bound to one fixed true witness, which exists before validation. No data-dependent choice or eightfold penalty is needed for the event that **all** are small. A training failure budget must be added for an unconditional test. The procedure inspects the known conditional scores associated with words, before the fresh reporting coin. A pass cannot certify calibration. A failure challenges the joint assumptions of successful decoding, nominal response, trusted mixture, stationarity and independent resets. The numerical thresholds do not cover every drifted device. No data have been taken.

## Scope of the result

The general lower bound is a loss relative to a signed efficient score at the **same achieved response**. A positive conditional excess can coexist with small marginal TV. At fixed physical effect the quantum variance term in FCS2 is identical, so the same excess also enters the expected intrinsic noise on this probe. The event incurring it need not have the largest absolute noise. Adding this number to the largest single-event count would be unjustified. See the independent [packing test](PACKING.md) for the universal count.
