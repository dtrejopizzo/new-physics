# One pulse, four literal displacements and a delayed question

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#actual-displacements-through-the-pole), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-446](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-444 with actual translations of the [GDT4 pulse](CROSS-TANGENTS.md). Replace the eight specially shaped reference superpositions by exact finite translations. Retain the [GNY1–3](RAW-SIGN.md) classical decision rule, common pole and the restriction to one electron per decision. This is an independent operational test of the Gram formula. The nine-message calibration question and the Paper 02 covariance test have different resource assumptions.

## GNZ1 · PROVED · Which finite Gram to use

Use positive quadratic dispersion, the incoming interface and the units of GDT4. Write $u=E/E_0=k^2$, $s=E_0t/\hbar$, $\ell_0=\hbar/\sqrt{2mE_0}$. In $L^2(du)$ let $f(k^2)$ be the normalized version of
$$
 (1+k^4/4)^2 k^2(k-.1)^2(1-k)^2\,1_{[.1,1]}(k).
$$
Extend f by zero, including negative energies. For sign $\sigma=\pm1$ and magnitudes $(a,b,c,d)$ prepare one of
$$
 f(u-\sigma a),\quad \sqrt{(k-\sigma b)/k}\ f((k-\sigma b)^2),\quad
 e^{i\sigma c u}f(u),\quad e^{i\sigma d k}f(u).
$$
Set the second expression to zero for $k-\sigma b\le0$. The first two are energy and momentum translations. The square root follows by translating $\sqrt{2k}f(k^2)$ in $dk$ and changing back. For $a<.01,b<.1$ both preserve norm since no support crosses the threshold. The last two are delay and negative position translation in the Fourier conventions of GDT4. They are unit-modulus multipliers. No self-adjoint time operator or half-line translation group is assumed.

Denote the eight amplitudes by $f_i$ in axis order, plus first. The complete bright Gram and blank masses are
$$
 H_{ij}=\int_0^\infty\frac{2k\overline{f_i(k^2)}f_j(k^2)}{1+k^4/4}\,dk,\qquad l_i=1-H_{ii}.
$$
Indeed $K=(1-iu/2)^{-1}$ multiplies every amplitude and loss is a single incoherent flag. Equal Grams give an isometry on the column spans by preserving all linear combination norms. Compressing an arbitrary full-space POVM to this span preserves all bright probabilities. Conversely extend any such POVM by routing its complement to a fixed answer. Thus no untested high modes can improve the full-aperture upper bound.

Choose axes uniformly and signs fairly. Identify the sign after being told the axis. The early reader knows which pair, energy–delay or momentum–position, before measuring. The common reader must produce a classical record before learning anything about the axis. Neither keeps a quantum output. For n possible axes, choose columns $z_i$ with Gram H. For each answer string s let $i(j,s)$ be the selected input index on axis j. By GNY1 the exact probability is
$$
 \frac{\sum_j\max_\sigma l_{j\sigma}}{2n}
 +\max_{\{M_s\}}\sum_s\operatorname{tr}(M_s R_s),
 \qquad R_s=\frac1{2n}\sum_j z_{i(j,s)}z_{i(j,s)}^\dagger .
$$
Here $M_s\succeq0$ and $\sum_s M_s=I$. Evaluate each pair separately and average for early disclosure. The optimized blank term is identical in the two arms. The optimization includes all finite or measurable reports since optimal guesses group them into at most sixteen strings. A finite isometry stacking the effect square roots suffices. Report sixteen strings plus blank in either arm, padding as necessary.

## GNZ2 · NUMERICAL · Two preselected contrasts

The matched case approximately equalizes the first-order excursions by GDT4. The crossed case makes delay larger in one pair and momentum larger in the other. No tangent approximation enters the probabilities.

| Magnitudes in axis order | Early optimum | Common optimum | Gain in percentage points |
|---|---:|---:|---:|
| .008, .006, .18, .25 | .522076472–.522084506 | .521750822–.521758952 | .0317520–.0333683 |
| .008, .065, 2, .25 | .639754948–.639762982 | .623473451–.623481582 | 1.6273367–1.6289531 |

