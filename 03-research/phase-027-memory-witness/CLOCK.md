# Which energy standard can certify a traveling orbital?

## Record check

12 December 2026 · extension after inspecting [WM2 and WM4](MOTION.md). Rechecked the [route register](../../05-meta-and-planning/ROUTES-INDEX.md) through 026-22, [context](../../01-context/RESEARCH-BRIEF.md) and project for conditional variance, maximal correlation, recurrence, cyclic subspaces, finite moments and phase standards. [026](../phase-026-shared-standard/TEMPORAL.md) asked whether a source could emit the electron. Here the task is to reject wrong orbitals already presented at the receiver. Web searches covered conditional expectation and additive noise, symmetric quantum tests, quantum recurrence with discrete spectra, reference frames, and maximal correlation of sums. The [BDK source](../../00-references/orbital-comparison/) is particularly relevant. Literature on cyclic subspaces, invariant hypothesis testing and strong data processing inequalities still needs a systematic equivalence review. No priority inference.

## YH1 · CITED · Prior mathematics

[Bryc, Dembo and Kagan, pp. 132–135, (1), (6) and Corollary 1](../../00-references/orbital-comparison/BDK.pdf) describe maximal correlation by the norm of centered conditional expectation and the square-root law for overlapping sums of independent identically distributed variables. Their Examples 1–3 discuss failures with discrete additive noise. Compare also [Šafránek, Ahmadi and Fuentes, preprint, Theorem III.2, (29)–(30)](../../00-references/finite-reference/1404.6421v1.pdf) on the loss of quantum Fisher information with an imperfect reference. A local comparison in discrete sectors need not control **all** orthogonal alternatives.

## YH2 · PROVED · The exact uniform rejection power for a pure reference

Use the fixed packet $\phi$ and orbital energy U of WM1. Supply any **pure** independent energy reference $\omega$ with self-adjoint generator R, including all actually accessible apparatus. Take X and Y to be independent classical random variables with laws given by the spectral measures of U on $\phi$ and R on $\omega$. Let
$$
 \rho_{\max}(X,X+Y)=\sup_{f,g}
 |\mathbb E[\overline{f(X)}g(X+Y)]|
$$
over centered square-integrable functions of variance one. For a single rejection effect commuting with every total-energy projection, with **zero rejection** on $\Phi=\phi\otimes\omega$, the maximum guaranteed rejection over orbitals orthogonal to the target is exactly
$$
 \boxed{\lambda_{\rm opt}=1-\rho_{\max}(X,X+Y)^2.}
$$
Guaranteed means the infimum over all such alternative unit vectors for the same effect. The optimal effect exists even if there is no worst vector.

**Proof.** Let $\mathcal C$ be the closed span of the spectral projections of the total energy acting on $\Phi$. Every admissible E annihilates this space, since positivity implies $E\Phi=0$ and E commutes with those projections. Conversely $\mathcal C$ reduces every spectral projection. Thus $I-\Pi_{\mathcal C}$ is the largest admissible rejection effect in operator order. Use spectral sums on their maximal domains. No assumption about a density of Y or finite second moments is needed here.

In the cyclic product representation, $f(U)\phi\otimes\omega$ corresponds to $f(X)$, and $\mathcal C$ consists of all square-integrable functions of $X+Y$. The identification holds by the spectral theorem for simple functions and completion in norm. The projection of $f(X)$ is its conditional expectation given the sum. On centered functions of norm one the supremum of its output $L^2$ norms is exactly the displayed correlation coefficient by maximizing over g. Any component of the alternative outside the cyclic space of U on $\phi$ contributes zero to this projection, since that space reduces U. Normalizing the inside component can only increase the projected norm. Subtract its squared supremum from one. Equality for a worst vector requires the norm to be attained by its projected function when the coefficient is positive. A mixed reference can be purified with a passive spectator, so the expression using its spectral law is an upper bound if the purification is unavailable.

