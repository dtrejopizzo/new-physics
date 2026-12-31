# CLOSED · A bounded multiplication potential suffices for the audit

## Record check

[577-2](../phase-577-finite-aperture-drive/FINAL-MEMO.md) reopens for population soundness and benchmark power only. [Search limits](bibliography/README.md). Radius, guard and derivative order chosen after design. No priority claim.

## SES1 · PROVED · Spectral transfer through the entire pulse

On the signed line start in rail zero and evolve for τ=10⁶ with

    H = p²/64 + Ω m(x) Y,     Ω=π/(2τ).

Here Y is Pauli Y on two rails, and m is the [EAP1](../phase-576-entrance-aperture/FINAL-MEMO.md) box taper with A=5·10¹⁴. The bounded Hermitian perturbation leaves the self-adjoint H² domain unchanged. This is a matrix multiplication potential, with no momentum coupling beyond free propagation. Rail zero at the end is an alarm. Let S be the transfer from rail zero to rail one. Its norm is at most one.

Translate the potential by z. The translated transfer S(z)=exp(izp) S exp(−izp) has norm derivatives through order 19 since the twenty-box taper has bounded uniformly continuous derivatives through order 19. Indeed differentiating j distinct boxes yields ‖m^(j)‖∞≤(40/A)^j. In the free interaction picture each term of order l in the Dyson expansion has l potential factors, with ordered volume τ^l/l!. Distributing n derivatives among them costs at most l^n (40/A)^n by the multinomial formula. The resulting norm majorant converges, so differentiation of the strong integrals is justified by uniform bounds on the translated Taylor remainders. Since l^n≤n! exp(l),

    ‖S^(n)(0)‖ ≤ (40/A)^n n! exp(eπ/2) ≤ (40/A)^n n! 3⁵

for n=19. This estimates all orders of scattering in the pulse.

For momentum sets I,J separated in order by b>0, compress the derivative between their spectral projections. On bounded truncations it equals i^n times the nth power of the map X↦p_I X−X p_J applied to the compressed S. If I lies above J, the inverse of this map is the integral from zero to infinity of exp(−tp_I) X exp(tp_J) dt, as differentiation verifies. Its norm is ≤1/b since the product of exponential norms is ≤exp(−tb). Reverse the sign for opposite ordering. Pass to arbitrary sets by strong convergence of truncations. Thus the compressed transfer has norm ≤b^(−n)‖S^(n)(0)‖.

Use P for the same enlarged first-label cells as EAP1 and P' for their erosion by b=7·10⁻¹² in momentum. Split the complement into a left and right part for each of 256 output cells. Triangle inequality gives

    ‖P' S (1−P)‖ ≤ ℓ = 512·3⁵·19! (40/(Ab))¹⁹.

The [check](checks/scalar.py) verifies the SCB guard with 1.1b energy erosion. No assumption on the incident upper momentum, spatial location or spectral coherence entered this estimate.

## SES2 · PROVED · A localized source for subsequent propagation

The transmitted wave h=Sg need not have compact support. For any normalized input g let ψ₀(t) be its instantaneous rail-zero component. The free rail-one equation with source gives exactly

    h = Ω ∫₀^τ exp(−i(τ−t)p²/64) m ψ₀(t) dt

using the sign convention Y₁₀=i. Each source is supported within 2A and has norm ≤1. In EAP2 commute the low cutoff χ through this extra free flight and include the flight in the ideal prefix. Keep K=50000, R=2·10¹⁶, r=64/(7·10¹⁵). The prefix time budget becomes 2·10¹²+τ and 2Ar<10. Applying the EAP2 derivative argument to each source and integrating gives

    ‖(W−U)χ h‖ ≤ η = (π/2)232π · 2·3⁷⁴·64!/(Rr)⁶⁴,

where W,U are the localized and extended query circuits. This bound relies on absence of initial population in the success rail. The charge mask commutator remains c_s=232π·10·64/(RK).

## SES3 · CONDITIONAL · Decision and resource accounting

For outside mass e, SES1 gives ‖P'h‖≤√(1−e)+ℓ. Applying EAP3 to the actual h with SES2 in place of compact support gives acceptance ≤1−0.988e+2ℓ+4c_s+2η. The [receipt](experiments/scalar.txt) bounds this additional term below one trillionth. The rejected branch contributes no acceptance. This is the only population comparison needed for unknown input states.

For the clean input use the EAP3 rms position bound 2.3·10⁸ at launch and the FAD2 timing convention. Compare instead to a uniform ΩY rotation alongside free flight. Its spatial rms throughout the pulse is at most 2.3·10⁸+2τ. Duhamel with that ideal prefix bounds the full output vector difference by c=(π/2)(2.3·10⁸+2τ)/A. Thus the rejected amplitude is ≤c and the transmitted amplitude differs from the freely advanced clean packet g_f by ≤c. Since χg_f=g_f, the high part of h has norm ≤c. Comparing W h with U g_f costs at most 2c+η by splitting at χ. This is below 2·10⁻⁶. Include the extra known flight in timing as in FAD2. The resulting clean alarm ceiling (0.000372+0.00005+0.000002)²+c²+0.00000031 is below 5·10⁻⁷. The same HMA2 guarantees follow under the inherited detector, monitoring, analytic prefix and source assumptions.

The entrance now requires a spatial half-support of 10¹⁵, five times FAD1's, with peak coupling π/(2·10⁶) in graph units. The charge plateau stays at 2·10¹⁶. This replaces only the entrance drive. It does not remove the separate rail dispersion switch or other extended controls. FAD3 still rules out uniform reproduction of the ideal aperture by this gate. Here fast missed electrons count as alarms, not as successful tests.

## OPEN

The conversion still assumes a spatially global difference of kinetic coefficients. Test whether finite regions of switched dispersion can preserve the same one-sided guarantee without unpriced interface scattering.
