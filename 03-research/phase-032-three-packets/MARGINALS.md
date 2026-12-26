# When each marginal pair determines the entire density operator

## Record check

13 December 2026. This is the [dated extension](DESIGN.md) of 031-23. Read the [brief](../../01-context/RESEARCH-BRIEF.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 031-23 on Pauli partners, marginal constraints and phase retrieval, [GX1](../phase-028-orbital-readout/RECOVERY.md), [US1](../phase-031-code-union/SEVEN.md), [QN1](NINE.md) and the [earlier phase-retrieval catalog](../../00-references/polynomial-retrieval/). Searches in the record, context, arXiv and journals covered Pauli partners on restricted supports, mixed-state tomography, nonredundant interferometry, distinct phase differences, intensity measurements, chirps and translations. See the separate [source review](bibliography/MARGINALS.md). A symmetry of the envelope can obstruct inference. No general uniqueness or priority claim.

## QM1 · Definitions · Which time and which position

Use the signed spectral phases $0,\theta_T=\alpha u,\theta_X=-\beta\sqrt u$ with $\alpha,\beta>0$. Here $u=E/E_0$, $E_0=h_{\rm Planck}/T$, $\kappa=\sqrt u=k\ell_0>0$ and $\ell_0=\hbar/\sqrt{2mE_0}$ for a quadratic free guide. Suppose f is real, nonnegative, normalized and supported on a compact interval inside $u>0$, positive almost everywhere on its interior. Define the three templates by multiplying f by the respective phase factors. The physical example has $\alpha=2\pi,\ \beta=32$ and the cosine envelope of [US1](../phase-031-code-union/SEVEN.md).

Take **either** of two experiments on the same spectral density operator.

- Energy is multiplication by $E_0u$ on the maximal square-integrability domain. The temporal profile uses the Fourier transform with kernel $e^{-i u s}/\sqrt{2\pi}$ on amplitudes extended by zero, $s=E_0 t/\hbar$. This defines a normalized time POVM by isometric compression of multiplication projections. Its use as detection time needs the specified phase-preserving incident interface and a calibrated temporal observable. A universal arrival detector is outside the claim.
- Momentum is proportional to $\kappa$ with full-line amplitude $\sqrt{2\kappa}f(\kappa^2)$ for $\kappa>0$ and zero elsewhere. Position is its Fourier partner with kernel $e^{i\kappa s}/\sqrt{2\pi}$ and $s=x/\ell_0$. These are compressions of the spectral laws of self-adjoint X and P on the full line, with multiplication domain $x\psi\in L^2$ and derivative domain $H^1(\mathbb R)$ respectively. No interval derivative or energy-conjugate self-adjoint clock is used.

In both models a marginal means the probability law predicted on **separate copies**. All comparisons below are of bounded functions of these laws. They are linear in the input density matrix.

## QM2 · PROVED · The Pauli problem with three specified phases

For every envelope and pair of strictly positive scales above, either pair of marginal laws identifies every density matrix on the span. Six real spectral expectations and the two parts of a single Fourier-side expectation suffice.

**Step 1.** Write an arbitrary Hermitian difference as $S D S^\dagger$ with column map $S=(f,g_T,g_X)$. In the order $(0,T),(0,X),(T,X)$ let c collect the real and imaginary parts of each lower entry of D. Put
$$
      L(u)=\big(2\cos\theta,-2\sin\theta\big)_{\theta=\theta_T,\theta_X,\theta_X-\theta_T},
      \quad \mu=\int f^2 L\,du .
$$
The spectral density difference in u equals $f^2(L-\mu)^t c$ since normalization fixes the trace of D to $-\mu^t c$. A momentum measurement gives the very same density after the known one-to-one change of variable. Integrate against L. The six differences are $C c$, with C the covariance of L under $f^2 du$.

C is positive definite. Otherwise a nontrivial linear combination of the six functions is constant on the interval. With $z=\sqrt u$, convert the trigonometric functions to exponentials of the seven polynomials $0,\pm i\alpha z^2,\pm i\beta z,\pm i(\alpha z^2+\beta z)$. They are distinct, with no constant differences. A relation extends to all complex z by analyticity. On the ray $z=R e^{i\pi/6}$ the real parts are strictly ordered for all large R by the quadratic then linear coefficient. Divide by the largest exponential present and let R grow. Every other term tends to zero with at least exponential decay in R, contradicting a nonzero leading coefficient. This argument also proves independence of the original three templates. See [the exponential-polynomial precedent](bibliography/MARGINALS.md).

**Step 2.** Subtract the operator formed by those coherences and the diagonal correction $-\mu^tc$ on f. The residual difference has coordinates $b_T,b_X$ multiplying $G_T-F,G_X-F$ respectively, where $G_i=|g_i\rangle\langle g_i|$. For spectral variable y equal to u or $\kappa$, let a be its unphased amplitude and write $\theta_i$ in y. Use the characteristic function of the Fourier-side distribution at shift h. With the above conventions use $e^{ihs}$ for time and $e^{-ihs}$ for position. Plancherel gives for the residual
$$
  b_T W_T(h)+b_X W_X(h),\qquad
  W_i=\int a(y)a(y+h)\{\exp(i[\theta_i(y+h)-\theta_i(y)])-1\}\,dy .
$$
Choose $0<h$ smaller than the support width and satisfying $h\max_i\sup|\theta_i'|<\pi$. Both real parts are strictly negative. The imaginary parts have opposite strict signs by monotonicity and positivity on the overlap. The two columns are therefore independent over the reals. This determines both populations. The same argument uses any h giving a nonzero determinant, even outside the sufficient range.

**Operational consequence.** A single fixed finite-output measurement from which both laws can be reconstructed for all such states must be informationally complete on the span, even if the decoder is nonlinear. By [QF1](FRAME.md) it needs at least nine reports. Conversely [QN3](NINE.md) gives nine for the specific templates. The two laws together have an inverse on the restricted family. The individual spectral law alone misses every diagonal exchange. Neither marginal has to be a classical postprocessing of the one-shot nine-report output. Signed reconstruction from repeated counts does not produce joint sharp events.

## QM3 · NUMERICAL · A stable finite test for the physical pair

The generic small-shift proof can be poorly conditioned. After testing trial shifts in deterministic midpoint approximations, freeze $h=.15$ for u and $.075$ for $\kappa$. These are dimensionless shifts in the argument of a spectral amplitude. Use [the program](checks/marginals.py) and [receipt](experiments/marginals.txt). The certified covariance eigenvalue floor is 1.85 by diagonal dominance, using the computed minimum diagonal minus off-diagonal absolute row sum of 1.86081. The two real column matrices, rounded here, are

| Fourier-side law | Real parts T, X | Imaginary parts T, X | Determinant |
|---|---|---|---:|
| Temporal mode | −.401394, −1.622184 | .787780, −.553649 | 1.500156 |
| Position | −.412324, −1.689176 | .777121, −.656717 | 1.583474 |

For columns $(a,b),(c,d)$ the inverse from complex modulus to population one-norm has norm $\max_\pm\sqrt{(a\pm c)^2+(b\pm d)^2}/|ad-bc|$. Maximize the four signed row sums of the inverse on the Euclidean unit disk. Both norms are below 1.40.

**Error control.** The rule reuses [UW3](../phase-031-code-union/SIX.md) and [NP5](../phase-029-finite-collection/PASSIVE.md) with 400 panels, degree 20, width at most .005 on the actual overlap, disk radius .018, and the common $10^7$ majorant. Evaluate the analytic expressions on the overlap, without extending the hard aperture analytically past a jump. For the spectral covariance the imaginary phase magnitude is bounded by $.018(2\pi+16/\sqrt{.032})<1.73$ for each factor. The real cosine envelope on the disk is bounded by $\cosh(.018\pi/2)$ in modulus. For both shifted factors apply the same bounds at their real centers. In $\kappa$, $|\mathrm{Im}(\kappa^2)|<.053$, the flux square root has modulus below 1.71, the envelope below 1.01 before that factor and each complex phase has imaginary magnitude below .58. These estimates give ample room for products and subtractions. Quadrature remainder per integral is below $5\cdot10^{-14}$ using the integrated nodal product of NP5. All endpoint and node floors are within four units of $10^{-32}$, including the square-root endpoints. At real nodes all nonconstant arguments and factors are bounded by 100, the square-root derivatives by 3 and the weighted exponential evaluations obey NP5. Even allowing $10^{11}$ fixed-point units per node before the weight and absolute rule weight sum below 2000 leaves roundoff below $10^{-14}$ including 8001 weight floors. Thus individual moment errors are below $10^{-12}$, row errors below $10^{-7}$ and determinant and signed column norm errors below $10^{-8}$. The checks use unrounded moments.

## QM4 · CONDITIONAL · Trace-distance cost of recovering the pair

Let t be the larger total variation of the two marginal differences for the physical templates. Given the QM3 bounds, the six spectral expectation differences have Euclidean norm at most $2\sqrt{12}\,t$ since $\|L\|_2=\sqrt{12}$. Thus $\|c\|\le2\sqrt{12}\,t/1.85$. For the traceless coherence correction $H_c$ of Step 2, $\|\mu\|<.011$ by US1. Its half trace norm is at most
$$
 \sqrt{2/3}\,1.005\sqrt{2+.011^2}\,\|c\| <1.17\|c\|.
$$
Indeed the coefficient matrix has that Frobenius bound before the Gram factor. In dimension three the larger absolute eigenvalue of a traceless Hermitian equals its half trace norm and the other two squared eigenvalues sum to at least half its square. The residual complex response has modulus at most $2t+2D(H_c)$ by contraction, with $D(H)=\|H\|_1/2$. Hence
$$
 D(H)\le D(H_c)+|b_T|+|b_X|
       \le 3.8D(H_c)+2.8t <20t
$$
for $t>0$, with zero distance when $t=0$. The converse $t\le D(H)$ holds by data processing. This transfers the nine-report count to either marginal task and gives an explicit stability comparison. It does not make their exact optimum inverse coefficients equal.

**Resolution control.** Compute an eight-vector of six spectral and two Fourier expectations. With respective Euclidean discrepancies $e_1,e_2$ the same proof gives $D(H)\le(3.8\cdot1.17/1.85)e_1+1.40e_2$. These eight functions are bounded and can be approximated by finite bins to any uniform tolerance using their value ranges. For instance, quantize each real function into intervals of width .02 and use the midpoint, taking the common refinement within each setting. Each difference moves by at most $.02D(H)$ per feature, by the signed-measure bound. The resulting extra coefficient is at most $.02(2.41\sqrt6+1.40\sqrt2)<.16$. Move it to the left to retain a finite inverse. Fourier-side bins may be unions of periodic intervals. This is a finite-report resolution result for the mathematical laws. It does not price a finite observation cutoff or an actual detector implementing these bins. LF4 uses a different, finite capture scheme.

## QM5 · NO-GO · The envelope and dispersion assumptions matter

Replace the quadratic dispersion by a positive band with affine energy in momentum and balance the delay and displacement so the phases, up to constants, are $\pm\omega y$ in the centered spectral coordinate y. Take any even real envelope a positive on the interior. The two vectors
$$
         a(y)[1\pm i\cos(\omega y)],\qquad \omega\ne0,
$$
belong to that three-template span and have equal norms. They are distinct rays since the cosine varies. Their spectral intensities coincide. The unphased and cosine-modulated amplitudes are real even, so their Fourier transforms are real up to the same centering phase. Both conjugate intensities also coincide. Affine rescaling carries this ambiguity to either pair of laws. This is a restricted Pauli example. The nonlinear spectral phase in QM2 breaks a degeneracy that the count alone cannot see. No inference about arbitrary electron states follows from the three-packet result.
