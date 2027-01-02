# Forced reconstruction with a quantum side channel
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HP](../phase-2361-hidden-pilots/LAW.md). HP2361F changes because the mask can inspect a restricted flag. Constants and quota selected after design.

## PL2362A · CONDITIONAL · Contract
Keep HP's 100000 slots, source, nulls, trusted pilot reads, flips and block acceptance A. Before each mask decision the fresh .04 pilot coin supplies a side state P on pilots and S on science, normal states of the available von Neumann algebra. Conditional on the classical past, this is the only current information available to the mask. Independent quantum memory is allowed (slice a joint effect against its fixed conditional state to get an effect on the side system). The side probe has no backaction on the experiment. Given flag and mask, retain HP's science hypotheses before fresh settings. Require B's defect at most .00001 uniformly. Separately, for availability require conditional probability q of a faulty pilot per slot at most .00002 before the coin. Neither assumption is estimated from acceptance.

## PL2362B · PROVED · Sharp one-step cost
For a fault effect E write f=(.96 S+.04 P)(E), q=.04 P(E), α=.038. Set h=α(.96 S+.04 P)−.04 P. The least uniform δ with q≥α f−δ for every effect is
    sup h(E) = (‖h‖+h(1))/2.
Indeed 2E−1 ranges over self-adjoint contractions, and taking the real part after a scalar phase rotation preserves the supremum defining the functional norm. This is sharp before imposing availability. Restricting access can only lower the supremum. For P concentrated on a common symbol and S disclosing science on a distinct symbol with probability 1/4000 and otherwise common, the common coefficient is negative and δ=.038·.96/4000<.00001. Perfect disclosure on rare rows is allowed.

## PL2362C · PROVED · Inspection
Let F,J indicate fault and faulty pilot. With u=1−6α/7, the conditional mean of u^(−F)7^(−J) is
    1+(1/u−1)f−6q/(7u) ≤ 1+6δ/(7u).
Iterate over 11800 slots, apply Markov and sum over eight blocks. For G meaning fewer than 400 faults in each block,
    Pr(A and not G) ≤ 392 u^400 (1+6δ/(7u))^11800 < .0008.
The event H of at most 600 pilots per block fails with probability at most 8(1.01)^11800(.8)^600 < .000002 by the pilot generating function at 5/4. Under availability, successive conditioning on each ordered-in-time triple gives Pr(reject) ≤ 8 binom(11800,3)(.00002)^3 < .018.

## PL2362D · PROVED · Forced output
Use K=1170 and HP2361D's estimator, returning phasor 1 also on rejection. On G and H there are at least 10800 clean science rows per block. Expose flag and mask before each science draw. The clean-row uniform tape of HP gives joint shortage probability at most 8/20000 since m=10800·.124 and (m−K)²/(2m)>10. No conditioning on future acceptance is used.

HP2361C holds on science alone (its .026 already precedes pilot dilution). Set pilot increments to zero. Stop virtually before fault 400 or after K selections and pad with the ideal center as in HP. The predictable residual on each faulty science row is bounded by .05·.026 and the centered second moment by (1/λ²+.05²) times conditional selection probability, λ=1.75/1.36. Summing expected selections costs at most K. Orthogonal increments and HP's synthesis weights therefore give
    b=.00655+2.5·.05·.026·400/K, V=(1/2.88+4/1.28)(1/λ²+.05²)/K.
With t=.42 the root mean square before adding drift is bounded by √(((1−t·1.8/1.75)·.04)²+t²V)<.0289. Charge shortage on G (including possible H failure) at fallback cost and accepted G failure at diameter cost. For HP integrated squared phasor loss,
    E[1_A L] ≤ ((.0289+t b)²+.000402·.04²+.0008·.08²)/(1−.12²) < .00107.
Add Pr(reject)·.04²/(1−.12²) for forced output. Under availability the total is below .0011.

## PL2362E · PROVED · Witness
At threshold .095 average over all block slots with zero pilots. Center the HP null before the coin (mean ≤.96·7/96=.07), and the target after flag and mask, before science settings. On G and H the target average predictable mean is at least (10800·.132−400·.012)/11800>.120 by HP2361E. Each centering gives a martingale difference of conditional range at most four. Thus each joint wrong-and-accepted probability is below exp(−94400·.025²/8)+.000802<.0015. This is not a forced witness guarantee.

## PL2362F · NO-GO · Independent requirements
With S=P, disabling all slots has zero defect but rejection probability at least 1−.0008 by C. With perfectly distinct symbols, suppressing science only gives q=0 and certain acceptance with no science reports. Neither promise implies the other. Physical isolation and availability remain unverified.

## PL2362G · NUMERICAL · Controls
[Checks](checks/control.py) bound rational margins and use positive Taylor partial sums for exponential denominators. Priority open.
