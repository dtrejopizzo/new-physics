# CLOSED · One momentum router for phase encoding and sector recovery

## Record check

[546-1](../phase-546-matched-click-window/FINAL-MEMO.md) reopens for a different stationary circuit. [Search limits](bibliography/). Priority OPEN. Window, grid, placement of the unknown interaction and phase compensation selected after design. The comparison counts cascaded propagation factors on the longest branch, not total area or independently calibrated parameters.

## MCR1 · PROVED · Resolve the occupied momentum cells directly

Use PCM1 inputs with d=256 and energy centers u_n=n/2²⁰ for n=dj+q. Here q is the hidden sector and j the phase index. The full energy cell width is 2⁻²³. In k=√(64(16+u)) every cell lies in [31.999,32.063]. Neighboring center separations are at least 0.99·2⁻²⁰ because k′=32/k. The maximum radius is at most 1.001·2⁻²⁰/16. Hence every cell is at least (0.99/2−1.001/16)2⁻²⁰ from a nearest-center boundary. For the slightly stronger bound used in the check, k′≥0.998 throughout this band and 0.998/2−1.001/16>0.99·7/16. Wrapping with momentum period 1/15 leaves a larger gap at the seam.

Take M=2²² Fourier slots, a=floor(M/10), B=10(a−1), z=exp(i30πk). Use the coefficients of ((1+z+...+z^(a−1))/a)^10 as the normalized input taper of [CPB2](../phase-533-causal-phase-bank/FINAL-MEMO.md), padding to M. Fourier output l is assigned to the closest center on the circle in momentum. Group its power into W_{jq}. These Laurent polynomials have degree ≤B, sum to one and are nonnegative. Every incorrectly assigned slot has circular grid distance at least 25 from the actual momentum by the preceding separation times 15M. The geometric sum and shell argument of CPB2 give

    1−W_{jq} ≤ ε = 2(M/(2a·25))^20 (1+25/19) < 5·10⁻¹⁴

on the corresponding input cell. This is a bound on power, not yet on coherent error.

## MCR2 · PROVED · Erase j and retain q

Factor W_{jq}=|f_{jq}|² on the unit circle as in CPB3. Complete the column of all f's to a lossless polynomial matrix. In branch r=1 or 2 apply exp(irjθ) on path (j,q), using r groups of conditional phase sections. For each q independently take the output row with entries z^B conjugate(f_{jq}) over j, and one additional empty input with polynomial entry of squared modulus 1−Σ_j W_{jq}. This is possible by scalar spectral factorization, and transposing a unit-column completion realizes the row in positive lengths. The other outputs are dumps. The useful output vector is exactly

    z^B Σ_{j,q} W_{jq}(k) exp(irjθ) |q〉.

Every frequency in input cell (j₀,q₀) therefore has vector error at most 2ε from z^B exp(irj₀θ)|q₀〉 by the triangle inequality. Integrating pointwise gives the same operator norm bound, including coherent inputs. A direct measurement of j would destroy the desired interference. Here j is erased in the amplitudes before reading q. Neither the input sector nor the unknown phase is needed to set the mixer coefficients.

This changes the apparatus. The unknown operation must be available as a repeatable conditional path phase while the cells are separated. It does not implement readout of an arbitrary unknown black box on a single external wire. The ideal output is equivalent to the MAR folded readout with perfectly identified sector, so the displacement probabilities are m₀=1 and all others zero. All inequalities using lower bounds on the correct-sector mass remain valid. The equal bare densities refer to the ideal encoded state before sector resolution. A port-resolved record is not a bare marginal.

## MCR3 · PROVED · Compensate the common wire phase only

Retain the MCW2 terminal plane H=2 and the reference filter of MCW1. On signal paths the common phase including final flight is kL with L=30πB+2. Use one common scalar filter before splitting with target

    w(k) c_s A(k)⁻¹ exp(iτ_s u−ikL),    τ_s=L+10⁶,

where c_s=0.99999 and A is TAB1's boundary response. On a circle of period 0.1 centered at 32.031, use the indicator of [31.995,32.067] convolved with eight normalized boxes of width 0.001. The plateau covers the occupied interval, support [31.991,32.071] fits inside the period, and passivity follows from MCW1's wider signal bound. Output phases on the occupied cells become energy-linear after this filter and local absorption.

The phase derivative τ_s k/32−L lies between 800000 and 2000000 on the support. With Fourier length step 20π>60, retain modes 1 through 50000. Both omitted tails have derivative separation at least 800000+60r for shell r≥0. The MCW1 Leibniz bound now gives 3·2000^j through order eight. The [check](checks/cells.py) applies the GDL1 recurrence with second derivative τ_s/32, sums the tails and charges passive rescaling. Both signal and reference filter errors are below 10⁻¹². The recorded signal and reference times have different known delays τ_s and 10⁶. Subtract these offsets in classical processing before computing the relative time, adding the earlier timer center D electronically if needed. No physical reference alignment bank is needed. The 3·10⁹ rms allowance of MCW3 still covers both ideal click times.

The terminal switch-on estimate is independent of all positive path lengths. The additional complete-event error from routing and filter synthesis on four rails is bounded by 8ε+8·10⁻¹²<10⁻¹⁰. Replacing the synthesis terms of MCW3 by this bound still fits the four-ppm margin, with the same passive attenuation. Therefore the DAQ2 quota-80 benchmark retains availability above 0.5370 at total deletion cap 0.02 under the same other assumptions. This statement uses exact ideal graph components, matched path phase and a calibrated offset subtraction. It does not model fabrication errors.

## MCR4 · PROVED · Resource tradeoff

The [receipt](experiments/cells.txt) counts at most 2B+50000=8438580 serial delay factors on a signal path, and at most 10666667 on the reference. The latter now dominates. The ratio of the GDL3 constructive depth bound 28117600550 to this new maximum exceeds 2600. It compares sufficient designs, not optimal depths. A single signal branch uses 65536 resolved paths plus 256 auxiliary inputs at recombination, with the two-port common filter in a separate stage. Parallel row completions require many simultaneous elements. Both pass-count branches are installed as in FGF2. The bound counts neither transverse coupling complexity nor the extra physical copies of the phase interaction. Elementary conditional phase depth on a selected branch remains r·255.

For a fixed choice of r the branch is stationary. No wave-packet capture, erasure of a measured which-cell record, or adaptation to a hidden label is assumed. The very large width and stable phase replication are serious physical limitations. Next test width reduction by reversible serial address extraction or derive a width-depth obstruction under a restricted coupling model.
