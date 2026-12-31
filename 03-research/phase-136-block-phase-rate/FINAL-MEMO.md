# CLOSED · Minimax effect of phase stability

## Record check

[Fixed port](../phase-135-port-calibration/FINAL-MEMO.md), [paired experiment](../phase-133-paired-rail-invariants/FINAL-MEMO.md), [GS context](bibliography/). Route 135-2 reopens under block resets. Priority OPEN.

## BPR1 · PROVED · Model and upper rate

Use n=BL paired trials (2n source preparations), B independent blocks of L≥2 pairs. In each block the second port has one unknown unit phase v acting on its first rail, arbitrary across blocks. Each pair undergoes its own common rail twirl as in PRI1. Select any ordered pair of the two sources before each capture. Allow subsequent collective POVMs on the twirled outputs. There is no bypass or coherent superposition of source choices. Assume the stationary matched UFD2 channel class with λ≥0.99 as in RDI2 (including the lossless idealization, or a fixed realizable UFD2 instance). Risk is squared complex error on h. Then uniformly

    minimax risk ≍ 1/√(nL).

Here constants are absolute. For the upper bound set x=D²h and y=D²m as in PCA2, so |x|≤y≤1. Split each block into two independent halves of size at least L/3. In each trial independently choose cross or pooled self with equal probability, choosing either self source fairly. Choose either quadrature fairly. Record a two-component complex vector with only the selected coordinate active, equal to 24 Z times 1 or i for real or imaginary setting, using PRI2. Its expectation is v(x,y) and squared norm ≤576. Each half mean (X_j,Y_j), j=1,2, thus has squared noise expectation ≤A/L with A=1728.

Average X₁ conj(Y₂) and Re(Y₁ conj(Y₂)) over blocks to obtain U,W estimating xy,y². For either statistic the mean squared error is at most

    σ² = 2A y²/n + A²/(nL).

Indeed expand each product around the means. The two linear terms and the product of centered errors are pairwise orthogonal by half independence, and block means agree after cancellation. No mutual independence of U,W is needed.

Put τ²=A/√(nL), r=√max(W,0). For r>0 project U/r onto the complex disk of radius r to obtain x̂, otherwise return zero. If y≤τ then E|x̂−x|²≤2(E r²+y²)≤4τ²+2σ≤(4+2√3)τ² since A/n≤τ². For y>τ and r≥y/2 compare to (r/y)x inside the projection disk. Nonexpansiveness gives

    |x̂−x| ≤ 2(|U−xy|+|W−y²|)/y + |W−y²|/y.

If r<y/2 the error is ≤3y/2≤2|W−y²|/y. Hence the mean squared error for y>τ is ≤25σ²/y²≤75τ² by the L² triangle inequality. This analysis never divides the data by an unknown radius.

Use floor(n/2) independent charge pairs as in RDI2 to estimate D by clipping to [0.99²,1]. The total charge is insensitive to all routing and phase choices. The mean squared error of its squared estimate is ≤60(1−0.99²)/floor(n/2). Divide x̂ by that squared estimate and project onto the unit disk. The triangle bound of RDI2 adds only order 1/n to the squared risk up to a constant factor. The rate proof uses loose constants and does not promise useful precision for every finite budget.

## BPR2 · PROVED · Matching obstruction even for collective detection

Fix any one admitted channel. Compare both sources zero with both the same real disk point √s. Then h is respectively zero and s. Routing cannot matter. For the alternative mix v uniformly over ±1 independently by block. This is a prior on allowed deterministic schedules. By PRI1 all pair states for both hypotheses and both signs commute in a common basis. Their informative flag has probability P=w²/6. Conditional on the flag the eigenvalue sign has mean ±k s, k=D²/w²≤1, and all other labels have the same conditional laws under both hypotheses. Thus measuring the common basis simulates even collective detection by classical postprocessing. Under the null let T equal the eigenvalue sign on the flag and zero otherwise. A pair likelihood ratio at block sign ε is 1+ε k s T.

The null second moment of the sign-averaged block likelihood is

    ((1+P k² s²)^L + (1−P k² s²)^L)/2
    ≤ cosh(L P k² s²) ≤ exp(L² s⁴/2).

The last bound follows termwise from (2j)!≥2^j j!. For s=(nL)^(−1/4) the total second moment is at most exp(1/2)<2. Total variation is below 1/2 by Cauchy–Schwarz on the centered likelihood. Nearest-target testing from any estimator incurs squared error at least s²/4 on each wrong decision. Equal prior testing error exceeds 1/4, proving worst risk at least 1/(16√(nL)). For a given design n,L the chosen alternative is fixed in advance. This bound already holds with known transmission and all eight output modes.

## BPR3 · NO-GO · Isolated pairs

At L=1 independent uniform port signs erase the entire varying part by RDI1 for any source assignment. Opposite unit h then give identical mixtures, forcing worst risk one, attained by zero. The discontinuity at two pairs concerns identifiability. For fixed L≥2 the squared risk decreases as n^(−1/2), whereas a single stable block permits n^(−1). The obstruction uses shrinking signals. It does not give a lower bound of the same order away from zero.

## Boundary

The lower bound requires separate common rail twirls on each pair. Shared phase coherence across the entire apparatus can enlarge the accessible algebra. The next test is whether direct interference between inputs sent through the same physical port at different times bypasses the obstruction under an explicit memory cost.
