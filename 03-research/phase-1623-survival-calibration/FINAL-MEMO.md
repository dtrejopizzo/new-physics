# CLOSED · Finite cost of survival normalization
## Record check
[Screen](bibliography/). Reopen [1622 D](../phase-1622-loss-variation/FINAL-MEMO.md). Box-only estimator and all parameter grids chosen after inspection of analytic bounds. Priority OPEN.

## SC1623A · PROVED · Experiment and marginal benchmark
Take N=100000 signal preparations of [1602 A](../phase-1602-pooled-loading/FINAL-MEMO.md), X=zz*, s=||z||²≤2, Y=sX, squared Frobenius risk. Use [1612 A–C](../phase-1612-causal-standard/FINAL-MEMO.md) with empty downstream dots and common capture set for upper power h at efficiency .999. Allow extra vacuum attenuation after capture giving arbitrary exogenous powers t_ij in [l,h] per rail and slot. Unknown affine incident phase, no standard. Keep fixed independent upstream inputs, known rail conventions, ideal two-word rotations and counts. The occupied stream changes each clipped risk by at most 16·10^−9 by 1612 C, since the same incoming modes suffice and extra loss is a channel. No reset of the thermal field is presumed.

The matched marginal class receives one local outcome per slot whose effects on returned modes are linear combinations of identity and one-body bilinears. Adaptive choices, classical processing, exact powers and phase are allowed. This includes reading a single occupation after a passive interferometer. Every such protocol has risk at least two in the worst case. Expand a product of effects at a fixed record, including its history-dependent settings. In each source trace at most two operators occur. All such moments are independent of z because each complementary coherence flips four occupations. Even input parity kills odd moments, also with a shared bath. Thus the full record is independent of z. The targets at (1,1) and (1,−1) have squared distance eight. The midpoint lower bound is attained by I since 1+(1−s)²≤2. This class excludes retaining simultaneous occupation coincidences and cross-slot quantum memory.

## SC1623B · PROVED · Two responses in one record
In the vacuum comparison the surviving word diagonals are t_ij t_ik/4 on each allowed word jk. Both complementary coherences acquire λ_i=√(Π_j t_ij), in addition to the phase. Measure both disjoint blocks in their real or imaginary superposition bases with independent fair axes, assigning the signed result to its coordinate and zero to the others. Choose the imaginary convention for positive imaginary response. Set p=l², g=h²/p. Multiply by 4/p to form complex vector W. Also record R equal to 1/p on a surviving word and zero otherwise. Then
    E W_i = u_i exp(iφ_i) z,   E R_i = v_i,
    u_i=λ_i/p,    v_i=(t_i1+t_i3)(t_i2+t_i4)/(4p).
Here 1≤u_i≤v_i≤g and u_i/v_i≥4lh/(l+h)² by the minimum geometric to arithmetic ratio for each side. The real raw second moment matrix of W is diagonal with entries ≤4g/p because each block has mass ≤h²/2. Var R≤g/p. No independence between W and R is needed.

Take the ordered quartet statistic H of [1615 B–C](../phase-1615-affine-span/FINAL-MEMO.md) with one block of length N. On the same distinct equal-sum quartets average the product of four R readings to obtain D. Expectations are UY and V, with U,V the respective averages of four u or v products. Thus 1≤U≤V≤g⁴ and U/V≥ρ=(4lh/(l+h)²)^4. The affine phase cancels. The moments can be computed by grouping ordered distinct pairs by sum, multiplying pair sums then subtracting the two repeated-pair orientations, since distinct unordered pairs at a common sum cannot intersect.

Use M ordered quartets, m=floor((3N²+1)/4), v=16g/p, w=g/p. Then
    Var H ≤ B(s)=(5m g⁶ v s³ +24N g⁴ v² s²+16 g² v³ s+2 v⁴)/M,
    Var D ≤ Z=(16m g⁶ w+72N g⁴ w²+96 g² w³+8 w⁴)/M.
For H apply the independent covariance enlargement of 1615 C. Undo the affine phases in the analysis. In the single-error derivative the product of the other three weights sums equally in each role by symmetry, bounded by g³ times the unweighted count. For higher errors each remaining mean contributes at most g, preserving signed multiplicity bounds. For D the first derivative coefficient is ≤4g³ times the first-role count. For two fixed errors there are ≤12N completions assigning distinct roles and one free time. Three have ≤24, four ≤8. Multiply these by 6,4,1 incidences per quartet and the corresponding powers of g and w, using independence across slots. These are Frobenius and scalar centered variances respectively.

## SC1623C · PROVED · Certificates
Clip all final Hermitian estimates spectrally to [0,2]. Let J=clip(D,[1,g⁴]), b=(1+g⁴)/2, f=(1−q)b+q, and F=H/((1−q)b+qJ) for 0≤q≤1. Against rY with r=U/((1−q)b+qV) the root mean square deviation is ≤(√B(s)+q r_max s²√Z)/f by subtraction and clipping, with r_max=g⁴/((1−q)b+qg⁴). An initial bound omitted r_max, which is unsafe at intermediate weights. The corrected calculation uses it throughout. Use ρ/f≤r≤r_max by monotonicity. For the affine estimate (1−2c)I+cF the deterministic squared bias against rY as proxy for F is
    (1−2c)²+(1−2c+c r s²−s)².
Add the stochastic root bound times c to the square root before squaring. For q=0 instead use 1/b≤r≤g⁴/b and add c²B(s)/b² directly to squared bias by centering.

For q=1 also test the positive projection and regularized radial inverse of 1615 C with threshold τ. Against Y the root deviation before inversion is ≤e=√B(s)+s²(√Z+1−ρ). For s≤τ the final root error is ≤e/τ+s−s²/τ and above it the squared risk is ≤5e²/(4s²) by 1615 C. The [script](checks/local.py) covers [0,2] in steps of 1/200 using upper endpoints for increasing terms and lower endpoints for subtractions or denominators, clipping the parabolic maximum to each cell. All reported risks include the thermal transfer.

## SC1623D · NUMERICAL · Fixed budget

| Power range | Survival affine q=1 | Box only | Box c |
|---|---:|---:|---:|
| .105–.110 | .942378 | .424394 | .45 |
| .100–.110 | 1.952253 | .824498 | .46 |
| .095–.110 | 2.039495 | 1.354495 | .34 |
| .075–.080 | 2.007414 | .743310 | .42 |
| .070–.080 | 2.072983 | 1.404212 | .29 |

[Output](experiments/local.txt) includes intermediate weights. Values above two are inconclusive. The sharper deterministic certificate exploits exact centering and does not prove dominance of the estimator itself. These are dimensionless squared Frobenius risks for X, not accuracy percentages. No pilot shots, no promise of bounded variation. The receiver itself uses signal modes alone. Thus this cannot establish superiority over all signal-plane receivers. Ideal simultaneous two-block rotations, preparation time and readout fidelity require validation. Next compare full passive coincidence records. All gates OPEN.
