# OPEN · Exact joint decoding of the local charge branches

## Record check

[223-1](../phase-223-mirror-peak/FINAL-MEMO.md) reopens with a different decoder. Use [222](../phase-222-finite-phase-test/FINAL-MEMO.md) for the charge statistics and [218](../phase-218-calibrated-phase/FINAL-MEMO.md) for first moments. [Search](bibliography/). Priority OPEN.

## JFD1 · NO-GO · A binary fallback is not optimal

Keep the trial and notation of FPT1–2, with p=1/4+4b⁴ the probability of either specified matched branch and m=1/2−p that of either specified mismatch. On early pass measure the four-angle Fourier POVM at angles y separated by π/2 with arbitrary common offset and apply a unitary letter to the early rail. On each early failure allow any signal-to-qubit channel. One qubit always crosses, with no flag. Allow arbitrary joint decoding with the two pilots. Both phases are uniform as in FPT1.

**Failed hypothesis (2026-12-27).** A first Hilbert-Schmidt argument assumed the fallback moment F=∫exp(−ix)ρ_out(x) dx/(2π) satisfies ‖F‖₂²≤1/8. This holds for binary measure-and-prepare with orthogonal outputs: F is traceless diagonal with trace norm at most 1/2 by CPF1. It fails for the permitted coherent fallback. Simply transmit one of the two signals. Then F=|1〉〈0|/2 has squared norm 1/4 while still having trace norm 1/2. Below this gives a strict improvement for 0<b<1/2.

## JFD2 · PROVED · Exact Bell-letter optimum and general enclosure

Write a=√8 b². In units of S0=1/(2√2), the optimal score for mutually orthogonal Bell letters is

    L = p + (a + √(a²+4m²))/2.

For arbitrary unitary letters the optimum lies in [L,U] where

    U = p + √(a²+2m²).

In particular no encoder in the specified family beats S0 for b≤0.450, while b=0.451 suffices. The smaller interval between the bounds for nonorthogonal letters remains OPEN.

**Proof.** By CPF1 optimize via trace norm of the pre-pilot first moment, multiplied by 1/√2. Measure late charge without loss since the early charge was measured and the joint reference conserves number. On late failure an early pass gives a maximally mixed transmitted rail regardless of the unitary. Double failure contributes at most p/2 to pre-pilot trace norm, attained by sending one signal on both early failures. On late pass the moment is

    M = m F ⊗ I/2 + R,      R = (2b² A₂/4) Σ_y exp(−iy) P_y,

where F is the conditional average fallback moment and P_y the singlet projector rotated on its first qubit by the chosen letter. This follows from the sector weights in FPT2 and the Fourier POVM probabilities. Here A₂=1/√2. The weighted identity term vanishes. The two terms are Hilbert-Schmidt orthogonal since both partial traces of R vanish. Opposite labels contribute nonpositive cross terms to ‖R‖₂² and adjacent labels have purely imaginary relative phase. Hence ‖R‖₂²≤a²/16. By ‖F‖₂≤‖F‖₁≤1/2 we have 2‖M‖₁≤4‖M‖₂≤√(a²+2m²). With classical orthogonal binary fallback this improves to √(a²+m²), strictly below L−p for am>0 by squaring.

For orthogonal letters RR*=(a/8)² I. We can maximize over traceless F with ‖F‖₁≤1/2 by considering only rank-one nilpotents of trace norm 1/2. Indeed write F=(r+i s)·σ with real vectors. Multiply by a phase to make r,s perpendicular (diagonalize their real Gram matrix), swapping lengths to put the larger first. A qubit basis rotation then gives F up to phase as hX+i kY with 0≤k≤h. Its singular values h±k give h≤1/4. This is a convex combination of (X±iY)/4 and zero, with zero itself a midpoint of opposite nilpotents. Trace norm is convex and all such extremal moments are achievable by transmitting one rotated signal.

For such F take the partial trace of MM* over the second rail. Cross terms vanish and the two eigenvalues are a²/32+m²/8 and a²/32. In the corresponding first-rail basis the trace of √(MM*) is at most the sum of square roots of diagonal entries by scalar Jensen in the eigenbasis. Within each first-rail sector Cauchy-Schwarz bounds this sum by √2 times the square root of its partial trace entry. Thus 2‖M‖₁≤L−p.

For equality choose the four Bell projectors jointly diagonalizing XX and ZZ (juxtaposition denotes tensor product). Assign angles so that exp(−iy) equals (x_sign+i z_sign)/√2 for the two eigenvalue signs. Then R=a(XX+i ZZ)/(8√2). Choose F=(Z+i X)/4 by rotating the transmitted signal. In MM* the cross terms cancel: Z anticommutes with X and commutes with Z, while X anticommutes with Z and commutes with X. The remaining terms are diagonal in the required first-rail basis tensor identity, attaining the bound. Use the polar optimizing unitary spectral readout on late pass and the analogous optimal moment decoder on failure. The pilot moment multiplies both scores. Fixed rail charges permit these logical operations with arbitrary local control.

For b≤9/20 the inequality U≤1 reduces by squaring to p²+2p−1≤0 using a²=2p−1/2 and m=1/2−p. At b=451/1000 the lower score exceeds one precisely when a(1−p)>(1−p)²−m², which follows by squaring both positive sides and substituting.

For an exact rational check see [program](checks/) and [output](experiments/). The endpoints were selected after algebraic inspection. Dephasing the reference in the early occupation basis restores the separable FPT1 ceiling even for coherent fallback. This analysis assumes ideal signals and pilots. The strict gain at 0.451 is small and does not imply the finite statistical certificate of FPT3.

## Status · OPEN

The Bell alphabet is solved, but a nonorthogonal alphabet can have a nonscalar RR*. The partial-trace step then needs a separate extremal argument. Next test whether that nonuniformity can compensate the fallback imbalance without reducing the correlation norm.
