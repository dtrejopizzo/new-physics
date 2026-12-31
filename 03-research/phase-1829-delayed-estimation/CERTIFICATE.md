# Normal duality for delayed compact estimation

## Record check

[Design](DESIGN.md), [070 CE1](../phase-070-compact-estimation/FINAL-MEMO.md), [072 HM1](../phase-072-hybrid-memory/FINAL-MEMO.md), [sources](bibliography/). Replace finite tuples by a countable decoder library and prove measurable extension. Priority open.

## DE1829A · PROVED · Value, attainment and equality

Take nonempty compact metric spaces T,Q,A. Nature chooses (t,q) in T×Q, supplying a normal state ρ_tq on a unital accessible von Neumann algebra N with faithful normal reference ω. It may be a restriction from M. Assume predual norm continuity. The real reward u(t,q,a) is continuous. Before learning q retain a classical standard Borel label z and a d-dimensional quantum system via a normal instrument. After disclosure choose a jointly Borel POVM decoder on A depending on (q,z). Write R(t,q) for expected reward. Then

    max_strategy inf_{t,q} R(t,q) = min_{π,y} y(1),

where π is a probability on T×Q and y a self-adjoint normal functional on N. The constraints for every completely positive branch H:M_d→N and continuous family b:Q→POVM_d(A) are

    y(H(1)) ≥ ∫ ρ_tq(H(b_q(u_tq))) dπ(t,q).

Here b_q(f) integrates f and continuity means pointwise on continuous tests in matrix norm. No trace, modular gap, separability of N or finite label cap is needed. For each fixed prior the minimum is attained and the minimizing y is unique. A strategy with floor v and a feasible pair certify optimality together iff its integrated reward equals y(1)=v. Equivalently the prior is supported almost surely on floor equality and integrated dual slack vanishes. No claim that the worst point of a Borel risk is attained.

### Instrument convention

For a label space Z use a unital normal completely positive map L from bounded measurable matrix fields modulo a probability μ into N. For an ultraweakly countably additive CP instrument take μ(B)=ω(L(1_B I)). Null sets are killed by faithfulness and positivity. Simple fields extend by uniform approximation. Normality follows by composing with each positive normal functional: the finite matrix of measures has integrable densities against μ. Conversely indicators give the instrument. The reward is ρ_tq(L(b_{q,·}(u_tq))). It is Borel by these densities and uniform approximation of the continuous predual family by finite-valued functions. Allowing a classical random choice of strategy preserves this class by disjoint union.

### Attainment of the worst-case value

Let D=POVM_d(A), equivalently unital positive maps C(A)→M_d. It is compact metrizable by the closed positivity constraints on a countable dense test set and boundedness, with the measure interpretation of CE1 entrywise. Choose a countable dense list q_j in Q and put Z=D^ℕ. Any strategy pushes forward its instrument to Z by its list of decoders. Conversely a unital CP map C(Z,M_d)→N defines such an instrument by the matrix measure argument in HM1. The map space is compact in pointwise ultraweak topology by the product of bounded balls and closed matrix positivity. For each t,j the reward using coordinate j is continuous in that topology. The maximum of their infimum exists by upper semicontinuity. Call it v. It bounds the original value from above.

Fix a maximizing instrument on Z. For this instrument consider the compact metric space P of unital positive maps C(A)→L∞(μ;M_d) with pointwise weak-star topology. Compactness follows as for D, using the separable L¹ predual on the compact metric label space. For each t, evaluation of the reward is continuous jointly in (q,P) by normality of L, the norm continuity of the state and uniform continuity of u. The graph of feasible decoders giving at least v for every t is closed. Its projection is compact and contains every q_j, hence all Q. There is a Borel selector: at each level intersect with the first closed ball of a finite cover of P by balls of radius 2^(−level) meeting the previously retained fiber. Each finite-history test projects a compact set. The nested intersections have diameters tending to zero and their centers converge measurably.

For clarity this selector admits a jointly Borel implementation. Average each selected map over the cells of successive refining finite partitions generating the Borel sets of Z. On zero-mass cells use a fixed decoder. Cell averages are Borel maps into D by countably many weak-star tests. For each q they converge almost everywhere on a countable dense set of action functions by bounded martingale convergence. Compactness of D gives a limit in D there. Use a fixed decoder off the jointly Borel convergence set. The exceptional null set may depend on q since L kills it for each q. This implements the floor and proves attainment.

### Continuous approximation and the saddle prior

For a fixed instrument and arbitrary Borel decoder, any fixed prior payoff can be approximated by decoders continuous in q uniformly over labels in the following finite-mixture sense. Take the Q marginal of π. Partition Q into small Borel cells and replace the decoder field by its conditional cell averages using this marginal. On refining generating partitions, matrix entries for countably many continuous action tests converge almost everywhere for the product of marginal and μ by martingale convergence. The resulting convergence in D implies convergence for u_tq at every t on that full set. Fubini and the instrument densities give convergence of integrated payoffs by bounded convergence. Replace the finitely many cell indicators by a continuous partition of unity agreeing on disjoint compact subsets of the cells of arbitrarily large total marginal measure (disjoint neighborhoods and assign leftover weight to the first cell). The error is bounded by twice the reward bound times omitted mass. Thus for any prior the supremum uses only finite continuous mixtures of fixed decoder fields.