**Reductions.** Linear trial functions give $\rho_{\max}^2\ge \sigma^2/(\sigma^2+V)$ for finite variances. This recovers WM2. For k extra copies with the same energy law, exchangeability gives $\mathbb E[f(X)\mid\sum X_j]=\mathbb E[\sum_j f(X_j)/(k+1)\mid\sum X_j]$. Independence and contraction bound its squared norm by $1/(k+1)$ for any centered unit function. The centered linear function attains equality for this packet. Hence the optimal power is $k/(k+1)$, agreeing with the independent symmetric projection. This is the known classical sums law in the present calibration problem.

**Connection with YH1.** In the discrete setting of Eq. (30) cited above take a product pure input, dephase in the total-energy projections and generate a small phase by the first energy alone. In that formula the normalized covariance for total energy s is $\mathbb E[X\mid X+Y=s]-\mathbb E X$ on each nonzero sector. The fraction of the initial Fisher information left is therefore $1-\operatorname{Var}(\mathbb E[X\mid X+Y])/\sigma^2$ for nonzero finite variance. This is the squared projection residual for the one linear trial function of X. The uniform test in YH2 minimizes the residual over **all** centered unit functions. A single phase direction need not reveal a badly detected alternative. This comparison does not require a normal infinite-time average on a continuous spectrum.

## YH3 · PROVED · An obstruction at matched mean, spread and edges

For WM1, **any purely atomic reference energy law gives zero guaranteed power**. Even allowing rejection d on the ideal target, the worst orthogonal rejection cannot exceed d. Write $W_n=\exp(2\pi i n R)$. There exist nonzero positive integers n along a sequence with $\|(W_n-I)\omega\|\to0$. For the first m atoms divide the unit m-cube of fractional phases into $L^m$ boxes. Two of the $L^m+1$ vectors of integer multiples starting at zero fall in the same box. Take the positive difference. The squared norm is at most $(2\pi/L)^2$ plus four times the omitted probability. Increase m and L. The argument includes an exact return and also works for a purification of a mixed reference.

Every $\exp(2\pi i n U)\phi$ is orthogonal to the target for nonzero integer n by WM4. Joint translation leaves the rejection probability d unchanged. Replacing the translated reference by its original state changes a probability by at most the vector norm above by the pure-state trace distance bound. Take the infimum. A coin of bias d attains this worst-case bound without extracting information.

**Single-period comparison.** Replace the pure continuous copy by a coherent three-level reference with energies $\mu-1,\mu,\mu+1$ and probabilities $\sigma^2/2,1-\sigma^2,\sigma^2/2$. Mean, variance and both spectral edges coincide with those of the copy. At delay T the reference returns up to a global phase. Any invariant test gives exactly the same rejection as for the target. A continuous matched copy instead permits rejection $1/2$ with zero false alarms, and WM2 proves optimality. This single alternative fits the translated mathematical code. At 100 ps it is a 100 ps offset. The universal atomic obstruction uses arbitrarily delayed inputs unless an exact period is available. It cannot simply be imposed on a model with a certified delay restriction.

**Finite calibration limit.** For any finite list of continuous real functions of energy on the band, the target's vector of averages lies in the convex hull of the evaluation curve by compactness. In m real coordinates a convex combination with at most $m+1$ terms suffices by deleting affine dependencies. Thus a pure discrete ladder with those populations matches the listed averages exactly and has zero uniform power. This includes any fixed list of energy moments. Compare the [cubature literature](../../00-references/optimal-reconstruction/). The statement allows a change in the reference spectrum. It does not apply if a trusted absolutely continuous source model or a coherent comparison is independently certified.

## YH4 · PROVED · A sufficient condition for positive power

