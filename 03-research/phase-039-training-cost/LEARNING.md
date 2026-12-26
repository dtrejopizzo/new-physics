# An explicit finite learner

## Record check

13 December 2026. Checked [the design](DESIGN.md), [context](../../01-context/), [routes through 038-12](../../05-meta-and-planning/ROUTES-INDEX.md), [comparison](bibliography/), [QM1–3](../phase-032-three-packets/MARGINALS.md), [XMA1–2](../phase-037-marginal-error/ERROR.md), [JXA1–5](../phase-038-common-accuracy/CERTIFICATE.md) and [the fixed-menu obstruction](MENU.md). Searches included qutrit SICs, regression, tomography, finite probe tails, quadratic subgaussian bounds, covariance and truncated normal integrals. The learner pays for calibration data as allowed by 038-8 and 038-12. The choice of probes, matrix bounds and probability allocations followed inspection. See [learn.py](checks/learn.py) and [the receipt](experiments/learn.txt).

## FCL1 · PROVED · Interpolating measured frequencies

Use one fixed [038 assignment](../phase-038-common-accuracy/checks/common.py) on every shot. Take $e_0=f,e_1=g_T,e_2=X'$ in the orthonormal basis of [FCB5](LOWER.md). For $i,k=0,1,2$ prepare the nine rank-one projections $P_j$ onto
$$
 (e_i-\omega^k e_{i+1\bmod 3})/\sqrt2,\qquad \omega=\exp(2\pi i/3).
$$
This is the Hesse symmetric informationally complete set, see FCR2. The sum of its projectors is $3I$ by root cancellation. Pairwise squared overlaps for distinct states equal $1/4$, either by the single common component or $|1+\omega|=1$. The Gram matrix $(3I+\mathbf1\mathbf1^t)/4$ is positive definite. Thus every Hermitian input has the expansion
$$
 D=\sum_j c_j(D)P_j,\quad c_j=(4\,\mathrm{tr}(P_jD)-\mathrm{tr}D)/3,\qquad
 \|c\|_2^2=(4\mathrm{tr}(D^2)-(\mathrm{tr}D)^2)/3.
$$
Take the nine traces to verify the first identity and pair with D for the last. For states $\|c\|_2\le1$.

Let M denote the **grouped** true response in this memo, A the trace-completed nominal response of JXA2 and $U=A^{-1}$ in QN1 coordinates. Write $D_l$ for the physical Hermitian matrices represented by its columns. The printed Gram tests in the program strengthen the upper dual order to $9\widehat G^{-1}$. The JXA2 transfer gives physical spectra in $[-6.71,9.01]$, hence trace norm below 17.02 by trace one and dimension three. The printed squared coefficient norms are below 119. Physical squared norms are below $1.005^2(119.000001)$ by the Gram upper bound and trace completion. Thus $\|c(D_l)\|_2^2<161$.

On each probe take m independent shots and record the nine relative frequencies. Let $\widehat M$ extend those nine probability vectors by the expansion above. Its output always sums to the trace. It can have negative entries on other states. It is used only to choose a decoder. Compute the signed inverse kernels r solving $r^t\widehat M=$ target in each event, where the kernel vector indexes messages. Use the positive part normalized to mass one on each axis and label, then couple conditionally as in JXA1. If singular, return the known mixed laws on all labels. There is no need to recognize the good training event in operation.

## FCL2 · PROVED · Two simultaneous concentration tests

For each nontrivial subset of the nine labels, up to complement, let $W\in\mathbb R^9$ be the probe frequency errors on that subset. There are 255 choices. Each coordinate has moment generating function bounded by $\exp(s^2/(8m))$. Indeed the second derivative of the log moment generating function of a centered Bernoulli is a tilted Bernoulli variance at most $1/4$. Integrate twice from zero and rescale m independent draws. Independence of probe blocks gives the corresponding vector bound.

For a standard Gaussian vector G in dimension nine independent of W, integrate $\exp(2\sqrt{m\lambda}G\cdot W)$ first over G, then in the opposite order. This bounds $\mathbb E\exp(2m\lambda\|W\|^2)$ by $(1-\lambda)^{-9/2}$. With $x=4md^2>9$ choose $\lambda=1-9/x$. A union bound gives
$$
 p_1\le255(x/9)^{9/2}e^{-(x-9)/2}
$$
for failure of simultaneous TV error at most d on **all states**, by Cauchy–Schwarz and FCL1. For signed differences of total mass zero the same subset maximum equals half the absolute norm. The scalar moment bound in direction $c(D_l)$ and both tails give
$$
 p_2\le4590\exp(-2mu^2/161)
$$
for failure of simultaneous TV error at most u on the nine dual columns. The symbol u here denotes a training tolerance.

## FCL3 · CONDITIONAL · Transferring the guarantees to physical output

On these two good events put $\eta=17.02(.0005)+24(1.1\cdot10^{-9})+u$. Each row of $L=(\widehat M U)^t-I$ sums to zero and has half one-norm at most $\eta$. This uses the uniform true drift on both signs of each dual and the ALT2 column error. Whenever
$$
 2\eta<1,\qquad 3(13.21)\eta/(1-2\eta)+10^{-6}<.38
$$
the inverse exists. The proof of XMA2 uses only trace preservation and the row bounds. It gives the same signed-density envelope as JXA2 even though the interpolant need not be positive. The negative masses of r on each axis are below .000093 and the positive-part pair overlaps at least .376970 by JXA3–5. Thus half the absolute difference between any two signed rows is below $1+2(.000093)-.376970<.624$. To verify this, sum half the absolute difference of the positive parts and half the sum of the two negative masses. For any signed input vector of sum zero, decomposition into its two equal-mass parts gives induced TV norm below .624.

