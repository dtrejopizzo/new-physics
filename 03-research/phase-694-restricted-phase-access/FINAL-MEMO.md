# CLOSED · Restricted phase monitors and a continuous decision–estimation gap

## Record check

[693-1](../phase-693-local-phase-feedback/FINAL-MEMO.md) explicitly permits restricted access. [Search](bibliography/README.md). The unknown-angle criterion was added during analysis. This is a deductive record with no numerical inputs. No novelty claim.

## RPA1 · PROVED · Uniform access and the restricted transition norm

Let N be any unital von Neumann algebra of accessible outgoing apparatus observables on H. All operators below are bounded. Use the two controlled unitaries of LPF1 and write V=U_0 U_1* in outgoing coordinates. The reference state σ is the program transported by U_1 and ranges over all normal states of B(H). On a finite monitor POVM (E_j) in N put

    f(E)=σ(EV),    a(E)=[σ(E)+σ(V* E V)]/2.

For a balanced single-electron two-rail input with relative phase θ in radians the post-monitor logical block is one half of the matrix with diagonal σ(V* E V), σ(E), upper entry exp(iθ) f(E) and conjugate lower entry. This follows by multiplying the controlled branches and tracing, using only the effect. Positivity gives |f(E)|≤a(E). The monitor distribution a is phase independent.

For known σ the supremal corrected real coherence is

    r(σ)=sup_E sum_j |f(E_j)| = ||f restricted to N||.

Here and below the supremum ranges over all finite outcome counts unless stated. Indeed phase alignment achieves the sum. Every phase-weighted effect sum B is a contraction by compressing diagonal phases with the isometry ξ ↦ (sqrt(E_j)ξ)_j. Conversely every contraction B in N is the upper left block of the unitary in M₂(N) with rows

    [B, sqrt(I−BB*)], [sqrt(I−B*B), −B*].

Direct multiplication uses B g(B*B)=g(BB*) B, first for polynomials and then uniform approximation. Compress its spectral measure to the first coordinate. Step phases on k equal arcs approximate B in norm with error at most π/k. This proves the norm identity and uses only effects in N. A uniformly shifted grid as in LPF1 implements exactly sinc(π/k) B in expectation by integration on each spectral point.

The best uniform real coherence with a common instrument independent of σ is

    R = max_{B in N, ||B||≤1} inf spectrum Re(BV) = inf_σ r(σ).

The operational value is a supremum since the compression may require a limit. For the equality let t be the right side. For any finite list of normal states the image of the contraction ball under B ↦ (Re σ_i(BV)) is compact convex by ultraweak compactness and normality. If it misses the orthant with all coordinates ≥t, strict separation gives nonnegative weights (the orthant is upward unbounded), normalized to sum one, with weighted maximum below t. Their mixture contradicts the definition of t. Compactness now intersects all closed constraints. Vector states detect the bottom of the spectrum. The reverse bound follows by testing each state. No trace, gap, conditional expectation or finite factor approximation is required.

Consequently R=1 exactly when V belongs to N. In fact an optimizer satisfies ||(BV−I)ξ||²≤2(1−R)||ξ||², so R=1 forces B=V*. Conversely use V*. More quantitatively, for d the operator norm distance of V* to the contraction ball of N,

    1−d ≤ R ≤ 1−d²/2.

The lower bound follows by testing approximants. At fixed k the uniform value lies between sinc(π/k) R and R with free independent seeds. Membership alone need not give finite exact recovery.

## RPA2 · PROVED · What a retained monitor record buys

Fix a calibrated σ, allow the monitor first and any conditional logical POVM next, without coherent joint readout. This is one accessible algebra, not the separated-station optimization. Ignore zero weights. Set c_j=|f(E_j)|/a(E_j). For antipodal phases with equal priors the optimal success is (1+r)/2: the block difference has eigenvalues ±|f(E_j)| and the positive eigenspace maximizes the effect pairing. The result also follows by summing weighted conditional biases.

Let J be the supremum of local classical Fisher information at a known operating angle, and G the supremum of worst-angle Fisher information for a single design independent of θ with its random seed retained. Units are inverse radians squared per carrier. Then

    J = sup_E sum a_j c_j²,                 r² ≤ J ≤ r,
    G = sup_E sum a_j g(c_j),              g(r) ≤ G ≤ r,
    g(c)=1−sqrt(1−c²).

