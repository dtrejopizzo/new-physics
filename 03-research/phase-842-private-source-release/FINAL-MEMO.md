# CLOSED · Phase cycling before a common single-contact release

## Record check

[841](../phase-841-private-disk-certificate/FINAL-MEMO.md) PDC1–4 price an ideal secret disk rotation. [822](../phase-822-distributed-actuation/FINAL-MEMO.md) supplies the oscillator displacement method. [839](../phase-839-finite-band-terminal/FINAL-MEMO.md) supplies the finite-memory inverse. Here the signal must already be stored in three source dots. This is not an inline gate on an arbitrary arriving electron. [Priority limits](bibliography/).

## PSR1 · PROVED · Key transfer and a sufficient leakage tolerance

Use a single electron in the [836](../phase-836-edge-grating/FINAL-MEMO.md) disk density on three degenerate source levels, identified in order with the sine bins. Choose the fair role and fourth-root key q=exp(iθ) as in PDC1, |θ|≤π. Disconnect the port. Put N=diag(0,1,2) on the single-electron source. A fresh oscillator in a real coherent state α=θ/(2λ), λ=1/5, drives exp(iλ N tensor (a+a*)). In the rotating frame use generator −λ N tensor (a+a*) times a nonnegative unit-area sin² envelope of duration four, peak 1/2 and peak derivative π/8 in the FBT units. The quadrature is sqrt(2) times position on its maximal multiplication domain, self-adjoint there. Each nonzero block has that domain, the zero block has full domain. The envelope bounds the coefficient, not the norm of the unbounded generator. Initial mean oscillator quanta are at most (5π/2)²<62 per shot, excluding refresh and drive losses.

On branch n this is displacement by iλn. Commuting the initial displacement through it gives phase exp(2iλαn)=q^n and a final common displacement by α. Split the oscillator after interaction with vacuum, leaking intensity fraction l to the receiver and tracing out the rest. The dump displacement disappears under trace. The remaining key-dependent displacement is exactly simulated by injecting a coherent state of amplitude sqrt(l/(1−l))α into the unused splitter port instead of vacuum, by the linear transformation of displacement operators. This identity holds jointly with the electron. Replacing that input by vacuum costs at most

    sqrt(1−exp(−l α²/(1−l))) ≤ sqrt(l/(1−l)) |α| < 1/4000

in trace distance for l≤10^(−9), by coherent overlap. The resulting ideal operation is the private rotation followed by a common channel, including the residual source-probe correlations. This is not a bound on total correlations with the electron. Allow an additional conditional trace-distance budget 1/4000 for source preparation, memory and other unintended tags combined, compared to the prescribed fresh source and common environment. Contractivity and the triangle inequality meet PDC2. The role and key must not otherwise be disclosed. The bound is sufficient, not a measured isolation level.

For the gain calculation discard the oscillator outputs in the receiver. Adjacent coherences are multiplied by exp(−λ²/2)>0.98 by the overlap of the two conditional imaginary coherent states. Thus this common channel simply scales the disk radius for the nominal contact. A receiver using the leaked port need not have this gain, though the PDC2 false-issue bound still applies under the preceding trust budget.

## PSR2 · PROVED · Release without reversing the sea

In the [839](../phase-839-finite-band-terminal/FINAL-MEMO.md) lab model take the filled [−100,0) band and empty positive continuum up to 100, apart from the source electron stored separately. Write U for the isometry from the source coordinates onto the three real sine bins. For R=1024 use the even STS1 taper χ_R through radius R with four additional units on either end. Let H be the time Fourier map with sign minus on the band, extended by zero in energy before Fourier transformation. Put K_R=H*χ_R H and η=17/20. Construct the auxiliary FBT1 loader with terminal line row sqrt(η) U* K_R on [−1028,1028]. The same Plancherel bound holds on every cut. All FBT2 peak, slew and action bounds hold because the taper derivative, band support and row norms are unchanged.

Use on the actual source the waveform −conjugate(b(−t)) of this auxiliary loader. In the interaction picture h_(−t)=conjugate(h_t), so the new skew generator is minus the entrywise conjugate of the time-reflected old one. Reversing the ordered product gives the transpose of the old unitary in the energy and dot bases. Since K_R has real symmetric kernel by evenness and U is real, the outgoing line column from the source is exactly

    C = sqrt(η) K_R U.

This transposes a designed one-body map, without any inversion of the populated many-body input. The source remnants are isolated and discarded, never conditioned on. The same port acts on the sea in all roles. With a product preparation the outgoing line covariance is CρC* plus a common background from scattering the sea, by block multiplication. The input sea is not assumed unchanged. These statements hold for finite occupied projectors and pass to the filled band for all finite output occupation expectations by strong convergence as in FBT3.

Place the receiver at dimensionless distance 1100 downstream and center its FBT2 pulse at time 1100. Its contact vector is h_(t−1100) by translation. Thus the two contact intervals are disjoint, the receiver starts at 1072, and its interaction-picture row is exactly the original Y. The oscillator pulse ends before release begins. The two contacts use the same free line and no other propagation model. Band projection precludes a strict relativistic locality claim. Repetition requires fresh seas, sources and resets.

## PSR3 · PROVED · End-to-end gain and scope of the marginal test

In time each normalized sine bin has modulus ≤2 sqrt(π)/|t²−π²| by direct integration. For a unit combination, Cauchy–Schwarz bounds the squared tail beyond R by

    8π / [R³(1−π²/R²)²] < (1/6000)².

Thus ||(K_R−I)U||≤1/6000. In the nominal receiver write T for the unitary change from bin coefficients to trine coefficients. By FBT3 the actual three-dot transfer Y C differs from η T by at most η(0.018+1/6000), since ||Y||≤sqrt(η). For the root-report diagonal unitary the sandwiched signal observables differ by at most 2η²(0.018+1/6000). Pairing against a trace-one disk density and taking antipodal differences bounds the response perturbation by the same amount. The sea gives only a constant offset. The real demodulated gain after oscillator dephasing therefore exceeds

    0.98 η² [1/2 − 2(0.018+1/6000)] > 0.32.

The 100000-shot PDC3 power and risk bounds therefore hold for this nominal two-contact receiver under the stated 1/2000 total allowance: abstention below 10^(−10) and expected squared disk error below 0.0012. The response-independent joint false-issue bound remains 0.033. No phase drift budget from DCT1 is stacked onto this gain.

For the narrower marginal comparator that gets the excess one-particle subnormalized law CρC* and a null flag for missing mass, replacing C by sqrt(η)U costs at most 2η/6000 in total variation, including the flag (trace norm difference at most 2η/6000 and missing-mass difference no larger). The ideal law is blind by EDG2. This is an additional approximation charge. With total per-shot variation ≤1/2000+2η/6000 the PDC2 marginal pass bound still falls below 10^(−200): the projected gap exceeds 0.22 and 100000·0.22²/8>600. This does not model access to all joint sea coincidences or to source remnants.

## OPEN · What remains trusted

The initial three-level state, absence of a role tag outside the allowance, weak tap and the common emission path are assumptions. A copy of the classical source selection would defeat this guarantee by PDC4. The model does not provide a meter for that copy. Nor does it price a real oscillator reset or establish an advantage over all coherent three-mode receivers. Next test an independent leakage monitor or a source design with no external role selector.
