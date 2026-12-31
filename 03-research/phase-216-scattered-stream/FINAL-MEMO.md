# CLOSED · Local scattering before adaptive capture

## Record check

[215-1](../phase-215-smooth-stream/FINAL-MEMO.md) reopens with interacting output. Unlike [stored interactions](../phase-103-stored-interaction/FINAL-MEMO.md), the scattering here acts on continuum stream modes before capture. [Co-occupation precedent](bibliography/). Priority OPEN.

## SCS1 · PROVED · A local interaction price

Use SSC2 with a fixed even unitary U on the incident stream, factored over the two sides of the cut. This allows buffering within each side. It does not assume that a time-nonlocal gate can operate with zero latency. In dimensionless evolution parameter s in [0,1] generate U by a self-adjoint sum H(s) of even Majorana words of degree 2 or 4 with coefficients λ_w(s) and normalized complex wave functions f_wj(s,t) supported on the word's side. Include physical duration divided by ℏ in the coefficients. Assume strong measurability of the waves in L² and integrable sum of absolute coefficients, allowing countably many terms. Self-adjointness can be imposed by including adjoints. Define

    A = ess sup_t ∫ ds Σ_w |λ_w| Σ_j |f_wj(s,t)|
    Q = ess sup_(t,u) ∫ ds Σ_w |λ_w| Σ_(j≠k) |f_wj(s,t) f_wk(s,u)|
    Λ = (√Γ + 2A)² + 2Q.

Assume both prices finite. Λ has units of inverse time. For every finite adaptive tree of [215](../phase-215-smooth-stream/FINAL-MEMO.md), comparing two quasifree inputs BEFORE the same scattering, the post-scattering record TV is at most

    4 Λ ∫∫ |K'−K|(t,u) dt du

for integrable kernel differences (absolute value pointwise). Hence a sharp or thermal input followed by this scattering admits cut dimension

    d exp(O(1 + log(1+Λ min(R,β)) + log(1/ε)))

at error ε in (0,1). The bound is uniform in local depth and width. It does not require the scattered stream to be Gaussian.

**Proof.** First work in a finite stream span with bounded wave functions. For the graded Majorana derivatives of SSC1 and test waves f,g, the integrated norms of ∂f H and ∂g∂f H are bounded respectively by A‖f‖₁ and Q‖f‖₁‖g‖₁, using the ordered deletions of one or two letters and unit norms of all other letters. The evolution exists by the absolutely norm-convergent time-ordered series, bounded termwise after integration by the exponential series in the integral of the coefficient sum. Differentiating the integral equation gives a single insertion of −i∂f H between unitary propagators. A second derivative inserts either −i∂g∂f H once or two single derivatives in either order with graded signs. The two time triangles together cost at most the product of single integrals. Thus U and its adjoint have derivative bounds A and Q+A² in the same L¹ units. These are exact inequalities at all interaction strengths.

For any record effect E the derivative constants of SSC1 are √Γ and Γ (split arbitrary test functions into cells and sum their L¹ norms). For U* E U the two same-factor scattering terms cost 2(Q+A²), the detector term Γ, and the distinct-factor terms 2A²+4A√Γ. Their sum is Λ. Apply the grid and Wick differentiation argument of SSC1 on the incident algebra, now including the scattering modes in the finite span. Apply the smooth covariance replacement of SSC2 with Λ in place of Γ. The gapped purification need only reproduce the enlarged input span. The scattering is then local to each side so it adds no cross-cut index.

For general waves, project all letters onto piecewise constants on refining time partitions split at zero. Use the projected letters without renormalizing. Norms are ≤1. The majorants defining A and Q are bounded by their bin averages and rectangular averages respectively, including for coincident bins. The projected generators converge in integrated operator norm by telescoping words, L² convergence of the projections and dominated convergence against the coefficient sum. The projected propagators converge in norm by Duhamel. Thus the TV comparison passes to the limit. For simulation first approximate U sufficiently well to spend ε/2 in TV (unitary norm error bounds half trace distance by purification, or use the effect norm estimate 2‖ΔU‖). Simulate that finite projection at ε/2. Constants stay absolute.

For disjoint blocks of length τ with waves bounded by M/√τ and absolute integrated coefficient sum at most J per block, A≤4JM/√τ and Q≤12JM²/τ by disjointness. The number of blocks does not enter. Diverging ultraviolet prices or a gate bridging the cut fall outside this conclusion.

## SCS2 · PROVED · Wick failure within the bound

In one block strictly on one side take real normalized smooth nonnegative bumps f1,f2 on separated ordered subintervals. In the chiral sea each real normalized mode has occupation 1/2 by particle-hole symmetry of the Fermi multiplier. Their coherence z=〈a1† a2〉 is nonzero by the constant imaginary sign of the separated kernel k from [214](../phase-214-adaptive-memory/FINAL-MEMO.md). Choose f3 as a normalized real combination of three disjoint smooth bumps in the remaining open interval. Both coherences to the first pair can be set to zero: they are purely imaginary, hence give only two real linear constraints. The initial three-mode restriction factors between the pair and mode 3 by Wick expansion.

Apply U=exp(−iφ n1 n3), with n_j=a_j†a_j. This is a bounded density interaction, since each number is a constant plus a bilinear in two Majoranas (omit the scalar generator). It conserves number. Conditional on n3=0,1 the pair coherence is respectively z and exp(iφ)z by conjugation, with equal weights. Cross coherences to 3 stay zero. Thus

    〈a1† a2 n3〉out − 〈a1† a2〉out 〈n3〉out = (exp(iφ)−1) z / 4.

This is a nonzero connected four-field cumulant for φ outside 2πℤ, since all other Wick pairings vanish. At π the unconditional coherence vanishes. For b=(a1+exp(iα)a2)/√2 the commuting count covariance of b and 3 equals the real part of exp(iα) times the displayed cumulant. Choosing α gives magnitude |z|/2 at π. Independent vacuum losses of efficiencies η_b,η_3 multiply it by η_b η_3 by expanding the two output number operators. These are ideal mode predictions, without a finite-control implementation claim.

## SCS3 · NO-GO · Classical attribution

For all pair operations read jointly with n3, draw a fair bit and prepare the corresponding phase-rotated pair conditional on it. The initial block diagonal state and controlled rotation give exactly this mixture, even as a three-mode density matrix. For the two counts alone draw the second bit with its conditional Bernoulli parameter. Hence this Wick violation cannot certify contextuality or exclude classical conditional phase noise. It distinguishes the scattered three-mode state from gauge-invariant quasifree states given its full covariance.

## Next dependency · OPEN

Can a continuum interaction without a bounded local smearing price still satisfy a cut converse? In particular test a causal impurity that transmits its own quantum memory and interacts nonlinearly between infinitesimal exchanges. Neither a general Luttinger-liquid theorem nor a universal information ceiling follows here.
