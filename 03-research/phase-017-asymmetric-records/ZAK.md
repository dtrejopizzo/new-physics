# Spatial realization under common position and kinetic bounds

## Record check

12 December 2026. Read the [design](DESIGN.md), [brief D1–D3](../../01-context/RESEARCH-BRIEF.md), [routes through 016-20](../../05-meta-and-planning/ROUTES-INDEX.md), [Z1](../phase-006-modular-reconstruction/RECONSTRUCTION.md), [JR17](../phase-012-joint-register/TRANSFER.md), [MS1](../phase-016-matched-encodings/SECTORS.md), [AP1](PAIR.md), [AN3](TERNARY.md) and [priority search](bibliography/). Record and context searches covered finite energy, cyclic allocation, modular marginals, angular sectors and positioning. The changed laws and pricing criterion reopen 016-12. The earlier sector construction uses entire great circles. Here the main components have discrete directions even though both recorded labels are continuous.

## AZ1 · PROVED · A finite direction law in a Zak cell

Use $L^2(\mathbb R)$ in vacuum with fixed spin. Momentum is $P=-i\hbar\partial_x$ on $H^1$, position is multiplication on $x\psi\in L^2$. Use the kinetic quadratic form. Put $x=L(j+s)$ for $j\in\mathbb Z,\ 0<s<1$ and fixed length $L>0$. Record the joint spectral measure of the commuting unitaries $\exp(2\pi iX/L)$ and $\exp(-iLP/\hbar)$. In the [Z1](../phase-006-modular-reconstruction/RECONSTRUCTION.md) convention $\phi=LP/\hbar\bmod 2\pi$ and the Zak row Z maps a logical column c to the orbital
$$
 \psi_c(L(j+s))=\frac1{\sqrt L}\int_0^{2\pi} Z(s,\phi)c\, e^{ij\phi}\frac{d\phi}{2\pi}.
$$
The map is isometric if $Z^*Z$ integrates to I against $ds\,d\phi/(2\pi)$. The derivative Gram matrix of $\partial_s Z$ gives kinetic energy in units $\hbar^2/(2m_e L^2)$ provided $Z(1,\phi)=e^{i\phi} Z(0,\phi)$. First and second position moments in units of L use $s+i\partial_\phi$ and its quadratic form. These facts follow by Fourier inversion in each cell, trace matching across cells and Parseval. The rows below have square-integrable piecewise derivatives, the stated trace in s and vanishing traces at angular joins. No second derivative domain is assumed.

Take any centered law on K unit directions $n_l$ with positive weights $w_l$. Choose logical unit spinors $u_l$ by $2u_lu_l^*=I+n_l\cdot\sigma$. These are orbital coefficients. Divide the s coordinate into K equal intervals and an angular band of width $\pi/2$ into K equal pieces. Let $g_i,\chi_j$ be the respective positive first Dirichlet sines extended by zero, of norm one under $ds$ and $d\phi/(2\pi)$ respectively. On each rectangle set
$$
 l=(i+j)\bmod K,\qquad
 Z=\sqrt{2w_l/K}\,g_i\chi_j u_l^*,
$$
using zero-based indices and zero elsewhere. The centre mass of the rectangle is $w_l/K$ and its effect direction is $n_l$. Each row and column of the cyclic array uses every l once. Centering gives the marginal densities $g_i^2 I/K$ in slot i and $\chi_j^2 I/K$ in bin j. Thus the isometry realizes the desired direction law with both marginal effects scalar and identical for all centered laws at fixed K.

The kinetic matrix is $K^2\pi^2 I$ by the common sine frequency. The position mean is obtained from s alone since $\int\chi_j\chi'_j=0$ in every bin. Its second moment is the sum of the marginal second moment of s and $4K^2 I$ from the angular derivative. The real cross term vanishes and the derivative norms agree on all angular bins. The two position matrices thus match across laws of this size and the second is bounded by $(1+4K^2)I$ in dimensionless units.

## AZ2 · PROVED · Matched spatial realization of the two price curves

Use two s slots and four angular bins of width $\pi/8$ within $(0,\pi/2)$. Choose a direction $p_j$ for the first s slot in each angular bin, and $-p_j$ for the second. Take $Z=g_i\chi_j u_{ij}^*/2$ for a spinor representing the specified sign and direction. Every rectangle has centre weight $1/8$. For [P](PAIR.md) take two copies of each antipode in the first slot. For the reflected law use all four directions once. At fixed j the directions cancel across s slots. At fixed s slot the four directions sum to zero. Hence the separate densities are precisely $g_i^2 I/2$ and $\chi_j^2 I/4$ in either encoding. Both isometries have kinetic matrix $4\pi^2 I$, the allowed ceiling, with the same position moments and second moment below $65 L^2 I$ by the AZ1 calculation.

For the prescribed dilution keep with probability $t=0.8q$ and independently replace each kept pair of labels with a draw from its known centre law with probability $1-v$. The two centre laws on physical labels agree here. Record failure separately. This realizes $t(I+v n\cdot\sigma)d\nu$ lifted to the original labels. Conditional labels given the direction are independent of the logical input. Grouping by direction and restoring labels from the conditional distribution preserve simulation cost in both directions. BR2 realizes these logical laws from temporal inputs using the kernels in AP2–AP3. That comparison does not implement a spatial converter. The actual line orbitals need infinitely many cells in general.

