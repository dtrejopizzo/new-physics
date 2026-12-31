# CLOSED · Occupation on a finite directed cascade

## Record check

[556-1](../phase-556-transit-field-action/FINAL-MEMO.md) reopens for fixed spatial support. [Search limits](bibliography/README.md). Constants and test pulse selected after design. No priority claim.

## SDA1 · PROVED · Sharp spectral occupation operator

Use the static forward-plus-return comparison of [TAB2](../phase-545-terminal-absorption/FINAL-MEMO.md), with identical terminals on all exits. Remove static edge connections by the SFC3 primitive gauge. On each finite edge e at coordinate x, let F_e(k,x) and G_e(k,x) map incident channels to forward and returning plane-wave amplitudes including propagation phases. Obtain F by multiplying the lossless mixers and delays from the input. At the terminals multiply the forward vector by r=(k−32)/(k+32), then propagate backwards with reverse mixers and positive travel lengths to obtain G. Include all vacuum ports in the scattering matrix. Fix measurable perturbation regions I_e on these edges and let ℓ_e be their lengths. Write U_e=F_e+G_e and V_e=k(F_e−G_e), the latter for static covariant momentum P. For X=U or V define

    D_X(k) = (32/k) Σ_e ∫_{I_e} X_e(k,x)* X_e(k,x) dx.

For incident amplitudes f(k) normalized in dk on a positive compact band, the integrated squared norm on the regions over the entire time line of Φ or PΦ respectively equals ∫ f*D_X f dk. Indeed each field is the integral of X_e f exp(−it k²/64) dk/√(2π). Changing variable to energy and applying temporal Plancherel contributes the reciprocal velocity 32/k once. Integrate the nonnegative result over the regions. Static gauge phases drop out. This uses the extended comparison solution, not evolution backwards from an absorbing boundary quench.

The optimal uniform squared norm for arbitrary incident packets in a fixed input subspace is the essential supremum of the largest eigenvalue of the compressed D_X. The upper bound follows pointwise. For the reverse, approximate the supremum within any positive tolerance on a positive-measure set. A countable dense set of unit vectors suffices to approximate the pointwise Rayleigh quotients, so one fixed vector works on a positive-measure subset. Normalize its indicator there. Ancillas tensor the form with identity. The constants need not be optimal for fixed PCM envelopes or a finite time interval.

## SDA2 · PROVED · Path length instead of total length

Let L be the maximum sum of ℓ_e along a directed path from any entrance to any exit. At fixed k and unit input, the squared forward amplitudes are a nonnegative unit flow: each vertex preserves total squared amplitude, including interference among inputs. Decompose into paths by following positive edges to an exit and subtracting the minimum flow along that path, exhausting at least one edge each time. Acyclicity prevents residual circulations. Hence the length-weighted sum is at most L. The reverse flow has mass |r|² and the same maximum length. Triangle inequality in the direct sum of region spaces gives

    D_U ≤ (32/k)(1+|r|)² L I,    D_V ≤ k² (32/k)(1+|r|)² L I.

Dropping the reflected term without a bound would miss cross terms. For a complete layer of equal lengths and zero reflection the first bound is attained, since the whole unit flow crosses once. At k=32 reflection vanishes and nearby packets approach this value by continuity. A single wire with successive disjoint regions adds their lengths exactly in the forward term. Thus a width penalty is unnecessary but replacing L by the largest individual segment generally fails.

## SDA3 · CONDITIONAL · Localized field budget

Keep the [TFA1](../phase-556-transit-field-action/FINAL-MEMO.md) regularity and assume a, its spatial derivative and scalar potential V vanish outside the fixed regions. Let A(t), B(t), C(t) be their respective spatial supremum norms. On the signal band [31.999,32.063] put K=32.063. By SDA2, both the spacetime norm of the local field and that of its momentum divided by K are at most 1.002√L. Applying Cauchy–Schwarz in time separately to the two source terms in TFA2 bounds the emitted amplitude change for comparison input by

    D_loc = 1.002√L [2K ‖A‖₂ + ‖B+A²+64C‖₂]/64.

The norms are on the observation interval. This compares to a static known packet before perturbation, so frequency conversion in the perturbed output is allowed. One can take the smaller of this bound and TFA2 in any admissible interior gauge, recalculating support each time. The projected-input allowance 2b remains. This is an upper bound on measurement disturbance. Local occupation alone cannot determine it, since a nonzero compact pure gauge can have identical records to the static model.

For a concrete stress test use a unit interval in each of any number of parallel label guides at one layer, so L=1. Take V=0 and a=α sin²(πx) sin²(π(t−t₀)/τ) there in local coordinates, zero outside, with α=8·10⁻¹³ and τ=10¹⁰ contained in the observation interval. Endpoints have vanishing first derivative. The temporal envelope has squared integral 3τ/8, B≤πA and A²≤αA. The [exact check](checks/dwell.py) gives D_loc below 52 parts per billion. The earlier uniform expression in this same gauge is at least 33/4000 from its linear A term alone. Their ratio exceeds 40000. This compares sufficient bounds, not observed disturbances. No pulse timing relative to the packet peak was assumed.

With other assumptions of TFA3 unchanged, 4(D_loc+2b) is below 720 ppb and [AFG1–2](../phase-555-adaptive-flux-guard/FINAL-MEMO.md) still apply. The example uses normalized units and ideal guides. It supplies no measured device bandwidth or many-body robustness.

## OPEN

The all-time bound loses the relative timing of wave and pulse. Determine whether the finite-window occupation kernel admits tight bounds on the physical family without access to its unknown phase.
