# Neutral columns after population screening
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [DS2471](../phase-2471-diagonal-screen/LAW.md) with forced early coordinates and a rectangular neutral fit using [SC2470](../phase-2470-spectral-capture/LAW.md).

## CF2472A · CONDITIONAL · Class
Keep DS2471A and SC2470A, including visibility, capped shell, two batches and τ=D/√N+1/m. For sufficiently large D define Q as the coordinate projector retaining only clique indices after the first K=ceil(D^(3/4)) clique pairs and with diagonal population ≤8/K. Define
    Ψ = min_y ‖Q(x−Ty)‖² + τ²‖y‖².
Here y ranges over the whole clique. Q and Ψ are analytical quantities. The design uses neither unknown quantity.

## CF2472B · PROVED · Forced prefix
Include the first K clique pairs unconditionally in DS2471B's selected set. On successful screening there are at most 2K selected. Abort if larger. The added weights sum to O(1) since Σv_e≤2Σt_e+2K/K on the enlarged set and the other weight sums are bounded as before. Halve the allocation constant in D of that proof. Thus the selected line misses O(ε) squared mass in expectation on success. Write U for the random complementary coordinate projector. On success U≤Q.

## CF2472C · PROVED · Rectangular approximation
In batch one also estimate H as in SC2470B. Use the leading m left singular directions of UH inside U (all if fewer), projector P. Since H is positive of trace ≤1, truncating H itself to rank m costs at most 1/m in operator norm. Multiplication by U is contractive, so the optimal rank m residual for UH is at most 1/m by singular value decomposition. Consequently on both good events
    ‖(U−P)T‖ ≤ Cτ,
    ‖(U−P)x‖² ≤ 2‖Q(x−Ty)‖² + 2C²τ²‖y‖².
Taking the minimum bounds missed mass by O(Ψ). Keeping all input columns permits prediction from correlations with selected pairs.

## CF2472D · PROVED · Rate
Use fresh passive exchange trials in batch two projected onto P as in SC2470C. The resulting line misses O(ε) inside P in expectation. Both lines are orthogonal. Validate them jointly with RL2464 star lines by RR2465E on independent preassigned trials in the same batch. Clipping covers the exponentially rare failures. Hence expected squared orbit loss is O(ε+Ψ). By dropping Q or setting y=0, Ψ≤min(Φ,B). Moreover
    Ψ ≤ min(τ/2,(2K)^(−2s)).
Indeed xx*≤T implies Σ_{λ>0}|x_λ|²/λ≤1 and no kernel component (apply the inverse square root on the support). Then Φ≤max_{λ≥0} λτ²/(λ²+τ²)=τ/2. The ordered tail gives the other bound.

## CF2472E · PROVED · Strict improvement over separate certificates
At s=3/8 let e be the first pair, h uniform on clique positions K+1 through 2K, a=D^(−3/5), b=(4K)^(−2s). Take T=a ee*+hh*/4, x=(√a e+√b h)/4 and remaining mass vacuum. For large D the vacuum Schur cost 1/16+b/4 is below vacuum mass. Tail after slot one is ≤1, more precisely the full norm squared tends to zero and after slot two only b/16 remains through slot 4K. Every h diagonal is 1/(4K). Thus B≥b/16 and Φ≥a/32 eventually since τ≥1/m. Both exceed ε in order. Yet y=√b h gives Ψ≤bτ²=O(ε) since τ is of order D^(−1/2). This is a comparison of guarantees.

## CF2472F · NO-GO · Sharp residual order
For every fixed 0<s<1/2 take h as in E, a=min(τ,(4K)^(−2s)), T=a hh*, x=√a h/2. Vacuum mass 1−a exceeds Schur cost 1/4 eventually. Support through slot 4K and total squared mass a/4 ensure every tail. Each nonzero diagonal is a/K and Qh=h. Completing the scalar square gives
    Ψ=(a/4)τ²/(a²+τ²) ≥ a/8.
Thus the supremum of Ψ has precisely the order in D above. Both τ/ε and K^(−2s)/ε diverge (for s≤1/4 use D/√N of order D^(−s), otherwise use 1/m). The joint certificate cannot prove uniform benchmark risk. This family is aligned and covered by NP2469 with zero residual, so it gives no lower bound against adaptive reference methods. General nuisance remains open.

## CF2472G · NUMERICAL · Controls
[Exact controls](checks/control.py) check scalar minimization, physical inequalities and powers. No sampling.
