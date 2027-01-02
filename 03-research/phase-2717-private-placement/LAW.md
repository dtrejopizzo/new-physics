# Moving conversion faults without a diagnostic interval
## Record check
[Sources](bibliography/), [FL2716F](../phase-2716-fault-localization/LAW.md), [IP2715](../phase-2715-idle-port/LAW.md), [EC2713B](../phase-2713-early-conversion/LAW.md), [HC2703](../phase-2703-hidden-calibration/LAW.md). Reopen the location problem by increasing physical space. This is not a six-mode improvement.

## PP2717A · CONDITIONAL · Resources
For each of 100000 slots an exogenous coordinate suffers an arbitrarily strong local fault during conversion. It may change between slots and need not appear during idle diagnostics. Choose a private uniform ordered injection of the five active IP2715 labels into 64 modes. Load four directly there, with the fifth empty. All other modes start empty and stay isolated through conversion. On a miss the localized fault acts trivially. On a hit allow any number-preserving channel on the active modes, independent of the chosen input, sign and quadrature after the switch. Require number preservation throughout conversion, including gate errors. Keep IP2715 tolerances on misses including active exposure ≤.06. After conversion independently encode all 64 modes for the hidden storage twirl and decode as in EC2713, with one-particle errors ≤.001 each. Only two occupations are read. Keep the same finite loader, errors, drift and losses. The exogenous channel paths do not depend on input assignment. Independent trials conditional on those paths. Q has free orientation, arbitrary ancillary modes and both masks as in FL2716E.

This requires 59 additional idle modes relative to the five active labels, arbitrary addressing, and full passive 64-mode drives. The two matrix pulses can use the dimension-independent spectral logarithm clock of HC2703F under an operator-norm cap. That assumes simultaneous matrix control and does not price connectivity, reprogramming or reset latency.

## PP2717B · PROVED · Placement bound
With d available coordinates the minimax collision probability for one hidden coordinate and k distinct active labels is k/d. Inclusion probabilities sum to k, and uniform placement equalizes them. Thus p=5/64 here. A setting-aware fault can always hit. No fault estimate is used.

Let g=63/65. Before storage the signed slope on a miss has first component ≥.8624 by IP2715D. On a hit its norm is at most one, since the signed observable has norm one on the physical disk. The zero-point input and lower survivor sectors are invariant under phase choice, so sign reversal removes offsets even on a hit. After averaging placements and the independent storage encoding the ideal signed response in slot i is a complex multiplier z_i including its drift rotation. Its norm is ≤g. After rotating coordinates by the common unknown angle, its real part is at least
g[(1−p).8624−p−.05]≥.646
by the .05 drift chord bound. This uses the fact that a single unknown row measured at two quadratures yields complex multiplication. It does not assume identical rows across slots.

## PP2717C · PROVED · Noisy moments
For the signed HC2703 statistic the mean at input w differs from z_i w by at most E=.004. Indeed number preservation bounds passive slope error by 4·.001·2=.008 on the ideal two-particle sector even for collisions. The GD2714C error transfer with this smaller term applies. The .0011 trace discrepancy is charged separately, so no particle-number bound is needed for the actual aperture leakage.

The expected pre-thinning port sum is bounded by
H=g[(1−p)(t²+.121+.06)+2p]+8t/(64·65)+.021,  t=.912.
Here .121 covers the IP2715 pedestal and .08 error, .06 covers reflection paths, a hit costs two, the total mean particle number for ideal loading is 2t and the final slack covers passive errors and state discrepancy. Consequently for any preassigned block of 50000 independent slots the variance of its complex mean is at most 4(.012H+.0002)/[50000(.012t²)²]<V=.0106.

## PP2717D · PROVED · Balancing time dependence
In each consecutive pair privately flip a fair coin for the order of a radius-b pilot and a target, b=.1. Let z be the mean of all z_i and y=|z|. The two assigned means of multipliers are z+Δ and z−Δ. The independent signs on half-differences give E|Δ|²≤1/50000, E|Δ|≤.0045. Conditional on the coins the two block estimates A,B are independent. Their means are within E of (z+Δ)b and (z−Δ)v respectively. Writing r=|v| and T=conj(A)B/b gives
Re[conj(v) E T] ≥ (y²−1/50000)r²−2bE(y+.0045)−E².
Indeed the real part of the product of the two multipliers is y²−|Δ|². For the second moment set f(x)=[(bx+E)²+V]². Both multiplier magnitudes are ≤min(1,y+|Δ|). Thus E|T|²≤[f(y)+.0045 f'(1)]/b² by conditional independence and convexity. This avoids assuming independence after averaging the assignment.

## PP2717E · PROVED · Risk
Shrink by k=.15 and project to the disk. The bound from D increases with r². At b its value is
b²−2k[(y²−1/50000)b²−2bE(y+.0045)−E²]+k²[f(y)+.0045 f'(1)]/b².
Its derivative is at most −4k b²·.646+4k b E+k² f'(1)/b²<0. Evaluating at .646 gives risk <.00945 versus [FL2716E](../phase-2716-fault-localization/LAW.md)'s full-mask Q lower bound >.0095979. No diagnostics or additional copies are used. This comparison is conditional on availability of the larger passive register and five-mode gate addressability.

## PP2717F · NO-GO · Setting disclosure
If the fault can follow the placement before the cycle, choose the physical image of logical 6 during that cycle. IP2715E applies unchanged: subsequent storage, including extra vacuum modes, contracts the antipodal distance. At exposure 12 worst risk is at least .0097336 versus LT2706D's physical Q rule below .009716. This also explains why the result does not cover gate-locked faults that always follow a particular logical pulse.

## PP2717G · NUMERICAL · Controls
[Check](checks/control.py), [output](experiments/control.txt). Exact constants only. No device evidence.
