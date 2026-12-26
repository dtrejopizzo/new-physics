# Phase 001 final memo

2026-12-12 · CLOSED · Positive classification, negative answer to carrier-only suppression.

## Record check

The [register](../../05-meta-and-planning/ROUTES-INDEX.md) contains 001-1, 001-2 and 001-3. These cover the carrier test, variable-order classification and independent finite checks. See the [dated search](bibliography/SEARCH-2026-12-12.md) and [original design](DESIGN.md). No criteria were relaxed.

## Answer and scope

**PROVED H2.** In the ideal zero-temperature single-channel model with the energy edge at zero, restrict a normalized detector mode to $(0,T)$ and extend by zero. The mode uses W consecutive positive labels beginning at N and p vanishing endpoint derivatives counting the value first. Along arbitrary integer sequences $N\to\infty$, $0\le p<W$, the supremum of its filled-half-line weight tends to zero exactly for $W/[N(p+1)^2]\to0$. [Uniform proof](UNIFORM-THRESHOLD.md) gives both directions and the physical energy scaling. It covers fixed p, growing p, and $p=W-1$.

**NO-GO H0.** For even $W=N$ and $p=1$, reversing signs halfway through a flat band gives weight at least $1/(2592\pi^2)$. **PROVED R5.** Alternating signs give at most $1/(12\pi^2 N^2)$ with the same rotor populations. Both have bounded second energy moment at fixed $N/T$. See [the counterexample](COHERENT-BANDS.md). A unilateral sign rule loses this distinction. The choice of a periodic basis is still available.

**NUMERICAL N1.** [Exact finite identities and two quadratures](experiments/) passed the prespecified checks. No finite test is used for the limit.

## What is invariant here

**CITED K10.** Use the angles *from* one subspace to another in [Definition 2.4](../../00-references/observables/). This geometric reading of R2–R3 was added after the calculation. The register, project and context search for principal angles and cross-projections found the initial literature screen, with no earlier gate result.

**PROVED R10, equivalent form of H2.** Let $G$ be the finite-dimensional subspace of zero-extended modes satisfying the band and trace conditions, $\Pi_G$ its orthogonal projection and $F=\operatorname{ran}P_F$. By R2 and the finite-dimensional Rayleigh principle,
$$
 D=\sup_{u\in G,\ \|u\|=1}\|P_Fu\|^2
   =\|P_F\Pi_G\|^2
   =\lambda_{\max}((\Pi_GP_F)|_G)
   =\cos^2\theta_{\min}(G\to F).
$$
Indeed $\Pi_G$ maps the unit ball onto the unit ball of $G$, and the compressed form is positive. Expanding in its orthonormal eigenbasis gives a convex combination of eigenvalues, maximal exactly on the unit sphere of the top eigenspace. H2 therefore characterizes convergence of this angle to $\pi/2$. Common unitary transport of both spaces conjugates the projections and preserves D. Changing only the actual gate subspace need not do so. For the two individual lines spanned by the R5 gates, the population lists agree while these angles differ for even $N\ge16$.

This invariant describes a mode and an occupied subspace. It does not relate all preparation and measurement inequalities. Its dependence on both spaces is a test for any proposed reduction that keeps only population data.

## Closure audit and next dependency

The threshold meets the positive criterion in the [phase record](README.md). The [optical precedent](../../00-references/finite-aperture/) rules out novelty of the continuous/discrete expansion alone. The remaining derivations have no priority clearance. No calibrated detector data or experimental discrimination are available.

The weight depends on the gate and on the reference sea. Its Fourier calculation is independent of particle statistics. It does not show an improved uncertainty relation. The first pending [dependency E2b](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md#order-of-work) is to decide whether an above-edge electron can separate the same gates *after* subtracting their own backgrounds. The program stays OPEN.
