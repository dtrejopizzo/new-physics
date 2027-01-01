# Selecting a phase contrast without measuring its gain
## Record check
[Design](DESIGN.md), [screen](bibliography/), [calibrated comparison](../phase-2229-priced-pole/LAW.md), [filter identity](../phase-2228-synchronous-charge/LAW.md), [dark-interval converse](../phase-2225-global-phase-stream/LAW.md). Window size and proof thresholds were tuned deterministically. The relative rule below avoids identifying the response rather than inferring an absolute current from an unknown standard.

## PF2230A · CONDITIONAL · One current, no injected tone
Keep the 100000-slot PP2229A experiment with the pilot removed. The signal and reference phases are λ+θ and λ. The stationary hidden brightness has mean .1, transition probabilities 1/9000 up and 1/1000 down, independent of the schedule. Keep full-slot even independent arrival offsets, efficiency at least .97, rotating analyzer w=π/32 with pole time at most two slots and no analyzer drift. The first 64 slots are empty startup. Use all remaining 1388 cycles of 32 signal, four empty guards, 32 reference and four empty guards. The current starts from rest with p dy+y ds=dQ and output g y for a constant unknown common p in [3.8,4.2] and g in [.95,1.05]. Units and signed charge effects are those of SC2228A. Guards carry no impulses.

Allow the same additive noise in both role channels or any coupling of two centered random linear functionals independent of all charge, timing and brightness. For either marginal N require log E exp(t N(f)) ≤ .05² t² ||f||²₂/2 for every deterministic real filter on the full record and every real t. This is a bound on arbitrary linear combinations, stronger than separate per-window tails. No independence of disjoint time intervals is assumed.

## PF2230B · PROVED · Scale-free readout
Apply the fixed weight F−4F′ of SC2228B to each role block. Sum complex reports separately for signal and reference on each of the 1383 six-cycle windows with one-cycle stride. Take the earliest window maximizing the smaller of the two lengths. Report the difference of arguments there, using a uniform angle if either length vanishes. The rule is unchanged by multiplying every report by one nonzero complex number, including tied rankings. It uses no amplitude threshold, though it requires storage of the best pair and the running sums.

In the proof divide by H=g(1−4iw)/(1−ipw), whose modulus exceeds .93 by the triangle inequality. By SC2228D the normalized current contribution equals the ideal harmonic sum plus an error from the gate slopes. At the beginning of an empty guard the absolute internal current is at most 1/[p(1−exp(−1/p))]≤1+1/p by summing over earlier slots, and decays throughout the guard. Boundary arrivals have probability zero. The two slopes have total absolute integral two. The residual per role in k=6 cycles is therefore bounded in norm by E=k×2.6×.2. This bound is pathwise. A common unknown gain still affects additive noise relative to the signal, hence the lower gain assumption.

## PF2230C · PROVED · Joint noise and interrupted directions
Let m=16k, δ=w/2. For any two real filters f₁,f₂, Cauchy–Schwarz on the two exponentials at doubled argument bounds the log moment of their summed noise at t by .05²t²(||f₁||²+||f₂||²). The same bound covers a single noise source. Same-role gates have disjoint supports across cycles. Each squared complex weight integrates to less than 57 by SC2228B. The variance proxy of any unit projection in the four real dimensions of a normalized window pair is at most

    V=m+2m(.708δ+δ²)+W,     W=2k×57×.05²/.93².

Indeed apply the random-time bound of SC2228E separately with the squared norms of the two projection components summing to one. Slot outcomes are conditionally independent given brightness. Here the proxy concerns centered ideal charge plus scaled noise, before the deterministic spill allowance. Coupling to the steady analyzer costs at most 100000 exp(−31) for the whole record.

After averaging arrival offsets the doubled harmonic on each complete role block cancels. As in SC2228E, summation by parts gives a deviation from a nonnegative multiple of each true unit direction (including the common analyzer lag) bounded by D=1/(2 sin w) per internal transition. A transition is internal to at most one role. Hence with j total transitions in a window the joint distance of the conditional ideal means from the product of the two forward rays is at most jD. The two spill errors together have norm at most √2 E.

