# Uniform information from fixed angular outputs
## Record check
[Design](DESIGN.md), [screen](bibliography/) and [locked model](../phase-2237-exchange-information/LAW.md). The angle in a score test indexes a family of functions of recorded data. No knob is set to the unknown angle.

## SE2238A · CONDITIONAL · Hardware assumptions
Use EI2237A,E with the same stationary path, independent common rotations, 64 initial and 36 final idle slots, 333 blocks of 288 active and 12 idle slots. Assume an ideal fixed ten-output analyzer with total survival .97, count all outputs, and allow one input permutation or reference change within a gap. On the exchange pair its rows are (1,exp(−iα))/√10 for α=2πk/10, k=0,...,9. The columns are orthonormal by geometric summation and extend to a passive unitary with vacuum inputs. Spectators bypass. With a common static angular offset δ the observed mass is
c(1+B cos(α−φ))/10, c=.485, φ=δ+θ,
and a null of mass 1−c. This prices slots but assumes matched ports and phase stability. Extra ports are an explicit resource.

## SE2238B · PROVED · Odd test
At a nominal φ let X=cos(α−φ), Y=sum from h=1 to 4 of a_h sin(h(α−φ)), a=(10,−7,4,−2), both zero on null. Conditional on B,
E X=cB/2, E X²=c/2, E Y=E XY=E X²Y=0,
E Y²=c(169−106B)/2, and the slope of E Y holding the test fixed is 5cB.
Indeed all angular polynomials including the density have degree at most nine, so the grid integrates exactly by roots of unity. Odd integrands vanish. Orthogonality gives sum of squares 169 and adjacent product sum −106, with only the first harmonic contributing to the slope.

## SE2238C · PROVED · Reuse without covariance
For each first-half cell take the next 144 cells, for each second-half cell the preceding 144. Define W_i as the sum of X_j X_k over unordered distinct pairs in that neighborhood. Use T_i=Y_i W_i. Given the full path the mean vanishes. For distinct centers the product expectation vanishes too, since each center contributes one Y times at most one X from the other weight. This remains true even when neighborhoods overlap. The derivative at fixed test differentiates only the center in expectation. Thus reuse does not require independent paths or pilot slots.

## SE2238D · PROVED · Exact path reduction
Write M=E[W_i|B_i=1], Q_b=E[W_i²|B_i=b]. Both directions agree by detailed balance (stationary fluxes .9/9000=.1/1000). Start in state b, repeat transition then multiply the new state z by
1+(97/400)z(t+u)+(97/400)tu
144 times, and sum final masses. This computes the expectation of the product over neighbors of (1+tX)(1+uX) by conditional independence. Extract coefficients (2,0) and (2,2) for the first and second moments. Higher degrees cannot return. With p=.1 each test has slope D=5cpM and variance
V=c[p 63 Q_1+(1−p)169 Q_0]/2.

## SE2238E · PROVED · Unknown brightness
For n active cells the sum gives information at least nD²/V by score Schwarz. The statistic has zero mean for every path law and every phase-independent scalar survival near the model, so it is orthogonal to their nuisance scores. Indeed differentiate the zero mean at fixed test. Subtracting any linear combination of those scores from the angle score preserves its covariance nD, proving the same bound after nuisance projection. All observed strings have positive probability from the all-dark path. The numerical value is evaluated at the specified true law. No uniformity over arbitrary brightness is implied.

## SE2238F · PROVED · Paid offset
Use 166 blocks as above and 166 with exchange rails reversed before the common offset, giving φ=δ−θ. Reserve the last block for a known zero contrast with the same brightness statistics. The signed sum of T_i on signal blocks (reverse sign on reversed blocks) has zero offset derivative by equal sizes, θ derivative nD and variance nV with n=332 times 288. Hence the nuisance bound survives. Moreover the unconditional complex first moment of the angular report (null mapped to zero) is cp exp(iφ)/2. The forward moment times the conjugated reference moment identifies θ by its argument, removing the half-turn ambiguity. Empirical moment products across repeated independent trains give a consistent construction by the law of large numbers. No efficiency or finite error guarantee for that estimator follows. The permutation is a label swap preserving separability. EI2237D therefore still grants the comparison reader 2500 even assigning every slot to signal and revealing the offset.

## SE2238G · NO-GO · Offset mismatch
If the three configurations have independent unknown offsets, increasing θ by h and changing forward and reversed offsets by −h and +h preserves the full law, including reference. With a single orientation and no reference even a common offset confounds phase. The balanced result requires calibrated relative paths.

## SE2238H · NUMERICAL · Replay
[Integer polynomial replay](checks/control.py) and [output](experiments/control.txt) certify at least 2787.804 with known offset and 2779.432 after balanced calibration, uniformly in the angles. This exceeds the oracle ceiling by over 11.17 percent. The test family is evaluable at every proposed angle. The result concerns local information throughout the circle, not global minimax error. Port mismatch, switching dynamics and positive-band implementation remain open.

## SE2238I · NO-GO · One-train ambiguity
Post-design check prompted by the distinction between information and risk. Even with perfectly shared unknown δ, the schedule in F cannot reliably resolve a half-turn in one train. Compare (θ,δ) with (θ+π,δ+π). Both signal configurations have identical phases modulo 2π. On the event that all 288 reference slots are dark the entire conditional record law agrees, even including the correlated signal blocks. This event has probability .9(8999/9000)^287 by stationarity. For any estimate, circular errors strictly below π/2 at the two parameters are disjoint successes. Averaging failures under equal priors and retaining only the common event gives worst-case failure at least
.45(8999/9000)^287 ≥ .45(1−287/9000) > .435
by Bernoulli's inequality. This is a lower bound for this schedule with unknown offset. Distributing reference slots over the correlation time changes the event. Local score bounds alone cannot certify the global objective.
