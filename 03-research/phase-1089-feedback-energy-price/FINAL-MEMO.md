# CLOSED · Redundancy trades waiting visibility for occupied energy

## Record check

[1088](../phase-1088-feedback-dephasing-threshold/FINAL-MEMO.md) prices a four-level wait. [039 sources](../phase-039-training-cost/bibliography/) already discuss error filtration. The distinction here is the cost for every round-trip encoder and a deterministic report even when filtration fails. [Search](bibliography/) incomplete. [Checks](checks/) test finite identities. Priority OPEN.

## FEP1 · PROVED · Resource law

Use the one-wait model, ensemble and asymptotics of FDT1, allowing B≥4 waiting levels with unflagged channel v id + p Π, v=1−p, Π pinching in individual pointer levels. All quantum systems retained by Alice through this channel count. In particular no other record of the input remains coherent at Alice. Free classical labels and a single classical reply as in FDT1 are allowed. Branches completed before waiting can be represented by a dummy ground level. The target is gain at least c δ for some fixed c>0 eventually, not a prescribed coefficient.

Necessary and sufficient conditions are

    liminf v > 0,       p/B = O(δ).

For necessity the fully pinched branch is equivalent to measuring the pointer before sending the first message and keeping only classical data. Even revealing those data to Bob, its gain is o(δ) by [1086 RQM3](../phase-1086-reverse-quantum-message/FINAL-MEMO.md) with message dimension one. The ideal branch gains O(δ) by SMT2. Thus visibility must stay bounded below. The FDT1 proof with B terms in the row sum instead of four gives gain at most

    C(δ² + δ/√M + δ √(B l)) − p l/4,

where M=ceil(nδ²)→∞ and l is the weighted pointer report mismatch of FDT1. All other constants use only operator norms of report moments, the three rails and the summed Kraus norms, independent of B. Maximization for p>0 gives O(δ² + δ/√M + δ² B/p), proving necessity. For B<4 the noiseless converse CFC4 applies.

## FEP2 · PROVED · No discarded trials

Set L=floor(B/4). After the initial phase of FDT2 encode each of its four orthonormal tetrahedral basis vectors into the uniform superposition of L distinct pointer levels, with disjoint groups. At return project onto the span of these four uniform vectors. On success decode, rotate by the sign-controlled angle β and report as in FDT2. On failure measure the group and give its unchanged tetrahedral report. This is one normalized POVM conditional on the reply.

On the identity branch projection succeeds surely. On the pinched branch each occupied pointer has squared projection 1/L onto its own uniform vector, and no projection onto the others. Thus success has probability 1/L and implements exactly the pinched four-level branch. Failure retains the group identity. On head input its report is Bayes optimal since the initial fourth-level phase did not change the head. The entire pinched protocol gains at least −12β²/L−O(δ²): the phase-aligned coupling in the pinched branch before rotation may contribute either sign, so we justify this estimate below with a choice of phases.

In the pinched state the interference contributes only through the real normalized trace of U_j after the initial phase. Every nonidentity Weyl has zero trace, but a reply-dependent rotation could weight the two signs differently. Here a transition from group v to group w has probability |(v·w+exp(±iβ))/4|², independent of the sign. Failure also ignores it. Choose the initial phase for the possible identity element to be π/2, giving zero real trace and |sin|=1. All other phases maximize average absolute sine, which is at least 2/π. Thus the pinched cross payoff vanishes exactly and the ideal cross payoff is at least (8c_s²/9)t (2/π) sin β with score amplitude c_s=1/8 and t=δ/128. Tail changes cost O(δ²) as in RQM1. Consequently

    gain ≥ c₁ v δ β − 12 (p/L) β² − O(δ²),     0<β≤1,

for an absolute c₁>0. A sufficiently small constant β works whenever p/L=O(δ) and visibility stays positive. One reply bit suffices. In particular fixed partial dephasing costs order 1/δ levels.

## FEP3 · PROVED · Mean energy, including unbounded pointer alphabets

Take a single particle in the common waiting space L²(0,w) with w>0, Hamiltonian −ℏ² ∂²/(2m*) for constant positive effective mass m*, domain H²∩H¹₀. Equivalently its complete sine basis has eigenvalues E₁ j², j≥1, E₁=π²ℏ²/(2m* w²), with square-summable energy-weighted coefficients as operator domain. This diagonal representation proves self-adjointness. Use energy units consistent with mass and width, and the quadratic form for mean energy. Assume Π resolves precisely these nondegenerate modes and known free phases can be undone. Let E be mean stored energy under the actual prior, averaged over every branch, with dummy ground on unused branches. There is no peak cutoff. For visibility bounded below the minimum order for fixed-fraction gain is

    E/E₁ ≍ max(1,(p/δ)²).

The statement means necessity for each fixed positive gain fraction and sufficiency for some fixed positive fraction. FEP2 with L=max(1,ceil(p/δ)) uses levels through 4L and energy at most 16L² E₁.

For necessity split the FDT1 row argument at any integer K≥1. In its notation set H_K=Σ_y Σ_{i>K} ||a_i||². Since the input mean dominates 3/4 of its uncoupled diagonal part by FTS5, whose head contribution has weight (3/4)/3 per rail, one has

    H_K ≤ (16/3) (E/E₁)/(K+1)².

Indeed apply the positive output energy test to the instrument and restrict the lower bound to the head. Truncated energy tests followed by monotone convergence suffice. For the first K rows the squared moment error costs ≤K Lip(f)² l as before. For the other rows the difference of moment and diagonal proxy has operator norm at most 2 sup|f|, so its summed squared action on those input rows costs at most 4 sup|f|² H_K. No factor counting those rows appears. The register-scalar diagonal proxy retains the original O(δ/√M) bound by summed Hilbert–Schmidt norms. Hence

    gain ≤ C(δ²+δ/√M+δ √H_K+δ² K/p)

when p>0. These estimates extend to countably many rows by norm convergence on the finite input columns and to general classical outcomes by Kraus refinement: the finite-input Choi measure has finite trace, and its positive density against that trace can be formed from countably many matrix-entry derivatives, positive on a countable dense rational span with trace one almost everywhere. Columns of the square root provide measurable Kraus vectors as in SRL2.

For gain ≥cδ choose K=ceil(A √(E/E₁)) with A a sufficiently large constant depending only on c and the displayed universal bounds. The tail term is then below cδ/4. Eventually K must be at least a constant times p/δ. Since E≥E₁ this gives the claimed lower bound also when p=0 by the ground floor. Rare very high modes cannot remove this mean cost.

## FEP4 · CONDITIONAL · Clock and limits

With visibility exp(−T/T₂) and fixed confinement, a budget E≥16E₁ permits a fixed gain fraction precisely in the scaling regime T/T₂=O(1) and T/T₂=O(δ √(E/E₁)), by the preceding bounds and choosing L=floor(√(E/E₁)/4). This is stored energy, not dissipated work or an electron source energy certificate. The hard-wall model and dephasing basis are assumptions. Finite-rate encoding, the preparation of FTS5, nonuniform dephasing and transport across a Fermi sea remain open. Next test how an actual energy-dependent noise kernel changes this cost.
