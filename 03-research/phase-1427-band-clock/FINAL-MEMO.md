# CLOSED · Overlapping sources and local capture
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1426-3](../phase-1426-separable-frontier/FINAL-MEMO.md) at r=−0.90. Unlike [438](../phase-438-nyquist-exchange/), prescribe the time ports first. All comparisons use the same fixed capture map. The control may optimize every slot-separable effect on its outputs including flags. No optimization over capture subspaces or observation of unused field modes.

## BC1427A · PROVED · Whole-train transfer
Use the linear chiral field CAR over L²(R), frequency ν in cycles per time, synthesis exp(−2πiνt), energy hν relative to the sea. Give each triple its own interval of length T with the inherited clock pauses. In local time u in (0,1) take the three normalized capture columns

    g_j = C T^(−1/2) sin^16(πu) exp(−2πiju),   j=65,82,99,

zero outside, C the inverse L²(0,1) norm of the taper. The squared taper has integer harmonics through 16, so spacing 17 ensures orthogonality. Disjoint intervals complete an isometry G with m≤303000 columns. With B the spectral projection onto [1,163]/T each column satisfies

    ||(1−B)g_j|| ≤ ε=(8/64)^16.

Indeed the demodulated extension has weak derivatives through order 16 in L² since traces through order 15 vanish. Its periodic polynomial has harmonics through 8, hence derivative norm at most (2π8/T)^16 by Parseval. The omitted frequencies are at least 64/T from the carrier. Plancherel gives the claim. Capture modes have RMS frequency ≤107/T by the first derivative estimate, without a hard frequency cutoff.

Prepare instead in the columns of F=BG(G*BG)^(−1/2). The omitted Hilbert–Schmidt norm squared is ≤mε²<1, so F exists and is isometric. These compact-band waveforms extend to entire functions by direct Fourier integration. They overlap on every open time interval up to isolated zeros. Use the full post-channel 1413 output density on F with its classical flags, filled negative frequencies and empty remaining positive modes. Failures can be padded with vacuum and discarded according to flags. This specifies a state preparation assumption, including the interacting occupation law. It does not derive that law from propagation of the sea.

To compare actual G ports to ideal F ports, diagonalize G*BG. In the common rotated coordinates the overlaps are cos α_i equal to the positive square roots of its eigenvalues. Orthogonal two-planes rotate F to G, with identity on coincident directions. Then Σ sin² α_i≤mε². The finite CAR unitary implementing the rotations acts on each plane by identity in charges zero and two and the rotation in charge one. Its norm distance to identity is bounded by telescoping by Σ 2 sin(α_i/2) ≤ 2mε. This even unitary fixes the complementary algebra and implements the column map also in the original coordinates. For any state, including one with flags and an infinite sea, conjugating by this unitary changes probabilities by at most its norm distance to identity (apply the vector pure-state distance bound in a cyclic representation). Thus every complete record has total variation distance ≤2mε<10^−8 from its ideal law. Pullback keeps port indices and hence the cut for separable effects. All slots are included together, without a leakage independence approximation.

## BC1427B · CONDITIONAL · Uniform finite risk
Assume the only extra calibration uncertainty is a fixed rotation Rδ of θ=(x,y) before known sign programming, |δ|≤0.005 radians, with no phase side channel. Retain all [1413](../phase-1413-common-attenuation/FINAL-MEMO.md) clock assumptions. Clip both receivers' reports to the radius 0.1 disk, reducing squared loss and bounding it by 0.04. In the ideal experiment the clock estimates Rδθ with root mean squared Euclidean error below 0.01161. Minkowski adds at most 0.1|δ| for the original target. Transfer bounded loss by BC1427A. For the control fix δ=0 and transfer its ideal minimax floor in the opposite direction. Thus

    clock worst risk ≤ (0.01161+0.0005)²+0.04(2mε) < 0.000146653,
    separable minimax risk ≥ 0.000160366−0.04(2mε) > 0.000160365.

The guaranteed reduction exceeds 8 percent. [Arithmetic](experiments/local.txt). No pilot cost is included for provision of this tolerance.

## BC1427C · NO-GO · Unreferenced drift
Post-design falsification. If both offsets δ=±d with d=0.13 radians are allowed, take targets R_{∓d}(0.1,0) with corresponding offsets ±d. They induce identical laws even on the full coded field. Averaging squared errors costs at least a quarter of their squared distance, 0.01 sin² d ≥ 0.01(d−d³/6)² > 0.000160366. This rules out retaining the small-drift absolute certificate without reference data. It does not order the two receivers at large drift.

The finite capture intervals do not bound preparation latency. Exact positive-band inputs require tails outside the experiment. The abstract capture kernels also require a coupler synthesis check. Next price phase reference samples inside the clock budget with a specified pilot channel. All gates OPEN.
