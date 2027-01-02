# Direct overlap error from two trial paths
## Record check
[Design](DESIGN.md), [screen](bibliography/), [kinetic pulse](../phase-2982-kinetic-pulse/LAW.md), [box](../phase-2981-operating-box/LAW.md), [complex gain](../phase-2980-positive-zero/LAW.md). Reopen 2982-7. Use a backward trial path to avoid applying a vector norm to the leading overlap error. Constants were chosen after the estimate.

## OS2983A · CONDITIONAL · Contract
Use KP2982A–C including the finite rings and thermodynamic limit. Work relative to the free ground energy. Let V be the sum of the spatial phases over particles, a(s)=s−sin(2πs)/(2π) for s=t/τ. Use the trial ket exp(−iaV)Ω from the initial sea and trial ket exp(i(1−a)V)Ω backwards from the final test Ω. Only the overlap is tested this way. Inserting the final parity needs its own estimate.

## OS2983B · PROVED · Residual norm
Write J₀=4θ²/h and

    C=wJ₀+√{w[(128θ²+16θ⁴)/h³+4(πw)²J₀]}.

The KP2982B residual norm at phase fraction b, |b|≤1, is bounded by |b|C. Indeed for the edge derivative density ρ from OB2981A, ρ≤2, ∫ρ=1, and ρ' is twice a difference of the two translated normalized bumps, each of peak ≤8. Thus ∫|ρ'|²≤64 by nonnegativity and ∫ρ⁴≤8. Sum both ramps. In the squared Hilbert–Schmidt norm of D on occupied plane waves the imaginary second-derivative term is orthogonal in real part to the two real terms, and the linear momentum cross term sums to zero. Use ∫(φ')²≤J₀, ∫(φ'')²≤128θ²/h³ and ∫(φ')⁴≤16θ⁴/h³. The trace contributes at most b²wJ₀. Thus the endpoint ket difference is at most D₀/2 with D₀=τC.

## OS2983C · PROVED · Direct scalar bound
Duhamel expresses the overlap difference from the endpoint impulse as the time integral, up to a unit scalar, of the forward residual against the exact backward ket. Replacing the latter by its trial ket costs at most

    D₀² ∫₀¹ a(s) ∫ₛ¹ (1−a(t)) dt ds = D₀²(1/24−1/(4π²)).

Indeed the integral is ∫(1−s)a(s)ds−(∫a)²/2. For the remaining pairing the symmetric occupied momentum set makes Ω real up to global phase (conjugation permutes columns). In each coordinate integrate the derivative of exp(−iV)φ' Ω² over the ring. The sum of the terms iaφ'' and 2iaφ'∂ acting on Ω against exp(−iV)Ω gives −a times the weighted (φ')² integral. Adding the a² term leaves −a(1−a). The modulus is bounded by a(1−a)wJ₀ using the uniform one-body density. Since ∫a(1−a)=1/6−5/(8π²), the total error is at most

    τwJ₀(1/6−5/(8π²)) + D₀²(1/24−1/(4π²)).

Both inequalities pass to the continuum by KP2982C. The leading term uses integrated gradient energy rather than the second derivative norm.

## OS2983D · PROVED · Independent tag check
Let the impulse tag magnitude be at least L=.88−w_max ε−4w_max h, with ε the maximum angle deviation, by PZ2980D. Decompose the parity-reflected test vector along the impulse ket and its orthogonal complement. The exact ket has real overlap with the impulse ket at least 1−D₀²/8 in the common phase convention, by B and normalization. Its perpendicular norm is at most D₀/2. Thus the exact tag magnitude is at least L(1−D₀²/8)−√(1−L²)D₀/2 for the positive first factors below. Apply first on rings with their actual impulse tag, then take limits. This controls a different observable from C. Whenever the sharp boundary margin exceeds 4w_max h plus C's error, the winding persists, and a positive tag gives the exact counter threshold at a tuned zero.

## OS2983E · NUMERICAL · Fixed-profile comparison
[Rational replay](checks/control.py), [output](experiments/control.txt). These are sufficient dimensionless durations and simultaneous two-line radius upper bounds from PZ2980E with the same 100000 attempts, above .95 coverage and ideal mode access.

| Profile | Duration | Scalar error below | Tag above | Radius below |
|---|---:|---:|---:|---:|
| OB2981 narrow | 2·10⁻¹² | .000003 | .86 | .257 |
| KP2982 wider | 3·10⁻⁷ | .0037 | .73 | .385 |
| w in [.4,.6], h=.01, ε=.18 | 10⁻⁵ | .007 | .55 | .840 |

For the last box the width margin exceeds .07 as before and the angular margin is at least .88 sin(.09)>.07. All three preserve winding. The first two raise the prior certified durations by factors 20000 and 300 at fixed respective profiles. The narrow box has total residual below .000048 everywhere, so two-counter TV remains below .043 for opposite inputs by SZ2979F. Only the first preserves the earlier .27 radius certificate. The numerical comparison measures improved sufficient bounds, not physical acceleration or an optimum.

## OS2983F · NO-GO · Proof limitation
The endpoint vector estimate alone cannot certify these winding comparisons at the selected durations: D₀/2 with the replay constants is .005, .21 and .255 respectively, each above the sharp lower margin used. This rules out that sufficient test with those constants, not the pulse. The scalar estimate alone cannot certify reconstruction because it does not bound the parity-inserted test.

## OS2983G · OPEN · Shared record
Seek a direct parity-inserted estimate that avoids the tag degradation in the wider box. The practical comparison still needs detector slew and an independent physical calibration of the drive. No independent priority verdict.
