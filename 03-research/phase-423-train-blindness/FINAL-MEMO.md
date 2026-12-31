# CLOSED · A phase ambiguity that survives all coincidence orders

## Record check

[422-2](../phase-422-exchange-train/FINAL-MEMO.md) reopens with a repeated pure packet rather than an independent random sign per occupied slot. [Search](bibliography/). Priority OPEN. The sharp fiber radius and shorter periods were added after the row factorization. These results concern a measurement class, not a universal uncertainty principle.

## TBL1 · PROVED · Transcript equivalence for repeated pure packets

Take the continuum EXT1 train with common pure coefficient vector a and constant ramp absorbed into a. The number of equally spaced translated bands may be any finite n. The train period is pT for positive even integer p. The comparator may observe all joint orders of unmodified energy and time, including mixtures of these coordinates within a train. Precisely, allow product effects of individual energy or time spectral densities restricted to the occupied space, evaluated in the antisymmetric state, and positive classical mixtures and coarse grainings of such records. This includes direct all-energy or all-time detection, energy-independent random splitting into the two arms with vacuum auxiliary inputs, and adaptive classical selection of the next coordinate in the ordered tensor experiment. It also covers independent losses, gates and timestamp errors applied to these raw coordinates. There is no coherent mixing of different energies before a time detection, coherent recombination of measurement branches, or frequency-selective arm routing. Giving arbitrary ordered product coordinates for the lower bound need not be physically achievable.

**Theorem.** The ideal transcript family has exactly the invariants

    |a_k|² for every band k,    C_h = Σ_k conjugate(a_k) a_{k+h} for h=1,...,n−1.

For a fixed ordered list of rank-one outcomes the density is the squared determinant of the orbital evaluation matrix divided by N!, directly by wedge expansion. Each row is a coordinate and columns label translates j. At energy E in band k the row equals a_k times a known row of translation phases and normalization. Outside all bands it vanishes. At dimensionless time u its j entry is

    F(u−jp) Σ_k a_k exp(−2πik(u−jp)) = F(u−jp) A(u),

where F is the first band's transform including its carrier and A is the displayed trigonometric sum at u. Integer translations are essential to the equality. Thus every row contributes only its common modulus squared to the density. The rest of the determinant may contain arbitrary exchange interference, independent of a. Expanding |A|² gives the C_h. This proves sufficiency also branch by branch after classical processing. It does not assume independence of the observed particle coordinates.

Conversely the normalized first energy intensity determines all populations. The time intensity is |A(u)|² times Σ_j |F(u−jp)|², positive in its envelope on an open interval. Equality gives equality of trigonometric polynomials there, hence everywhere by polynomial uniqueness. This establishes necessity for the full ideal experiment. A single coarse detector may lose more. The same factorization works for any translated common spectral envelope with disjoint bands and orthonormal slots, whenever its time envelope is nonzero on an interval.

## TBL2 · PROVED · Exact three-band fibers and sharp orbit radius

Write a=(a₀,a₁,a₂). With at most two occupied bands, populations determine the orbit under global phase and linear band ramp. Otherwise C₂ fixes the outer relative phase. By a common change of coordinates on all members of a fiber, set both outer coefficients real positive, A and C. This changes C₁ by a common phase only. Write the center B exp(iθ), B>0. Then

    C₁ = B[(A+C)cos θ + i(A−C)sin θ].

For A≠C both trigonometric coordinates are fixed. For A=C the possible angles are θ and −θ, with equal orbits precisely when θ is a multiple of π/2 (a ramp π preserves the outer coefficients and reverses the center). Thus every fiber has at most two orbits. This is an ambiguity of phase curvature, since a₀a₂/a₁² is unchanged by any ramp.

Put t=B². For the two representatives their inner product after a relative ramp α, up to a unit factor, is

    (1−t)cos α + t exp(−2iθ).

Its squared modulus is convex in cos α and maximal at an endpoint, with maximum (1−t)²+t²+2t(1−t)|cos(2θ)|. Squared Hilbert–Schmidt orbit distance of the projectors is therefore

    d² = 4t(1−t)(1−|cos(2θ)|) ≤ 1.

Equality requires and suffices that t=1/2 and cos(2θ)=0. For equal transcript laws any randomized estimate has worst expected squared orbit loss ≥d²/4 by the quotient triangle inequality and the two-square bound. Conversely the density midpoint of optimally aligned projectors attains that radius on the pair, since ordinary distances upper bound orbit distances. Thus the maximal residual squared radius given exact ideal invariants on the pure family is exactly 1/4. This is not an upper bound for finite data or for mixed states.

The explicit vectors (1,1±i,1)/2 attain equality. Their populations are (1,2,1)/4 and C₁=1/2, C₂=1/4. Their orbit-invariant center phase differs despite identical joint laws. The argument extends to any number of independent repetitions at the same settings. Varying the source phase from slot to slot can invalidate row factorization. A constant zero path suffices for minimax lower bounds when the nuisance class includes it.

## TBL3 · PROVED · Matched train comparison

Consider the full three-band density class and at most eight preassigned changes of the unknown ramp, with EXT1 preparation, clock and efficiency ranges and squared orbit loss. Give the comparator even ideal unmodified coordinates. The constant-path pure pair is included so the infimum worst-case risk over that comparator is at least .25. This lower bound remains after the comparator is given the nuisance values on the pair. The EXT4 coincidence improvement for a different mixed segment remains valid.

For the fixed passive SPD3 receiver keep the number-resolving, excitation-selective instrument and timing assumptions of EXT3. The [check](checks/blind.py) verifies the pair algebra and reevaluates the EXT3 bound with centered RMS sT and g=1/25, replacing the timing contribution by (Ks)²+75s²/16. The latter term is 3s²/(16g). Use only cases meeting the .41 overflow condition. The [receipt](experiments/blind.txt) gives the following guarantees at N=100000.

| Period | RMS budget | Receiver upper | Marginal lower |
|---|---:|---:|---:|
| 120T | .001T | .124651 | .25 |
| 24T | .004T | .200090 | .25 |
| 32T | .006T | .202690 | .25 |

At 120T the reduction in worst-case squared orbit risk is at least 50.13 percent relative to optimal marginal-only processing. This compares risks, not improvements in success probability. The 24T period is shorter than the network maximum path delay. EXT2 already accounts for overlapping responses of the static linear network. It does not require resetting that network between packets. The calculation does require synchronized output guards after the common latency.

No bound here compares with arbitrary signal-subspace receivers. The designed splitter itself operates on signal bands. The result does not price temperature, finite preparation tails beyond the ideal packet model, source feedback, dead time or additional coherence resources. It neither establishes priority nor closes the hardware gate.

## OPEN

Does timing diversity that preserves slot orthogonality remove the ambiguity without a calibrated coherent filter? Test noncommensurate translations or shaped envelopes against the determinant argument and charge their preparation cost.
