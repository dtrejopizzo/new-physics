# CLOSED · From loop loss to phase estimation, and where the implication stops

## Record check

[592-1](../phase-592-weighted-loop-deficit/FINAL-MEMO.md) reopens for a distinct operational loss. [594](../phase-594-chiral-fringe-network/FINAL-MEMO.md) supplies the scattering embedding. [598](../phase-598-blind-port-twirl/FINAL-MEMO.md) leaves temporal selection unresolved. Its detector refinement is deferred to test the cross-pillar implication first. [Search limits](bibliography/README.md). The complete graph extension and sector comparator follow design. Priority open.

## PIL1 · PROVED · A phase metric for an arbitrary record algebra

Use the WLD3 branch class. Draw two labels x,y independently from μ. Expose an equal two-arm superposition with conditional unit environment vectors ξ_x,ξ_y to unknown phases θ(x),θ(y). This is a family of controlled phase interrogations, not passive copies of a single unknown orbital. A common record-preserving repair assigns one isometry V_x per label independent of its partner. Mixing assignments before the draw with a recorded independent seed is allowed. Retain the pair and seed for decoding. For now only measure the output path qubit, discarding the environment. Let c=⟨V_x ξ_x,V_y ξ_y⟩ and v=|c|. Its off-diagonal magnitude is v/2 and its angle changes by the phase difference up to orientation.

For a real tangent f the optimal local Fisher information conditional on the pair is

    v² (f(x)−f(y))².

Indeed at a fixed reference phase the qubit is (I+v σ_r)/2 in its equatorial radial direction. Differentiation in the angle gives v σ_t/2 on the tangent axis, so L=v σ_t solves ρ'=(ρL+Lρ)/2. For any effect E, (Re Tr ρEL)²≤Tr(ρE) Tr(ρLEL) by Hilbert-Schmidt Cauchy–Schwarz. Summing over outcomes bounds information by Tr ρL²=v², attained by the tangent basis. This also bounds arbitrary outcome spaces by finite partitions. All tangents use the same basis for a given pair. At the local point the measurement may use known overlaps and pair labels. No unknown true phase is supplied to a global estimator.

Consequently the joint local metric on real L²(μ) is the integral of this expression (average also over the seed). It is bounded by 2 Var_μ f, and extends from bounded tangents by continuity. Replace v by the SVI1 pair optimum F to define the benchmark. Its metric minus the common one is positive semidefinite. For any parameterization, all phase contrasts invisible to the measurement are exactly the differences constant modulo 2π across almost every positive-visibility edge when both quadratures are available: the two means give the complex overlap times the phase factor. This statement compares phase functions, not intensity profiles.

Write K for the infimum of the integrated coefficient loss ∫(F²−v²) over common strategies. With J the WLD3 absolute visibility loss,

    J² ≤ K ≤ 2J.

Indeed (F−v)²≤F²−v²≤2(F−v) and Jensen and infimization give the result. Random mixtures cannot lower the scalar infimum. This is not a lower bound in every tangent direction. To interpret the coefficient operationally, on compact metric labels take finite partitions of vanishing mesh, with independent fair ±1 phase slopes per cell. Averaging the metric difference over these slopes gives twice the integral of coefficient loss across different cells. This approaches twice the full loss by dominated convergence since v=F=1 on the diagonal for a common assignment. Convergence is uniform over strategies by bounding omitted off-diagonal mass by the measure of distinct pairs at distance at most the mesh. Thus the scalar infimum also has a limiting random-mask interpretation. No claim of bounded spatial resolution in that limit.

## PIL2 · PROVED · Sharp complete-graph comparison

Take n≥3 paths and a uniform unordered distinct pair per interrogation. The unknown parameter is the entire vector of phases modulo a common phase. Put a=1/(n−1). Use two retained blocks with unit vectors v_i^s of Gram entries 1 on the diagonal and s a elsewhere for s=±1. Existence follows from eigenvalues 1−s a and 1+(n−1)s a. Set ξ_i=(v_i^+ ⊕ v_i^-)/√2 with fixed common hidden vectors. Preserve the two full matrix blocks. The common repair class is SLW1 including arbitrary blank memories. For each sector let u_i^s be its unit output memory vectors. Write p_ij=⟨u_i^+,u_j^+⟩ and m_ij similarly. Then

    c_ij=a(p_ij−m_ij)/2,      F_ij=a.

