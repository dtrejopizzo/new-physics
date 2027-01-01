# Recovering a harmonic charge integral through a slow current pole
## Record check
[Design](DESIGN.md), [screen](bibliography/), [bins](../phase-2227-integrated-charge/LAW.md), [analyzer](../phase-2226-rotating-analyzer/LAW.md), [single-cut control](../phase-2225-global-phase-stream/LAW.md). The compensation, mismatch test and constants were selected during analysis.

## SC2228A · CONDITIONAL · Interface
Measure time in slots Δ and charge in electrons. Keep the 100000-slot stationary path, unknown angles, 64-slot startup, rotating analyzer with w=π/32, analyzer pole time ≤2 slots, efficiency ≥.97 and global half-circle loss of RA2226A–C. Repeat 32 signal, four guard, 32 reference, four guard. Guards consume clock slots but inject no charge into this circuit. Require blanking not to change the hidden path. Omit incomplete final cycles.

Conditional on brightness, arrivals are independent across active cells with identical even density about each midpoint, supported within halfwidth b≤1/2. Conditional on time s the trinary charge is ±1 or zero with the probabilities of the rail effects of RA2226A with independent losses scored zero. Equivalently refine the rail POVM by integrating its time-dependent effects against the normalized arrival density on each measurable time set. Only the filtered aggregate is accessible. Assume the charge measure Q (unit signed impulses or losses) drives a linear nonsaturating current y from rest,

    p dy + y ds = dQ,       |p−4|≤ε≤.05.

This second pole belongs to the readout, separately from the analyzer. Assume matched timing between pulse clock and mixers. The same classical current feeds two role channels, each reporting two real integrals per block. For each role add independent centered current noise before weighting. For real filters f assume log E exp(t noise(f)) ≤ ν²t² ∫f²/2, ν≤.05, with independence on disjoint intervals within a role, independence between roles and from trials. This is a specified noise contract, not a measured spectrum. No charge duplication or coherent copying of input states is required.

## SC2228B · PROVED · Smooth compensation
For each 32-slot block take a real gate a equal to one on the block, rising from zero as (1−cos(πu/4))/2 on the preceding four slots, falling by the reversed profile on the following four and zero elsewhere. The first rise uses the end of startup. With F=a exp(iws), use the complex weight G=F−4F′. Accumulate its two components on the noisy current. Integration by parts for the continuous piecewise smooth test F and the bounded-variation current gives

    ∫ F dQ = ∫(F−pF′) y ds.

Thus at p=4 every previous response tail cancels exactly. Only the target block contributes since the guards are empty. The known weights are applied as the current arrives, with four slots of reporting latency after a block. No noisy derivative is measured. Same-role supports are 40 slots long and start 72 slots apart, leaving 32 slots for conversion and reset. Opposite-role gates may overlap on the same analog current. There is no alternating subslot selector.

The gate is C¹ with |a′|≤π/8 and piecewise |a″|≤π²/32. Hence |G|≤1+4(π/8+w)<3 and its speed is bounded almost everywhere by π/8+w+4(π²/32+2wπ/8+w²). The continuous weight is Lipschitz. Also ∫aa′=0, ∫(a′)²=π²/16 and ∫a²≤40, giving ∫|G|²≤40+16(π²/16+40w²)<57. The hardware price includes signed mixers, four real accumulation channels and a linear unsaturated front end.

## SC2228C · NO-GO · A universal exact weight
If a single bounded compactly supported weight K must return ∫F dQ for every individual impulse time, its response at s is ∫_s^∞ K(t) exp(−(t−s)/p) dt/p. This absolutely continuous function has derivative (response−K)/p almost everywhere. Therefore K=F−pF′ almost everywhere. Exact equality for two distinct poles forces F′=0 and compact support forces F=0. This obstruction concerns equality for all impulse times. It does not exclude a common complex gain, additional channels or restricted inputs.

## SC2228D · PROVED · Phase cancellation and spill bound
Write X=∫F dQ, Z=∫G y ds and H=(1−4iw)/(1−ipw). Direct substitution into B gives

    Z/H = X + (p−4)/(1−4iw) ∫ a′ exp(iws) y ds.

