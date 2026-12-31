# CLOSED · An unconditional transfer curve for a sea-loaded receiver

## Record check

[255-1](../phase-255-disturbance-frontier/FINAL-MEMO.md) reopens on continuous rails. Use [CACT1](../phase-085-capture-action/FINAL-MEMO.md) for the passive dilation and [DTW1](../phase-121-detuned-windows/FINAL-MEMO.md) for the drive convention. [Search](bibliography/). Priority OPEN.

## SLD1 · PROVED · Two distinct capture errors

Use two independent chiral CAR rails on the time line with negative frequencies occupied and positive frequencies empty at zero temperature. One normalized positive-frequency packet f carries a dual-rail qubit S, initially maximally entangled with an isolated reference R. Work in a dimensionless aperture [0,1] of physical duration T. With Fourier kernel exp(−2πiνt), write P₋,P₊ for the frequency projections. Each rail has the same terminal annihilation row g supported in the aperture, with an independent empty register input completing its norm. Set

    η=‖g‖²<1, a=‖P₋g‖², τ=|〈g,f〉|² ≤ η−a.

Only the dot pair is retained. The signal input is independent of all unused modes. For a pure rail spinor rotate both rails into that spinor and its orthogonal complement. The seas and loading transform identically on both rails. The two dot occupations are independent with probabilities a+τ and a: the occupied spinor is a Slater extension by f, the other rail is unchanged, and the disjoint number projectors factor. Number symmetry removes coherences between distinct local charges. Thus the one-charge block on any signal density ρ is

    τρ + (p−τ) I/2,     p=τ+2a(1−a−τ).

Indeed its two eigenvalues are (a+τ)(1−a) and a(1−a−τ). Vacuum and double probabilities are (1−a−τ)(1−a) and a(a+τ). These scalar branches are independent of the signal. Linearity on the span of pure states proves the channel identity also with R attached. On the Bell input the one-charge block is τ P_Bell+(p−τ)I/4. A nonzero finite-duration g has strictly positive mass on both frequency halves: its Fourier integral extends to an entire function by bounded support and would vanish identically if zero on an interval. In particular zero sea loading is impossible at finite aperture. The optimum overlap at fixed g uses f=P₊g/‖P₊g‖. This assumes source shaping and does not require a positive-frequency packet to have compact time support.

## SLD2 · PROVED · Exact fixed-loader frontier

After loading allow any code-controlled channel within the one-charge sector as in SDF1. The other sectors are one-dimensional flags with zero readout score, kept in the output. No access to outgoing fields, purification or R, no recharge or charge mixing. Charge-preserving dilations within the pass block may use fresh fixed-charge work registers. The disturbance is half the trace norm distance on dots and R for the central code input from the original pure Bell state embedded in charge one. It includes loading and local processing. The transfer is unconditional L, with pre-pilot cosine L/2.

For τ>0 define

    δ₀=1−(p+3τ)/4,    δ_full=1−p/4.

Below δ₀ no channel is feasible. For δ≥δ₀ the maximum is p times the SDF3 function of e=min(3/4,(δ−δ₀)/τ), namely (1+t)√A with A=(1−t²)/(1+2t+2t²) and e=(A+2−2t)/4. Here the factor p multiplies the whole function. When τ=0 the minimum budget is 1−p/4 and the maximum there is p, including zero for an empty pass.

Indeed the code and Pauli twirl of SDF3 preserves L, cannot increase disturbance and leaves the failure sectors unchanged. The twirled pass output is Bell diagonal, with target weight (p−τ)/4+τ(1−e) for central nonidentity Pauli weight e. The total distance is exactly one minus that weight because all other components are orthogonal to the target. The pass marginal is maximally mixed before processing, so SDF3's polar construction gives the attainable score scaled by p. No postselection is used.

## SLD3 · PROVED · Peak and slew supremum with unbounded carrier

Take matched sources and real coupling β with endpoints zero, |β|≤B and |β'|≤D almost everywhere, absolutely continuous. The one-dot Markov model with constant detuning m cycles per aperture gives

    g(t)=exp(2πi m(1−t)) β(t) exp(−∫_t^1 β²/2)

as the conjugated input row for the sign of DTW1's evolution. Choose the sign of m so the Fourier shift is positive. Then η=1−exp(−∫ β²), τ=η−a and p=η+(1−2η)a. Define

    β*(t)=min(B,Dt,D(1−t)),   η*=1−exp(−∫ β*²).

Assume η*≥1/2 and B,D finite positive. Every feasible envelope has η≤η* pointwise in the action comparison. For η≥1/2, p≤η, and for η<1/2, p≤2η(1−η)≤1/2. Thus p≤η*. For 0≤e≤3/4 the required disturbance obeys

    1−p/4−τ(3/4−e) ≥ 1−η*(1−e).

Consequently at any δ>1−η* the exact supremum is the SLD2 formula evaluated at p=τ=η*. It is approached by β* and increasing positive carrier shift since the negative spectral tail tends to zero. Continuity at the clipped endpoint suffices. At or below 1−η* no finite carrier is feasible because δ₀=1−η+a(1+η)/2 for matched loading (the zero row has distance one). This supremum does not price unlimited carrier energy, a hard spectral cutoff or source synthesis.

## SLD4 · CONDITIONAL · A finite control witness

Under the same ideal continuum dynamics choose β=4 sin(πt), m=−64, and a one-pole coupling drive 0.1 β'+β=u. The drive has magnitude below 5.26 with possible endpoint command jumps. Physical peak tunnel rate is 16/T, coupling slew below 13/T^(3/2), pole time constant 0.1T and absolute detuning 64/T in cycles per second. The action is 8. The zero-detuning row has squared derivative norm at most 8π²+320 by dropping the squared attenuation factor from (β'+β³/2)², integrating the cross term to zero and using the sine sixth moment 5/16. Zero endpoints permit extension by zero in H¹. Plancherel bounds a by (8π²+320)/(2π·64)². With the matched positive-frequency source and t=17/20 in the variational formula, the [rational check](checks/sea.py) certifies δ<0.095 and L>0.477 using p≥η−a and δ≤1−η+a+e. This is transfer in the specified score, not a probability of identification or a comparison to classical bypass.

## OPEN

Price source mismatch and finite carrier together, and test finite temperature and achievable post-capture gates. The normalized controls are not a calibrated device. The two-rail Bell resource and central disturbance task differ from the uniform phase trial of FPT1.
