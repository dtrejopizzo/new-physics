# One record for a delay test and calibrated phase recovery
## Record check
[Design](DESIGN.md), [screen](bibliography/), [VP](../phase-2374-vacancy-probe/LAW.md). Unlike [090](../phase-090-drifting-complex-gain/) the gain can depend on the realized past and the fresh role is randomized. Unlike [1301](../phase-1301-calibrated-phase-risk/) estimate one continuous late phase and test the same record for a causal constraint. Constants selected after design.

## PC2375A · CONDITIONAL · Timing and cost
Use VP with a=1/4, d≤1/2 as faster null, unshifted n=1 and fixed early hopping bit. The late mode starts at 3/4. VP's integral gives ideal contrast C=.175537109375. The normalized early and late restrictions remain independent of the plane in the required sense because no nonzero affine profile vanishes on an open interval. Each of N=100000 fresh shots uses three prepared modes (holes allowed), one bit and private independent choices: R=0 reference or R=1 science with equal probabilities, θ uniform on the four quarter turns. Apply exp(i(θ+Rφ)N_h) at the source, where N_h is occupation of the late mode and z=exp(iφ) is the unknown reproducible phase. A reference bypasses the unknown phase while retaining the same apparatus. The role counts are random with expected 50000 each. No extra shots or discarded records. Phase insertion is local in the late interval and may require buffering before delivery. This is a controlled encoding experiment, not recovery of an arbitrary unknown packet.

## PC2375B · PROVED · Preparation law
Condition on all previous records. Any common pre-rotation state, including entanglement with memory, and any common downstream binary measurement give
    E[2Y−1 | R,θ,past] = b_i + Re(g_i exp(iθ) z^R)
because the unitary is (1−N_h)+exp(i(θ+Rφ))N_h. Expanding the two projectors yields only the constant and conjugate first harmonics. Arbitrary common preparation and readout drift therefore change the predictable real offset and complex gain. On the null g_i=0 by disjoint support of the late rotation and early pullback. Allow additional setting-dependent probability deviations ≤.001 on each branch, including imperfect bypass, leakage or differential preparation. This is a separate apparatus promise. A sufficient condition is that input trace distance plus readout effect norm error sum to ≤.001 relative to the common model after intended phase insertion, by contractivity and the triangle inequality.

For power and forced risk require |G|≥.15 pathwise for G=Σ g_i/N. This does not require knowing its angle. For example common pre-rotation trace distance plus effective readout effect deviation from ideal ≤.006 per shot suffices: each signed mean changes by ≤.012 so four-angle extraction changes g by ≤.024. This condition includes the effective channel in the pulled-back readout. These are assumptions, not experimentally measured tolerances.

## PC2375C · PROVED · Interleaved calibration
For role j let W_ij=4 times its indicator times exp(−iθ)(2Y−1), and H_j its average over all N. Averaging over both private choices gives conditional mean g_i z^j plus an error of modulus ≤.004. For any unit direction, W_i0 projected onto it has conditional second moment 4 by the four angles and fair role. The centered increment has absolute value ≤8. Hence for the centered reference average M,
    Pr(|M|≥t) ≤ 8 exp(−N(.9t)²/(2(4+8·.9t/3))).
Indeed one of eight equally spaced directions captures at least cos(π/8)>.9 of its norm. For each direction, expand the conditional exponential of a centered increment for 0<λ<3/8. Bound absolute moments of order k≥2 by 4·8^(k−2) and use k!≥2·3^(k−2). Iteration gives log moment bound N·4λ²/(2(1−8λ/3)); Markov at λ=.9t/(4+8·.9t/3) gives the display. Thus |G| lies within .044 of |H₀| except with probability below .00001 (t=.04). This is an unconditional confidence statement about a realized predictable average.

## PC2375D · PROVED · Joint decision
Declare evidence against all stated faster nulls if |H₀|≥.10. False positives require |M|≥.096. Under the gain promise false negatives require |M|≥.046. Each probability is below .00001 by C. The test uses the reference portion alone, so the unknown phase need not be favorable. The aperture change from VP weakens the excluded delay range from .8T to .5T in exchange for contrast.

## PC2375E · PROVED · Forced continuous estimate
On a positive decision return the projection of H₁/H₀ onto the closed unit disk. Otherwise return zero. For H₁−zH₀ the predictable error has modulus ≤.008, and the martingale part has second moment ≤16/N because the uncentered per-shot difference has modulus exactly four and centered differences are orthogonal. Projection cannot increase distance to z. Thus on the target class
    E|estimate−z|² ≤ (4/√N+.008)²/.10² + .00001 < .043.
This uses an unconditional second moment, not a ratio of conditional expectations. Both guarantees use the same shots. For the exact null experiment with no differential leakage the early transcript is phase independent by induction for a fixed apparatus and source independent of φ before insertion. Its minimax disk risk is one by averaging over uniform φ and using the zero estimate. This comparison is limited to the early record, not all marginal benchmarks.

## PC2375F · NO-GO · Differential phase
If an unknown phase offset β acts only on science then the observations depend on φ+β. The pairs (0,0) and (π,π) give identical records and opposite phasors even at ideal reference contrast. Averaging squared losses gives at least one. Thus common calibration cannot establish differential alignment. The empirical gain interval cannot verify the mismatch promise or replace the power condition by conditioning on a favorable test.

## PC2375G · NUMERICAL · Controls
[Checks](checks/control.py) verify rational geometry, concentration and forced risk margins. No hardware validation or priority claim. Source work and preparation bandwidth remain unpriced.
