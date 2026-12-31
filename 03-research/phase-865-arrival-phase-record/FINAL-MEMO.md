# CLOSED · Arrival tags, energy sidebands and accessible phase

## Record check

[864](../phase-864-finite-exposure-transport/FINAL-MEMO.md) FETR4 discards an arrival variable. [527](../phase-527-timestamp-slew/FINAL-MEMO.md) TSC1 addresses mixer slew with a different signal class. Here change the readout algebra on one explicit outgoing continuum state. [Search limits](bibliography/), [threshold check](checks/labels.py), [receipt](experiments/labels.txt). The coherent tag comparison and threshold were added after design. No priority claim.

## ARPR1 · PROVED · Positive-band model and its local dilation limit

Use one electron with D≥2 orthogonal rails j=0,...,D−1 and energy Hilbert space L²(0,∞). Energy multiplies by E on the maximal domain Eψ in L². Work with a normalized incoming packet f supported in I=[E₀,E₀+W] with E₀>0 and 0<W<ℏΩ. The unknown phase θ multiplies rail j by exp(i j θ). Encode arbitrary normalized rail amplitudes c_j independently of f. A driven rail-dependent converter produces

    Ψθ = sum_j c_j exp(i j θ) |j> ⊗ f_j,     f_j(E)=f(E−jℏΩ),

using zero extension. All sidebands are positive and orthogonal. A unitary on the half-line swaps I with I+jℏΩ by opposite translations, fixing the complement, separately on each j>0. For j=0 use identity. This self-adjoint involution U has bounded interaction-picture generator πℏ(I−U)/(2T) for duration T>0. It transfers mean energy ℏΩ sum j|c_j|² on this input. It is not a passive energy-conserving scatterer.

There is a spatially local realization on an auxiliary full-line chiral dispersion. Take free generator −iℏv∂x on H¹(R), v>0, and bounded real multiplication potential per rail

    V_j(x,t)=ℏ v j χ(x)[Ω(t−x/v)−θ],

with smooth nonnegative compactly supported χ of integral one. At each finite time the bounded perturbation preserves self-adjointness on H¹. Along x=v(t−u), the transport equation accumulates exp(−i∫V_j dt/ℏ)=exp(i j θ−i j Ωu) after passage. The explicit translation and phase propagator is unitary, differentiates on H¹ and gives the scattering limit by dominated convergence in retarded time u. Thus the action agrees on the incident band. This dilation uses an unbounded temporal ramp, a two-sided free spectrum and no Fermi sea. It does not establish a spatially local half-line Hamiltonian. Indeed pure upward translation on the entire half-line misses the bottom interval and is not unitary there. The band swap above avoids that obstruction by changing the other inputs.

## ARPR2 · PROVED · Exact law for a classical timestamp

Measure time on the energy factor by zero extension, unitary Fourier transform with kernel exp(−iEu/ℏ)/sqrt(2πℏ) and the real-line time PVM, compressed back to positive energies. This normalized POVM needs no self-adjoint time operator. Its outcome density is |f̂(u)|² independent of θ. Conditional rail amplitudes acquire exp(−i j Ωu) by translation. This is a joint measurement with a subsequent rail POVM, not destructive counting followed by a second measurement of the same electron. The phase X=Ωu modulo 2π is exactly uniform since every nonconstant integer Fourier coefficient is an overlap of f with a disjoint translate. Trigonometric polynomials determine the circle law. The packet need not have compact temporal support.

Permit any θ-independent classical processing H of u before choosing the rail POVM, with no other timing side channel. Set m(H)=E[exp(iX)|H] and C=cos(π/(D+1)). The optimum worst-case squared complex error for exp(iθ), allowing disk reports, is

    R(H) = 1 − C² E|m(H)|².

