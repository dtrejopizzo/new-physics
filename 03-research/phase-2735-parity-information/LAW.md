# When the threefold contrast is information
## Record check
[Sources](bibliography/), [SS2734F](../phase-2734-shared-sea/LAW.md), [passive splitter](../phase-2726-passive-pairs/LAW.md). Reopen 2734-6. Optimize the complete single-pair record rather than the mean of one statistic.

## PI2735A · CONDITIONAL · Contract
On four incident modes take density (I+sΠ)/16 with number parity Π, −1<s<1. Use vacuum on the orthogonal continuum complement. This fixes a finite excitation model, not a thermal sea. The earlier two examples use s=±1/2. Use SS2734 joint addition, planar signal ρ(x), pure +X reference, known preparation and independent accepted rounds. Compare known phase with an unreported common Z rotation redrawn uniformly per round, before loss. At x=0 compute the maximum trace of classical Fisher information over measurements on one pair, and quantum information per direction. No external observation of the random angle.

## PI2735B · PROVED · Flags
For a pure signal choose its spinor and the reference as the first mode in their respective arms. The prior is diagonal in this basis by number invariance. Success 1/4 requires these two modes empty. Conditioned on addition, the two remaining occupation bits 00,01,10,11 have weights q,p,p,q with q=(1+s)/4, p=(1−s)/4. Consequently the arm-number blocks (1,1),(1,2),(2,1),(2,2) carry respectively signal times reference, signal times double, double times reference and two doubles. Mixing preserves this list because success is constant.

With known phase exactly q+p=1/2 carries the signal qubit. This experiment is equivalent by channels in both directions to a flagged erasure of the signal with survival 1/2. Read the orthogonal sectors and discard ancillary factors. Conversely sample the parameter-independent conditional flags and append those factors. Thus even arbitrary collective decision problems are identical for all s in this access model.

## PI2735C · PROVED · Uniform common phase
Only the (1,1) sector can retain planar dependence. In its basis 00,01,10,11 the uniform rotation removes coherences between different numbers of ones. States 00 and 11 each have probability 1/4 within that sector. The remaining block on 01,10 is exactly ρ(x)/2 by multiplication of the two qubit entries. In particular the full experiment is equivalent by the same two channels to flagged transmission with probability t=q/2. A larger t simulates any smaller one by independent erasure.

At the origin any single-qubit effect c(I+v·σ) contributes c times the squared planar length of v to Fisher trace, summing to at most one. Revealing the flag only helps. Hence optimal trace is t and optimal directional information is t for every unit direction. The symmetric logarithmic derivative matrix is tI by placing the two Pauli scores on the surviving block. The two scores cannot simultaneously give classical information tI. Balanced axes give tI/2, minimizing inverse trace at 4/t. The asymptotic collective local trace cost is 2/t by [CD2730C–D](../phase-2730-count-deficit/LAW.md): Pauli scores divided by t have zero mean commutator and attain the symmetric bound by the pointer. Drop null fixed sectors if needed. Replace t by 1/2 for known phase. Thus at s=±1/2 the lossless uniform-phase optimum differs by three, not nine.

## PI2735D · PROVED · Passive attainment
With known phase count the first arm along the chosen axis and retain its single-occupation flag. Under uniform phase first apply a relative orbital phase to choose the logical equatorial axis. Mix arms at a balanced splitter separately for orbital indices 0 and 1. Retain exactly total number two with one electron of each index. Before the splitter this selects the logical block, since neither arm can initially be empty. By fermionic antisymmetry the symmetric combination of 01,10 exits in different ports and the antisymmetric one in the same port. Their signs read logical X, rotated by the programmed phase. Thus four occupation counts attain C without prior sector measurements.

## PI2735E · PROVED · Finite aperture
A bounded time window can realize exactly uniform transmission τ arbitrarily close to one on designed smooth positive-band columns. Start with four orthonormal smooth band vectors and enlarge the finite interval until their compressed time restriction has minimum eigenvalue above τ. Diagonalize it. As in [AG2719B](../phase-2719-aperture-gap/LAW.md), choose four more smooth orthonormal vectors orthogonal in both metrics to the first group with compression norm below τ (compactness of restriction). Diagonalize their compression and mix disjoint high/low pairs by convex squared weights to obtain four incident columns with Gram τI in the window. Normalized restrictions capture the entire accessible excitation. With vacuum complement the window is independent loss on these modes by the orthogonal inside/outside decomposition.

For uniform phase and r=1−τ the (1,1) block after loss has a signal term of weight qτ² and a maximally mixed two-qubit term of weight τ²(4pr+4qr²): from either three-particle sector one loses one of the two particles of the double, and from two doubles one loses one per arm. The logical subblock has weight τ²(q+4pr+4qr²)/2 and derivative amplitude τ²q/2. Tracing out any occupied logical orbital kills its off-diagonal derivative, so other blocks are uninformative. The sharp quantum directional information and single-pair Fisher trace are therefore

    I_Q = τ² q² / [2(q+4pr+4qr²)].

The splitter test D now includes false positives from two particles in a single arm. Such events have weight τ²(2pr+2qr²), with fair same/different signs by splitting a double. Its attainable information is

    I_split = τ² q² / [2(q+8pr+8qr²)].

At τ=0.99 the plus splitter exceeds the minus full quantum bound by more than a factor three [check](checks/). This sandwiches the passive optima without claiming the finite-window splitter is optimal. The exact lossless ratio is not a universal finite-loss multiplier.

## PI2735F · PROVED · Intermediate angles
With arbitrary independent per-round common phase distribution the fuller (1,1) branch can simulate the signal-only branch by discarding its reference. To convert larger q to smaller q, move the excess to (1,2) this way and move the same mass from (2,2) to (2,1) by preparing the averaged reference. This is a channel comparison for lossless modes.

For any planar unit direction n, let w be its randomly rotated vector and u the rotated reference direction. The single-branch directional information is |E w|². In the joint branch the observable (E w)·σ on the signal gives the same score projection at the center. Its residual derivative against (a·σ)⊗(b·σ) equals aᵀ Cov(w,u)b, by the Pauli anticommutator. If the rotation is not deterministic modulo 2π this covariance is nonzero since w is a fixed rotation of u and tr Cov(u)>0. Thus the single-branch score tensored with identity cannot solve the joint symmetric score equation. The joint center state is faithful in this case, and completing the square in 2 tr(ρ' H)−tr(ρ H²) gives strict improvement. Hence directional quantum information increases strictly with q for every nonconstant phase law. This does not assert a threefold ratio for partial randomization.

## PI2735G · NUMERICAL · Control
[Exact checks](checks/) verify sector weights, splitter signs and finite-window comparison. B–F DERIVED. Priority open.