The WM1 target has density p bounded by one and positive on the interior of its connected band. Suppose the law of a pure reference has a nonzero absolutely continuous part. It dominates $\gamma g(y)\,dy$ for some $\gamma>0$ and g uniform on a bounded measurable set A of positive length. Indeed some positive level set of the density in a bounded interval has positive measure. For a centered unit f the squared residual from predicting $f(X)$ given $X+Y$ is the infimum of the mean square over predictors. It is at least $\gamma$ times the infimum for independent noise with density g. In that component the latter infimum equals
$$
 \tfrac12\int |f(u)-f(v)|^2 p(u)p(v)
 \left[\int \frac{g(s-u)g(s-v)}{(p*g)(s)}\,ds\right]\,du\,dv ,
$$
by conditioning two independent copies of X on the same sum. Set zero-mass integrands to zero. The convolution is at most one. The overlap of A with a small translate is bounded below by half its measure by continuity of translation in $L^1$. Thus for some $\delta>0$ the bracket is at least $1/(2|A|)$ for $|u-v|<\delta$, almost everywhere against $p(u)p(v)$.

Partition the band into finitely many consecutive intervals of equal length below $\delta/2$, all with positive p masses $m_j$. For the local pair integral restricted to $|u-v|<\delta$, within-cell terms give $2\sum m_j^2\operatorname{Var}_j(f)$ and adjacent-cell terms contribute at least $2\sum m_j m_{j+1}|\bar f_j-\bar f_{j+1}|^2$. If this integral could tend to zero, all conditional variances and neighbor differences would vanish along the sequence. Finitely many cells and zero overall mean force every cell mean to vanish, contradicting unit norm. Therefore the infimum is strictly positive. YH2 gives the assertion. No size independent of the density is claimed and a singular continuous law remains unclassified here.

These results price a mathematical measurement. They leave its realization with finite interaction time and a finite set of physical controls open. In particular a reference of adequate energy spread may still fail the calibration in [YT1](TEST.md).

## YH5 · PROVED · Two singular continuous clocks behave differently

**Extension after inspecting YH4, 12 December 2026.** Project and web searches included singular continuous laws, Rajchman measures, Cantor convolutions, factorial recurrence, and odd and even binary digits. Search results gave background on Fourier decay, with no exhaustive comparison to calibration experiments. The following elementary constructions concern mathematical reference models. For any prescribed compactly supported nonnegative probability law M one can take a multiplication operator on $L^2(M)$ and the unit vector 1. There is no device claim.

A useful sufficient condition is that the law $\nu$ of $Y-Y'$ for independent copies dominate a positive multiple of Lebesgue measure near zero. Indeed writing $s=u+y$ the conditional law of y given s is $p(s-y)M(dy)/(p*M)(s)$. Integrating the two-copy conditional variance as in YH4 and dropping the denominator bounded by one from **above** gives the lower bound
$$
 \tfrac12\int\nu(dh)\int p(u)p(u+h)|f(u)-f(u+h)|^2\,du .
$$
Where the denominator vanishes the integrated numerator vanishes by Tonelli. The same finite-cell argument then proves positive uniform power.

- **Positive.** Let Y be an equal mixture of the laws of $A=\sum_{j\ge1} a_j2^{-(2j-1)}$ and $B=\sum_{j\ge1} b_j2^{-2j}$ with independent fair bits. Each component is nonatomic by uniqueness of its digits up to null ambiguities. Each support has length zero by covers of $2^m$ intervals of length at most $4^{-m}$. For one cross pair, $A-B$ is uniform on $[-1/3,2/3]$ because $1/3-B$ has the law of B and the independent odd and even digits fill a uniform binary expansion. Thus $\nu$ dominates one quarter of Lebesgue measure on that interval.
- **Zero.** Instead take $Y=\sum_{j\ge2} a_j/j!$. The tail past m is at most $2/(m+1)!$ and is strictly smaller than $1/m!$ for $m\ge2$. The digit coding is injective and nonatomic, supported on a null set by the corresponding finite covers. At $n=m!$ the phase of $nY$ in cycles differs from an integer by at most $2/(m+1)$ uniformly. The recurrence argument in YH3 applies.

Both admit bounded spectra. The distinction is invisible to a classification by the three spectral types alone.
