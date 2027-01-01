# Two prices for a correlated stream of phases
## Record check
[Design](DESIGN.md), [screen](bibliography/), [all hits](../phase-2216-memory-pressure/LAW.md), [iid partial hits](../phase-2222-threshold-exponent/LAW.md). The block hit count need not be binomial. We reserve a small portion of the stream to enforce an exact quota.

## MS2223A · CONDITIONAL · Experiment
Let Ω_n be stationary consistent positive matrix-valued probability measures (total trace one) on n hidden targets with finite-dimensional quantum probes per site. Assume for every cut, as measures in positive order,

    a Ω_m ⊗ Ω_n ≤ Ω_(m+n) ≤ b Ω_m ⊗ Ω_n,    0<a≤1≤b<∞.

Targets may be continuous. A joint POVM reports guesses at selected indices. Given targets and guesses, independent coins score hits with probabilities g(target,guess) in [0,1]. Allow exact matches on finite alphabets or continuous scores on compact metric spaces. Require a blind randomized guess with hit probability ≥δ>0 uniformly. The score coins are unavailable during decisions. Let G_n maximize (as a supremum) probability of at least r hits with exactly h answers, h/n→α, r/n→β, 0<β<α<1.

## MS2223B · PROVED · Block pressure
Let W_k maximize expected exp(sA+tC) over arbitrary answer counts A and hit counts C on k sites, real s and t≥0. On independent blocks W multiplies even for collective measurements. Indeed each report has a positive reward matrix obtained by integrating its conditional exponential reward against Ω. Independent block reports give tensor products. For finite report grids the dual minimizes trace over common upper bounds, with strict feasibility on both sides. Product upper bounds and product POVMs match. Compact continuous guesses follow by uniformly approximating guesses on finite nets for each fixed length, keeping blank patterns unchanged. Hidden-target integration requires no discretization.

Thus a W_m W_n ≤ W_(m+n) ≤ b W_m W_n by positivity. Write f_k=k⁻¹ log W_k. Tiling by k with bounded remainder yields liminf f_n ≥ f_k+log(a)/k and limsup f_n ≤ f_k+log(b)/k. Sending k to infinity gives a limit f with these uniform bounds. Put

    L_k = min_{s∈ℝ, t≥0} [f_k−αs−βt],   L = min [f−αs−βt]

on the same domain. Indeed with u=s+t each objective dominates max(0,u+log δ)−αu+(α−β)t by silence and blind guessing. This gives uniform coercivity. Continuity follows from bounded slopes. Exponential domination on success gives limsup n⁻¹ log G_n ≤ L.

## MS2223C · PROVED · Repeated blocks with slack
At minimizing prices for L_k a randomized block measurement has exponentially tilted means E A=kα and E C≥kβ, with equality for t>0, allowing closure of attainable laws. To see this take the compact convex closure of probability vectors on the finitely many count pairs. The gradients of active normalized log rewards form a compact convex set of tilted means divided by k, since their denominators coincide. Directional derivatives are maxima over this set by taking convergent maximizing subsequences and uniform Taylor expansion. Separation from (α,β), or from the upward ray there when t=0, gives a feasible descent direction, impossible.

Fix a small fraction ε>0. In an independent product comparison use M=floor((1−ε)n/k) main blocks and the remaining l=n−Mk sites as one reserve block. Under the tilted product law both main totals differ from their means by at most n^(2/3) with probability tending to one by bounded variance per independent block. Undoing the tilt costs a factor at least exp(Mk L_k−(|s|+t)n^(2/3)) on that event. At zero hit price no control of an excess mean is needed. For each fixed n the probability of this count event is continuous in the original block law, so closure costs at most a factor two by approximation.

