# Cycle length and the price of terminal drift
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CP](../phase-2376-cycle-phases/LAW.md). Unlike [136](../phase-136-block-phase-rate/FINAL-MEMO.md), nuisance phases live on vertices and global dependence first survives on a closed cycle. Constants and schedules selected after design.

## CC2377A · CONDITIONAL · Experiment
Fix a simple bipartite cycle of length l≥4. Each known block of L shots has its own arbitrary vertex offsets, fixed before the block, possibly chosen using earlier blocks. Fresh binary signs have conditional mean v cos(θ+ψ_e) with CP terminal phases, one corner exposed once, orientation chosen so signed cycle phase is φ. Static known 0<v≤1/2, four quarter turns, one chosen edge per shot. Allow classical feedback within and between blocks. Use b blocks and squared disk loss for z=exp(iφ). This is a classical record minimax statement, not a collective quantum bound. The square application below relaxes the visibility promise.

## CC2377B · PROVED · Upper rate
For L≥l take m=floor(L/l) shots per edge with independent uniform turns. Ignore any remainder. The average H of 2Y exp(−iθ), Y the sign, has mean v exp(iψ_e) and variance (4−v²)/m. Form the signed cycle product of H/v, conjugating reversed edges. Conditional independence within the fixed schedule gives mean z and variance
    (1+(4/v²−1)/m)^l−1.
Average across blocks and project onto the disk. Centered products are martingale differences. Alternatively return zero. For x=L v² this gives worst risk at most a constant depending only on l times
    min(1, 1/(b min(x,x^l))).
Indeed m≥L/(2l), and expanding gives powers x^(−1) through x^(−l).

## CC2377C · PROVED · Adaptive lower rate
Choose independent uniform vertex angles each block as a minimax prior. For x≥1 the Fisher information per block is at most 4x/3 even revealing the vertices, by the Bernoulli score on exposed trials and orthogonality of conditional scores. For x≤1 supply a larger experiment: pre-draw L independent signs for every edge and each of the two axes 0,π/2 conditional on offsets. Opposite axes just negate signs. Any permitted adaptive policy can consume unused entries in sequence, so its marginal score is a conditional expectation of the table score.

Relative to fair signs the averaged table likelihood f is the vertex average of the product of 1+Y v cos(θ+ψ_e) over 2lL slots. Jensen applied to log gives f≥exp(−2l x), since each cosine is symmetric and half log(1−v²)≥−v². Expand in orthonormal sign monomials. A coefficient whose selected edges miss any cycle edge is independent of φ: the subgraph is a forest and vertex shifts absorb all physical phases. A degree k coefficient has derivative bounded by k v^k by the product rule. Parseval therefore bounds information by
    exp(2l) Σ_{k≥l} k² (2l x)^k/k! ≤ exp(4l)((2l)²+2l) x^l.
The constants are intentionally loose. Across b blocks scores add in information. With uniform φ and estimator w, put A=E Re(w exp(−iφ)). Periodic integration by parts gives A=E[Im(w exp(−iφ)) score]. Thus risk ≥A²/I for total information I>0 and ≥(1−A)² by Jensen. Minimizing their maximum yields ≥1/(1+√I)². For I=0 the same argument forces A=0. This proves matching order in B. If L<l each adaptive terminal path uses a forest, so the likelihood is phase independent under the prior and minimax risk is exactly one.

## CC2377D · NO-GO · One traversal
For the square with L=4 and uniform vertex prior compare to a reference law additionally randomizing φ independently per block. On paths missing an edge likelihoods agree. On paths using each edge once, relative to fair signs the reference likelihood is one and the difference has modulus at most v⁴/8: expanding four cosines leaves only the two oriented cycle terms. Adaptive edge choices are fixed along each path and private random seeds can be conditioned upon. Conditional chi-square divergence per block is therefore ≤v⁸/64. By the chain rule for relative entropy, log t≤t−1 and Pinsker, total variation from the reference is at most √(b v⁸/128). For CP ideal v and 25000 blocks this is below .05. Opposite phases are within .10 of each other by the triangle inequality. Under the equal two-point prior the disk Bayes risk is one minus the mean squared posterior sign, at least one minus total variation since sign means have modulus ≤1. Thus worst risk exceeds .90 despite 100000 shots.

## CC2377E · PROVED · Shared square record
Use CP's buffered a=.35 geometry with threshold delay .30T. Take 20 blocks of 5000 shots, 1250 per edge. Allow arbitrary new terminal offsets at each boundary and unknown edge visibilities in [.235,.245] fixed in each block. Allow fixed edge baselines consistent with valid probabilities. Fresh randomized turns and independent signs conditional on block settings suffice. Normalize by v₀=.24. The conditional product mean is z times a scalar between (.235/.24)^4 and (.245/.24)^4. Its deviation from z is at most β=(.245/.24)^4−1. Its conditional variance is at most
    V=((.245²+4/1250)^4−.245^8)/.24^8
by expanding the product variance in positive terms. Thus unconditional projected disk risk ≤(√(V/20)+β)²<.043. This allows predictable movement across blocks. It does not allow CP's arbitrary within-block differential errors.

Test latency separately on the same data by thresholding the mean of the 80 edge-block |H| values at .16. For a prefix-local faster null without turn leakage each complex increment 2Y exp(−iθ) has conditional mean zero even with adaptive memory. Choose one of eight directions per edge-block to capture at least .9 of each magnitude. Union over all direction strings and apply the range-four martingale tail to obtain false positive probability ≤8^80 exp(−100000(.9·.16)²/8). For the target project instead onto the predictable true direction in each block. The conditional projected means are at least .235, so false negative probability ≤exp(−100000(.235−.16)²/8). Both are below .00001. No decision gating is used for the phase estimator.

## CC2377F · NO-GO · Boundaries
Independent fresh uniform vertex phases every shot erase all phase dependence in this sign experiment. Even arbitrarily long blocks fail if a free extra offset is attached only to the exposed edge, by CP. The 5000-shot choice is sufficient, not a minimum. Timing boundaries, calibrated visibility range, ideal turn control and a nonleaking source are experimental requirements for E. The rate does not establish advantage over all possible electron observables.

## CC2377G · NUMERICAL · Controls
[Checks](checks/control.py) certify the short-block variation margin, risk and shared-test tail bounds by rational arithmetic. No physical stability measurement or priority clearance.
