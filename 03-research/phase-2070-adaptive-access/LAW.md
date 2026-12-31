# Timing the choice of access
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PP2069B–F](../phase-2069-prior-path/LAW.md), [AR2068B–E](../phase-2068-angle-risk/LAW.md), [grid](../phase-2068-angle-risk/experiments/control.txt). The adaptive trigger reopens 2069-5. The quartic amplitude, path selection and hard-cap construction followed initial trials with the quadratic amplitude. Priority open.

## AA2070A · PROVED · A strict timing separation
In the 2069 continuous experiment fix 50000 trials per sign. On each shot the receiver can request the full register (cost one) or its real part in the fixed basis (free). A classical choice may use previous results and a quantum memory via an instrument. The following are necessary integer caps on the expected total cost uniformly over phase and calibration, hence also necessary hard caps.

| Worst MSE target | Before current input | After remote bit | After remote bit and register number |
|---|---:|---:|---:|
| .0244 | 24988 | 23263 | 4463 |
| .0267 | 16083 | 14973 | 2873 |

With an ideal nondestructive number flag, a hard cap of 22000 suffices for .0244. Thus even the best adaptive strategy seeing only the remote bit before choosing cannot meet this target at the same cap. These are access costs, not costs of all readout, energy or wall time.

## AA2070B · PROVED · Input convention
Use the independent block states of PP2069D. Reveal no current flag, the remote bit alone, or both flags before charging, respectively. Unrevealed flags are included in the delivered state. Each branch receives its fresh conditional state independently of the memory given the flags and parameters. Free replacement by the real part defines a statistical experiment on product inputs, equivalently removing the imaginary coordinate for free observations. The paid option delivers the original state. A real single-shot POVM has identical probabilities on the replacement. No physical transposition channel is assumed. Exclude coherent superpositions of access choices and preliminary probes of the current register beyond the granted flags.

## AA2070C · PROVED · Memory accounting
For finite quantum memory and finite classical records use the maximum scalar Fisher information over final POVMs. This equals the symmetric score norm by PP2069D, also on singular blocks by solving in an eigenbasis with coefficients twice the derivative divided by the sum of eigenvalues, zero for two null indices. The null-null derivative vanishes by two-sided positivity. A parameter-independent instrument retaining a classical branch cannot increase this maximum since any final POVM pulls back. On orthogonal branches the score norm is the classical flag information plus the probability-weighted conditional norms, by adding each log-weight derivative to its centered score. Zero branches have zero derivative and may be omitted at that point. Adding a fresh conditional input adds its norm by product centering.
Consequently revealing a flag adds its classical information, choosing an action by instrument cannot increase memory information, and receiving the chosen conditional input adds its conditional norm on average. Final processing obeys the same contraction. Iterate from a parameter-independent memory. Our theorem covers arbitrary finite dimensions, not an unrestricted infinite-memory model.

## AA2070D · PROVED · Increment prices
Let B,F be 2069's real and full scores. Let δ_t be the difference of full and real subnormalized singles scores for remote label t. It is nonnegative since averaging with the conjugate cannot increase the best Fisher information (convexity of squared derivative over mass and conjugating the POVM). The flag-mass term cancels. With remote mass L_t and joint singles mass T_t the largest incremental prices at signed phase y are respectively
    F−B, max_t δ_t/L_t, max_t δ_t/T_t.
Indeed nonsingles carry zero increment. The unconditional free contribution including flags remains B. Thus at fixed θ the final information is at most
    50000[B(θ)+B(−θ)] + Eθ[cost] max_{y=±θ} price(y).
This permits correlation of the chosen sign with the data provided both quotas are filled. It also covers discarding shots by completing quotas with ignored free observations.

## AA2070E · PROVED · Integrated converse
Take PP2069C with r=.0015 and k=.0008. For x=θ/.8 choose prior density proportional to f² with f=(1−x²)(1−x²/4). Write Z for the integral of f² from zero to one. Its prior information is
    H=4(25/12−1+1/7)/(.64 Z)
by integrating the squared derivative. For uniform expected cap m, integrate D, then use the integration by parts of AR2068F. Risk is at least the reciprocal of H plus 100000 times mean B plus m times mean maximum price, all in the denominator. H below checks the integer immediately below each entry of A. The earlier predetermined certificate used a different prior. The stronger first column gives no evidence that adaptation hurts.

## AA2070F · PROVED · Hard-cap construction
Read the number without resolving the two single modes. Since the states are block diagonal this preserves their conditional coherences. Request full access on singles until the cap, using AR2068D's immediate measurement. Process other sectors for free. Couple to unrestricted data until overflow, then return zero. Each singles probability is
    2b(1−b)+(1−2b)s ≤ 2(.054)(.946)+.892 D/2 < .1981
by monotonicity in b,s on the box. The expected count is below 19810. For an independent Bernoulli sum, each centered log moment generating function has second derivative at most 1/4 (tilted Bernoulli variance) and zero value and slope at zero. Exponential Markov optimized at four times excess divided by sample size bounds overflow by exp(−2·2190²/100000). Even multiplying by 2.56 for clipped loss costs less than 10⁻²⁵. The unrestricted grid ceiling .023788 plus .0005 interpolation leaves ample slack below .0244. This comparison is between information services. A destructive counter that erases the singles state cannot implement this construction.

## AA2070G · PROVED · Boundaries
Without the current number flag the 22000 cap fails even with the remote bit. With both flags the minimum hard cap for .0244 lies between 4463 and 22000 inclusive. The gap is unresolved. A common current sign, postselection without counting rejected preparations, or allowing arbitrary weak previews would change the accounting. No rate extrapolation, hardware feasibility or gain over all physical receivers follows.

## AA2070H · NUMERICAL · Replay
[Source](checks/control.py), [output](experiments/control.txt). Reuse PP2069H outward arithmetic with 800 symmetric slabs. Integrate f² by its polynomial primitive. Take upper endpoints across reflected slabs and allowed labels before averaging. Five calibration paths include the earlier (18,7) control in units of .0001. Score ceilings are in billionths and targets in millionths. Separate assertions check all six exclusions and the construction slack. No sampled data.
