# Paying for the complex transfer measurement
## Record check
[Design](DESIGN.md), [screen](bibliography/), [filtered readout](../phase-2228-synchronous-charge/LAW.md), [path comparison](../phase-2225-global-phase-stream/LAW.md). This analysis changes the rejection bound as well as the calibration protocol. The pilot length, threshold and numerical tolerances were chosen analytically during the comparison.

## PP2229A · CONDITIONAL · Resource statement
Measure time in slots. Keep SC2228A with full-slot even pulse density, four empty guards per switch, efficiency at least .97, analyzer pole at most two slots, unchanged stationary brightness path and independent electronics channels of noise scale .05. The noiseless observed current is now g y with p dy+y ds=dQ, constant g in [.95,1.05] and p in [3.8,4.2]. Gain multiplies the signal before additive output noise. The same gain and pole govern the two roles and the pilot. Assume independent noise on disjoint intervals including calibration, independent of the path. Require a phase-locked electrical injection at the input of this pole, downstream of the analyzer, of known signed current cos(ws) at w=π/32 with peak one electron charge per slot. This tests the electronics only. It assumes a trusted standard, access to the injection port and linearity at pilot and operating amplitudes.

Spend 2240 of 100000 slots before data. Ramp the pilot envelope from zero to one over four slots, hold to time 2176 and ramp to zero over four slots (half cosines). Start the analyzer at 2176. Start data at 2240, so the first gate rises at 2236. Allow 60 slots after pilot integration for setting filters. The remaining 97760 slots contain 678 complete 144-slot chunks with 128 unused slots. No calibration trial or failure is removed from the resource comparison. The pilot is independent of the two unknown phase angles. The single-cut rival retains all 100000 slots.

## PP2229B · PROVED · One frequency identifies both nuisance parameters
For a perpetual unit cosine the steady output is Re(K exp(−iws)) with K=g/(1−iwp). Consequently p=Im K/(w Re K) and g=Re K (1+w²p²). On [64,2176] use a weight a rising by a half cosine over 64 slots, flat until 2112 and falling by the complementary half cosine through 2176. Folded modulo T=2048 the weights sum to one almost everywhere. Integrate the average of the two noisy channels against 2 a exp(iws)/T to form Khat. Since T contains 32 periods the steady term is exactly K. At time four the transient error is at most 2g, subsequently decaying exponentially. The resulting complex bias is at most 4g exp(−60/p)<.00001.

For a unit projection, the average halves the noise variance proxy and ∫a² cos²(ws−φ)≤∫a cos²(ws−φ)=T/2 by folding. Thus the projected noise has proxy .05²/T. Sixteen evenly spaced directions cover the unit circle with projection factor above .98. By exponential Markov and a union bound the chance of complex error exceeding .00601 is at most

    16 exp(−T (.98 × .006)²/(2 × .05²)) < .00001132.

## PP2229C · PROVED · Calibration event
Write ε=.00601, D=1+(4.2w)². On the good event |K|>.87 and Re Khat≥.95/D−ε. Invert B on Khat to obtain phat and ghat. Then

    ||Khat|/|K|−1| ≤ ε/.87 < .007,
    |phat−p| ≤ ε √D / (w(.95/D−ε)) < .085.

The second bound follows by projecting the complex error on (−wp,1). An initial target .08 did not pass this bound. Require positive real part and phat in [3.715,4.285], otherwise report a uniform angle. All such failure costs are covered by B. No decision checks the unobservable good event.

## PP2229D · PROVED · Propagation into a single record
Use the gate F of SC2228B and weight G=F−phat F′. The same energy calculation gives ∫|G|²<60 and peak below four. Sum each role over eight cycles and use radius threshold h ghat with h=100. Return the direction difference on the earliest passing window with two-cycle stride, uniform otherwise. For analysis divide both vectors by H=g(1−iw phat)/(1−iwp). Its phase cancels. Its modulus exceeds .93 since g≥.95 and the inverse relative factor is at most 1+w×.085. Crucially ghat/|H|=|Khat|/|K|, so the threshold cost uses the measured modulus error directly.

