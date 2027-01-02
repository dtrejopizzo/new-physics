# Loss before release and an envelope budget
## Record check
[Search](bibliography/), [CM2740](../phase-2740-causal-memory/LAW.md), [LT2739](../phase-2739-local-transfer/LAW.md). Reopen 2740-2,4,5 for storage loss. The sufficient interval was chosen after a coarse survival scan.

## SF2741A · CONDITIONAL · Resources
Four identical independent empty memories, one per lane. Keep the LT2739 unfiltered source error 10⁻⁵, independent thermal destination, ideal post-transfer additions, uniform hidden phase and 99 percent readout. Capture lasts T_c, hold lasts H, release lasts T_r. Model extra damping before release by independent empty loss ports with number decay rate λ(t)≥0. Assume these ports disconnected during release. No timing or environment records. Peak K and slew S refer to the rotating-frame amplitude k (units time^−1/2 and time^−3/2); |k|² is a rate, not electrical power.

## SF2741B · PROVED · Sharp action envelope
For a real envelope vanishing outside [0,T], with |k|≤K, |k'|≤S, action ∫k² has supremum

    A_max = S²T³/12                         if ST≤2K,
            K²T−4K³/(3S)                   otherwise.

Indeed |k|≤min(K,St,S(T−t)). Integrating the squared tent or trapezoid gives the formulas. Shrink the available interval by a small amount at both ends and convolve its trapezoid with a nonnegative smooth unit mollifier supported inside that slack. Peak and slope do not increase. Dominated convergence and downscaling realize every strictly smaller positive action by smooth compact pulses. This optimizes action alone, not overlap for a prescribed source.

Choose actions A_c=6 and A_r=32. For each duration T the caps K=8/√T, S=64/T^(3/2) permit action up to 160/3 as a supremum. Alternatively invert the displayed formula for a fixed apparatus. The two actions sum to 38 per lane, 152 across four. For carrier Ω a complex modulation adds at most |Ω|K to the laboratory slew. Total sequential time is T_c+H+T_r excluding source and readout.

## SF2741C · PROVED · Packet matching and genuine losses
The capture row from the source has modulus k(t) exp(−∫_t^Tc (k²+λ)/2) for nonnegative k, by integrating the damped amplitude equation of CM2740 with extra term −λc/2 and vacuum drive. During H the amplitude acquires exp(−∫hold λ/2). With Λ the total integrated number decay over capture and hold, squared overlap with the normalized lossless row is at least exp(−Λ)(1−exp(−6)) by pointwise comparison of positive integrands. No knowledge of the loss profile is required. The scalar transfer probability u is the squared overlap with the actual source packet after hold. For the ideal source the memory words therefore undergo independent Bernoulli thinning by u: the remaining row components see vacuum. This is exact after tracing source and loss outputs. The source error contracts through this operation.

Use the normalized lossless capture row and release column as desired temporal shapes, modulated identically in a carrier convention cancelling the coupling phases. Each baseband shape has derivative norm at most 400/T: before normalization use √T(S+K³/2), then divide by √(1−exp(−A)). A smooth frequency taper equal to one through angular detuning 10¹⁰/T, zero beyond 2·10¹⁰/T, followed by normalization costs at most 8·10⁻⁸ in norm by Plancherel and triangle inequality. Choose a positive carrier above both cutoff radii. These conservative sufficient bands are not realistic hardware specifications. Packet matching is a design choice, not an assertion for arbitrary fixed bands. Source pulses can be time translated and synchronized; keep the spatial collision tail budget of LC2738.

Since capture is contractive, u≥exp(−Λ)(1−exp(−6))−2·10⁻⁷. Thus Λ≤0.14 suffices for u≥0.85 (use exp(−Λ)≥1−Λ). For constant loss this requires λ(T_c+H)≤0.14. Release has residual exp(−32), so the whole outgoing column differs from its positive-band destination by at most √(2 exp(−32))+10⁻⁷ <10⁻⁶. The thermal excess argument of CM2740C still applies. The readout window is chosen for the new destination shape.

## SF2741D · PROVED · Exact thinned parity
For ideal source and corrected release as in CM2740E, every proper set of the four memory bits remains independent with occupation u/2 by [PS2737D](../phase-2737-parity-source/LAW.md). Put b=1−u/2. The full-vacuum probability is b⁴±u⁴/32 by summing initial weights (1±Π/2)/16 against the probabilities that every occupied bit is lost. Joint addition succeeds with probability b² by diagonal input and the two-bit marginals. Only initial vacuum leaves both arms single. Uniform phase averaging then gives logical qubit weight

    t_± = b²/2 ± u⁴/(64 b²).

All other sectors are independent of the planar input: a pre-existing signal particle makes the accepted arm double with probability determined by the input populations, while an occupied reference leaves the signal twirled. Thus t_± is the exact unrestricted directional Fisher information at the origin before aperture loss. Its ratio decreases to one as u tends to zero.

## SF2741E · PROVED · Sufficient noisy interval
For plus, the signed splitter of TE2736 has slope τ²t_+ with τ=0.99. The centered incident word law is diagonal by the equal thinning and twirl. Its ideal hit probability is t_+. The bit replacement argument of TE2736D gives second moment ≤t_++4(1−τ) by union bound. Minus information is at most t_− even with the entire field. The independent exterior in this comparison can have thermal distortion. Corrections cost D=0.000014 as in LT2739C, because only the final memory columns need rotation. Success b²≥1/4 and lane symmetry permit the same endpoint penalty P=6·2D/(1/4−D). The actual directional ratio is bounded below by

    [τ⁴ t_+²/(t_++0.04)−P]/[t_−+P].

The [rational interval check](checks/) proves this exceeds 1.05 throughout [0.85,1]. It bounds the two positive terms of t_+ separately and uses monotonicity of t_− and of x²/(x+0.04). This is a sufficient tolerance, not a critical loss. Ratios are per accepted pair, not per unit time.

## SF2741F · PROVED · Obstruction from a deadline
For perfect storage except a constant number decay λ during hold, even a perfectly matched incoming column has u≤exp(−λH)(1−exp(−A_max(T_c))). This follows from the capture row norm. If λH≥0.2 this is below 0.85 even at unbounded capture action by exp(0.2)>1.2. This only excludes the specified survival target. The bound does not show that every advantage vanishes. Loss throughout emission and a fixed physical carrier are open.

## SF2741G · NUMERICAL · Control
[Checks](checks/) enclose the full survival interval and exponential margins. B–F DERIVED. Priority open.
