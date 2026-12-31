# CLOSED · A single environment mode for a specified pair

## Record check

[466-1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) reopens for field access. [Search](bibliography/). Priority OPEN. The full-output lower bound was added to test the coherent reference proposal. Count only independent uses with fresh thermal inputs and classical feedback between uses.

## FWI1 · PROVED · One-mode readout

Take the low and high real HTC3 pulses at a fixed carrier, with early power 0<b≤.1 also satisfying HTC1 feasibility. The unobserved device index is the only unknown. Their capture modes g₁,g₂ are orthogonal by the sine grids. Their emitted modes h₁,h₂ satisfy ‖h_i−g_i‖≤b/(1−b) by the pointwise multiplier in HTC1. Hence d=‖h₁−h₂‖≥1. Use the single early output mode m=(h₁−h₂)/d. This is prior-dependent. The two emitted overlaps are d/2 and −d/2 since both are real and normalized.

Prepare one electron in the equal superposition of the writer coordinate and an isolated auxiliary mode c, in a common phase convention. On each use measure the difference of occupations of the balanced sum and difference of m and c. This is the self-adjoint bounded CAR observable a*(c)a(m)+a*(m)a(c), with spectrum contained in {−1,0,1}. Its mean is respectively −√b d/2 and +√b d/2 because the emitted column is −√b h_i and the independent incident field has zero cross expectation with c. This does not require a charge-nonconserving reference. It does require a coherent auxiliary path and access to a superposition across the early gate. Zero extra field modes cannot distinguish by HTC1, even with the auxiliary mode retained. Thus one is minimal in this specified-pair model.

The wrong sign probability for n fresh repetitions is at most exp(−nbd²/8): the log moment generating function of a centered bounded score has second derivative at most one by the tilted variance bound. Apply exponential Markov and optimize. Thus 24/b repetitions suffice for error below .05. A sharper bound uses the second moment. Put z=√b d/2. The square of the score is n_c+n_m−2n_c n_m. Conditional on c occupied, the writer is empty and the field contribution to n_m is unchanged. Conditional on c empty the writer adds z². Thus the second moment is (1+z²)/2. For the score signed to have positive mean, the probabilities of ±1 are (1±z)²/4. Its negative exponential moment at log((1+z)/(1−z)) is exactly 1−z² by summing the three outcomes. The sign error is therefore at most exp(−nbd²/4) by Markov. For b≤.001 the distance bound gives d²≥1.99, so 7/b suffices. Only the capture modes were assumed orthogonal. No single-shot certainty follows.

## FWI2 · PROVED · Fresh-use lower bound even for full field access

On the early writer plus field the one-particle evolution V obeys

    ‖V−I‖²_HS ≤ 2b+2b²+b²/[2(1−b)²] ≤4b.

Indeed the two off-diagonal blocks each have squared norm b. The survival deficit squared is at most b². The triangular field defect is β(t) times the contractive propagator times β(s) on t>s, giving the stated last bound by integrating |g(t)g(s)|². All subsequent operations on the full system are common for the two hypotheses, including the late coupling determined by early survival.

For precision about infinite fields, V−I is compact normal by unitarity. Truncate its spectral expansion to finitely many nontrivial eigenmodes, leaving identity elsewhere. The unitaries converge in operator norm without increasing the HS defect. Include the writer coordinate in the finite supporting space, so it splits into the writer and a finite field space. On any common purification of the actual initial state the overlap after this finite unitary is the expectation of its number-conserving Fock implementer. This expectation depends only on the diagonal writer probabilities and the restricted field covariance: off-diagonal writer terms change field number and have zero expectation by gauge invariance. The input can therefore be replaced for this expectation by a Bernoulli writer and the independent quasifree field restriction. Purify that product as a Slater state by diagonalizing the covariance and occupying √p times each eigenmode plus √(1−p) times a private orthogonal auxiliary mode. The squared overlap is at least 1−‖V−I‖²_HS by the occupied-frame determinant bound of CEC3. The same estimate consequently holds with arbitrary independent writer preparation, even entangled with an untouched ancillary system.

Aligning phases with the unchanged purification, the two output purifications have overlap magnitude at least 1−8b by resolving along and perpendicular to the unchanged vector. Any common measurement has classical affinity at least this much by Cauchy–Schwarz on its effects. For observables in the CAR algebra the estimate passes to the limit: finite products of creation and annihilation operators converge in norm under the induced transformations, and approximate general effects by density. Finite partitions suffice for the affinity bound. This argument uses the input state on the CAR algebra, without assuming a trace-class density for the whole sea.

Conditioning on common past records, the affinity bound multiplies for fresh preparations with classical feedback as in CEC3. Total variation is at most √(1−(1−8b)^(2n))≤4√(nb). Equal-prior error at most .05 requires TV≥.9, hence n≥81/(1600b). The bounds match in inverse-power order. They exclude coherent reuse of a quantum memory across trials.

The [check](checks/) and [receipt](experiments/witness.txt) report integer necessary and sufficient counts. At b=.0001 the sharper sufficient count is 70000. The bound is deliberately conservative. These are diagnostic probe uses, not the state reconstruction budget.

## OPEN

Is any fixed finite bank sufficient without knowing the pair? Physical mode synthesis, phase drift and hidden energy cost remain unpriced.