For J the normalized qubit Bloch vector has rotating transverse length c and fixed longitudinal component z. Its derivative is perpendicular with length c. The Pauli operator L along the derivative (including its length) satisfies ρ′=(ρL+Lρ)/2 by Pauli multiplication. For any effect F, squared probability derivative is at most tr(Fρ) tr(F LρL) by Hilbert–Schmidt Cauchy–Schwarz. Sum to obtain tr(ρ L²)=c². Measuring L attains this for c>0, and c=0 is constant. The positive-probability score convention ignores null outcomes. Monitor weights have zero derivative.

For G, write each logical effect as w(I+n·Pauli) with |n|≤1, sum w=1 and sum w n=0. Integrals replace sums for general POVMs using half-trace as dominating measure. Its probability is w(A+B cos(θ−α)), with A=1+z n_z and B=c |n_transverse|. The angular average of its Fisher contribution is

    w [A−sqrt(A²−B²)].

Indeed divide B² sin² by A+B cos to get A−B cos−(A²−B²)/(A+B cos). The reciprocal averages to 1/sqrt(A²−B²) for A>|B| by t=tan(θ/2) and the integral of 1/(1+t²). Equality cases follow by cancellation away from isolated zeros or zero contribution when A=0. Nonnegativity permits interchanging integrals.

For c<1 the square root is at least sqrt(1−c²)+z n_z/sqrt(1−c²). If the right side is positive, square both sides using |n_transverse|²≤1−n_z². The excess is at least c²(1−c²−z²)n_z²/(1−c²)≥0. Otherwise it is automatic. Summation yields average information ≤g(c), hence the worst angle cannot exceed it. For c=1 use J≤1. A uniformly random equatorial projective axis recorded with the outcome gives exactly g(c) at every angle by the same integral. This uses continuous randomness. The two bounds now follow by convexity of square and g, their upper chord c, and monitor sequences approaching r. These are Fisher statements, not finite-sample risk or nuisance guarantees.

## RPA3 · PROVED · Sharpness on a continuous aperture

Take H=L²(0,T) tensor C² with T positive, accessible multiplication on the interval tensored with identity on the hidden bit. Use a normalized constant envelope and equal hidden populations. Let V act by opposite hidden phases ±α(t). Then a is uniform integration and f integrates the monitor function against cos α. For any prescribed r in [0,1] compare

* constant α=arccos r,
* α=0 on the first fraction r of the interval and π/2 elsewhere.

Both have the same restricted norm r and identical unmonitored logical state at every θ. In the first every nonzero monitor outcome gives c=r, attaining both lower bounds. In the second the two interval cells give c=1 or 0 with weights r and 1−r, attaining both upper bounds. Thus even complete knowledge of the optimal antipodal success leaves a sharp continuous-information ambiguity. If the monitor label is erased after optimal phase alignment the remaining transverse length is at most r, forcing the lower-end values in the supremum. The upper-end gain requires retaining the label.

These examples persist after adjoining any represented type III factor to the accessible algebra with an independent normal ancillary state. Slicing any effect by this state yields an original effect with identical block entries, and tensoring original effects by identity realizes the converse. The constant envelope models an aperture coordinate only. No positive-energy preparation, interacting Fermi background or electronic implementation is inferred.

## RPA4 · PROVED · Exact worst record cost at prescribed uniform access

For any R₀ in [0,1] and k≥1 the least uniform k-outcome value among models with R=R₀ is exactly R₀ sinc(π/k), with seeds as in RPA1. For the matching example use multiplication on the circle with normalized angular measure and a hidden bit as above. Let V multiply by exp(i(t±α)) with cos α=R₀. The accessible correction exp(−it) gives real part R₀ for every state. Uniform t with balanced hidden populations bounds even the unrestricted value by R₀ through the integral triangle inequality. For that same state each k-outcome correction is a stochastic encoder of t. Its real score is bounded by R₀ times the integral of the maximum cosine over its k angles, at most R₀ sinc(π/k) by the cyclic gap proof in [LPF1](../phase-693-local-phase-feedback/FINAL-MEMO.md). This holds for every seed. RPA1 gives the reverse bound. Tensor amplification as above preserves the upper witness and the uniform lower control. This is a class envelope, not equality for every register.

## OPEN

These results connect restricted access, finite classical records, decisions and continuous estimation for a controlled phase. Test simultaneous estimation of an unknown envelope and phase with nuisance calibration and a physical positive-energy aperture. The single-algebra theorem does not settle the locality, preparation, recovery or interacting-source gates.