For the worst-case floor the same class suffices by a different construction. Freeze decoders at a finite question net and interpolate by a subordinate continuous partition of unity. At a nearby question the frozen payoff changes by at most the reward bound times the state norm difference plus the sup norm reward difference, uniformly in t and instrument. Hence floors tend to v. Each such mixture has continuous risk on T×Q. The resulting class of risks is convex by disjoint union. For each ε>0 separate it in C(T×Q) from the open convex set of functions everywhere above v+ε. As in CE1 the separator normalizes to a probability bounding every such risk by v+ε. A weak limit as ε decreases to zero bounds every continuous mixture by v and, by the fixed-prior approximation, every strategy. This yields a least favorable prior.

### Normal supporting functional

Disintegrate π(dt,dq)=π_q(dt)ν(dq). For a fixed prior π its conditional law π_q can be chosen Borel on these compact metric spaces. Regard the disclosed variable as the point w=(q,π_q) of the compact metric space Q×Prob(T). The corresponding conditional reward for a fixed instrument and fixed decoder is continuous in w, with a modulus uniform over strategies: the integrands in t have a common norm bound and common continuity modulus by the state and reward estimate above. Uniform convergence of integrals follows by a finite uniform net of these scalar functions.

For any instrument the optimized conditional value function on this compact space therefore has the same common modulus. Take a maximizing sequence of instruments for its integral against the pushed prior. For each instrument pick decoders within 1/n of its conditional optima on a countable dense list of w (the nth instrument uses this tolerance at all list points). Push forward to the common countable product as before. Along a subnet the instruments converge on continuous fields and the value functions converge uniformly by compactness of equicontinuous bounded functions. At each listed w the limiting coordinate realizes the limiting function by continuity of the conditional payoff in the instrument (approximate its t integral by finite sums uniformly). The closed-graph and Borel implementation argument above gives decoders meeting this continuous limiting function everywhere. Composing with q↦(q,π_q) gives a prior optimizer. The optimized conditional integral was an upper bound on all actual payoffs, so equality holds.

Write E_tq=L(b_{q,·}(u_tq)) for this optimizer and set

    y(X)=∫ ρ_tq((X E_tq+E_tq X)/2) dπ.

This functional is normal: on self-adjoints |y(X)|≤||u||∞ √h(X²) by Cauchy–Schwarz with h=∫ρ_tq dπ normal by predual norm integration. The resulting real bounded functional on XΩ_h is a vector pairing in the normal GNS representation, giving a normal complex linear extension. Insert a branch H with decoder b at small weight s and sandwich the old instrument by √(1−sH(1)). The uniform norm expansion in HM1 gives the asserted dual constraint by the right derivative at zero. Also y(1) is the optimal prior reward.

Conversely every feasible y bounds any continuous mixture strategy. Approximate its finitely many label-dependent decoder fields by simple fields uniformly in D using compactness. The action test family u_tq is compact in C(A), so the induced matrix error tends uniformly to zero. On each label cell the integrated instrument is a CP branch, and the decoder is continuous in q. Sum the tests and pass to the limit, then apply the prior approximation. Finally for any optimal dual and the same primal optimizer, sandwich its branches by 1+sX for self-adjoint X and real s. The dual bound still applies to the resulting unnormalized instrument with right budget y((1+sX)²), by applying the normalized bound to the functional Y↦y((1+sX)Y(1+sX)), itself feasible by branch composition, and the original strategy. Equality at zero forces equality of derivatives, giving precisely the displayed y(X). This proves uniqueness and the saddle slack test.

### Limits

At d=1 a finite question set gives the tuple formulation of CE1. For the Pauli benchmark of NE3 with two equiprobable questions the minimax version over the two questions has the same success by the symmetric bisector measurement and the uniform-prior upper bound. With d=2 retain the qubit until disclosure and read the requested axis. Free classical labels matter by HM3. The result does not assert a finite label optimizer.

## DE1829B · NO-GO · Continuous decoding need not attain

Take a trivial state, Q=[−1,1], actions ±1 and reward qa−|q|. The sign decoder guarantees zero, the pointwise ceiling. A continuous mean report attaining the same floor must equal −1 at every negative q and +1 at every positive q, impossible at zero. Even a continuous decoder at each fixed label yields a continuous mean by bounded convergence. The clipped report max(−1,min(1,q/ε)) implemented by randomization has loss at most ε/4 by maximizing x(1−x/ε) on [0,ε]. This example was added after deriving the saddle argument.

## DE1829C · PROVED · Finite resource approximation

For a question cover of mesh δ with k centers use the interpolation above. Round actions to a finite η-net by a Borel nearest-point rule. Let the resulting action count be m. At each center replace the decoder by a member of a finite ε-net of m-outcome d-level POVMs in maximum effect norm. Such a net of size N exists by matrix compactness. Store the tuple of those k net indices instead of the original label, merging the corresponding instrument branches. This uses at most N^k classical labels and the same d. With reward bound B the floor decreases by at most

    B ω_state(δ) + ω_question(δ) + ω_action(η) + B m ε,

using uniform moduli in predual norm and absolute reward, respectively. The last term follows by summing m effect errors before applying the unital instrument. Taking ε small after m is chosen gives arbitrarily accurate finite strategies. This is an existence bound without a hardware timing model.