Both protocols within each row receive exactly the same inputs and count all failures. Different rows describe different sources of variation. This demonstrates a cost of deciding which information to retain before learning the pair. It does not assign simultaneous sharp values or optimize the choice of displacements.

### Independent integration

Run `python3 -I -S -B -W error 02-foundations/shift-games.py` from the root. The [checker](shift-games.py) uses integer fixed point at scale $10^{50}$ and exact rational checks. The [receipt](shift-games.txt) scales probability endpoints by $10^9$. The squared unnormalized pulse norm exceeds $10^{-6}$ by exact integration in [cross.py](cross.py).

Split at all translated support endpoints. On each active piece take panels of length at most .003. In complex disks of radius .015 centered at panel midpoints each active analytic branch is bounded. For the positive energy shift the nearest root of $k^2-.008$ is at least $\sqrt{.018}-\sqrt{.008}>.04$ away. For the negative shift the roots are imaginary at distance at least $\sqrt{.008}$. An active momentum branch has $k\ge.035$ and $k-\sigma b\ge.1$ on the real panel. The complex disk has $|k|\le1.08$ and $|k|>.019$, so the pole denominator has modulus above .65. Each shifted shape argument in momentum units has modulus below 1.15. The polynomial has modulus below 30 there by multiplying the factor bounds. The momentum prefactor is below 3 and an active phase below 11. Conjugate analytic values on the real line are continued by reversing phase signs. Thus $10^6$ bounds every unnormalized integrand on the disks, including the Jacobian.

The sixteen positive weights and real nodes on the standard panel are checked directly through degree 31 with moment errors below $10^{-40}$. Cauchy's coefficient estimate gives a scaled Taylor tail at most $10^6\,10^{-32}/.9$ since half-width over radius is at most .1. Apply this to both the integral and the rule, adding the moment errors times the absolute coefficient sum bounded by $10^6/.9$. Total length below 1.1 and normalization give error below $10^{-19}$ per entry.

Fixed-point details. Each elementary product, division or square root rounds down by at most $10^{-50}$ at its exact input. Rounded support edges differ by at most this amount. The actual nodes are separated from panel edges by over $10^{-8}$ (the outer node has modulus below .99 and distinct breakpoints in these two lists are more than .0001 apart). Thus the active branches at quadrature nodes are unchanged. The true integral can use the adjacent analytic extensions on the tiny edge slivers at additional normalized cost below $10^{-34}$. Node and scaled width errors are below $10^{-48}$. On active branches all square-root arguments exceed .009, divisors exceed .03 and phase arguments have magnitude at most two. Inactive square roots below threshold contribute zero. In particular the k-squared input error is below $10^{-46}$, the translated argument error below $10^{-41}$ by division and the root derivative, and the shape error below $10^{-36}$ by its factored polynomial. The phase series through order 60 has remainder below $2^{61}/61!$ by real Taylor expansion of the complex exponential. For a fixed phase argument each recurrence rounding costs at most $2\cdot10^{-50}$, with propagation bounded by the exponential series at two. Thus amplitude errors are below $10^{-32}$. The same elementary bounds on the real weight give absolute error below $10^{-42}$. Even summing 10,000 terms of product errors with amplitudes below 330 and dividing by the norm costs below $10^{-17}$. Allow $10^{-16}$ overall for integration.

### Rational prices and alignment

The [witness file](shift-games.json) is ordered by row of the table, each with an eight-by-eight column matrix U followed by the two early games and the common game. For each game store price Y then effects in lexicographic answer order with plus first. Complex pairs are scaled by $10^{14}$. The pilot used NumPy 2.0.2, 24-point Gauss integration on each whole support interval between breakpoints, Cholesky coordinates and the GNY2 barrier schedule. Initial independent rounding broke exact Hermiticity in the crossed second arm. The checker symmetrizes realifications toward zero after bounding discrepancies by two integer units. It adds $10^{-10}I$ to Y and to each effect, then divides the m effects by $1+2m\,10^{-10}$. Verify positive prices $Y-R_s$, positive effects and positive completeness residual by exact fraction-free leading minors. Assign the residual to the first string but omit its reward from the lower bound. The trace of the adjusted price is an upper bound by summing against all effects. No stationarity of the floating solver is required.

