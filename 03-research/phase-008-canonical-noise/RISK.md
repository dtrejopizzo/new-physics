# What predicts optimal simultaneous displacement error?

## Record check

Read the [design](DESIGN.md), [preparation and calibration conventions](CANONICAL.md), [prior audit](bibliography/INFERENCE-REVIEW.md) and [route log](../../05-meta-and-planning/ROUTES-INDEX.md). The [earlier Fisher obstruction](../phase-006-modular-reconstruction/TRANSFER-TEST.md) concerns a different input family and binary loss. Here the estimator sees a translation of one calibrated joint law and the prior is specified independently.

**CITED CN3a.** The Gaussian-noise conditional mean and Fisher identity are known, see [Rioul, preprint v2, Proposition 6, (28)–(29)](https://arxiv.org/pdf/0704.1751v2#page=11). The global optimum for coherent signals with Gaussian shifts has prior stronger measurement-class bounds, including [Namiki, preprint v1, (16)–(22)](https://arxiv.org/pdf/1704.05299v1#page=3) with unit gains and $\lambda=1/s$. See also [Genoni et al., preprint v3, (35) and (38)](https://arxiv.org/pdf/1206.4867v3#page=5). The unsmoothed trace of Husimi Fisher information has additional known special properties. Its value at zero prior width is not the entire function used here.

## CN3 · PROVED · A sufficient functional at every prior width

Let $\phi_s$ be the centred planar normal density with covariance $sI$, $s>0$, and $m_s=\phi_s*f_\sigma$ the click density averaged over incident shifts. The full matrix
$$
 {\cal J}_s=\int(\nabla m_s)(\nabla m_s)^T/m_s,\qquad J_s=\operatorname{tr}{\cal J}_s
$$
is determined by the seed through [equation (1)](CANONICAL.md), before choosing a decision. This is **classical translation Fisher information of the prior-smoothed outcome distribution**. In contrast, the unsmoothed density describes a fixed known displacement. The posterior mean and minimal squared error per incident electron are
$$
 \widehat\theta(y)=-s\nabla\log m_s(y),\qquad
 \widehat\theta(\varnothing)=0,\qquad
 \boxed{R_\sigma(s)=2s-\eta s^2 J_s.} \tag{2}
$$
Differentiate the Gaussian factor in the convolution, permissible since its derivatives are bounded and the other factor is a probability measure. This gives the numerator of the conditional mean. The density is strictly positive and Jensen gives $s^2J_s\le 2s$. Orthogonal projection in the real space of square-integrable random vectors gives (2) and says that any other rule incurs exactly the expected squared difference from the posterior mean. Randomization independent of the state given the observation cannot lower it. The equality condition is agreement almost surely.

The function $s\mapsto J_s$ thus predicts this family of risks for each fixed instrument. Two instruments have the same optimal risk for every such prior iff their traces agree at each positive s. Predicting the optimal *rule* generally needs the score field. For a coarsening Y to a record D including an overflow, the score vector in the formula for the mean becomes the conditional expectation of the original one given D. The exact increase in risk is the expected squared norm of the discarded part of the posterior mean. This reduction holds with a flag for every erasure. It assumes no hidden access to the original Y.

**Symmetry.** For a positive definite prior covariance K the same argument gives conditional mean $-K\nabla\log m_K$ and error matrix $K-\eta K{\cal J}_K K$. Under simultaneous linear transport S of prior, probe, outcomes and reference, the score transforms by $S^{-T}$, the error by congruence and the loss matrix by inverse congruence. Their contracted risk is invariant. The Euclidean trace alone is not invariant under squeezing with a fixed metric.

## CN4 · PROVED · Gaussian reduction and the worst seed at fixed covariance

Set $C=V+I/2$ and $D=C+sI$. For a Gaussian seed the smoothed score is $-D^{-1}y$, hence
$$
 R_G(s)=2s-\eta s^2\operatorname{tr}D^{-1}.
$$
For $V=(n+1/2)I$ this is $2s-2\eta s^2/(1+s+n)$. If only a symplectic area is specified, even Gaussian risk at fixed Euclidean scale can vary. With $s=1$, compare $V=I/2$ and $\operatorname{diag}(1/4,1)$. Both have determinant $1/4$ but their inverse D traces are $1$ and $4/7+2/5$, respectively. Their oscillator costs differ. This is a warning about an area-only prediction. The [matched test](PAIRED-SEEDS.md) also fixes the entire covariance and number distribution.

For **every** seed with the specified V,
$$
 {\cal J}_s-D^{-1}=
 \mathbb E[(\nabla\log m_s(Y)+D^{-1}Y)
            (\nabla\log m_s(Y)+D^{-1}Y)^T]\succeq0.
$$
The cross identity $\mathbb E[\nabla\log m_s(Y)Y^T]=-I$ follows from the posterior mean and independence of the displacement and noise. The Gaussian therefore maximizes risk. At positive efficiency equality for the trace forces the Gaussian score almost everywhere, hence everywhere by smoothness. Integrating gives the Gaussian density. Division by the nonzero prior and probe Gaussian characteristic functions in (1) forces the seed itself Gaussian. To see injectivity, equality of the seed characteristic functions implies equality of the Husimi laws. Multiplying their diagonal coherent-state entries by $e^{|\alpha|^2}$ recovers an absolutely locally convergent series in $\bar\alpha,\alpha$ whose mixed derivatives at zero determine every number matrix element. Conversely a Gaussian with this V exists by CN2. Any non-Gaussian seed at the same V improves the optimally processed Gaussian risk. Restricting the decoder to linear estimators hides exactly this difference.

## CN5 · PROVED · Best possible value and what fixed energy costs

For any seed,
$$
 R_\sigma(s)\ \ge\ 2s-2\eta s^2/(1+s). \tag{3}
$$
We reconstruct the bound and its equality case for our receiver. Write the input coherent amplitude as $\alpha=(\Theta_q+i\Theta_p)/\sqrt2$. Its density on the complex plane is $e^{-|\alpha|^2/s}/(\pi s)$. Put $\lambda=s/(1+s)$ and let T be the averaged input. Angular integration of the coherent expansion gives $T_{jj}=(1-\lambda)\lambda^j$, zero elsewhere. The average of $\alpha|\alpha\rangle\langle\alpha|$ equals $aT=\sqrt{\lambda}\,T^{1/2}aT^{1/2}$, with lowering operator $a|j\rangle=\sqrt j|j-1\rangle$ on $\sum j|\psi_j|^2<\infty$. This follows by the same radial moments. The products extend to trace class because of the geometric weights.

For a click POVM density E at y define $B_y=T^{1/2}E T^{1/2}/m_s(y)$. Its average is T. Its mean number is finite almost everywhere by positivity and $\operatorname{tr}TN=s$. The conditional amplitude estimate is $\sqrt\lambda\operatorname{tr}(aB_y)$, by the preceding identity and finite-level approximation. Therefore
$$
 \mathbb E|\mathbb E(\alpha\mid Y)|^2\le
 \lambda\int m_s(y)\operatorname{tr}(NB_y)\,dy=\lambda s .
$$
The inequality is nonnegativity of the mean squared norm of $a-\operatorname{tr}(aB_y)$ on the spectral components of $B_y$. Multiplying by two converts back to both real coordinates, giving (3). Equality requires every positive-weight component to be an eigenvector of a with the same eigenvalue. The coefficient recurrence gives a unique coherent ray. Since T has dense square-root range, $T^{1/2}ET^{1/2}$ having rank one implies E has rank one, by taking the range closure of $E^{1/2}T^{1/2}$. Undoing $T^{1/2}$ on a coherent vector changes its amplitude by $1/\sqrt{\lambda}$ and preserves normalizability. Consequently almost every E is proportional to a coherent projector. Undo its displacement to see that the centred seed must be vacuum. This choice attains (3) by CN4.

At a **fixed** $V=(n+1/2)I$ with $n>0$, (3) is the sharp infimum, unattainable. For integers $K>n$, use
$$
 \sigma_K=(1-n/K)|0\rangle\langle0|+(n/K)|K\rangle\langle K|.
$$
All have exactly the specified covariance. No mixture label is supplied. Use the vacuum rule $sY/(1+s)$ projected onto the closed disk of radius H. On the vacuum portion the excess conditional risk is at most $\mathbb E|sY/(1+s)|^4/H^2=8[s^2/(1+s)]^2/H^2$. On the other portion the error is bounded in expectation by $4s+2H^2$. Thus the excess per incident electron is at most $\eta(8[s^2/(1+s)]^2/H^2+(n/K)(4s+2H^2))$. Taking $H=K^{1/4}$ proves convergence at fixed s. The large K tail explains why a mean price and a hard cutoff are inequivalent. At n = 0 positivity forces vacuum. With a mean ceiling only, vacuum is feasible and attains the optimum. A seed prepared at positive cost can beat the equal-covariance thermal seed yet still lose to vacuum.

These are per-incident errors. For $s\downarrow0$, (3) and the zero estimator bound $2s$ squeeze $R/(2s)$ to one. For $s\to\infty$ at fixed seed the erasure term alone costs $2s(1-\eta)$, and on clicks using Y costs at most $\operatorname{tr}C$. No improper flat prior has been substituted. Gaussian inversion, the scalar extremes and the conditional projection supply a predictive reduction for this loss. [CN7](FINITE-CALIBRATION.md) tests whether a finite list of marginals can replace it.
