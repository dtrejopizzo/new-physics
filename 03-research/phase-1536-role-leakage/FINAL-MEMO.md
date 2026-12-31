# CLOSED · Distinguishable settings and a sharp radial ambiguity
## Record check
[Search](bibliography/). DERIVED. Extend [1535](../phase-1535-private-audit/FINAL-MEMO.md) with a quantum side register. The diameter, gain range and constants are post-design. Keep the six labelled choices (two signed axes and two pilots), discard private F coins, and protect collection. Given past history and current choice c, the controller including all its memory has density σ_c independent of the twirled current electronic state and fixed across candidate current disk inputs for the one-step test. Allow fresh private work space for the controller. A common charge-preserving control at action ≤π/4 acts on D and controller, leaving the spectator untouched. For sequential bounds impose the hypotheses conditional on every past at the true parameter. No inference about the microscopic origin of a side record.

## RL1536A · PROVED · Universal one-step cancellation
Average over the two spectator values. Write L for large-to-small transfer and S for small-to-large transfer. Each is the expectation in σ_c of a fixed effect bounded by I/2 by the [angular bound](../phase-1524-transfer-budget/FINAL-MEMO.md). For small input weight w the output weight is L+gw with g=1−L−S. The input weights are 3/8 ± z_j/4 on signed axis j, 1/2 and 1/4 on pilots A,B. Collection multiplies differences of output weights by 8H. Thus for the 1535 scores

    E U_j = 2(L_+−L_−) + 3(g_+−g_−)/4 + z_j(g_++g_−)/2,
    E V = 4(L_A−L_B)+2g_A−g_B.

For E U=z E V at every z under every common control it is necessary and sufficient that all six σ_c coincide. Sufficiency follows by substitution. For necessity one can implement either L or S alone equal to half the expectation of any chosen projection on the tag. Conditionally on the projection rotate just the selected incoming sector with a fresh work space into unused opposite-sector states through π/4. Concretely pair each selected word at work index zero with a distinct opposite word at a nonzero work index in the same D charge. Leave all other initially occupied words fixed. The direct sum generator has off-block action π/4. Taking S alone at z=0 forces equal tags within each signed pair since projections separate states. Equating coefficients with S alone then gives σ_j=2σ_A−σ_B. With L alone it gives −σ_j=2σ_A−3σ_B. Together these force equality. This is a worst-control criterion for this score, not a necessity for tomography with redesigned settings.

## RL1536B · PROVED · Tolerance for a role label
Let all four science settings have tag σ and both pilots tag ρ. Suppose trace distance (half trace norm) is at most δ each step. Then |ΔL|, |ΔS|≤δ/2 by the effect bounds. Thus the residual W of 1535 has conditional mean (g_science−g_pilot)z of norm ≤δ. Its raw second moment bound is unchanged because every choice retains the same charge bound. Centering only decreases covariance and raises the norm bound to at most 51.

At δ≤.01 repeat the six-direction proof in 1535 B. False acceptance at error above .4 forces a centered projection average above .26 since .78·.4 cos(π/6)>.27. The probability is at most 2B(.26,858,51)+4B(.26,429,51)<.042 at 100000 total shots. Under the same RMS action cap as 1535 C, the pilot gain still averages at least .98, so rejection stays below .031. These are joint-event and power bounds. The .01 is a sufficient tag distance, not an inferred hardware specification.

## RL1536C · PROVED · Exact diameter even with all sector labels
Consider stationary iid role channels and exact conditional output weights including the pilots, before collection. Require pilot gain ≥h=.9 and δ in [0,.1]. Among inputs with the same labelled weights the maximum Euclidean separation is

    D = (8δ/5)/(h+3δ/5).

Indeed the pilot weights fix pilot L,S. Science gains are ≥h−δ. Equality of science midpoints means 5ΔL=3ΔS between worlds, and |ΔS|≤δ by comparison with the common pilot. Thus science gains differ by at most 8δ/5. Equality of signed differences fixes the vector gain times z. Positive gains force collinearity, so separation is at most the gain difference divided by the larger gain. Maximizing this ratio gives D.

For attainment take both pilot transfers p=1/20. World one uses science transfers (p+δ/2,p+δ/2), world two (p−δ/10,p−δ/2). Choose real z values 1 and (h−δ)/(h+3δ/5). The midpoints and signed differences agree. Implement the same side channel in both worlds, revealing role with probability δ and otherwise a blank. In world one use revealed pilot transfers (0,0), revealed science (1/2,1/2). In world two use revealed pilot (1/10,1/2), revealed science (0,0). In either world take blank transfers equal to the pilot pair minus δ times the revealed pilot pair, divided by 1−δ. Both components lie in [0,1/2]. Implement each transfer pair by the disjoint work-index rotations of A in both directions with angles arcsin of the square roots. Apply a final sector twirl. Each spectator block now has identical conditional densities across worlds for every label, so any collective terminal readout after common collection also agrees. This uses inaccessible fresh work registers, without a fixed thermal memory budget.

By the squared-distance midpoint identity any estimator has worst risk ≥D²/4 for every sample size on this class. At δ=.1 the floor is 1/144. A fixed positive leakage can obstruct consistency while retaining coarse finite accuracy. The diameter concerns this schedule and ideal sector statistics, not all possible passive encoders.

## RL1536D · NUMERICAL · Checks
[Output](experiments/local.txt) encloses the tail via positive exponential sums and tests 101 rational instances. The first check used integer division via Python / producing a float for the unit endpoint and failed equality. Replacing that input by Fraction(1) restored exact arithmetic. No change to the proof.

## Decision
Next test whether trusted randomization after the last leakage point can restore identifiability without hiding the nominal signal versus pilot schedule. Physical isolation, the full continuum, priority and all gates remain OPEN.
