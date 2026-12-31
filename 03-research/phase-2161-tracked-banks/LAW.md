# Tracking while paying for the clock
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DB2160](../phase-2160-direct-banks/LAW.md), [PL2158](../phase-2158-positive-loops/LAW.md), [PG2159](../phase-2159-paid-gain/LAW.md). No independent priority claim.

## TB2161A · CONDITIONAL · Paths
Use the four physical banks of DB2160 with initial fractional errors in [−.04,.04]. Replace stationarity by arbitrary exogenous paths with Lipschitz constant at most 4×10⁻¹⁰ per ns (400 ppm per ms). Each quarter turn samples its bank during the slot, subtracts the programmed trim and incurs at most another 10 ppm of area error. Keep independent readings conditional on paths and controls, pilot contrast ≥.90 and the linear trim law. The schedule depends on time and pilot readings only. Preserve DB2160 data noise, storage and comparator assumptions. Allow trim magnitude .05 and pulse headroom .10, sufficient over the tested clocks even after a pilot mistake by clipping trims to ±.05. All possible updates sum to less than .04+6(.00356)/5, so clipping is never needed.

## TB2161B · PROVED · Moving sign test
Each stage starts with a common radius a and separate bank centers. Measure n pilots per bank serially, each using k actual quarter turns as in DB2160B. Include 1500 ns for all updates per stage. For n≤40 this takes at most 62300 ns including 380 ns per pilot. All pilot gain errors relative to stage start therefore differ by ≤35 ppm including slot error. Move each center by a/5 times the sign of its summed readings, breaking ties arbitrarily. Within .6a of center either decision leaves distance ≤.8a at stage start. Otherwise the correct sign does so.

Initialize a=.04. For eleven stages use k=32,40,48,60,76,96,120,148,184,228,284 in order and update a to .8a+.000025 to cover motion until next start. The checks verify for every stage and the refresh below

    .34 ≤ k(.6a−.000035)/2 ≤ k(a+.000035)/2 ≤ .66.

Thus in the sign-sensitive case the tangent reading has correct signed mean at least .90 cos(.16π)>.78 even under path variation, since each pilot is a multiple of four turns and cos x≥1−x²/2. The binomial exponential bound in DB2160C applies to independent nonidentical bounded readings as well.

## TB2161C · PROVED · Refresh invariant
After initialization round the radius up to g=.00356. Split M=40000−68n signal electrons into six as-equal-as-possible groups of intact pairs. Before each group perform one stage with a=g and k=352. With all required decisions correct, the start-time distance from the updated center is ≤.8g. Each group and its preceding stage last at most

    380 ceil(M/12) + 4n × 380 + 1500 ns.

The checked path excursion during this interval is ≤g/5. Hence the residual baseline is bounded by g throughout the data and at the next stage start. Induction does not require the path to remain near its initial value. There are 68 sign tests including all banks. The chance of any required mistake is at most β=68(1−.78²)^(n/2) by conditioning on prior successes. Unlike a pre-run test, the interval is renewed at each group.

## TB2161D · PROVED · Control drift cost
Freeze each gain at the start of each padded compilation of one quarter turn. Over 13 ns the added variation is below 1 ppm, so including slot error the difference from frozen gain is ≤11 ppm. PL2158C applies to the frozen values. For the perturbation use actual active pulse counts. With probability 3/4 only one quarter turn runs and with probability 1/4 thirteen run. The mean summed angle is therefore 2π. Telescoping before averaging increases the operator error by at most 2π times 11 ppm. This uses ideal idles apart from storage already priced. Fixed padding makes the frozen path independent of the private choice. With K=37/12 as proved in DB2160D the total double-survival variation allowance is

    D=2 R K (D₄(g)+2π × .000011).

This refinement also applies to a stationary implementation, so a comparison of the two published bounds alone does not isolate an advantage due to tracking.

## TB2161E · PROVED · Unconditional comparison
Condition on the exogenous paths and all pilot records. No signals feed the pilot loop. Hence the independent-pair argument of PG2159E applies on success with M, D and β above. Explicitly for N=40000, R=.15, q=.99e, e=.98, r=e/(2−e), A=(1+2r)/3, t=2h and

    c=[A+((A−r(.2)²/3)(1−3t²)−4r(.018)/9)(1−.009)]/2,

the N-scaled squared risk is bounded after averaging by

    (N/M) 2(3+A²R²+t²+4D)/(c²q²)
    + N(R(A−c)+4D)²/c² + 4NR²β.

This charges every pilot failure against the projected ball diameter. Compare to SO2154B at b=.03 with N unknown signals for the reference.

## TB2161F · CONDITIONAL · Physical price
At n=34 allocate 2312 pilot electrons and 37688 signals plus at most 37688 spectators, total 77688. The clock is 8064780 ns including all updates, with 466208 pilot quarter turns. The longest pilot takes 352 rotation slots. Use DB2160F storage, contrast, timing and switch assumptions including 270 unitary slots per data pair. The 1500 ns update includes changing between reference and signal sources. This is an engineering requirement without measured validation.

## TB2161G · NUMERICAL · Decision
[Replay](checks/control.py), [output](experiments/control.txt). After the cube checks columns are n, density phase tolerance in mrad, pilots, signals, largest group in pairs, total ns, pilot turns, failure bound rounded up in parts per trillion and savings rounded down in ppm. The tested n=34 case at 20 mrad certifies 4.0866 percent savings. This is a lower guarantee against the stated comparator, not a measured gain or an optimum.

## TB2161H · NO-GO · Invisible motion
Fix any data interval of duration T between reference windows. Paths zero outside it and ±L min(t,T−t) inside it with local time t are L-Lipschitz and yield identical pilot transcripts by induction even with adaptive trims. At midpoint their separation is LT. By the triangle inequality any pilot-only estimate has worst expected absolute error at least LT/2. Without a rate envelope even noiseless references cannot certify a smaller interior excursion uniformly over continuous paths. Next test how much drift information is available in the signals themselves with the incident state unknown. Full hardware and priority audits remain open.
