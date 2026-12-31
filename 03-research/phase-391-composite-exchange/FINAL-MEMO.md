# CLOSED · Echoed controlled exchange

## Record check

[390-1](../phase-390-prefix-rotation/FINAL-MEMO.md) reopens with stable common offsets. [Search](bibliography/). Priority OPEN, especially for the composite phase gate itself. [Arithmetic](checks/).

## ECX1 · PROVED · A number-resolved correction

Replace one PFX1 wire control on one channel pair. Write Z=diag(1,−1) in its second-axis basis and n for total pair occupancy. A primitive conditional on wire one applies exp(−iθ N_u) for the occupation of an arbitrary normalized orbital u of this pair. Assume exact passive orientation and θ=π+δ identical throughout one burst. On one particle this is exp(−iθ/2) times R=exp(−iθ σ/2), with σ=2uu*−I. On two particles the determinant is exp(−iθ), on vacuum the action is identity.

Take σ equatorial. The special unitary part U has rows (a,b), (−conj(b),a) with real a=−sin(δ/2). Shifting all azimuths by φ conjugates the product by a Z rotation, replacing b by exp(−iφ)b. Denote that shift by Uφ. The upper diagonal of U Uφ U is

    a³ − a |b|² (1+2 cos φ).

At φ=2π/3 both diagonals thus equal a³. Iterate twice to obtain W of length nine with diagonal t=a⁹. For |δ|≤0.08 replace its off-diagonal parameter by its unit normalization and its diagonal by zero to get V. The norm distance is at most |t|+1−sqrt(1−t²)≤2|t|. Since Vφ V has diagonal entries −exp(∓iφ), Wφ W at φ=−π/2 approximates −iZ within 4|t| by telescoping.

Use those eighteen pulses on wire one. On wire zero apply eighteen more by bracketing that burst with wire flips, choosing nine pairs of antipodal axes so their special unitary parts cancel exactly. Both branches now have the same scalar exp(−9iθ n). After factoring it out the target on wire one is the exterior lift of −iZ, hence the PFX1 exchange times (−i)^n. The error bound extends unchanged to Fock space because both special unitary determinants are exactly one.

Each pair total commutes with every field rotation and control in that copy by the common channel-pair decomposition in PFX1. The unknown common scalar therefore disappears on refined occupation readout. Apply i^n to the corresponding physical wire's one component for every such burst using that record, before syndrome recovery, in addition to PFX1's sign correction. This also handles double occupancy. Corrections commute through subsequent diagonal controls considered as whole bursts. A wire Z fault between pulses passes a wire flip up to global sign and otherwise commutes. These arguments hold branchwise for classical fault histories.

## ECX2 · PROVED · Sufficient budget

Assume fixed classical offsets allowed to vary between bursts. Compare with replacing each special unitary product by its target, keeping the common scalar. For any purified input the vector distance per replacement bounds trace distance (half trace norm) and is at most 4(0.04)^9. Measurement and feedback contract trace distance, so summed over G=203616 replacements this bounds the change in total variation. With the same per-copy aggregate independent-wire model as PRC3 at p≤0.00001 and d=9 the clipped squared risk is at most

    0.000656585 + 0.49 [8 binom(9,5)(1414p)^5 + 4G(0.04)^9]
    ≤ 0.000656968811 < 0.000657.

The cost is 7330176 conditional orbital phases excluding flips, orientation and readout. The wire fault budget is per copy even with the longer sequence. Differential offsets between the two halves leave a relative factor exp(−9i(δ₁−δ₀)n) even before special unitary errors. Number readout alone gives no value for that angle. Next test within-burst drift and physical duration. No hardware or optimality conclusion.