## AZ3 · PROVED · Uniform resource ceilings beyond every fixed binary list

Using AZ1 alone for arbitrary K would violate the energy ceiling. Use instead a common component that leaves a strictly positive energy margin.

**Low-energy component.** Inside $|\delta|<\pi/4$, $\delta=\phi-\pi$, use four equal angular bins and their normalized sines $\chi_j$. In each half assign one bin phase $\beta_j=0$ and one $\pi$, using identical assignments at opposite $\delta$. Write
$$
 Z_{\rm low}=\sqrt{2/4}\,\chi_j e^{i\delta s}
 (\cos(\pi s+\beta_j/2),\sin(\pi s+\beta_j/2)).
$$
The seam holds since $-e^{i\delta}=e^{i\phi}$. For fixed $\phi$ the direction rotates once around the x,z circle. For fixed s the two phases cancel the direction after angular integration. The marginals are scalar and the direction law $\lambda_0$ is centered. In the kinetic matrix the derivative of the real row contributes $\pi^2 I$ and the gauge term at most $(\pi/4)^2 I$. Cross terms odd in $\delta$ cancel between reflected bins. This is also the computation of MS1 with constant envelope. The position gauge cancels under $s+i\partial_\phi$, giving mean zero and second moment $64 L^2 I$ by integration of the angular derivatives.

**Combine the components.** Take the finite laws $\lambda_\pm$ of [AN3](TERNARY.md) on their common support of size K. A common centered spanning frame may first be mixed into both to ensure informational completeness. Use the following disjoint bands.

| Component | Angular region | Centre weight |
|---|---|---:|
| P of AZ2 | $(0,\pi/2)$ | $1-\rho-\xi$ |
| Low-energy component | $(3\pi/4,5\pi/4)$ | $\rho$ |
| AZ1 with $\lambda_\pm$ | $(3\pi/2,2\pi)$ | $\xi$ |

Sum the three rows multiplied by the square roots of the weights. This is a single two-column isometry for each sign. Because supports and first derivatives are disjoint almost everywhere, the effects and quadratic forms add with these weights. Choose $0<2\rho<\min(1,\epsilon_0)$ from AN1 and $0<\xi\le\rho/K^2$. The common kinetic matrix in dimensionless units is bounded by
$$
 \pi^2[4(1-\rho-\xi)+17\rho/16+\xi K^2]I\prec4\pi^2I.
$$
The common second position moment in units of $L^2$ is bounded by $[65(1-\rho-\xi)+64\rho+\xi(1+4K^2)]I\preceq69I$. Both first moments, kinetic matrices and separate modular POVMs match exactly. The direction laws have the form (3) of AN1 with $\epsilon=\rho+\xi$. Every common part cancels in the difference of expected tests, while the two off prices differ by
$$
 -\frac{\delta_A t\xi}{u}\left(\int R\,d\lambda_+-\int R\,d\lambda_-\right)\ne0 .
$$
Thus the number of arbitrary fixed binary tests does not affect the two resource ceilings. It can require narrower bins, an increasingly small probability mass and finer preparation control. No uniform gap, compact spatial truncation or bandwidth bound is asserted. The example does not match the complete canonical marginals or provide sharp joint canonical values.

The matched spatial examples in AZ3 have a **continuous circle component**. Their difference has finite support in direction space. In the AZ1 band the two center laws on joint physical labels may differ, even though each separate modular marginal agrees. Dilution and conditional label sampling use the center law of each respective encoding. The frontier comparison fixes the electronics and allows the decoder to depend on the requested encoding.

## AZ4 · PROVED · Why the continuous component matters at this ceiling

Post-inspection check. Suppose instead that the entire undiluted law of a two-column Zak isometry has finite direction support, that its angular marginal is scalar and that its kinetic matrix is at most $4\pi^2I$ in these units. Then the direction law must be antipodally symmetric.

Indeed for almost every active $\phi$ the row is continuous in s by the one-dimensional Sobolev property. Its direction is constant on every connected nonzero interval, since its continuous projector there takes values in a finite set almost everywhere. At the seam extend by the constant phase twist. There must be a zero, since a single nonzero direction could not have a scalar angular marginal. Cut at a zero. Write $\ell_j$ for lengths of the nonzero intervals and $a_j$ for their fractions of total squared row norm along that fiber. Then $\sum\ell_j\le1$, $\sum a_j=1$ and $\sum a_j n_j=0$. The triangle inequality gives $a_j\le1/2$ for each j. Applying the first Dirichlet inequality to both components and convexity to the lengths gives
$$
 \frac{\int\|\partial_s Z\|^2ds}{\int\|Z\|^2ds}
 \ \ge\ \pi^2\sum_j a_j/\ell_j^2
 \ \ge\ \pi^2/(\sum_j a_j\ell_j)^2
 \ \ge\ 4\pi^2 .
$$
The integrated trace ceiling forces equality almost everywhere on active fibers. Equality in the last bound requires total length one and each positive interval to have weight one half. Strict convexity forces both lengths to be one half, and centering forces opposite directions. Equality in the first step requires first sines on those intervals. Integration over angle preserves the antipodal symmetry. By [MT1](../phase-016-matched-encodings/SIGNATURE.md) two such laws matched on all equiprobable tests coincide. AZ3 avoids this obstruction while retaining the ceiling. This argument would not apply to a general noisy marginal imposed only after further state-dependent processing.
