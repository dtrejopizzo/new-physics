# A finite obstruction after releasing the entire classical controller
## Record check
[Design](DESIGN.md), [screen](bibliography/), [frozen programs](../phase-2893-frozen-calibration/LAW.md), [pilot interface](../phase-2891-weak-pilots/LAW.md), [target](../phase-2887-null-routing/LAW.md). Reopen 2893-7 by discarding conditional independence of released words. The numerical pair was selected by exploration. Its certificate does not depend on optimal parameter selection.

## AA2894A · CONDITIONAL · Experiment
Use N=80000 independent signal inputs, M=20000 weak pilots, nominal trace cap τ=.195 per signal and survival in [.99,1]. Permit arbitrary single-copy positive click effects of summed trace at most τ, with null collecting everything else. A pilot supplies a click with pre-loss probability at most τ and any known conditional label independent of survival. Allow history-dependent measurements, signal and pilot ordering, private coins and an arbitrary randomized map of the whole history to N words. Exclude coherent memory and side information revealing the actual survival or input. Compare against the filled product word law without extra loss. Test world zero with diagonal second population p=.188 and survival h=.99314 versus world one with q=.192 and k=.99.

## AA2894B · PROVED · Exact adaptive affinity
Write B(P,Q)=∫√(dP dQ), with integration against a common dominating measure understood. Cauchy on each output fiber shows B cannot decrease by a common channel (equivalently apply conditional Cauchy under the mixture law). For these worlds every signal action is a randomization of two extremal bits. For effect i with diagonal x_i,y_i choose branch (i,first) with probability x_i/τ or (i,second) with probability y_i/τ, using leftover probability for a sure null. On the chosen orbital's click return i. The two bit pairs of parameters are

    (τh(1−p),τk(1−q)),   (τhp,τkq).

The diagonal laws make this simulation exact even for nondiagonal effects. For continuous outcomes use the two diagonal measures. Keeping the branch label gives the weighted average of bit affinities and hence a lower bound by their minimum b. Every pilot similarly has affinity at least c for the pair (τh,τk).

With n signals and m pilots remaining, the conditional future affinity is at least bⁿcᵐ. Indeed at any common past apply induction to each child, multiplying by the square root product of the next two probabilities and summing. The action at a common history is the same rule under both worlds. Randomize with logged coins, padding unused trials. Repeating the minimizing orbital and maximal pilot achieves equality before decoding. Thus bᴺcᴹ is the exact minimum history affinity and bounds the decoded affinity below. This is not an assertion of optimality for total variation.

## AA2894C · PROVED · Target statistic
Merge both singles into one word. The nominal double, vacuum and single probabilities at population x are

    (.1501x, .205−.0349x, .795−.1152x).

Each actual component differs by at most e=3·10⁻⁹ by the effect bounds of NR2887A (the single mass changes by the trace perturbation minus twice the double increment). For nominal vectors u,v the actual one-trial squared root distance is at least

    G=Σ (|u_i−v_i|−2e)²/(√(u_i+e)+√(v_i+e))²

since each nominal difference exceeds 2e. Thus target product affinity is at most (1−G/2)ᴺ. The same grouping of simulated words preserves the history lower bound.

## AA2894D · PROVED · A bounded witness
For grouped target laws P,Q let f be √(Q/P) clipped to [1/4,4]. For any two simulated laws P',Q' on those words, the arithmetic-geometric mean gives

    B(P',Q') ≤ (E_P' f + E_Q' 1/f)/2
              ≤ (E_P f + E_Q 1/f)/2 + (15/4)δ

if each original output TV error is at most δ. On the upper clipped tail the excess over target affinity is the integral of (√(Q/P)−4)²/8 against P. The lower tail reverses P and Q. For z≥4 the maximum of (z−4)²/z⁸ occurs at z=16/3 by differentiation. Hence the combined excess is at most

    [3⁶/(4⁸·4⁷)] max{∫(Q/P)⁴dP, ∫(P/Q)⁴dQ}.

Each fourth moment factors. For example the second is bounded by [Σ (u_i+e)⁴/(v_i−e)³]ᴺ. This gives a finite TV lower bound without assuming a likelihood ratio bound for the simulator.

## AA2894E · NUMERICAL · Certified separation
The [rational replay](checks/control.py) rounds square roots by integer square root at scale 10²⁴ and powers by directed squaring. [Bounds](experiments/control.txt) give history affinity above .879833714, grouped target affinity below .877981418 and clipping cost below .000409818. Therefore uniform TV error exceeds .00038466. This does not exclude .003845. The positive lower bound applies even after feedback and block decoding. The larger frozen-program bound cannot be substituted here.

## AA2894F · PROVED · Exact next testing reduction
For unnormalized prior weights x,y≥0 let V(n,m,x,y) be maximal correct binary testing mass with n signals and m pilots remaining. V(0,0,x,y)=max(x,y). For each available bit pair (a,b) from B form

    V(n',m',xa,yb)+V(n',m',x(1−a),y(1−b)),

decrementing the resource used. Take the maximum over the legal choices. This is exact by B's randomization, backward induction and attainability of each bit. All pilots can be taken first because their maximal bits are independent of the unknown signal conditional on the world and can be stored until requested. Equal-weight history TV is V(N,M,1,1)−1. Unlike the affinity recursion, the maximizing action can depend on the posterior. No large-horizon evaluation is claimed.

## AA2894G · OPEN · Remaining gap
Does fully adaptive decoding meet .003845? The pair certificate only excludes arbitrarily accurate simulation. Next seek a tighter testing certificate or a more informative decision problem, without transferring the independent-word hypothesis from phase 2893.
