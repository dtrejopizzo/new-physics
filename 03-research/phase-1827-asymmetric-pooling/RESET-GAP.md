# A reset gap separates stored pairs from passive thermal lines

## Record check

[Design](DESIGN.md), [289](FILTER-GAIN.md), [JN](HERALD-CEILING.md), [JT](PAIR-OPTIMUM.md), [II](CAUSAL-DRAIN.md), [screen](bibliography/). Reopen KB by imposing common envelope limits and varying available time between slots. Periods, noise margin and thermal extension chosen during analysis. Priority OPEN.

## AP1827KC · PROVED · All local instruments on two fixed normal lines

Keep independent JK signal banks and the local parity rules of JU. Allow arbitrary classical messages, separable reference ladders and arbitrary local parity-preserving readout. No cross-slot quantum communication. Each of two independent identical spectator lines supplies a fixed normalized row on each of two windows of length T at center separation PT, P>1. Rows may differ between windows but are replicated on the two lines. Each spectator has gauge-invariant quasifree covariance given by a monotone decreasing occupation multiplier between zero and one. This includes arbitrary Fermi temperature and chemical potential. Keep the signal outputs fixed throughout. Uniform transmission η=4/5.

Write p,q for the attenuated occupations, z for squared cross coherence and d=pq−z, e=1−p−q+d. Between disjoint intervals a step multiplier has kernel of modulus 1/(2π|t−s|), by exponential regularization. A bounded monotone multiplier is a constant plus a positive mixture of steps of mass at most one, so the same envelope holds (the constant has no off-window kernel). Squaring and integrating in window units gives the Hilbert–Schmidt bound

    z ≤ η² log(P²/(P²−1))/(4π²) ≤ Z = η²/[4π²(P²−1)].

Take P≥2. The covariance is bounded by ηI, hence d≤η² and e≥.2−.25d by the determinant of ηI minus the covariance. If de≥z the JN blocks are separable. Otherwise d<.06 because d(.2−.25d) is concave and exceeds Z at both .06 and .64. Hence e>.185.

In the odd block remove singlet mass w=2(z−de) as in JN. In the even block **add** unnormalized product mass

    h=z²/e²−d²

on the doubly filled local pair on each side. This increases the product of the two corner populations to z² while leaving the other diagonal product at (de+z)². The JN product phase average now gives separability. Thus the original resource is a separable positive operator of trace 1−w+h plus a singlet of mass w minus a product projector of mass h. This signed identity is used only for linear rewards.

Grant signal flags with slopes L,K and use the optimizing classical score vector g of the actual strategy at the center, extended by zero on null events. Its norm is at most L+K by directional operator order. The linear reward 2g·∇p_out−|g|²p_out sums to the actual trace, and on the subtracted product state sums to at least −3(L+K)². On each positive component it is bounded above by that component's optimal trace by completing squares. The separable trace averaged over flags is 2B, the arbitrary global one is 2B(1+Δ) by JT, and E(L+K)²=2B+2J². Therefore relative excess is at most

    wΔ + h[1+3(1+J²/B)] ≤ 2ZΔ + (Z/.185)²[1+3(1+J²/B)].

This prices the even coherence quadratically in z, while a trace-distance replacement alone costs order z. It applies to non-Bell instruments and arbitrary fixed temporal shapes, even with unbounded control. The [rational certificate](checks/reset_gap.py) gives less than 0.8045 percent at P≥2 and less than 0.0059 percent at P≥12. The conclusion is per independent pair and does not include a correlated train.

## AP1827KD · CONDITIONAL · Common response budget with storage

Fix P=2, i.e. a full window of idle time. This is an imposed reset schedule, not a consequence of the pole. Time is in T units. Both sides have II's signal ports, carrier 256/T, pole time .01T and per-port command and derivative caps 63 and 28000 in T^(−1/2) and T^(−3/2). Impose these same bounds on any normal spectator ports. KC already grants more. The KB waveform fails this budget since at distance exp(−512+4) its required coupling squared is at least η exp(508)·8/(3·512·64⁴) by sin(π/128)≥1/64, whereas a stable initially empty pole has output modulus ≤63.

For the alternative use KA's two stored dot pairs, prepared over one additional T before the first slot, allowing the same setup time for both sides. For coherent rotations allow each platform per-generator angular command and derivative caps 4/T and 12/T² with the same pole. In dimensionless time use b=2θ sin²(πt), command b+.01b′. For θ≤π/2, |b|≤π, |b′|≤π² and |b″|≤2π³, proving both bounds and zero endpoint commands. Use the JV pairing rotation θ=arcsin√(9/40) on each empty pair and a vacuum beam splitter θ=arcsin√η into an empty readout mode on each half during its slot. The latter implements the mandatory loss by discarding the residual dot. These are distinct Hamiltonians from passive continuum loading. No coupling between the normal stations is granted.

Assume total independent phase damping on the two stored late halves before transfer, preserving populations and multiplying each one-mode coherence by at least √.99 (known phases removed). Both logical coherences then retain at least .99, since their matrix entries differ in both late occupations. For exponential single-mode damping with rate γ and waiting time 2T from preparation end to late transfer start, 4γT≤.01 suffices by exp(−u)≥1−u. Assume ideal gates during pulses and no other storage faults. Replacing both KA visibilities by .99 of their values gives a lower bound by monotonicity of the JR trace. The [receipt](experiments/reset_gap.txt) gives relative gain above 1.5644 percent, exceeding KC by more than 0.759 percentage points of local Fisher trace.

The separation prices envelope response, latency, ancillary loss and a specified memory error. It depends on a pumped nonlocal source, two fresh aligned ladders of mean 64 pairs each, ideal reference preparation and local logical POVMs. It does not establish hardware feasibility, statistical significance, a source ordering at contact, or superiority over reallocating spectator ports. OPEN. Remove the imposed reset gap by deriving a response-dependent bound for touching windows, or show a normal finite-rate competitor. The macroscopic and calibration gates remain open.