For uniform θ the apparent angle φ=θ−X is uniform independent of (X,H). Given H every rail outcome depends on φ alone. Hence its posterior first moment for θ factors into m(H) and the posterior moment for φ, whose modulus is at most C by [859](../phase-859-shared-phase-budget/FINAL-MEMO.md) SPB1. This bounds Bayes and therefore minimax performance. Conversely normalized sine amplitudes and the Fourier readout of SPB2 give a phasor with conditional mean C exp(iφ). Multiply that phasor by C m(H). Expanding loss at each fixed θ yields exactly R(H), proving attainment. This also covers mixed rail preparations by revealing a pure decomposition for the converse.

Erasure gives risk one. Exact time or just exact wrapped phase gives 1−C². For a refinement H' containing H the exact gain is C² E|m(H')−m(H)|² by conditional orthogonality. Thus the relevant retained statistic is a conditional harmonic, not timestamp variance.

## ARPR3 · PROVED · Optimal K-symbol timing

For K≥1 labels the minimum risk is

    1 − C² sinc²(π/K),     sinc(x)=sin(x)/x.

Indeed each label h of mass p has assignment function between zero and one on the uniform circle, after averaging any extra randomization at fixed X. Project its integral of exp(iX) onto the integral's direction. Filling the centered arc of length 2πp maximizes it because the cosine inside exceeds that outside, giving magnitude at most sin(πp)/π. Therefore E|m|² is at most the sum of g(πp)/π over labels, g(x)=sin²(x)/x with g(0)=0.

For K≥2 the tangent to g at y=π/K dominates g on [0,π]. In detail x³g''(x)/2 equals x²cos(2x)−x sin(2x)+sin²x. Its derivative is −2x²sin(2x), so g is strictly concave up to a single inflection after π/2 and then convex. The tangent dominates up to the inflection. At π the tangent value is nonnegative since g(y)+(π−y)g'(y) decreases through y=π/2 where it vanishes. Convexity then covers the remaining interval. Summing tangents proves the bound. Equal consecutive arcs attain it. Equality requires equal masses by strictness up to the inflection (the additional tangent contact at π for K=2 cannot pair with equality at zero), and arc assignments up to null sets. For K=1 the first moment vanishes directly.

For D=6144, 289 labels give scaled risk above 3.965045 and 290 below 3.937928. Monotonicity by nesting shows 290 is the minimum for the isolated target 100000 R<3.94. The check uses Machin's identity as in [861](../phase-861-local-phase-feedback/FINAL-MEMO.md), alternating arctangent and cosine/sinc remainders, and monotonicity on these small positive arguments. Nine fixed-length bits suffice. The equal cells repeat every 2π/Ω and have width 2π/(290Ω). This is an ideal periodic time assignment, not a jitter specification. D here counts rails, not the 64-port link of 863. No full disk comparison follows from the isolated target.

## ARPR4 · PROVED · Coherent access changes the label requirement

Replace the time POVM by an arbitrary measurement of the energy factor first, with K outcomes passed to the rail decoder. On the same sine input, exact recovery of the ideal risk 1−C² is possible iff K≥D. This concerns exact recovery, not a threshold slightly above it.

For sufficiency measure the D-point Fourier basis of the orthogonal packets f_j and undo the known linear phase on the rails. For necessity let E_h be each tag effect compressed to their span. The conditional rail density is proportional to diag(c) E_h^T diag(c)* at θ=0, with the phase orbit thereafter. Label probabilities are independent of θ. Attaining the uniform-prior bound forces every positive-probability conditional density to have rank one. Otherwise reveal a pure decomposition including a vector in its support with zero first component (a small positive multiple of its projector can be subtracted by the least positive eigenvalue on the support). That component has at most D−1 consecutive remaining charges and strictly smaller posterior harmonic bound. Even with the extra label the ideal risk is impossible. Since all sine amplitudes are nonzero, each nonzero E_h must then have rank one and summing to identity requires at least D. The distinction is between a partition of arrival time and a coherent sideband measurement. The latter requires mode-selective apparatus.

## OPEN

The ideal time POVM integrates over the entire line. Bound missing arrivals and phase error jointly for finite gate duration, jitter, and limited drive amplitude. Resolve whether an energy-positive local device with occupied background can approach the predicted gain. Priority and all gates remain open.