Let q denote the normalized positive decoder. On any unknown state the error decomposes exactly as
$$
 q^t M-\text{target}=(q-r)^t M + r^t(M-\widehat M).
$$
The first term is weighted by the **true** label probabilities. Its TV costs at most .000024013942, .000004330310 and .000010663247 on E, T and X respectively by JXA5, including tails. The second is bounded by $.624d$. This order avoids weighting by estimated signed probabilities. For $m=6\cdot10^9$, $d=.0000416$, $u=.000408$ even the old dual bound 18 passes the transfer test. The first two failure budgets sum to below .0402 and all marginal errors are below .00005. This proves the simpler 54 billion launch construction and the transfer used in FCP5.

## FCL4 · PROVED · A sharper test using the spectral request

For energy, let $z_l$ be the six off-diagonal real coordinates of $D_l$ in QN1 order and $f_l=.04\sqrt{2.15}\,z_l$. Let $\xi=(M-\widehat M)(\rho)$ for an arbitrary input state. The nominal signed decoder $r^0=(I+L)r$ gives on $\xi$ the target law of the traceless matrix with coordinates $U\xi$. By QM2 the ideal spectral density is the real trigonometric row centered against the spectral envelope, paired with the off-diagonal coordinates. Cauchy–Schwarz and the QM3 covariance row bound below 2.15 imply
$$
 \|(r^0)^t\xi\|_{\rm TV}\le \left\|\sum_l \xi_l f_l\right\|_2 .
$$
The factor .04 is half the visibility. The correction from using r instead is at most $2d\eta(.624)$ by the row bound and the signed diameter.

Let $p_j$ be the true nine-label law on probe j and $\hat p_j$ the frequencies. Stack the nine vectors $Z_j=\sum_l(\hat p_{jl}-p_{jl})f_l$ into $Z\in\mathbb R^{54}$. The signal bound in FCL1 controls the preceding Euclidean norm by $\|Z\|$ simultaneously for all inputs. To control its tail take an independent standard Gaussian G of dimension 54 and truncate the test function to
$$
 \Phi(Z)=\mathbb E_G[1_{\|G\|\le25}\exp(\sqrt{17m}\ G\cdot Z)].
$$
By rotation and sign symmetry this is nondecreasing in $\|Z\|$ (average the exponential with its reflection). At radius R, complete the Gaussian square. The shifted norm squared has mean $54+17mR^2$. Thus $\Phi(Z)\ge .85\exp(17mR^2/2)$ for $\|Z\|\ge R$ if $(54+17mR^2)/625\le.15$.

For each j take an upper covariance matrix $V_j$ of the random six-vector $f_l$ under $p_j$. All $\|f_l\|<.5$. The centered vector has norm at most one. For fixed G inside the truncation each single-shot exponent v therefore satisfies $|v|\le25\sqrt{17/m}<.002$. Taylor's formula gives $e^v\le 1+v+(18/34)v^2$ by bounding the higher powers geometrically. Taking expectations, using zero means and independence, bounds the conditional moment by $\exp(9\sum_jG_j^t V_j G_j)$. Extend this positive Gaussian integral to the full space and diagonalize. If all $I-18V_j$ are positive definite, the resulting failure probability is bounded by
$$
 p_3\le \frac{\left[\prod_j\det(I-18V_j)\right]^{-1/2}}{.85\exp(17mR^2/2)} .
$$
No independence between the three success tests was used.

## FCL5 · NUMERICAL · Covariance and final constants

Use the [program](checks/learn.py) and [receipt](experiments/learn.txt). Compute the nine nominal vectors $\bar p_j$ from the JXA2 matrix on the SIC, rounding to eight decimals. The two rational substitutes for $\sqrt3/2$ and the normalization of $X'$ have squared residuals below $10^{-11}$. With the overlap errors from ALT3 their absolute errors are below $2\cdot10^{-11}$. Before division by $\sqrt2$ the three packet coefficients change by less than $10^{-9}$ each by the displayed basis formula, so every coordinate product in the code changes by below $10^{-8}$. The rounded matrix entries have magnitude below one. Add the ALT2 response allowance for state coordinate one-norm below ten, probability rounding and .0005 drift. Then $p_{jl}\le\bar p_{jl}+.00051$. Use
$$
 \mu_j=\sum_l\bar p_{jl}f_l,\qquad
 V_j=\sum_l(\bar p_{jl}+.00051)(f_l-\mu_j)(f_l-\mu_j)^t .
$$
Centering at any fixed vector dominates covariance about the true mean. The product of determinants is above $7\cdot10^{-10}$, with positive successive pivots, and its inverse square root is below 38000. Only rational products of the common radical are needed.

Choose $m=2700000000$, $d=.0000628$, $u=.00088$, $R=.0000252$. These give $\eta=.0093900264$ and pass all preceding inequalities. For positive exponentials in the denominators the first 101 Taylor terms give lower bounds. The failure ceilings from the program are .014147153, .000000025 and .020935529. Their sum is below .035083. The two error budgets are
$$
 \begin{aligned}
 E,P &: .000024013942+R+2d\eta(.624)<.000049950,\\
 T,X &: .000010663247+.624d<.000049851 .
 \end{aligned}
$$
**CONDITIONAL FCL6.** For every stationary device in the declared ball, **24,300,000,000** known probe launches suffice with confidence above .964917 for one learned rule passing the entire delayed task. Because of the state supremum this statement also covers a choice of unknown input made after calibration. It presumes trusted preparations and ideal arithmetic for the conditional distributions. These counts are design guarantees, without observed shot frequencies or a claim of count optimality.
