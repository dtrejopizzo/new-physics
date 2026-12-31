# CLOSED · Pricing both response floors in the same model

## Record check

[Design](DESIGN.md), [scope](bibliography/), [CACT1](../phase-085-capture-action/FINAL-MEMO.md), [CPS1](../phase-110-causal-phase-swap/FINAL-MEMO.md), [WGC1–3](../phase-111-weak-gain-calibration/FINAL-MEMO.md). The capture intensity changes from 0.96 to 0.98. All bounds refer to a normalized aperture and assumed Markov controls.

## SWR1 · PROVED · Matrix capture under uniform leakage

During capture add −γI/2 to the CACT1 register generator and independent input ports with coefficient sqrt(γ)I. Set internal Hamiltonian to zero, let R be the CPS1 real two-row kernel at intensity λ, and W(x) the propagator from x to 1. For β=W^(-1)R the required equation is

    W'=γW/2+RR* W^(-*)/2,   W(1)=I,
    WW*=exp(γx)[exp(−γ) I−∫_x^1 exp(−γs) R(s)R(s)* ds].

The second identity follows by differentiation. Strict positivity of the bracket at zero is necessary and sufficient for finite action with this target row. Necessity follows by invertibility of finite-action propagation. Conversely the bracket increases in matrix order, keeping the inverse bounded, and the solution remains bounded by the displayed identity. Local existence and continuation of the smooth-in-W equation away from singular matrices then give the synthesis. For λ=0.98 and known constant 0≤γ≤0.005 the squared singular values are at least 1−γ−λ. Hence ||W^(-1)||<8.2, ||β||<17 and ||β'||<3000 by differentiating β and using ||R'||<57. The pole time T/1000 needs peak drive below 20 in units T^(−1/2). These are sufficient limits with the drive precomputed for the actual leakage rate.

Norm conservation with the added outputs gives terminal modes equal to sqrt(λ) times the desired input modes plus sqrt(1−λ) times two orthogonal noise modes. Assume the initial register and leakage inputs together are even and independent of the incident stream and signal. Their joint state may have arbitrary occupation and correlations. Thus the one-body matrix at the gate is λ times the input compression plus (1−λ) times a positive contraction. Post-capture leakage is excluded.

## SWR2 · CONDITIONAL · Simultaneous response and trust

Keep the CPS1 temperature range. Pulse area is π+u with |u|≤0.08 using the same sin² envelope, so peak and slope are at most 2(π+0.08)/T and 2π(π+0.08)/T². Assume stable signal dephasing before readout with coherence modulus at least 0.95. Its phase together with a common planar detector rotation has absolute value at most 0.10 radians. Assume exact carrier mixing and independent symmetric flips on the two bath counts, on the Z count and on the two signal parity counts, each probability at most 0.002. Require equal flip rates on the two carrier counts and a stationary response across inference and calibration. Source isolation, tags and the other CPS1 controls are retained.

The branch statistic before counting is the expectation of half the difference between the carrier imbalance and its gate conjugate. Its one-particle matrix has norm at most one. In the real e,o basis the incident off-diagonal is purely imaginary, since the symmetric part of the centered multiplier is half identity. The imbalance is the imaginary hopping, and its orthogonal real hopping has zero incident expectation. The controlled rotation therefore gives (1+cos u)/2 times the initial carrier contrast on the desired fraction. The arbitrary noise fraction contributes at worst −(1−λ) since the difference observable is traceless with opposite eigenvalues, also after second quantization. Equal carrier flips scale the difference and the Z flip scales it again. With δ the CPS1 tail bound this gives

    b ≥ [λ(1−2δ)(1−0.08²/4)−(1−λ)] 0.996² > 0.94.

For phase readout let p be the actual even-mode occupation. Multiplication by its sign leaves the coherence factor 1−p+p exp(−iu). Either endpoint of this convex combination has real part at least cos(0.18) after the common phase. One bath and two signal bit flips scale the correlation. Thus

    Re G ≥ 0.95 (1−0.18²/2) 0.996³ > 0.90.

The [exact check](checks/) verifies the same resource point for both inequalities. A fixed rotated planar observable still anticommutes with Z. Independent symmetric flips shrink the two coordinates and preserve the common-parent disk. Independent signal dephasing can be included in the common output channel. WGC1 still bounds the intrinsic discarded coherence since these branch flips only reduce its measured contrast. Consequently the WGC2–3 ledger applies under the stated assumptions.

## What remains

These controls do not certify a laboratory device. In particular the inverse drive needs a known leak rate, storage after capture is isolated, and the model excludes outcome-dependent electronics and tag leakage. At λ=0 the port state alone may have zero contrast. A biased common-mode readout error need not shrink the disk and must not be absorbed into the symmetric flip model. Next test control uncertainty or obtain an experimentally sourced resource comparison.
