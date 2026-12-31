# CLOSED · One spatial harmonic, with a synthesis time gap

## Record check

[1094](../phase-1094-slew-limited-clock-code/FINAL-MEMO.md) prices independent links. [1093](../phase-1093-mixed-clock-law/FINAL-MEMO.md) supplies the storage channel and [1086](../phase-1086-reverse-quantum-message/FINAL-MEMO.md) the positive head slack. [Search](bibliography/) incomplete. [Checks](checks/) are finite controls.

## SCD1 · PROVED · Bounds and model

Keep SLC1 and MCL1, with L=log(1/δ). In dimensionless time ω times physical time, use a real scalar potential in units E₁ of the form

    u(t) cos(π x/w),      0<x<w.

It is bounded multiplication, preserving the free Dirichlet Hamiltonian domain under addition. In the sine basis the perturbation has only adjacent entries u/2 by the product identity, including at the lower endpoint. Any fixed positive amplitude and first derivative caps on u suffice asymptotically. We prove the following time bounds for leading gain in the prescribed wait model:

    Ω(L²) ≤ required preparation time ≤ O(L^(3/2) δ^(−1/4)).

The lower bound follows from SLC3. The upper bound covers encoding and decoding together, excluding the initial instrument, communication and final level detection. No random clock error or dissipation acts during pulses. No hard Fourier cutoff is imposed. The upper control has no exact peak spectral support guarantee.

## SCD2 · PROVED · A uniformly accurate selective pulse

Fix a link j and k=2j+1. On an interval of length T write z for elapsed time divided by T, ε=1/T, and set

    u(t)=2ε [q(z) exp(ikt) + conjugate(q(z)) exp(−ikt)].

Assume uniformly bounded q and first two derivatives, with q and its first derivative zero at both endpoints. In the interaction picture the equation is ψ'=ε B(t,z)ψ. Upper entries of the skew-adjoint B at l,l+1 are −i exp(−i(2l+1)t) times the bracket. Let B₀ denote its period average at fixed z. Only the target pair remains, with upper entry −i q. Let P be the zero-mean periodic primitive of B−B₀ and D the period average of BP. These are bounded uniformly in j: each row and column has boundedly many entries with at most two harmonics each, and nonzero integer divisors have magnitude at least one.

D is skew-adjoint since the average of BP+PB is the average derivative of P². It is diagonal. Indeed a two-step displacement would require 4l+4 to equal 0 or ±2k, impossible modulo four. Returning paths to the same site require opposite carriers, so every diagonal entry is a fixed imaginary coefficient times |q|². This includes the counter-rotating term at the addressed transition.

Let Q be the zero-mean periodic primitive of

    BP − P B₀ − ∂_z P − D.

It and its first slow derivative are uniformly bounded by the same finite-band argument. Both P and Q vanish at pulse endpoints. For y'=(ε B₀+ε² D)y, substitute (I+ε P+ε² Q)y in the exact equation. The order ε and ε² residuals vanish by definition and the remainder has norm ≤C ε³ ||y||. Integrating against the exact unitary gives endpoint operator error ≤C/T². All derivatives in fast time can be taken strongly, first on finite vectors then by the uniform bounds on the primitive derivatives. This uses no finite-level truncation.

To implement a desired equatorial rotation take q₀ of constant phase and smooth envelope with integral of its modulus equal to the desired angle ≤π. Compute D from q₀. Let Z be diagonal with Z(0)=I in local time and Z'=ε² D Z. Choose q=q₀ Z_jj conjugate(Z_(j+1)(j+1)). Its modulus is unchanged, so the computed D is exact for this pulse and the slow derivative assumptions remain uniform (use a fixed smooth bump). Then B₀(q)=Z B₀(q₀) Z*. In the frame Z the effective gate is the desired rotation. Thus the true pulse is within C/T² of that gate followed by a known diagonal. The derivative of u is O(k/T+1/T²), so fixed laboratory caps hold for T sufficiently large relative to k.

## SCD3 · PROVED · Compilation and performance

Keep the accumulated diagonal on the output side by conjugating each next equatorial rotation by that diagonal, which changes only its phase. Free evolution also contributes a known diagonal. The waiting channel commutes with diagonal conjugation and the final level measurement ignores a terminal diagonal. Any desired fixed gate on four levels can be reduced by complex Givens rotations to a diagonal by eliminating entries columnwise; equivalently right elimination gives a diagonal times a product of the available rotations. Moving a diagonal through later gates just changes their phases. Together with the residue sweeps of SLC4 this needs at most C L pulses with j=O(L). The inverse code acts separately on each residue class at the ideal endpoint; modes outside its finite support may use any bounded fallback report. By telescoping the operator error of the compiled stages is at most η=C L/T², also for conditional branches.

It suffices to have η≤a√δ for a sufficiently small constant a. Here is why a generic linear perturbation estimate for the total risk is unnecessarily strong. Split off the head contribution. For any head input instrument the excess over the ideal head baseline is the integral of the positive slack L(x) of RQM2 against the induced head effects, with the head normalization. Equivalently this is the squared Hilbert–Schmidt norm of the dilated output map with each report block right-multiplied by √L(x), using normalized register trace and the fixed head weight. This equality follows by expanding the trace on each classical outcome, retaining all noise and instrument Kraus indices. The square root of this excess therefore changes by at most C'η by triangle inequality, since L(x) is uniformly bounded and the input rail dimension is three. More explicitly the difference of the two dilations on unit vectors is bounded by η by using the same noise isometries and deferring readout in orthogonal outcome registers. Summing squared column errors over the three rails and averaging over register inputs costs at most 3η² before the bounded slack factor.

The MCL4 implementation has head excess O(δ) from its pinched pass bound and overlap error. Hence the added head loss is O(η√δ+η²). The cross block has trace norm O(δ) and costs O(δη) by dilation continuity. The selected tail has weight O(δ²), and unselected sectors retain their separate exact baseline protocol, requiring no waiting code. Therefore a small enough a preserves a fixed positive fraction of MCL4's linear gain. Choosing T a sufficiently large constant times √L δ^(−1/4) meets the caps and proves SCD1.

For clarity even the mean energy at storage need not blow up due to off-target tails. The integrated perturbation norm in each gate is bounded, and the commutator with the level-index operator J=diag(j) is bounded by |u|. Thus the final ||Jψ|| is O(L) for low-level inputs. To improve this crude estimate, the interaction-picture Dyson series has total norm parameter ≤C L and its order m changes level by at most m. Above B L for a sufficiently large fixed B the J-weighted tail is bounded by Σ_{m≥BL−J₀} (m+J₀)(CL)^m/m!, exponentially small in L, where J₀ is the fixed input cutoff. Below BL the weighted difference from the ideal code is at most BLη=o(1). These norm bounds apply also with inert references. The MCL1 mean order is preserved at the start of waiting. Energy consumed during control is not determined.

## Next decision

The bounds leave a real gap. Test whether higher-order resonances obstruct shorter synthesis or can be cancelled with one spatial waveform. Independent addressing, infinite precision, source preparation, response delay and device feasibility must remain distinct. Priority OPEN.
