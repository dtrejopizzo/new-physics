# CLOSED · Serial phase addressing and sector readout

## Record check

[547-1](../phase-547-momentum-cell-router/FINAL-MEMO.md) reopens with separate routing stages. [Search limits](bibliography/). Priority OPEN. Window, degree, accounting and filter settings selected after design. The construction preserves the MCR conditional path-phase resource and exact stationary mixer assumptions.

## SLR1 · PROVED · A smaller partition of unity

Use t=15k modulo one, z=exp(2πit) and the same nearest-center regions for the 65536 cells as MCR1. The distance from any occupied point to the nearest decision boundary is at least g=0.0000061 turns by the MCR1 derivative bounds and seam gap. Let m=150000, b=600000 and B=b+m−1. For |x|≤1/2 take the nonnegative kernel

    K(x) = |Σ_{r=0}^{m−1} exp(2πirx)|²/m · T_b(cos(πx)/cos(πg))²,

where T_b is the Chebyshev polynomial. The usual recurrence T₀=1, T₁=s, T_{j+1}=2sT_j−T_{j−1} gives parity and the cosine and hyperbolic cosine identities by addition formulas. Thus the squared second factor is a polynomial of degree b in cos(2πx), and K is periodic of degree at most B. Outside |x|<g the second factor is at most one. The first factor integrates to one over the circle by orthogonality.

On |x|≤1/(4m) the first factor is at least 4m/π² by the sine quotient. The argument of T_b is at least cosh(h) for h=0.000018. The [check](checks/serial.py) lower bounds the numerator by 1−(22/(28m))²/2, upper bounds the denominator using the fourth-order cosine polynomial at 3.14g, and uses cosh(h)≤1+h²/2+h⁴ by the positive series and a geometric remainder. Hence the squared second factor is at least exp(2bh)/4. Integrating the central interval bounds normalized mass outside the guard by

    ε = 2π² exp(−2bh) < 9·10⁻⁹.

The check uses an exponential partial sum through degree 64 for a rational upper bound. Convolve each nearest-region indicator with K divided by its integral. The resulting weights W_{jq} are nonnegative Laurent polynomials of degree ≤B summing to one. The intended cell has weight ≥1−ε. These weights need never be implemented as separate physical paths.

## SLR2 · PROVED · Two narrow stages

Write P_j=Σ_q W_{jq} and Q_q=Σ_j W_{jq}. Each marginal partition is concentrated to at least 1−ε on its own correct label. The following stages process a single incident signal per branch.

1. Use [CPB3](../phase-533-causal-phase-bank/FINAL-MEMO.md) to factor P_j=|f_j|² and complete the column to a 256-channel degree-B circuit. Apply the path phase exp(irjθ) with the branch pass count r. Return by its delayed adjoint, keeping only the matched port. The scalar transfer is z^B Σ_j P_j exp(irjθ), with the other 255 ports routed to dumps. Its error against the correct phased scalar z^B exp(irj₀θ) is ≤2ε on cell (j₀,q₀).
2. On the retained port synthesize the column z^B(Q₀,...,Q₂₅₅) of ordinary degree ≤2B. Its squared norm is ≤1 because the Q are probabilities. Factor 1−Σ Q_q² as the squared modulus of one more polynomial of degree ≤2B. Complete the resulting unit column by degree stripping. The 256 useful amplitudes are within 2ε in Euclidean norm of z^B times the correct basis vector by the stronger sum-of-absolute-values bound.

The second module needs no input copy of q. Stationarity leaves the energy coordinate in the matched field after erasing j. Multiplying the two contractions yields error ≤4ε in matched operator norm and common factor z^(2B). This controls coherent superpositions and references by integration. Crucially the second stage uses Q itself as an amplitude. Using an arbitrary square root spectral factor instead would generally introduce a sector-dependent phase within the target band. Dumps are counted as failures, never conditioned away. Small matched error does not prove that every dump is phase blind.

## SLR3 · PROVED · Repriced local readout

Use MCR3's common signal filter with L=30π(2B)+2 and τ_s=L+10⁶. Its derivative margins still hold. On references shorten the MCW1 delay to 50000, with the same width-0.01 boxes but eight rather than six convolutions of the half-width 4.40 indicator. The plateau [27.64,36.36] covers √(64[12,20]); support [27.56,36.44] is still within the passive bound for c_r=0.997. For the latter support the maximum reflection modulus is ≤4.44/(64−4.44), whose square is below 1−c_r². At both omitted tails the phase derivative separation is at least 25000 plus the shell term by 27<k<37. The [receipt](experiments/serial.txt) uses the MCW1 derivative recurrence through order eight, bounding each filter's rescaled error below 4·10⁻¹².

Subtract the revised known delays as in MCR3. The finite-window rms allowance still holds. Replace the two signal matched vectors by ideal sector readout with correct phase, and all four filters by their ideal attenuated response. Telescoping gives additional complete-event error ≤16ε+8 max(filter errors). Even adding that to the entire earlier 2779 ppb allowance yields less than three ppm. The ideal comparison has perfect sector identification; no old sorter leakage is required. Under the [MCW3](../phase-546-matched-click-window/FINAL-MEMO.md) hypotheses this preserves the 0.005 wrong-report bound and the quota-80 benchmark availability above 0.5370 at total deletion cap 0.02. These are sufficient bounds in the idealized model.

## SLR4 · PROVED · Resource accounting

The maximum simultaneous mixer width per signal module is 257, down from 65792 at MCR recombination. Counting the two-port filter, 256-port phase module and 257-port sector module joined by single retained channels gives 2+255+256=513 external input ports and the same output count per signal branch. Of those outputs 256 are useful and 257 are dumps. This includes the spare vacuum inputs. Parallel branches and reference circuits require their own resources. The signal delay-factor count is at most 4B+50000=3049996. Reference depth is at most 533334. The earlier maximum was 10666667. This does not count constant mixer decomposition, the number of waveguide segments across all paths, or fabrication of phase couplers. Spatial lengths and propagation losses remain substantial.

## OPEN · Physical tolerances

The smaller network still assumes accurately synthesized unitary factors. Next bound how errors accumulate in this serial architecture, distinguishing common phases, systematic coupling errors and independent fluctuations. No microscopic or priority verdict follows.
