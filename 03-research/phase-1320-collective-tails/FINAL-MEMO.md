# CLOSED · A joint tail test without passive resets

## Record check

[Coverage](bibliography/). PP1319C bounded an additive mean. PP1319D explicitly required additional reset assumptions for concentration. We change the proof by weighting the input operators before contracting a joint effect. Thresholds selected in analysis. DERIVED, priority OPEN.

## CT1320A · PROVED · A positive decomposition of the weighted message

Use the PP1319A independent hidden keys, finite or continuous, on the fixed L-particle sector of 2L modes. D=2m, c=2^(1−L). Each reported vector w has ℓ¹ norm at most one, including the sparse reports of PP1319D. Write S=Re Σ conjugate(z_j) w_j, so |S|≤1. No labels or scores reach the receiver before all reports are fixed. For 0≤u≤1 define

B(w,u)=E_key (1+uS)ρ = [I+(ur/2) Σ_j (w_j |B_j〉〈A_j| + conjugate(w_j) |A_j〉〈B_j|)]/D.

This uses just the two character moments. B is a convex mixture of pure Slater states. To see this, for one target pair match the L occupied sites to the L empty ones. On each edge put a balanced superposition with relative phase θ_i and multiply the second amplitude by a random sign s_i. Choose the signs uniformly conditional on product +1. In the wedge expansion two distinct words retain coherence only if they differ on every edge: flipping a sign inside and a sign outside a proper nonempty difference set cancels its character. Take A as the all-first word. Choose the first L−1 phases independently uniform on fifth roots and the last so their product phase gives the desired total, correcting the fixed ordering sign. A complementary coherence with mixed orientations averages to zero since some remaining exponent is ±2. The target survives with modulus 2^(−L), equal to every transverse diagonal. Thus scaling this mixture by 2ᴸ/D and filling all nontransverse diagonals with occupation Slaters produces I/D plus a target coherence of modulus 1/D. Mix these constructions with weights ur|w_j|/2 and fill the remaining mass with I/D. 

For any simple unit wedge ψ on this sector, the determinant bound of CI1315A gives

〈ψ|B|ψ〉 ≤ (1+uβ)/D,    β=rc/2.

Indeed the absolute complementary product is at most c/2. This is sharp for a specified word pair by a matched balanced wedge with aligned phase and a single-coordinate report. Sharpness here concerns a branch, not a full normalized measurement.

## CT1320B · PROVED · Multiplication under collective passive processing

Give the receiver N independent signals and allow any joint passive circuit of AO1317A with Slater ancillas, classical feedback and arbitrary final reports across messages. Orthogonal message sectors embed by ordered wedge. Refine all outcomes into rank-one global Slater effects before restriction to the sectors. This follows by pulling a complete occupation outcome backwards as in AR1302B. Contracting a joint simple wedge against a fixed simple wedge on other registers and projecting to the remaining orbital space yields a simple wedge or zero, by successive single-orbital contractions and exterior projection. No product assumption is made about the effect.

For a fixed terminal effect M with fixed reports, contract all weighted factors but the first using A's mixtures. Each summand then obeys A's scalar bound on the remaining input. Replace B₁ by (1+uβ)I/D in this expectation. Iterate since I/D is itself a Slater mixture. This gives

tr M (⊗ B_i) ≤ (1+uβ)^N tr M (I/D)^{⊗N}.

Here I means the identity on each message sector, with operators embedded by zero elsewhere. This is a restricted expectation inequality. It need not hold in positive operator order. The same reasoning allows independent random passive environments and arbitrary extra Slater mixtures by convexity.

For t≥0 convexity gives exp(tS)≤cosh(t)(1+tanh(t)S). Apply the product inequality before summing effects. Even conditional on any positive-probability terminal record, the ideal exponential moment of the total score is bounded by (cosh t+β sinh t)^N because the unweighted record probability is exactly the right-hand trace. Thus for a>β,

Pr{mean S≥a} ≤ exp(−N(a−β)²/2).

Indeed the logarithm of the one-factor bound has derivative β at zero and second derivative at most one by the variance of a tilted sign. Optimize the resulting quadratic. This does not require a sequence of conditionally independent scores. Finite mode bounds pass to limits in record TV on the finite key design.

## CT1320C · PROVED · Preparation margin and limitation

Allow independent actually prepared states σ_i(z) on the same sector with ‖σ_i(z)−ρ(z)‖op≤δ/D uniformly. The weighted average for each record is bounded in positive order by B_i+δ I/D since the weights are nonnegative with mean one. Replace all factors by these majorants first. Each majorant is an unnormalized Slater mixture so B's iteration now gives the unconditional moment bound (cosh t+β sinh t+δ cosh t)^N by summing the *ideal* trace weights. The unconditional tail is at most

exp{−N[(a−β)²/2−δ]}

by 1+δ≤exp δ. This does not assume that the actual states themselves are Slater mixtures. Correlated side channels or unbounded entangled ancillas are excluded.

## CT1320E · NO-GO · Marginals alone

Counterexample to a guarantee from single-message marginal calibration alone: fix one common uniform 21-key phase index H for all N inputs. Each marginal is ideal. Announce w₁=1 and all other coordinates zero on every trial, ignoring the apparatus. With probability at least 1/21 the mean is one. Thus independence is substantive.

## CT1320D · CONDITIONAL · Full scheduled run

Use L=3, r=.3, N=96000 independent 21-key challenges, threshold .112 and δ=.002 (operator norm tolerance .0001). The ℓ¹ report restriction yields β=.0375 instead of the earlier Euclidean bound .075. The [rational check](checks/local.py) gives false positive probability below 10⁻³⁰ even with one joint passive readout. This is a model bound, not an observed frequency.

For the alternative use PP1319D's prescribed parity pointer, six-rail ports, clock and stationary noise assumptions. In the fresh comparison each mean exceeds .1485 before preparation errors. A score in [−1,1] changes by at most the trace norm of the preparation error, bounded by δ. Thus independent comparison trials have means above .1465. The centered log moment argument gives miss probability below 10⁻²². The SE1311C coupling applies uniformly to each given input sequence with fresh device register resets but no reset of the common field or OU trajectory. Averaging the key law transfers the event bound with additive 49·10⁻⁹ TV, yielding miss probability below 5·10⁻⁸. No additional four-shot block resets enter. Passive and active assumptions differ as to the allowed interaction. The unrestricted passive null even permits retaining all incoming registers.

## OPEN

Verify the preparation promise without trusting hidden labels or assuming arbitrary coherent sources. The limits do not test a common unknown waveform, certify device readiness or imply a universal uncertainty principle.
