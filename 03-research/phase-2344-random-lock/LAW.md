# One draw versus scheduled use of a common menu
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FC](../phase-2343-finite-comparison/LAW.md), [FR](../phase-2340-fixed-rank/LAW.md), [ST](../phase-2342-shared-tilts/LAW.md). Routes and local record including context searched for randomized fixed access, random support and mode slew. [082](../phase-082-adaptive-rails/README.md) asks about adaptation in a four-rail experiment. Here the draw precedes all independent copies. The real kernel and ramp profile are post-design choices.

## RL2344A · CONDITIONAL · Budget
Use FC2343A and its eight signed probes. A lock selects one pair once by any known lottery independent of the source, reveals the draw and keeps the same first-station algebra for 100000 copies. Worst-case risk maximizes over one common parameter after averaging over the lottery. The scheduled receiver may change that pair but sacrifices slots during each transition. Both start configured, share the same per-trial X/Y resources and keep the FC nuisance contract. Slots are independent preparations with equal duration Δ; no surviving state bridges slots. Only probe changes are priced here.

## RL2344B · NO-GO · The old deterministic floor does not extend
Draw uniformly. Write u for the unit coefficient vector (.6 on the constant, ±.8 on one contrast), x=u·θ. Estimate x as in FC2343D using all 100000 trials for this probe. Without the thermal complement the variance is below .000051 and absolute bias at most .11|x|+.00047 by the same binomial bound. Use the scalar estimate times u and project onto the ball before phasor conversion. Before projection the squared vector loss splits orthogonally into ||θ||²−x² and the scalar error. The eigenvalues of E uuᵀ are .36 and .16 (four times). Hence risk including thermal restoration is at most
    [.84·.04²+.000051+(.11·.04+.00047)²]/(1−.12²)+16·100000·10^(−24) < .00145.
This receiver also has FC's raw witness uniformly conditional on the draw. Thus .0016 cannot lower-bound the randomized minimax risk, even though it holds for each deterministic choice separately.

## RL2344C · PROVED · A shared invisible direction
For any lottery there is a contrast index j whose two signs have combined probability at most 1/4. For the other six settings, the upper orbitals belong to the span of PF and P(Fφ_k) for k≠j. In demodulated coordinates all four generators are real by FC2343C. So is the physical band projection B of Fh after demodulation, for real h. Orthogonality of B(Fh) to those generators imposes at most four real linear conditions on five real coefficients. Choose a kernel vector θ of norm .04. It need not be the omitted basis vector. The lower rail is orthogonal to this variation by its rail label.

Exactly as in FR2340B, the two inputs ±θ have equal band normalization and identical restrictions for every draw outside index j. This remains true under arbitrary decoding on the restricted copies and all other stations, with nuisance fixed identically. Give the two inputs equal prior independent of the draw. Conditional mean squared phasor error averaged over that prior is at least .0016 on the indistinguishable event by the parallelogram identity. Elsewhere it is nonnegative. Thus the larger of the two unconditional risks is at least .75·.0016=.0012. The argument also covers any larger menu obeying the same high-probability four-real-generator condition. It does not cover arbitrary lotteries over complex two-planes.

## RL2344D · PROVED · Mode speed and dead slots
Let g and h be successive normalized upper modes in the common demodulated real space. Write h=g cos α+k sin α for α in [0,π] and a real orthogonal unit k in the same rail (choose any such k at antipodes). During 800Δ set the upper mode to g cos β+k sin β with β=α(3s²−2s³), s elapsed fraction. Remodulate by the common carrier. The endpoints have zero speed and the norm speed is at most 3π/(1600Δ)<.006/Δ. Equivalently the skew rotation on that plane has that operator-norm speed bound and preserves the CAR. The path concerns configuration time, not the rapid time variation inside an orbital. A controller capable of following this path with the indicated speed and no residual settling is assumed. A speed limit alone does not imply such control. Discard all seven transitions, leaving 94400 trials, 11800 per setting. No failed trial inside a live block is discarded from the witness.

## RL2344E · PROVED · Finite comparison
For n≥11800 define
    V(n)=[1/((n+1)p)+3/((n+1)(n+2)p²)]/λ²+10^(−12)
with p=.12 and λ=1.75/1.36. FC's empty probability estimate still holds since .88^300<10^(−12). Its proof gives V(11800)<.000428. The scheduled estimator therefore has risk bounded by
    [(.6·.04+.4·.008)²+.4²·.000428(1/2.88+4/1.28)]/(1−.12²)+16·94400·10^(−24) < .001.
The raw test has each error ≤exp(−94400·.023²/8)<.002 by FC2343E. Thus the scheduled risk is strictly below five sixths of the optimal lottery risk for this menu. This is a worst-risk comparison, not a per-state improvement. It prices seven configuration intervals, not the energy of implementing the modes or a physical shot duration.

## RL2344F · PROVED · General menu obstruction
More generally for any fixed distribution of preselected supports, if an event of probability p₀ has upper-rail real overlap map on the five imaginary directions of joint real rank below five, the identical pair proof gives p₀·.0016. Here joint rank means the codimension of the intersection of the real kernels for all supports on that event. The event and kernel may depend on the distribution but not on its realized draw. For diffuse lotteries the bound can vanish, so it does not settle that case.

## RL2344G · NUMERICAL · Checks
[Rational certificates](checks/control.py) cover risks, tail, dimensions of the ideal coefficient design and speed constants. They do not simulate a device or independently verify the operator proof. Priority open.