The phase of H cancels in the difference of directions, and ||H|⁻¹−1|≤wε. At any time the absolute current is bounded by (1+1/(1−exp(−1/p)))/p≤1+2/p by summing at most one impulse in the current cell and one per preceding cell. Since ∫|a′|=2, the residual per block is at most 3.1ε. This is deterministic even when tails in neighboring blocks are correlated. In a window of eight cycles, with acceptance radius h=95 in raw units, the total allowance for perturbations and threshold scaling per role is

    E=(8×3.1+h w)ε.

Use Z/H only in analysis. No phase or amplitude estimate of the actual pole enters the decoder.

## SC2228E · PROVED · Random timing and concentration
Couple the analyzer to the steady tone at cost ≤100000 exp(−31) as in RA2226B. Within a role, form the ideal vector sum of the complex X values from eight blocks. At time s the expected signed vector equals brightness times η divided by the analyzer amplitude denominator sqrt(1+(w τ/Δ)²), times u(ws)u(ws)ᵀv, with u the unit direction and v the target shifted by the common analyzer lag. Each complete bright block contributes 16 times that scalar times v by averaging the doubled-angle geometric sum with the common offset law. Thus the full projection mean on all bright cells is at least .95m, m=128. Any prefix has traceless matrix sum of norm at most D=1/(2 sin w) by the same geometric sum and convexity in the arrival distribution. Internal transitions in one role contribute at most iD to transverse or backward mean as in IC2227C.

For any projection, the squared maximum absolute contribution from a slot at midpoint relative angle x is at most cos²x+δ|sin(2x)|+δ², δ=wb, by Taylor's theorem. Over 256 midpoints, cos² sums to m and sin²(2x) sums to 128 by the fourth harmonic. Hence the sum of absolute sines is at most 256/√2. The bounded-sign log moment argument applied to the joint time and charge variable, together with projected noise divided by H, yields variance proxy

    V=m+256(.708δ+δ²)+8×57 ν²(1+wε)².

No resolved time or per-arrival output is needed for this bound.

## SC2228F · PROVED · Global comparison
Sum the reported vectors per role over eight cycles, stride two cycles. Use the first window with both lengths at least h and return the direction difference. Otherwise return a uniform angle. Apply IC2227D with the following replacements. An all-bright window rejects with probability at most 2 exp(−(.95m−h−E)²/(2V)). For the directional union, replace the projected tail factor by exp(−max(0,h−√2(iD+E))²/(4V)). Indeed the threshold after division is at least h−hwε and the perturbation per role is at most 8×3.1ε. Both bounds use only the ideal vectors with scaled noise. Thus even under pole mismatch, no acquisition implies all privately selected disjoint bright tests fail their sufficient ideal forward conditions. These ideal events are independent conditional on the path since same-role filters in distinct selected windows have disjoint support and the two electronics noises are independent. This justifies the five-weight propagation despite physical spill. Include the seven-transition term, half the propagated no-acquisition bound and the startup cost. The comparator keeps all slots and unrestricted joint measurements at any fixed single cut.

## SC2228G · NUMERICAL · Calibration tolerance
[Integer endpoints](experiments/control.txt) from [outward arithmetic](checks/control.py) use the conventions of IC2227G. After each width and error pair the six bounds are rejection, no acquisition, exceptional transitions, directional union, steady risk and full risk. At b=.5 and ε=.01 the full upper bound is below .003412. At b=.25 and ε=.03 it is below .003315. Both are below the single-cut lower bound .003471. For b=.25 and ε=.05 the certificate overlaps, leaving that setting open. Only the stated tolerance is priced through worst-case risk. Its experimental establishment is pending.

## SC2228H · CONDITIONAL · Physical scope
At Δ=100 ps, full-slot pulses allow a 400 ps readout pole with ±1 ps tolerance in the first certificate. The second allows ±3 ps with a 50 ps total pulse support. Each gate ramps over 400 ps and the same-role reset interval is 3.2 ns. Slot duration does not specify electronic bandwidth by itself. A stable linear response to overlapping arrivals, correct blanking, separate noise channels and knowledge of the pole tolerance are substantial requirements. The result leaves the calibration shots, off-model nonlinear response, positive-energy tails and physical realization open. It does not separate from unrestricted signal-subspace strategies.