For the data component alone, SC2228D gives a residual per block at most 3.1×.085 after division because the two gate slopes integrate in absolute value to two and |y_data|≤1+2/3.8. The pilot component at time 2180 has magnitude at most g. Its entire subsequent contribution after the first gate starts, divided by |H|, is at most 4×1.05×4.2 exp(−56/4.2)/.93<.0001 by disjoint same-role supports. Thus the combined radial and projected allowance is

    E=8×3.1×.085+.007h+.0001.

For the directional bound use the same allowance as SC2228F. Given calibration, future electronics are independent of it. The common rotation and residual estimates do not require independent physical tails.

## PP2229E · PROVED · Variance on bright intervals
The worst-direction proxy V of SC2228E remains valid with electronics term W=8×60×.05²/.93². On fully bright windows a tighter forward bound is available. In the steady analyzer let r=η/√(1+(w τ/Δ)²)≥.95. For one slot with forward midpoint angle x and arrival offset U in [−.5,.5], the projected charge is a sign or zero times cos(x+wU). Its mean is r(1+c cos(2x))/2 with c=E cos(2wU)≥1−w²/2 by evenness. Its second moment is at most E cos²(x+wU). Summing 256 slots, the second moments total at most 128 while squared means total r²(64+32c²) by the complete rotations. Hence the total forward variance including electronics is at most

    S=128−.95²(64+32(1−w²/2)²)+W.

For an independent centered contribution bounded in absolute value by two, Taylor expansion gives log moment at most variance times t²/[2(1−2t/3)] for 0≤t<3/2 by k!≥2·3^(k−2) for k≥2. This also dominates the electronics log moment with variance replaced by its proxy. Apply the bound to negative forward deviations with t=d/(S+2d/3), d=.95×128−h−E>0. The conditional rejection upper bound is 2 exp(−d²/[2(S+2d/3)]). The preliminary midpoint-only variance formula used c=1 and was replaced before certification to cover random arrival times.

## PP2229F · PROVED · Composition
Use the [edge-count split](../phase-2227-integrated-charge/LAW.md) with L=576, 248 internal edges per role and n=675 windows. As in SC2228F, with i internal transitions the three directional tests per role use tail exp(−max(0,h−√2(i/(2 sin w)+E))²/(2×2V)). Charge seven or more transitions separately. Propagate the rejection bound of E over 678 chunks via [GS2225E](../phase-2225-global-phase-stream/LAW.md). Conditional on the good calibration transcript and brightness path the ideal forward tests on the selected disjoint bright windows involve independent measurements and disjoint noise per role. A passing ideal test guarantees acquisition despite bounded spill. Add half the no-acquisition bound, the directional and exceptional terms, the analyzer startup union 100000 exp(−31), and the entire pilot failure probability. All bounds are uniform over angles and the specified g,p range.

## PP2229G · NO-GO · Untrusted input
With unknown positive pilot amplitude A, electronics-only observations cannot identify g separately. The pairs (A,g)=(1,.95) and (.95,1) at identical pole have identical output laws through the whole pilot including ramps under identical additive noise. Under a blank continuation this remains true. This obstruction is to this calibration experiment alone. Additional trusted inputs or informative data may distinguish the gains.

## PP2229H · NUMERICAL · Equal clock comparison
[Outward replay](checks/control.py) and [endpoints](experiments/control.txt) give total worst-case probability of angular error at least π/2 below .002791 versus a lower bound above .003471 for every predetermined single cut. Data entries are bright rejection, no acquisition, exceptional transitions, wrong directions and data risk before startup and calibration. Rounding and coefficient conventions follow SC2228G. This does not show that adding calibration improves performance over a known pole. The sharper variance estimate changed the certificate. The current standard, pole model, independent electronics noise and analyzer specifications have not been experimentally verified. No general comparison against adaptive signal-subspace strategies follows.
