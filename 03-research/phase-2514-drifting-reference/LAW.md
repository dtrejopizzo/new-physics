# Tracking a fixed phase through a causal reference path
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LF2513](../phase-2513-locking-frontier/LAW.md), [SS2512](../phase-2512-shared-standard/LAW.md). Replace the iid relative rotation by an unobserved path. Do not reveal its realized values to the estimator.

## DR2514A · CONDITIONAL · Access and metric
Keep LF2513's fixed phases, eight rails, fresh sources and jitter, survival η, ideal passive readout and worst case over 39/40≤z≤1. Before trial i the environment chooses τ_i using arbitrary past records and its own randomness, independently of current fresh preparation noise and private quadrature coins. Conditional on this choice the state is the specified rotated bundle. No persistent quantum side system is assumed. Require almost surely
    d_all = 1−|Σ exp(iτ_i)/n| ≤ D,    0≤D≤1.
This bounds dispersion around an unknown orientation, not angular velocity. Loss is squared shortest arc error for μ modulo π. Set A=1/(nη⁶), B=1/(nη⁸), B₀=min(1,B). The receiver knows n and η but not D.

## DR2514B · PROVED · Synchronized records
For n≥6 reserve floor(n/3) trials each for a first and second segment, and all remaining trials for a final internal measurement. Each segment has length at least n/4. In the first segment estimate z by the same-species internal signal exchange of LF2513C. In the second segment perform LF2513B's two signal/reference exchanges and the A exchange simultaneously on disjoint pairs of rails. Each time randomize the quadrature privately and independently. For segment two of length m put
    M_k=Σ exp(ikτ_i)/m,   d=1−|M₁|.
Pathwise d≤4D: project each unit phasor on the direction of the total sum (any direction at zero) and sum its nonnegative deficits on the segment. The second moment disk applies to the empirical law, so |M₂−M₁²|≤1−|M₁|².

Divide the sign vectors (twice the signed coordinate, zero on rejection) by 2w²η⁶ for the first three exchanges and by 2w²η⁴ for the A exchange. Their segment averages estimate, respectively,
    z,  z exp(iφ₁) M₁,  z exp(iφ₂) M₁,  |a|² M₂.
For each trial subtract its conditional mean given the history and current rotation, before drawing the quadrature. These residuals have zero conditional mean, and different times are orthogonal by iterated expectation. Their conditional second moments are bounded by Cη^(−6) or Cη^(−4) by the coincidence probabilities in SS2512. Thus the expected sum of squared errors V about these possibly random targets is ≤C A. This does not condition on the future path.

## DR2514C · PROVED · Receiver without a supplied D
Estimate d as one minus the clipped ratio of the first cross length to the first-segment length floored at .9. The norm triangle inequality yields (d_hat−d)²≤C V pointwise. Use T=√B₀/20. If d_hat≤T take the angle estimate from the two cross directions minus the A direction, halved as in LF2513B. Otherwise use the internal eight-particle estimator on the reserved final segment. For n<6 bounded error suffices up to constants.

On the cross branch the squared error is ≤C(V+d²) pointwise. For d≤.1 this follows from LF2513B's disk estimate and the three target lengths bounded below, using arbitrary angles at zero observed length. For d>.1 it follows from bounded loss. On selection d≤T+C√V and always d≤4D. Hence the expected contribution is O(A+min(D²,B₀)).

On the internal branch the conditional expected loss given all previous records is ≤C B₀ uniformly. Indeed use separate internal quadratures on the two groups. Each marginal measurement conserves its own group's number, so its conditional law is unchanged for every current rotation. The same martingale calculation as B and the internal vector bound of LF2513B apply conditionally. No multiplication of correlated unconditional errors is needed. If D≤T/8 the internal choice implies |d_hat−d|≥T/2 and has probability ≤C A/B₀. Otherwise B₀≤25600D², already sufficient. This proves the uniform upper order with no tuning to D.

## DR2514D · PROVED · Restricting indistinguishable priors to the path budget
Deterministic paths are included, so mixtures supported on them give lower bounds even for joint decoding. The aligned constant path gives the min(1,A) bound from SS2512D. For D>0 take LF2513D's two iid testing laws with locking defect d₀=D/16 and common shift zero versus
    t=min(d₀/4,1/(4√(n C₁η⁸))),
using its same mixed jitter and constant C₁. Before restriction their output variation under any measurement is ≤1/4. For either law the expected empirical defect is at most d₀ by convexity of modulus, so the probability of violating D is ≤1/16 by Markov. Condition each prior on admissibility. The change of each output law has variation ≤1/16 because the original is a mixture of the conditioned law and the discarded component. Thus the two admissible prior mixtures have variation ≤3/8. The nearest-endpoint test forces worst risk at least 5t²/64. This is a constant times min(D²,B); at D=0 this term vanishes. The argument uses mixtures of fixed paths and does not require that a feedback-dependent distribution be a product state.

## DR2514E · PROVED · Uniform law
Combining the two comparisons gives minimax squared risk
    Θ(min(1, A + min(D²,B))).
Constants are absolute over the declared source class; the lower bound is not a finite hardware certificate. In particular a path confined to an arc of half-width h about an unknown fixed direction has d_all≤1−cos h≤h²/2 for 0≤h≤π. The upper bound then has an orientation term at most of order h⁴. The lower prior need not satisfy an arc constraint, so no matching arc-class claim follows.

## DR2514F · NO-GO · Separating the measurement times
Take equal halves with τ=0 followed by τ=h, 0<h<π/2. Estimating both first-harmonic directions exclusively in the first half and subtracting the second-harmonic direction measured exclusively in the second gives μ−h even at the population level. The empirical defect is 1−cos(h/2), so this plug-in bias squared is order D rather than D² as h tends to zero (by the cosine Taylor bound). With synchronized full-path moments the first moment has angle h/2 and the second has angle h, giving zero bias. This refutes the separated plug-in rule, not every sequential design.

## DR2514G · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the empirical disk and segment inequality by rational phasors, and the separated-estimator example by complex multiplication. Full-text priority remains open.
