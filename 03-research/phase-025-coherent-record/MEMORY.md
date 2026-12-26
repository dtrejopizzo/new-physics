# Who chooses when to read the record?

## Record check

12 December 2026. Read the [design and inputs](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 024-18, [preparation bound](../../02-foundations/COMPOSITE-MOTION.md), [QT1](../phase-023-reference-limits/TAGGED.md), [DA1](../phase-024-delayed-axis/DECISION.md), [DF1–DF4](../phase-024-delayed-axis/FOCK.md) and [DI2](../phase-024-delayed-axis/INTERNAL.md). Record, context and literature checks are in the design and [priority audit](bibliography/). Searches also screened restricted channel discrimination and entanglement-assisted displacement sensing including [arXiv:1004.0888](https://arxiv.org/abs/1004.0888) and [arXiv:2402.18809](https://arxiv.org/abs/2402.18809) at abstract level. The resource comparison is related to those questions. No claim of first discovery. Constructions and additional controls after the two step choices are exploratory.

## WA1 · PROVED · A general equality test for a fixed experiment

Let a known incident state $\rho$ have finite rank r. A trace-preserving experiment applies one of a prior-weighted set of channels to that input. The receiver may see a finite or countable direct sum of accessible blocks and may use any POVM inside each block, also acting on a neutral spectator. Assume each relevant block is finite dimensional, all action rewards bounded and finitely many possible reports and decoders. The block index can guide the detector but cannot be passed along for free. Fix the same set of answers C in every block. An independent failure can be priced afterwards. No spectator can interact with the unknown channel or be retained past reporting.

**Quantum comparison.** In an eigenbasis of $\rho$, prepare
$$
 |\Omega\rangle=\sum_i\sqrt{p_i}|i\rangle |i\rangle .
$$
Every extension with that marginal is a channel on the second factor. Indeed, purifying the extension gives mutually orthogonal normalized coefficient vectors for the nonzero $p_i$ by taking its partial trace. Map the second basis to those vectors by an isometry, then discard the purifying environment. Pull the channel back onto the POVM to see that the r-dimensional spectator suffices. This operation preserves the readout constraint because the spectator has trivial charge. A separate constraint on its controls could invalidate that step.

**Classical comparison.** Allow all ensembles of $\rho$ and give the analyzer their index at no cost. Support is restricted to that of $\rho$ by positivity. Refinement to pure states cannot hurt. A decomposition into subnormalized states $B_a$ corresponds exactly to first measuring the spectator by
$$
 F_a=(\rho^{-1/2}B_a\rho^{-1/2})^{\mathsf T}
$$
on that support. Indeed the $F_a$ are positive, sum to identity and steering gives $B_a$ by contraction of the purification. The operation commutes with the unknown channel. Any separable extension can be simulated by this classical resource by preparing each local spectator state from its flag and pulling it into the analyzer. Orthogonal flags realize the reverse inclusion given enough dimension. For finite spectator dimension a finite product decomposition suffices by convexity. For separable limits the success functional is continuous in trace norm.

**Consequence.** Let $Q_b(C)$ be the optimal subnormalized block score on the purification. Let $f_b(\psi,C)$ be the optimal block score on a normalized pure input with no spectator. Include prior weights in both. Use the concave envelope at the prescribed density matrix, maximizing the mean over pure decompositions. Then
$$
 V_{\rm cl}(C)=\operatorname{cav}_{\rho}\sum_b f_b
 \ \le\ \sum_b\operatorname{cav}_{\rho} f_b
 \ \le\ \sum_b Q_b(C)=V_{\rm joint}(C). \tag{1}
$$
The middle value has an operational meaning. First read the block without resolving within it, then choose the spectator measurement using that block, then measure the remaining output with that result. For each b the steering identity gives precisely its own decomposition at the *input* marginal and its own probability-weighted score. No one ensemble across all b is required in the middle. If the analyzer has further restrictions, use (1) only where these conditional strategies are feasible.

The sums converge uniformly on the input support. For example, tail probabilities are expectations of positive tail effects there, whose traces tend to zero by trace preservation on each of the r basis inputs. Absolute scores are bounded by a common reward bound times those probabilities. Block optima are attained by compactness and the sums are continuous. The total classical optimum is attained by at most $r^2+1$ flags by taking a convex combination of pure states and their total scores in real dimension $r^2$. In fact $r^2$ suffice. For an optimal finite ensemble of greater length, the projectors have a real linear dependence. Vary its weights in both directions until one vanishes, preserving the barycenter. The linear score must have zero slope by optimality. Iterate. Compare [the roof literature](bibliography/PRIORITY.md). Direct sums give bounded optimal effects. Consequently equality of the endpoints holds **if and only if one steering POVM chosen before the block realizes the joint optimum in every block** with conditional measurements. Indeed all block deficits are nonnegative and the classical maximum is attained. When C also varies over finitely many menus, there must be such a menu attaining the joint maximum. The two possible losses in (1) separate the timing of a local decision from an advantage even over block-dependent spectator-first readout. Neither requires an uncertainty inequality to be violated.

## WA2 · PROVED · A control where even unrestricted quantum memory is redundant

Take a single binary unitary question with no charge restriction and arbitrary output POVMs. For equal sign priors and unitaries $U,V$ the pure-branch success is $(1+\sqrt{1-|z|^2})/2$ for $z=\langle U\psi,V\psi\rangle$ by the two nonzero eigenvalues of the projector difference (both zero at coincidence). The purification has $z=\operatorname{tr}\rho U^\dagger V$. One can realize the same complex z on every member of one ensemble. On any support of rank at least two, take a nonzero Hermitian variation annihilating the trace and the real and imaginary linear functionals of z. There are at most three real constraints on at least four parameters. Both signs of the variation reach a lower-rank state at finite distance by tracelessness and positivity on the current support. Split into those endpoints and recurse. Thus equality in (1) is possible even for entangled inputs. This flat-decomposition step is known, see [Uhlmann, preprint v1, p. 7, Propositions 2.2–2.3](https://arxiv.org/pdf/1108.3218v1#page=7).

**Boundary.** Measuring one spectator first for many questions or under a conserved readout requires a common maximizing measurement. A single matched overlap does not ensure this. Test the two inequalities in (1) separately in [the charged model](CHARGED.md), the [zero-reference control](NO-TOKEN.md) and the [temporal comparison](TEMPORAL.md).
