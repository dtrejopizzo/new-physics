# CLOSED · Unknown stationary correlation
## Record check
[Search](bibliography/). DERIVED. Freeze [TP1406](../phase-1406-triangular-meter/FINAL-MEMO.md) including the nominal score operators at −0.9, b=2000, a=1/98 and all timing and fault assumptions. Only r varies. Work at x=y=0 on regular probability supports.

## BC1407A · PROVED · Exact nuisance orthogonality
Keep the independent uniform coordinate signs per block and the raw records. At zero the raw conditional law given signs is identical for every sign pattern throughout the nuisance family. A nuisance score is therefore independent of signs. By the chain rule the x score is a sum of block x signs times functions of the entire raw record, obtained by differentiating separate block inputs before identifying their coordinates. Likewise for y. Orthogonality of these characters makes the two scores mutually orthogonal and perpendicular to the closed span of all sign-blind nuisance scores. Thus efficient Fisher equals ordinary signal Fisher even with correlated blocks. This does not require inverting a nuisance matrix.

If a sign leaks to the background this need not hold. For a binary raw report with success probability (1+ξx+ξη)/2 and recorded fair sign ξ, the nuisance η has the identical score and efficient x information is zero. No robustness to such drift follows.

## BC1407B · PROVED · Uniform certificate with mismatched scores
Use [RS1401](../phase-1401-retained-spectator/FINAL-MEMO.md) notation. Keep l and k fixed at nominal values. At actual r the transverse slope and second moment by tracing the displayed output matrix are

    R=P+vᵀl, V=P+(lᵀR_block l+C k²)/2.

Here R_block is the leading matrix before the factor 1/2. For a cell use lower R and upper V,q,H. The code factors √3 out of D and l₁. All coefficients of P,A,B in the three moments are nonnegative (for R the A coefficient is 3(l₂−l₁/√3)/4, positive by nominal substitution). P,A decrease and B increases with |r|. Hence independent endpoint bounds suffice.

In FS1402B the derivative sum is now bR, while every absolute remainder uses V because the eigenvalue bounds and conditional domination are unchanged. The endpoint covariance estimate uses only bounded conditional second moments and their stationary mean V. Thus in TP1406B replace Jx by R−a²V(1/3+bV+2H), and J in u by V. In Y replace J by R²/V since both sector slopes are positive, the cosine attenuation is unchanged and the kick variance bound uses V. Keep q at its cell upper bound. All comparisons grant the pair-first receiver true r.

## BC1407C · CONDITIONAL · Fixed experiment
[Output](experiments/local.txt) from [exact arithmetic](checks/local.py). After broad boxes lost certification, subdivide into overlapping cells of radius 0.0001 spaced 0.0001 apart. This changes only the proof. For −0.91≤r≤−0.89 the two time-adjusted ratios are at least 1.008809 and 1.018897. No pilot slots or r-dependent controls. At radius 0.02 this certificate alone is inconclusive. The experiment uses 100000 slots with the original stringent device assumptions. Fisher orthogonality at the null does not supply an estimator normalized without knowing r. Next price finite-sample response calibration and bias away from zero. All gates OPEN.
