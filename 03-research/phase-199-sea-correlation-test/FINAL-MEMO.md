# CLOSED · A common four-mode score

## Record check

[Compact modes](../phase-198-compact-sea-witness/FINAL-MEMO.md), [live line](../phase-197-live-fermi-bath/FINAL-MEMO.md), [Gaussian bound](../phase-091-paired-mixture-witness/FINAL-MEMO.md), [local model](../phase-092-local-record-test/FINAL-MEMO.md), [sources](bibliography/). Route 198-1 reopens with a dedicated exposure. Priority OPEN.

## SCTEST1 · PROVED · Two nulls with different trust requirements

Take a local pair of modes on each side. Each measurement is the number difference of the two output ports after a passive rotation. Values are −1,0,1 including vacuum and double occupancy. Define local Z,X as Pauli operators in the single sector extended by zero. Include a fixed phase convention making the target Bell state Φ+ in these bases. Use independent uniform binary settings x,y with A₀=Z, A₁=X, B₀=(Z+X)/√2, B₁=(Z−X)/√2. Score each clocked trial by T=(−1)^(xy) A_x B_y using observed values. No coincidence selection.

Under any local answer table with choices independent of the table and history, the conditional mean is at most 1/2: four times it is bounded by |B₀+B₁|+|B₀−B₁|≤2. Stochastic local response is included by averaging. The separation and independence assumptions of LR1 matter. An arbitrary classical device with communication is outside this null.

For trusted mode analyzers the mean operator is (ZZ+XX)/(2√2)=(F₊−F₋)/√2, where F₊ projects on Φ+ and F₋ on the antisymmetric Bell state. This follows by diagonalizing the two commuting products on the joint singles sector, with zero elsewhere. By GW1 every convex Gaussian input satisfies mean at most 1/(2√2), even with local phase adjustments. This applies to the state at the analyzers before the independent choices, including common Gaussian loss. Arbitrary setting-dependent detector behavior is not covered by the Gaussian claim. Thus the same threshold tests the union of these two conditional nulls under their respective assumptions.

## SCTEST2 · CONDITIONAL · Extended live-sea exposure

Use fresh independent ideal preparations as in LFB2 but turn off storage control and expose for πΔ, with the same W=40Δ, gΔ=1/2. Use the two CSW1 bath modes constructed about the midpoint translate of f, with D=20. Their total free-coordinate aperture is 81W. In the interaction picture compare to freezing the coupling at that midpoint. For normalized modes a,b the norm of N(a)−N(b) is √(1−|⟨a,b⟩|²)≤||a−b||: restrict to their span, where only the single sector contributes, and diagonalize the difference of two rank-one projections. Thus the dimensionless generator differs from its midpoint value by at most π|s−π/2|/80. Duhamel gives unitary error at most π³/320, also an upper bound on output half trace distance by purification.

Under frozen evolution the initial u-only term of probability p² yields exactly the Bell vector of CSW2 since cos(π/4)=sin(π/4). The frozen four-mode output is within distance 1−p²≤2/(9D) of that Bell state. The actual mean before loss is therefore at least

    [1−2(π³/320+2/(9D))]/√2

by the score operator norm. Equal independent vacuum transmission η on each detected mode multiplies the mean by η² since each local number difference scales by η in the adjoint channel. The [check](checks/sea.py) uses η=0.99, √(1/2)>0.707 and π<22/7. At D=16 the first bound was 0.539237 rounded down, short of the planned 0.54. Increasing D to 20 after that calculation gives a lower bound above 0.543. This is a design revision, not selection on observed experimental outcomes.

## SCTEST3 · CONDITIONAL · Power and scope

Use 50000 trials and reject at average T≥0.52. Under the conditional null bound ≤0.50 or alternative ≥0.54 the respective error probabilities are at most exp(−50000·0.02²/2)<0.000046 by the [receipt](experiments/sea.txt). Indeed for a variable in [−1,1] the log moment generating function has second derivative equal to its variance under exponential tilting, at most one by support. Integrating twice gives the centered upper bound λ²/2. Iterate conditionally and use exponential Markov with λ=0.02 on the relevant signed deviation. This controls one shared rejection event, without two independent statistical tests.

No counts were collected. Fresh storage seas or demonstrably equivalent preparations, a known Slater input, an addressable extended interaction, independent settings after decoupling, spatial isolation for the local test and coherent access to both compact modes with high transmission are assumptions. The free-coordinate interval describes support, not a proven causal extraction circuit. A half-filled input is not a vacuum loss port. This diagnostic is separate from the reconstruction budget and supplies no claim about nonlocality in that run. Next test causal extraction of both compact bath modes on one occupied chiral line.
