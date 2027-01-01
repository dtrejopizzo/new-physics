# Which shared sign faults matter?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [parallel protocol](../phase-2203-batched-readout/LAW.md), [risk proof](../phase-2202-sequential-budget/LAW.md). Internal derivations. Independent priority open.

## SP2204A · CONDITIONAL · Fault placement
Keep BR2203A–F before fault injection. On each potential pair write six bits in order early 1, early 2, late 1, late 2, X1, X2. Bit one reverses every nonblank signed vote in that bank across both batches. The fault is downstream of routing and cannot change erasures, clocks, targets or costs. Define the record as conclusive flags, both available early versus late comparisons, corrected parity when available, masks and work. Raw signs are excluded.

## SP2204B · PROVED · Exact invariant subgroup
For bits (a,b,c,d,e,f) define over the binary field

    Hx = (a+c, b+d, c+d+e+f).

Unanimity and absolute margins commute with reversal, hence the same batch requests occur, including at the global abort boundary. Each available product changes by the sign corresponding to its row of H. This proves sufficiency of zero syndrome even with arbitrary dependence on the full path. Necessity for all possible records follows by taking all banks present and conclusive. Rows are independent by columns one, two and five. Exactly eight of 64 patterns preserve the record for every input. With missing banks only available rows constrain that instance. This is a record symmetry, not necessity for a single randomized verdict.

## SP2204C · PROVED · Structural protection
Every invariant pattern has the unique form (u,v,u,v,u+w,v+w). Route a common polarity bit per site to its early, late and X banks, and a third bit to both X banks by XOR. These three lines can fail arbitrarily often without degrading the certificate if their action is exactly this wiring. For any linear routing matrix B from common bit faults, protection for every input is equivalent to HB=0 by B applied to basis vectors. At most three independent output fault directions are possible. A polarity change between windows violates the model. This is a specification for shared sign control, not a cure for independent detector errors.

## SP2204D · NO-GO · Even all pair laws miss the parity fault
Take independent fair u,v,w in C, then compare this law with the same law toggling only the last bit. All distinct linear forms among u,v,u+w,v+w are pairwise independent and fair, and the duplicated forms are unchanged. Thus every one- and two-bank law agrees. Yet every available parity changes sign between the coupled records. Mixing the two laws equally independently on each pair makes reported parity a fair coin conditional on the prefault path whenever available. Mixing either control with the same point mass at zero preserves the low-order ambiguity at arbitrarily small marginal error. A fixed global parity reversal alone need not change a minority test.

## SP2204E · CONDITIONAL · Residual syndromes
Take residual syndromes iid across pairs independent of the prefault experiment, allowing arbitrary dependence within a triple. Let p bound the probability either comparison bit is one, h the probability the parity bit is one. Ignore any added kernel component by B. Under the null, the late and X selection and the resulting sign vector remain independent of the paired retention masks on the uncapped schedule. Consequently SQ2202G's conditional minority randomization still has size α even when the sign vector changes. The visible false trigger costs at most 4Nv+Np by union bound, where v is the prefault spectator wrong-report bound. Use α=.05−4Nv−Np−δ with the same capture allowance δ. Aborting cannot raise size.

## SP2204F · PROVED · Endpoint transfer
In SQ2202G notation replace the decisive probability lower bound by

    s=Rgc exp(−c)(1−2u−p),   J=(1−s)^(N−1).

A retained gap switch needs its two correct reports and no comparison inversion. Replace 2Ru in the exceptional term by R(2u+p). Add NhJ to the wrong-report allowance, charging any parity inversion, including on hidden switch pairs, only if no other decisive pair exists. Independence across pairs gives J for this union bound without conditioning within a triple. Elsewhere a decisive trigger suffices before abort. Usability of untouched pairs is assessed before sign inversion, which leaves availability unchanged. On paths without any charged inversion affecting parity the original minority proof applies with the reduced α. All other allowances including the budget remain unchanged. The ideal visible comparator is unchanged. The resulting lower bound is coordinatewise decreasing in the two error allowances where the original side conditions hold.

## SP2204G · PROVED · Calibration obstruction
Even grant a perfect monitor of the relevant syndrome on iid control pairs. A deterministic rule certifying an individual upper bound r after n zero events has false certification probability approaching (1−r)^n from below as the true rate decreases to r from above. Thus n must be at least the ceiling of log(.05)/log(1−r) for 95 percent individual confidence. The zero-only rule attains this for each individual check. Observing zero of both in the same control sample also gives a joint pass/fail test at the larger sample size since any violating coordinate alone bounds false passage. This does not give simultaneous intervals for arbitrary outcomes. It assumes transferable controls and does not lower-bound all calibration schemes or prove that larger faults necessarily destroy power.

## SP2204H · NUMERICAL · Sufficient operating point
[Replay](checks/control.py) and [output](experiments/control.txt). For 100000 signal pairs, 2810000 pointers, p=5×10⁻⁹ and h=10⁻⁷, the endpoint power lower bound is .991856 against visible upper .991808. These are sufficient rates, not a sharp frontier. Exact enumeration checks the eight cosets and pair tables. Directed fixed-point powers bracket the adjacent integers for the two calibration thresholds, 599146454 and 29957322 controls respectively. This excludes direct zero-event qualification of these tolerances in 100000 controls, even apart from the signal budget. Structural protection needs an independent physical argument for the residual faults. The experiment remains a restricted parity test.