Each real and imaginary component of $U^\dagger U$ differs from the integrated target by less than $5\cdot10^{-14}$ before the integration allowance. Hence $\|U^\dagger U-H\|<10^{-12}$ by row sums. Use the positive square roots as aligned column matrices up to output isometries. For positive A and B within $\epsilon$ in norm, $A\le B+\epsilon I$ implies $\sqrt A\le\sqrt{B+\epsilon I}\le\sqrt B+\sqrt\epsilon I$. The first inequality follows by integrating the order-preserving resolvent expression $t^{-1/2}A(A+tI)^{-1}/\pi$ from zero to infinity, which gives the square root by scalar substitution. Reverse the roles to bound the difference in norm. Here the column error is below $10^{-6}$. Both sets of column norms are at most one. Each correct-effect probability and each blank probability therefore changes by at most $2\cdot10^{-6}$. The checker allows $4\cdot10^{-6}$ on both total optima. For an actual lower reader use the polar isometry from the true bright columns to the aligned coordinates of U, compressing the certified effects to the occupied span.

## GNZ3 · CONDITIONAL · A finite gate and two tests

Assume the [GDT7](CROSS-TANGENTS.md) coherent interface, independent uniformly selected inputs, no label or loss side channels, one fixed apparatus per permitted setting and independent calibration within .0001 TV per incident report law. The new signals need their own gate bound. Use $|s|\le25000$ with the missed probability merged into blank. The pole time constant is $\hbar/(2E_0)$ and the gate length $50000\hbar/E_0$. For example at $\hbar/E_0=1$ ps the filter time constant is .5 ps, gate length 50 ns and crossed delay magnitude 2 ps. No sorter bandwidth or reset time follows.

All zero extensions lie in $H^2$ because the shape and first derivative vanish at the support endpoints. Polynomial integration gives $\|f'\|<3.5$, $\|f''\|<170$ and $\|f/k^2\|<2.5$ in du. For the second bound use $1/k\le10$ after differentiating the first derivative in k and dividing by two. For the translated momentum amplitude put $y=k+\sigma b$. Conjugating differentiation in $y^2$ back to the original variable u gives $A\partial_u+r$, with $A=k/y$ and $r=\sigma b/(4ky^2)$. Thus $A'=2r$ and the square has coefficients $A^2,4Ar,Ar'+r^2$. Use $|Ar'|\le |r|(1/(2ky)+1/y^2)$ and the largest bounds at $k=.1,y=.1-b$ for the negative shift, which also dominate the positive one. The pole and its first two derivatives have suprema bounded by 1, .5 and .5. The checker bounds the resulting second derivative norm by 600 for matched and 160000 for crossed. The energy translation preserves both derivative norms. The delay and position phase derivatives of the real exponents are bounded by 2 and their second derivatives by 62.5 on the original support, giving less than 600 after the pole by the product rule.

Plancherel therefore bounds each discarded amplitude norm by $D/25000^2$ with D the relevant second derivative bound. Against a fixed blank answer, subtract that answer's correct indicator times identity from the bright correct effect. This has norm at most one. Telescoping the window on the state costs at most $2D/25000^2$ in success. The common upper bound already allows windowing. With the additional TV allowance the crossed early lower and common upper lie on opposite sides of .631 by more than .007. At 80,000 launches per arm each wrong crossing has probability below $\exp(-7)<.001$ by Hoeffding. For matched inputs the threshold .521916 leaves more than .000055, sufficient with 1.2 billion launches per arm. These counts are conservative sufficient values with calibration extra. A reproducible crossing in the wrong direction tests the assumed source, timing, mode access and isolation. No experimental validation or priority claim is made.
