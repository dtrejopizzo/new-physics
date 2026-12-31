# Causal emission and the price of conditioning the incident sea

## Record check

[Design](DESIGN.md), routes 241–243, [258](../phase-258-causal-source/FINAL-MEMO.md), [1035](../phase-1035-compact-source-leakage/FINAL-MEMO.md), [ID](SHARED-SEA.md), [HZ](MIXED-STORAGE.md), [HH](SWITCHED-COUNTS.md), [screen](bibliography/). Replace the packet swaps in [IH](EDGE-TRAIN.md). The upstream drain, finite-energy rolloff and undrained covariance bound were selected after analysis. Priority OPEN.

Use the same eight chiral lines, n=50000 slots at period 12, retarded unit capture time T, no return paths. Keep HZ storage and the mandatory .8 vacuum collection efficiency on both sides. The independent class has arbitrary aperture rows local to each source, five total, fixed before reading the pair, arbitrary within-pair POVM and only classical feedforward across slots. No auxiliary source or drain output is accessible. Assume independent prepared logical dot pairs, reset between slots and ideal wide-band linear ports. The input prior to any drain is the sharp negative-frequency sea.

## AP1827II · CONDITIONAL · A causal source with finite response

Use q=C sin⁶(πt) of unit norm on [0,1] and carrier 256 in angular units. Apply 258 CSC2 in parallel on all eight rails, source survival d=10⁻⁷, detector efficiency .8. The source rotating coupling is β=y/sqrt(H), y=sqrt(1−d)q, H=d+∫_t^1 y². The matched detector uses reversed time with d replaced by .2. Rail combinations precede detection. The emitted column is sqrt(1−d) times h=q exp(−256it) up to a known phase. Its normalized mass outside [128,384] is at most (6π/128)^12<10⁻⁹ by the sixth weak derivative norm and Parseval. Exact positive support is relinquished as required by compact emission. This controls the signal column only, not all excitations of the scattered sea.

For either port bound |y^(j)|/sqrt(H) by 17,2040,255000 for j=0,1,2. On the first half H≥1/2 and C<3. For z=1−t≤.05 use sin(πz)≤.16 and differentiate the six factors, bounding by 3(6π)^j .16^(6−j) times 3163. In between, concavity gives H≥zy²/13 by integrating the sixth power squared along the chord to zero. Also |y'/y|≤6/z and |y''/y|≤30/z²+6π². Differentiating β gives derivative bounds v=2040+17³/2 and a=255000+3·17²·2040/2+3·17⁵/4. Thus the pole command β+.01β' and its derivative are bounded by 63 and 28000 in units T^(−1/2) and T^(−3/2). The pole starts and ends at zero. No bound on laboratory carrier generation follows.

## AP1827IJ · CONDITIONAL · Controlled risk without any drain

By CSC1 the matched row has source transmission η=.8(1−d) and bath coefficient squared .8d, including source scattering. The five normalized residual modes per slot after adjoining empty detector inputs are orthonormal, also across slots by disjoint contact intervals. Their expected total occupation is at most p=5·.8d/(1−η). Condition throughout on private settings when forming these rows. Vacuum on the residual modes gives precisely the HZ channel. Each local report effect pulled back onto residual modes commutes with their total number: all couplings, counts and storage maps are gauge covariant and the local source has fixed charge. Thus each slot's residual vacuum test may be inserted without changing the record law. The tests are mathematical decompositions only.

Relative to independent vacuum residuals the marginal mean shift is ≤8p and second moment increase ≤16p by report norm ≤4. In two different slots the probability of both tests failing is ≤p²: bound by the product of number operators in expectation and use the quasifree identity E n_i n_j=C_ii C_jj−|C_ij|² for distinct orthogonal rows. The relevant state is the incident environment plus empty ports, not the logical input. Center each report by its ideal conditional mean at fixed settings. The expected inner product of these centered reports vanishes if either slot is vacuum, since that factor is pure and the local source inputs and controls are independent. Otherwise its magnitude is ≤64. Subtracting the product of mean shifts gives absolute covariance trace ≤128p². Averaging independent settings gives the same bound since each local marginal depends only on local settings.

With b=.00183+8·.0001+6·.00015 bounding HZ bias, the scaled risk of the projected mean is at most

    3.93 + 16p + 16(1+b)p + n(16bp+64p²) + 128n p² < 3.94.

This uses the HZ preprojection bound and needs no clustering or minimum guard beyond local hardware timing. It works for any common gauge-invariant quasifree input. Interacting environments would require a separate joint failure bound.

## AP1827IK · CONDITIONAL · Unrestricted temporal rows on a conditioned line

Before each source put three stationary two-port stages in cascade. Each couples two levels by hopping a=32/√2 with amplitude damping a on each into its own line. Specifically the internal equation has drift −aI−iaX, input coefficient sqrt(2a)I and output input minus sqrt(2a) times the internal amplitude. Each second input is an independent empty wide-band field. Fourier inversion of the two-by-two system gives through amplitude −ω²/[(a−iω)²+a²]. The drift is stable and the flux identity follows by differentiating internal squared norm. In stationarity the downstream occupation is therefore

    1_{ω<0} [ω⁴/(ω⁴+32⁴)]³.

This modifies the sea equally for both strategies. It costs 48 levels and 24 vacuum inputs across the eight lines. With κ=32 the steady missing particle flux per line is bounded by ∫₀^∞ 3 min(1,(κ/u)⁴) du/(2π)=2κ/π. The corresponding hole energy flux is ≤3κ²/(2π)<512 in ℏ/T² by inserting u. This prices removed occupations only. Maintaining empty continua, startup and source reset are unpriced. A single Lorentzian loss tail proportional to u⁻² would instead give logarithmically divergent hole energy on this ideal line.

At positive separation s the off-diagonal kernel is the oscillatory integral of exp(ius)[u⁴/(u⁴+κ⁴)]³ over u>0 divided by 2π. Insert Abel damping exp(−εu), rotate to arg u=π/8 below the nearest pole, then remove damping by domination. For fixed ε the connecting arc vanishes exponentially. On this ray the rational modulus is bounded by (|u|/κ)^12. Each exponential across slots k apart factors into a rank-one kernel with nuclear norm ≤exp(−|u|(12k−1)·3/8) since sin(π/8)>3/8. Integration and ID give full input record distance from independent windows bounded by

    D=16n·2·12!/[6κ^12(11·3/8)^13],

using Σ k⁻¹³≤2. Local source operations preserve this comparison. In the independent experiment move mandatory loss before the passive source unitary by adding identical attenuation on discarded outputs. For each source k local collected rows see at most k projected source dimensions. Adjoin the fixed attenuated bath and trace unused outputs to simulate them from those attenuated planes. HH therefore applies even with arbitrary temporal shaping. Project estimates to the disk and transfer bounded loss to obtain scaled independent risk ≥10125/2546−4nD>3.97. IJ gives controlled risk below 3.94 on this same line.

[Exact check](checks/causal_drain.py) and [receipt](experiments/causal_drain.txt). OPEN. The undrained short-period independent converse remains unresolved. A finite-depth reservoir, imperfect cooling and the cost of preparing correlated logical dot states remain physical gates. This is a resource-dependent separation, not a macroscopic verdict.
