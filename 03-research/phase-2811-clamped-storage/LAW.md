# Joint leakage control by clamped capture
## Record check
[Screen](bibliography/), [finite bank](../phase-2810-selective-storage/LAW.md), [pilot law](../phase-2809-plane-deformation/LAW.md), [endpoint identities](../phase-2792-clamped-plane/LAW.md). Reopen 2810-7 with a different plane and a direct two-row tail estimate. Carrier, degree and cutoff were chosen after exploratory scans. A floating diagnostic overflowed for degree 40 and is excluded from evidence. All reported bounds use rational arithmetic.

## CS2811A · CONDITIONAL · Scope
Keep PS2810A–C including the 65-unit connected clock, blank bank, input cap 3.5, ideal terminal processing, η=.8 and period 36. Change angular carrier to 11.75. Require a combined exterior Hilbert–Schmidt response below .0000065 including both guards. Retain 43000 targets, 47000 standards and 10000 monitors on the same static affine family. Compare against the numerical threshold .002028031 and the exact sine obstruction, without transferring the whole shorter-clock WT2787 comparator.

## CS2811B · NUMERICAL · Witness
The [rational replay](checks/control.py) defines two columns in e_j+e_{j+2} by short in units 10⁻¹⁰ with two final coefficients per column solved exactly from the CL2792B parity sums. Hence values and first derivatives vanish at both endpoints. Use the positive inverse square root of the raw Gram. Exploration diagonalized the shifted derivative form relative to the Gram on this clamped subspace and searched contractive graphs from its first two eigendirections to the rest as in PD2809B. Only the displayed witness is certified. The raw Gram is between I and 2I. Raw LB2804E slack exceeds .0001 I, so normalized slack exceeds .00005 I. This absorbs 1−tanh(36a/2)<10⁻¹⁰ in PS2810C with a=3·3.5²/4. The terminal row cost remains below one. The same moment checks as PD2809B give sharp squared contrast between .003944 and .003945 and single mass between .067660 and .067661 up to the 10⁻⁹ integration allowance. The replay uses unrounded fractions with this allowance.

## CS2811C · PROVED · Endpoint vectors
Write P for the row of two raw polynomial functions before rotating the carrier. Let E_j bound the Euclidean norm of P raised to derivative order j at either endpoint. In shifted Legendre degree i the derivative at one is (i+j)!/(j!(i−j)!) for j≤i, by expanding the Rodrigues polynomial about one and differentiating. At zero multiply by (−1)^(i+j). Phases (−i)^i split the sum into real and imaginary parity parts, so both endpoints have equal norms. The replay computes squared norms exactly and rounds roots up. Orders zero and one vanish. Gram normalization cannot increase any norm because the raw Gram dominates I.

## CS2811D · PROVED · Joint tail
Let N=24500 and Ω=4260. A Fourier coefficient at index n of the demodulated row integrates the polynomial against an exponential with frequency of magnitude at least 2π|n|/36−11.75. Repeated integration by parts terminates exactly, leaving endpoint vectors of order j divided by frequency to power j+1. With period L=36 the combined omitted L² norm is bounded by

    Σ_{j≥2} 2 E_j / √(π(2j+1)Ω^(2j+1)).

Indeed square each order separately, include both signs, and dominate the decreasing sum from N+1 by the integral from N using 2πN/L−11.75>Ω. The Fourier normalization contributes 1/L after Parseval. Add the order norms by the triangle inequality. This treats the two outputs simultaneously. The PS2810C free-test multiplier on the tail has modulus below .9 since √.8(1+6.125/4260)<.9. The repeated clock costs less than 1.42 in norm.

## CS2811E · NUMERICAL · Guard guarantee
In PS2810E the combined derivative norm is at most √2·7<10. Thus the feedback primitive costs at most 70√(400/(15Ω⁵)) and both image errors together cost below 2·10⁻⁹ after including both rows. Contractivity acts separately on both rows and therefore on their squared sum. The [certificate](experiments/control.txt) bounds full Hilbert–Schmidt error by .000005730573. The ideal rows are zero outside [0,1], so this same bound applies to combined exterior response, including prehistory. Inside it is also below .0007 relative to this redesigned target.

## CS2811F · NUMERICAL · Paid comparison
Apply PD2809C–E to the new moments and PS2810F to the actual finite rows. The operator error is at most the joint bound, so the same conservative per-endpoint total variation allowance .000024 applies. The ideal single mass including failure exceeds .066, hence the actual mass exceeds .0659 and the atom bound .013 still holds. The replay forms its slope floor from the rounded-down contrast and thermal remainder, then subtracts twice the variation allowance. It includes the possible intercept in the pilot imbalance. With the same raised floor increment .00067, uniform squared risk is below .002026006. This is below the [adaptive exact sine floor](../phase-2808-sine-allocation/LAW.md). It is a looser guarantee than PS2810G at a lower certified cutoff.

## CS2811G · PROVED · Resource statement
The finite diagonal realization has 49001 slots, angular peak below 4290 in inverse aperture units and zero internal slew. For a 2 ps aperture the peak bound is below 342 THz in cycles per second. Both sufficient budgets decrease by more than sixfold relative to PS2810. No necessity or realistic implementation follows. OPEN — explore direct optimization of the Fourier tail under the joint leakage constraint, measuring the effect on information rather than assuming that extra endpoint conditions help.
