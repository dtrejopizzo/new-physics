# CLOSED · Terminal matrices beyond matched transfer

## Record check

[463-1](../phase-463-reader-threshold/FINAL-MEMO.md) reopens for a prescribed terminal register map M at potentially nonminimal action. [Search](bibliography/). Priority OPEN. The fixed-transfer rank jump was tested after deriving the inverse equations.

## UMI1 · PROVED · Realizing an arbitrary radiating frame

Use the retarded single-field Markov cascade of [LSC](../phase-453-local-scattering/FINAL-MEMO.md), two finite registers and freely chosen terminal rotations within each register. Let M be an invertible lower block triangular contraction. Set P=I−M* M. Then every smooth compact field row u(t) with ∫u* u=P can be the initial-register to outgoing-field row for this terminal matrix.

Indeed solve from Φ(0)=I with b=−Φ^(−*)u*, b=(b_w,b_r) in register coordinates and

    Φ′=GΦ,   G=[−b_w b_w*/2, 0 ; −b_r b_w*, −b_r b_r*/2].

This is exactly the cascaded one-particle equation, with b as input column and −b* as output row. On invertible matrices the vector field is locally Lipschitz. Since G+G*=−bb*, differentiation gives Φ*Φ=I−∫₀ᵗu* u≥M* M>0. Thus the solution and inverse are bounded throughout, and continuation yields the desired compact controls with U=−b*Φ=u. At the end Φ and M have the same Gramian. Their quotient MΦ^(−1) is a lower block triangular unitary, hence block diagonal by unitarity and invertible square diagonal blocks. The terminal rotations implement that quotient. Conversely every such cascade has this Gramian by flux conservation. The action is −log det(M* M). No independent field path between registers was used.

## UMI2 · PROVED · Criterion for every realization of M

Use RTH1's uniform protection definition over realizations of M, with S a fixed initial covariance independent of the sea. Let Π project onto ran P. Protection is equivalent to

    Π S Π ≤ Π/2.

Sufficiency follows because U annihilates ker P by the integrated Gram identity. So does the derivative of U, and the OCR2 argument only needs that bound on the register term. This includes P=0.

For necessity take a unit v in ran P with v*Sv>1/2. Choose η>0 smaller than the smallest positive eigenvalue of P. Prescribe an early pulse u=√η f v* with real normalized smooth f supported in the first subinterval, positive in its interior. Realize the remaining Gram P−η vv* with orthogonal later pulses via its eigenvectors. UMI1 gives the terminal matrix exactly. At the start of the first pulse ‖u(t)‖²/‖b(t)‖² tends to one by Φ→I. Thus uSu*>‖b‖²/2 on some open interval. The localized shifted phase construction of [RTH2](../phase-463-reader-threshold/FINAL-MEMO.md) now applies unchanged: the common phase preserves G and M and the large-temperature, shifted correction has the sign of the windowed integral of ‖b‖²/2−uSu*. This violates protection for finite choices of offset and temperature. This is a criterion over all waveform realizations, not a claim about every realization separately.

## UMI3 · NO-GO · Continuity in action alone

Keep a fixed scalar transfer amplitude s in (0,1) and choose e in [s,1). Set

    M = [[√(1−e),0],[s,√(1−e)]].

The defect Gram P has diagonal e−s²,e and determinant e²−s². Its rank jumps from one to two immediately above e=s. For a full writer and empty reader the matched point is protected by RTH3, whereas for every e>s the criterion fails. The excess action 2 log((1−s)/(1−e)) can be arbitrarily small. The [check](checks/) verifies the determinant on [495 rational fixtures](experiments/unmatched.txt).

This refutes a fixed positive action tolerance for an all-realizations guarantee. It does not yet prove instability for waveforms near one specified matched control, since the witness bounds and pulse shapes can vary with e.

## OPEN

At a growing carrier, determine the scale of mismatch that preserves protection under common control bounds. Can a waveform converging uniformly to a particular matched pulse still fail?