Define the guaranteed fraction as the greatest γ for which one common randomized repair has local Fisher matrix at least γ times the individually optimized matrix on the whole contrast space. The latter is a² times the uniform edge average of (e_i−e_j)(e_i−e_j)ᵀ. Then exactly

    γ = n/[2(n−1)].

For the upper bound take traces, since each edge vector has squared length two. We have |c_ij|²/a²≤(1−Re(p_ij conjugate(m_ij)))/2. The products are inner products of unit vectors u_i^+ ⊗ conjugate(u_i^-). Nonnegativity of the squared norm of their sum gives Σ_{i<j} Re(p_ij conjugate(m_ij))≥−n/2. Edge averaging gives the stated ratio, also after mixing. For equality leave the positive block fixed and attach the n distinct equally spaced circle phases to the negative blocks. The product vectors sum to zero and both edge moduli inside the difference are one. Randomly permute the assignment before the pair draw and retain its seed. Every edge then has the same expected squared visibility. For n=3 no permutation is needed.

In particular three paths give 3/16 versus 1/4 per unit pair phase slope. The [check](checks/phase.py) confirms [normalizations](experiments/phase.txt). For unrestricted n the fraction tends to one half while the benchmark itself vanishes as a². This is not a constant absolute advantage.

## PIL3 · PROVED · One retained bit removes this loss

Keep the identical source, pairs and common-repair requirement. Permit measuring the central sector sign jointly with the path output. With identity repair the two sectors occur with equal probability independent of the phases. Within each sector the normalized path overlap is s a. Measuring the path tangent and reversing the classical output sign in the negative sector gives exactly a² information. Equivalently only the product of two compatible binary outputs need be stored. No pair-dependent physical phase compensation is needed. This central readout preserves the retained algebra in the nonselective Heisenberg sense because Σ_s P_s X P_s=X for every retained X.

No branch repair followed by a sector-conditioned path measurement can exceed a² here: the two conditional moduli are a|p_ij| and a|m_ij|, each ≤a. This upper bound is for sector and path access only. It is not the incident pure-state phase bound of one. Relative to the optimal common path-only guarantee, the three-branch uniform matrix ratio is 4/3. If the pair is announced before choosing the repair, the path-only device can itself attain the pair benchmark by a partner-dependent block sign. Thus both access and timing of the choice matter.

For a fixed global readout, choose X or Y with equal probability and record the choice. After sign correction their means give a cos(θ_j−θ_i) and a sin(θ_j−θ_i) in a known convention. The connected graph identifies every phase modulo a shared origin. The Fisher coefficient is

    (a²/2)[ sin² δ/(1−a² cos² δ) + cos² δ/(1−a² sin² δ) ]

by the binary likelihoods at edge difference δ. It is at least a²/2. This globally specified scheme is distinct from the local tangent optimum. An unknown fixed per-path instrument offset entering additively with θ is indistinguishable from θ itself by the same likelihoods, even with infinite data.

## CONDITIONAL · Continuum scope

For n=3 use the stationary chiral network of CFN1 with a common normalized positive-band electron envelope, equal sector weights and a phase applied on each incoming path. All calculations factor through the internal overlaps because the energy-independent scattering and full-time counters leave the common packet unchanged. The central sign is obtained by resolving the sector of the outgoing electron. The same arguments hold for n paths with enlarged rail counts. This uses programmed path superpositions, matched local phase settings and trusted offsets. It does not solve continuous unknown-packet tomography, non-Gaussian transfer, detector pricing or the comparison to all marginal and signal-plane strategies. It supplies a counterexample to inferring an unavoidable information loss for every compatible readout solely from a positive loop deficit.

## OPEN

For one unknown incoming packet instead of scheduled pairs, determine which phase directions are recovered by one fixed passive sector-resolved measurement, what remains invisible with background correlations, and how nuisance calibration changes the Fisher advantage. Compare identical counter budgets.
