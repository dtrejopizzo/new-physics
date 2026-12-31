# CLOSED · Reconstruction under feedback resets

## Record check

[415-1](../phase-415-pooled-orbits/FINAL-MEMO.md) reopens for adaptive paths. [Search](bibliography/). Priority OPEN. The frozen bias refinement and finite grid were added after the initial bound. All risk is expected squared Hilbert–Schmidt distance to the ramp orbit.

## Model and sampling protocol

Keep POA1 with L=0 but allow each ramp to depend on all earlier detector letters and private randomness revealed before the shot. Conditional on this history the next shot follows the specified response to the rotated fresh state. At most r changes occur pathwise. The fixed response B and efficiency η are unknown. No conditioning on a complete path is allowed.

Split N observations into m>2r consecutive blocks of b=floor(N/m) letters, using leftovers only for the POA1 global trace estimate g. Write Y_j for each block mean of Z.

## TRA0 · NO-GO · A rejected proof step

The initial trimmed least squares argument tried to use the mean residual vector over clean blocks to bound distance of the fitted center to the orbit. This implication alone fails. Two opposite ramps 0 and π on the equal superposition of bands 0 and 1 have mean diagonal with zero mean residual about it but squared distance 1/2 to the pure orbit. This does not disprove trimmed estimation. The preliminary .120069 five-reset calculation based on that step is withdrawn (2026-12-27). Using individual residuals instead costs a factor four in squared error by the triangle inequality and equal residual budget, giving only .127344 at three resets in the initial continuous-center calculation. The randomized rule below was designed subsequently.

## TRA2 · PROVED · Pair comparison game

For a finite set of Hermitian candidates C and a finite rotation subgroup define d by minimum Hilbert–Schmidt distance over relative rotations. For each candidate x pick h=m−r indices J_x and orbit representatives x_j minimizing

    F(x)=Σ_{j in J_x} ||x_j−Y_j||².

Ties are fixed. There is a distribution on outputs U in C satisfying simultaneously

    E_U d(U,x)² ≤ 2F(x)/(m−2r)    for every x in C.

Indeed draw x,y independently from any common prior on C. At least m−2r indices overlap, each bounding d(x,y)² by ||x_j−y_j||². At each j put I=1_{j in J_x}, v=I(x_j−Y_j) with v zero outside the set. The expected overlap contribution is 2 E[I] E||v||²−2||Ev||² by independence. Summation proves the prior-average inequality. To see simultaneity, take the convex hull of row vectors indexed by y with entries d(y,x)²−2F(x)/(m−2r). If it misses the closed negative orthant, a closest pair exists by compactness of the hull. The difference vector from orthant to hull is nonnegative, nonzero and orthogonal to the orthant endpoint by coordinate clipping. By differentiating squared distance along each hull segment it has strictly positive dot product with every row. Normalizing its sum gives a prior contradicting the average inequality. Choose an intersection by finite linear feasibility. This argument works for arbitrary isometric group orbits with attained representatives and finite candidates.

## TRA3 · PROVED · Feedback guarantee

Take M=4096 equally spaced ramps. Use all Hermitian matrices with coordinates in [−1,1] on a 1/65536 mesh in a real orthonormal Hermitian basis. T=ηρ has norm ≤1 so its nearest grid point x has error ≤u=3/131072. This is a proof of statistical existence. The finite game is enormous and no practical solver is claimed. There are finitely many letter strings so choosing one strategy per string is measurable. Draw privately after all observations and report density projection of U/g.

Let W_j average Z_i−Bσ_i on block j where σ_i is the actual predictable state. At block start take σ to be its first state and R the grid rotation nearest its forward ramp. For analysis set

    e_j = W_j + Bσ − R x.

On clean blocks this equals Y_j−R x. On every block the offset is fixed before its first outcome and has norm ≤ηδ where δ=2ε√S+√2 π/M+u/a by BRF1. Martingale orthogonality including against this offset gives

    E F(x)/η² ≤ E Σ_j ||e_j||²/η² ≤ m [S(c+2ε)/(η b)+δ²].

The first inequality uses at least h clean blocks pathwise. Including all blocks on the right avoids conditioning on survival. The clipped trace RMS error divided by η is ≤H/a as in POA1 by the same martingale argument with predictable trace bias bounded by 2εη/c. Apply TRA2 conditional on the record, triangle inequality to T and POA1 projection against the nearest rotated target. Continuous orbit loss is no larger than grid loss. Thus expected squared orbit risk is at most

    [√{2m/(m−2r) [S(c+2ε)/(a b)+δ²]} + (H+u)/a]².

[Exact rounding](checks/) with POA2 parameters and N=100000 gives .084959 for r=4,m=16 and .123591 for r=6,m=24, below .125 from the constant-path marginal subproblem. At seven the scanned bound is inconclusive. The scan minimizes an upper certificate over m≤60, not true risk. No adaptive detector changes or within-block continuous drift beyond the stated jump budget are included.

## OPEN

Can the game be compressed with a certified additive error small enough to retain separation? This remains a statistical result without a hardware or runtime verdict.
