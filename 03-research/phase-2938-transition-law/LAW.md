# The observable transition contrast beyond scalar persistence
## Record check
[Design](DESIGN.md), [screen](bibliography/), [three reflections](../phase-2937-memory-rate/LAW.md), [earlier transfer](../phase-166-adjacent-transfer/FINAL-MEMO.md). Reopen 2937-7. Use successive observations on overlapping edges to avoid a mixing assumption.

## TL2938A · CONDITIONAL · Class
Keep MR2937A, including continuous disk, fixed nuisance and uniform initial hidden reflection, replacing the increment mechanism by any fixed row-stochastic 3 by 3 matrix P. The chain is exogenous. Let q be the uniform row, Q the matrix of such rows and δ=max_i ‖P_i−q‖₁. This discrepancy includes marginal bias as well as memory. For equal-column-sum kernels the initial law stays uniform and any contrast is temporal. Results concern the comparison experiment with fresh preparations. Use N≥2 slots, each privately assigned reference or target with equal probability and independently axis X or Y equiprobably. Keep the partition key and report all failures. No supplied P, phase or success probability.

## TL2938B · PROVED · Local decoder
On a two-particle observation J=g−bS as in MR2937B define three real components

    X_i=1−2·1{J=i},    Y_i=(2/3)b [i−J]₃,

where the bracket is the representative −1,0,1. Otherwise set both vectors to zero. Averaging the fair sign b at fixed g,S on success gives E X=e_g and E Y=S(e_g−q) by the two possible values of J. In particular the matrix E[X₁⊗X₂]=s² P/3 identifies P in the population of repeated two-slot experiments since s is the observable success probability. This does not imply consistent estimation of all rows from one reducible trajectory.

For t=1,…,m=N−1 form X_t⊗Y_{t+1}, multiplied by 4 or 4i according to the second axis. Assign the matrix to the second slot's task with zero in the other task. Denote averages over all m by U (reference), B (target). Given the entire hidden path the conditional means are s²u H and s²uz H, where u=M exp(iφ) and

    H=m⁻¹ Σ_t e_{g_t}⊗(e_{g_{t+1}}−q).

This follows by independence of fresh observations conditional on the chain and averaging over both task and axis. Conditional second moments per edge and task in squared Frobenius norm are at most 16·3·(8/9)/2<22. Nonadjacent centered terms are conditionally independent. Splitting odd and even edges and applying the squared triangle bound gives mean squared error ≤44/m for each average about its path mean.

## TL2938C · PROVED · Occupancy without mixing
Let f be empirical first-site frequencies over the m edges. Write H=diag(f)(P−Q)+E. The edge innovations e_{g_t}⊗(e_{g_{t+1}}−P_{g_t}) are martingale differences with expected squared norm ≤1, so E‖E‖²≤1/m (expectation outside the norm). For a row i attaining δ, |f_i−1/3|≤√3‖H‖+1/m: the column sum of H is the second-site frequency minus 1/3, and shifting loses only endpoints. Hence

    δ ≤ 3 f_i δ + 3δ |f_i−1/3|
      ≤ 7√3 ‖H‖ + 3√3 ‖E‖ + 4/m,

using δ≤4/3 and f_iδ≤√3(‖H‖+‖E‖). All matrix norms here are Frobenius. Thus a rarely visited informative row forces an observable occupancy imbalance. No ergodicity or stationary concentration estimate is needed.

## TL2938D · PROVED · Paid upper rate
Minimize ‖B−wU‖ on |w|≤R using the disk projection of the complex least-squares quotient, zero if U=0. For estimator error d=|w−z|, triangular comparison with the feasible true z gives

    s²|u| ‖H‖ d ≤ 2(‖B−s²uzH‖+R‖U−s²uH‖).

Multiply C by d, use d≤2R, s≥.225 and |u|≥1−.15²/8. Taking root mean squares gives

    δ rms(d) ≤ 14√3(1+R)√(44/m)/(.225²(1−.15²/8))
                + 2R(3√(3/m)+4/m).

The constants are conservative. Combined with the diameter bound this proves order at most min(R²,1/(Nδ²)) without knowing δ. At the finite physical horizon add 4R² times the CL2927F distance for 72500 attempts. This rate proof alone gives no useful finite separation there. The tighter symmetric checkpoint remains in 2937.

## TL2938E · PROVED · Matching adaptive obstruction
Fix the perfect loading angle submodel. Give the estimator P and nuisances and allow adaptive equatorial axes and tasks as in MR2937D. Compare disk points at distance Δ. For δ≤1/32 every predicted row lies coordinatewise between 1/3±δ. Posterior L¹ difference at most 8Δ implies next prior difference ≤8δΔ because the difference annihilates Q. For each observed successful partition the likelihood vector is a permutation of 0,(1+w)/2,(1−w)/2 and its difference has zero sum and L¹ norm ≤Δ. Normalizing the products bounds the posterior discrepancy by

    2(8δ+1/3+δ)Δ/(1/3−δ) ≤ 8Δ.

This closes induction from identical priors. Failed slots are uninformative in this submodel. Cancellation against q bounds each predictive partition probability difference by 9δΔ. Thus conditional divergence is at most 3·81δ²Δ²/(1/3−δ) via the chi-square bound. For larger δ reveal the exogenous path and use the Bernoulli bound Δ²/(1−R²) per slot. In either case transcript divergence is ≤2048 N δ²Δ². The antipodal test of MR2937E gives lower risk min(R,1/(128√N δ))²/4 for δ>0. At δ=0 the exact minimax value is R². Together with D this proves the uniform rate Θ(min(R²,1/(Nδ²))) for each kernel, and consistency exactly when Nδ² diverges along a sequence in the comparison.

## TL2938F · NUMERICAL · Exact controls
[Replay](checks/control.py) and [output](experiments/control.txt) check all decoder inputs, the example's matrix identities and the moment and filter constants using fractions. The checks do not simulate long trajectories.

## TL2938G · NO-GO · Eigenvalues and repetition are insufficient
Compare Q to P=Q+(1,−1,0)ᵀ(1,1,−2)/6. The perturbation has zero row and column sums, is nonzero and squares to zero by orthogonality. Entries of P are nonnegative. Therefore P²=Q, its eigenvalues are 1,0,0 as for Q, and both uniform stationary chains repeat with probability tr(P)/3=1/3. But δ=2/3 for P versus zero for Q. Adjacent records suffice for a vanishing risk for P while independent refresh remains blind. Sampling only every other slot with intermediate records discarded makes both chains identical. This is a property of a hidden detector, not an electron uncertainty inequality. Next determine whether temporal contrast can be certified without a trusted permutation response.