Use only the observed answer count to fill h−A_main slots in the reserve by independent blind guesses. On atypical reports truncate or fill arbitrarily if necessary. On the event above the required slots equal αl+o(n), lie between zero and l, and exceed the hit shortage bounded above by βl+o(n). All reserve guesses hit with probability at least δ^l even for correlated reserve targets. The true chain dominates this product comparison by a^M. Let n grow then ε decrease to zero. Therefore

    L_k+log(a)/k ≤ liminf n⁻¹ log G_n ≤ limsup n⁻¹ log G_n ≤ L ≤ L_k+log(b)/k.

The exponent equals L with certificate width log(b/a)/k. No smoothness of pressure or iid assumption on individual hits was used.

## MS2223D · CONDITIONAL · Passive phase experiment
Take disjoint temporal cells inside a bounded aperture with two normalized orthogonal orbitals per cell, for example translated smooth compactly supported bumps on disjoint half cells. Put one fermion per cell. In the ordered wedge identification of these sectors a bright cell holds (|0⟩+exp(iθ)|1⟩)/√2 and a dark cell holds I/2. Phases are independent uniform angles. Conditional states factor given a stationary two-state Markov brightness path independent of phases. Supply a readable classical brightness flag. Strictly positive transitions T give the cut constants min and max of T_ij/π_j for stationary law π by path likelihood ratios and positive integration. A balanced orbital mixer and occupation counters read the plus/minus basis. These even observables commute across cells. This is a time-mode CAR embedding without a positive-energy or finite-bandwidth realization claim.

## MS2223E · PROVED · Exact phase score
Use g(θ,φ)=(1+cos(θ−φ))/2, a randomized fidelity score. The phase-averaged state is I/2. The hit-weighted bright state is I/4+(cos φ X+sin φ Y)/8 by Fourier integration, with X,Y the Pauli matrices. It is dominated by 3/4 times the average. The dark ratio is 1/2. Conditional on flags, each fixed joint report and any earlier hit pattern, tensoring this inequality with the other positive score matrices and tracing against the report effect bounds each next hit probability. For continuous reports the inequalities integrate against the POVM on any report set. Sequential uniform coupling thus dominates the actual hit count by independent coins of these caps for the selected flags. Replacing dark by available bright slots increases the tail. Measuring the plus/minus basis and guessing 0 or π saturates each cap independently. Hence conditional on J bright sites the exact optimal tail is that of

    Bin(min(J,h),3/4) + Bin(h−min(J,h),1/2)

with independent terms. The same cap argument maximizes exponential reward by answering each flag when z(1+(y−1)p)≥1 for z=exp s, y=exp t and cap p.

## MS2223F · PROVED · Distinct rates at fixed local calibration
Take π_bright=1/10, α=.9, β=.63. For iid flags use z=4/5, y=3/2. The one-site reward is 101/100. Thus the exponential upper rate is log(101/100)−.9 log(4/5)−.63 log(3/2). With bright persistence 999/1000 and dark-to-bright probability 1/9000 the stationary marginal is unchanged. The all-bright path alone gives lower rate log(999/1000) since .63/.9<.75 and the conditional tail tends to one. The strict separation follows by raising the positive bases to power 1000 as checked below.

## MS2223G · NO-GO · Single-site substitution
The two experiments have identical one-cell target-probe laws, including flags, and identical optimal local analyzers. Their distinct rates preclude recovering the exponent from those laws. Persistence changes the frequency of favorable blocks. The example uses classical memory and supplies no witness of quantum memory. Both models have typical best mean hits per site .1×.75+.8×.5=.475 by the finite-state ergodic law and E. This change of rare tails need not improve typical reconstruction.

## MS2223H · NUMERICAL · Finite separation
At (n,h,r)=(1000,900,630) the [rational calculation](checks/control.py) bounds iid success above by 4.01×10^−20 and persistent success below by .03679 using just the all-bright event. [Output](experiments/control.txt) gives floors in units of 10^−24. These are probabilities of a scored stream event, not precision for repeated copies of one unknown state. No experimental data are used.
