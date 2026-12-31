# CLOSED · Coherent streaming with a finite charge window

## Record check

[Design](DESIGN.md), [screen](bibliography/), [collective law](../phase-1241-shared-reference-risk/FINAL-MEMO.md), [spin loading](../phase-896-mixed-token-clock/FINAL-MEMO.md). Keep SR1241B exactly, including flags available before processing, independent pure equatorial survivors, one common sine reference and no phase standard. The conserved weight is second-rail occupation plus ladder weights. Each survivor leaves as one electron, so physical particle number is unchanged. Permit arbitrary invariant rotations, a classical survivor count, a neutral failure flag and a final invariant POVM on the two ladders. The reference is isolated until readout.

## ST1242A · PROVED · Sequential realization

After n survivors keep j second-rail occupations in the window |2j−n|≤W for even W. Encode by memory weight q=W/2+j−floor(n/2) in 0,…,W, initialized sharply at W/2. Let a(n,j) count binary paths ending at j that stayed inside at every step, starting with a(0,0)=1. Add the two parent counts inside the next window, writing zero elsewhere. On the successful branch the unnormalized amplitude at q is

    exp(i j θ) √(a(n,j)/2^n).

To see this, at the next electron group inputs by new total j, with parents j and j−1 accompanied by incoming bits 0 and 1 respectively. Both have the same joint weight and phase. For an allowed j rotate the vector of square roots of the parent counts onto the basis vector with outgoing bit floor((n+1)/2)−floor(n/2) and new memory label. This target exists by the window and has the same joint weight. Zero blocks need no specified rotation. Complete each rotation to a unitary in that weight block. Flag disallowed blocks collectively without distinguishing successful blocks. The flag test commutes with weight. The outgoing bit is deterministic on success so disposal preserves coherence. Erasures do nothing. This proves the recursion including phases, without generating coherence from a hidden reference.

On failure ignore remaining inputs and report uniformly. On success measure the invariant first moment obtained by lowering memory one step and raising the reference one step (zero at endpoints). Its norm is at most one and the unitary dilation in SR1241A is invariant with a neutral auxiliary. Its expectation on the unnormalized branch has phase θ and modulus

    cos(π/(d+1)) Σ_j √(b_j b_{j+1}),    b_j=a(n,j)/2^n.

The uniform failure report contributes zero to the first moment. Thus this is the unconditional cosine reward given n. With W≥N₀ no path is lost and the collective optimum is attained exactly. The initial memory weight is an additional invariant resource. The construction stores a coherent statistic, not a coherent bank of input electrons.

## ST1242B · PROVED · Sufficient memory for the benchmark

Post-design choose W=1920, N₀=100000, d=1391. Let p_j be the full binomial law conditional on n. The missing mass ε_n=Σ(p_j−b_j) is exactly the exit probability of a fair sign walk by n steps. This is a counting identity, not a measurement of intermediate j. For each edge, the lost affinity is at most

    (p_j−b_j)√(p_{j+1}/p_j) + (p_{j+1}−b_{j+1})√(p_j/p_{j+1}),

by √(uv)≥u+v−1 on the unit square applied to retained fractions. On central vertices n/5≤j≤4n/5 each neighbor ratio after square root is at most two. Elsewhere it is at most √n. For n≤W the loss is zero. Otherwise the binomial mass outside the central interval is at most 2 exp(−0.18n) by the sign moment bound cosh t≤exp(t²/2) (compare power series and optimize at t=0.6). Thus the excess chord risk is at most 8ε_n+8N₀ exp(−100), including the factor two converting reward to risk.

Average over the flags. The sign walk now steps ±1 with probabilities 0.4 each and holds with probability 0.2. For λ=0.024, x=λ²/2, the log moment per launch is at most 0.8x/(1−x) by the cosh bound and geometric series. The exponential of λ times walk position divided by the exact moment to the elapsed power is a mean-one martingale. Stop at first upper crossing or N₀, then apply the same argument with opposite sign. This gives

    E ε_n ≤ 2 exp(−λW+N₀·0.8x/(1−x)) < 2 exp(−23).

The [rational check](checks/stream.py) and [receipt](experiments/stream.txt) give excess below 1642 trillionths. Adding the [collective upper bound](../phase-1241-shared-reference-risk/experiments/threshold.txt) gives risk below 0.000017595981, hence below 0.0000176 uniformly in θ. The collective lower bound still excludes d≤1390 with an initially invariant independent memory, since taking the initial memory expectation compresses any invariant protocol to an invariant POVM on the original systems. The sufficient memory width is not proved minimal.

The first enumeration used an unavailable integer bit-count method. The portable version counts ones in binary strings. It checks small path counts independently. The large bound uses rational inequalities without simulation.

## OPEN

This protocol requires coherent memory throughout the run, charge-dependent rotations with exact coefficients and a final joint ladder readout. It prices neither lifetime nor pulse precision. A meaningful next test is the admissible phase diffusion per launch under the same risk budget. No claim of experimental implementation or priority.
