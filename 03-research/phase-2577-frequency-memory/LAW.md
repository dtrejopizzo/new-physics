# Frequency memory across the calibration boundary
## Record check
[Design](DESIGN.md), [screen](bibliography/), [AF2576](../phase-2576-arbitrary-flags/LAW.md), [LE2575](../phase-2575-leaked-exchange/LAW.md), [HE2574](../phase-2574-hidden-exchange/LAW.md). Reopen independent preparation. Retain the continuous positive-frequency packets, finite gate, delayed input and paid unknown offset.

## FM2577A · CONDITIONAL · Stationary model
Start with a uniform frequency pair X₁=(i,j). At each subsequent step independently copy the preceding pair with probability ρ, otherwise redraw uniformly with replacement. Keep fresh random phases λ,ξ, independent detection and fresh particles on every use. Given the frequencies the preparations are products across uses. Permit an arbitrary per-use binary flag channel on the current pair with independent coins, no source phase leakage. Use fixed schedules and no reset between settings. The common delay and offset are stable. This is classical source memory and does not model coherent bath backaction.

## FM2577B · PROVED · Local receiver bound
Give the PPT receiver the entire copy coin list, and disclose both labels on every run containing a copy transition, including its initial draw. Runs are defined by coins, not by accidental equality on redraw. Conditional on coins, singleton labels remain independent uniform and therefore contribute at most C=a²/[d(1−a²)] per use to expected transpose information by AF2576C. On longer runs, conditional on the revealed frequencies there is a product of known-label states. Each has phase information a²/2 after transpose by the two-dimensional block calculation LE2575C with both marginal support sizes one (diagonals 1/4 and off-diagonal magnitude a/4). Extra flag data carry no phase given the labels. All conditional products allow joint PPT effects across slots. The chance a slot touches a copy coin is at most f=1−(1−ρ)² by independent neighboring coins, including the smaller endpoint probabilities. When C≤a²/2 this gives

    C_mem=(1−f) C + f a²/2,
    worst local chord risk ≥ 1/(1+T C_mem/4).

Indeed condition on the auxiliary data before the two-torus score argument of AF2576C and average the directional information, each slot having angular speed ±1/2. The enlarged receiver can simulate the original by ignoring the disclosures.

## FM2577C · PROVED · Correlated quadratures
Ignore flags. Before gating, let Y_i be the signed score with incomplete detections assigned zero. Its marginal expectation is the same as LE2575D by stationarity, with second moment p=s/2. For i<j the covariance is bounded in absolute value by p ρ^(j−i): a refresh makes the endpoints independent with unchanged marginals, and on no refresh Cauchy bounds covariance by p. Thus for any real weights w,

    Var Σ w_i Y_i ≤ p (1+ρ)/(1−ρ) Σ w_i²

by 2|uv|≤u²+v². For a lower deviation u>0 of the weighted sum, the tail is at most

    exp(−u² (1−ρ)²/(2 Σ w_i²)).

To see this reveal X_i,Y_i successively. Conditional on the preceding history the possible conditional expectations after this reveal have range at most 2 Σ_{k≥0} ρ^k |w_{i+k}| (extend weights by zero). Couple future refresh coins and draws so all dependence disappears at first refresh. Fresh outcome noise leaves only X_i relevant to future means. The sum of squared ranges is at most 4 Σ w_i²/(1−ρ)² by the triangle inequality in sequence norm. Applying Hoeffding's exponential moment inequality conditionally to each centered martingale increment and optimizing the exponent gives the tail.

For either source type, the radial and perpendicular projections of the sample mean use weights of squared norm 1/n across the full schedule, with zeros on other slots. Hence [PE2572C](../phase-2572-paid-exchange/LAW.md) gives the upper bound

    4p(1+ρ)/[(1−ρ)n(1−δ)²r²] + 8 exp(−n δ²r²(1−ρ)²/2)
    + 8Tπ²/(BH−.01)².

Here r is a lower contrast and B|τ|≤.01. The gate union bound needs only single-packet tails. No independence between estimates or nonoverlap of memory runs and measurement blocks is used.

## FM2577D · NUMERICAL · Budget
Use T=50000, d=64, a=.8, n=12500, δ=.2, BH=200000, s=.98², r=.4·.965s and p=s/2. For 0≤ρ≤.015 evaluate both monotone penalties at .015. The [certificate](experiments/control.txt) gives exchange risk below .00191 and local risk above .00218, a ratio below .875. This is a sufficient interval for the paid β comparison, not a critical memory probability. It assumes ideal input banks and ignores reset overhead.

## FM2577E · NO-GO · Frozen source
At ρ=1 every single-pair marginal is unchanged. Yet the local receiver can measure rail and band on the first 20 A inputs. Rail outcomes are independent fair bits even conditional on labels. Seeing both rails identifies i,j with failure probability 2^−19. Then use HE2574E on remaining copies with label-dependent alignment. At local quadrature, equal signal and standard counts give efficient information (T−20)a²/16 conditional on success, as the product sign has amplitude a/2. On failure output a constant. Success is phase independent, so multiply by 1−2^−19. This exceeds TC/4 for the independent binary bound at the stated parameters. Thus the independent local information ceiling fails, even without flags. This does not prove that local risk beats joint risk in the frozen experiment.

## FM2577F · NUMERICAL · Replay
[Checks](checks/control.py) verify cost inequalities and frozen information. No experimental or priority clearance.