## PF2230D · PROVED · A joint angular tail
Let 0<α≤π/2. Fix an analysis radius h>0. Suppose both normalized lengths are at least h but the reported contrast has circular error at least α. There is a test among 34 unit projections, each nonpositive on the product of forward rays, with observed value at least

    .98 h √(1−cos α).

If either report is in its backward half-plane, use the nearest of nine directions spaced π/8 on that closed semicircle and zero on the other role. Otherwise the absolute individual angle errors a,b are at most π/2 with a+b≥α by the triangle inequality. The pair of transverse scalar components has squared length at least h²(sin²a+sin²b)≥h²(1−cos α). For the latter inequality reduce a,b monotonically to sum α and use 1−cos α cos(a−b) at that sum. Test the nearest of 16 equally spaced directions of the transverse plane. In both cases cos(π/16)>.98. The directions depend on the parameters only in the proof.

For j≤6 use the path mass M_j of RA2226D multiplied by (8999/9000)^(431−j) to charge stays. Let R=binom(431,7)/(9000³ 1000⁴) bound seven or more transitions by the first seven locations. The probability of any such erroneous large pair is bounded by

    1383 [R + 34 Σ_(j=0..6) M'_j exp(−max(0,.98 h √(1−cos α)−jD−√2 E)²/(2V))],

where M'_j denotes the stay-adjusted mass for length 432. This prices the combined angular error, avoiding separate half-angle tests.

## PF2230E · PROVED · Acquisition under shared noise
If some window has both normalized lengths at least h, so does the maximizer. Otherwise charge failure in full. Condition on the path and privately select J disjoint wholly bright windows greedily on the cycle grid. If no window reaches h, for every selected window at least one role has forward projection below h. For any fixed assignment of one such role per window, the sum of centered forward deficits of ideal charges plus noise must exceed Jd with d=.95m−h−E>0.

For one chosen role the sum of independent charge variances is bounded by m−.95²(m/2+(m/4)(1−w²/2)²) by PP2229E. Add W to define S. The combined noise for J roles has proxy at most JW by C applied to the two sums of filters, since different selected windows never reuse a same-role block. Thus the Bernstein argument of PP2229E applied once to the entire sum gives probability at most exp(−Jd²/(2(S+2d/3))). Union over the 2^J assignments gives e^J with e=2 exp(−d²/(2(S+2d/3))). No factorization of noisy acceptance events is required.

Propagate E[e^J] by GS2225E with 72-slot chunks and six consecutive bright chunks per selection. Keep a dark endpoint and six bright endpoint weights with pending run length zero through five. Charge e only when a sixth wholly bright chunk completes a run. This is the no-acquisition upper bound. Add D and startup for total risk. The hypothetical h can differ across tail questions without changing any report.

## PF2230F · PROVED · Equal clock comparison
GS2225B applies with uniform conditional failure 1−α/π on either role being entirely dark. Its bound for every predetermined single cut is therefore .9(1−α/π)(2x^49999−x^99999), x=8999/9000. This grants that rival all 100000 slots and joint quantum access even to cells discarded here. The comparison concerns the scheduling constraint. The proposed rule itself only processes signal and reference orbital data.

## PF2230G · NO-GO · What cannot be removed
If the two roles have unrelated unknown angular origins before analysis, replacing θ by θ+π and subtracting π from the signal origin preserves the entire state sequence and every output law. The two admissible contrasts have disjoint open success arcs for α≤π/2. Worst-case failure is then at least one half. Likewise zero gain with independent electronics gives no contrast information. Removing an injected amplitude standard does not remove the need for a stable relative axis and a signal-to-noise floor.

## PF2230H · NUMERICAL · Two tails of the same rule
[Exact replay](checks/control.py) and [integer bounds](experiments/control.txt) use the outward arithmetic of PP2229H. For each angular tolerance the entries following h are the assignment factor e, no acquisition, seven-transition union, joint directional union, subtotal and total after startup. For 90 degrees use h=72, giving upper risk below .001679 against lower above .003471. For 82 degrees use h=75, giving upper below .003526 against lower above .003780. The second certificate uses cos(82 degrees)≤8π/180. These calculations do not establish precise small-angle reconstruction. The electronics model, blanking, stationary classical path and common reference are assumptions. There is no claim of independent priority, a quantum-only advantage, or a comparison against unrestricted schedules.
