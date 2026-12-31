# From count probabilities to calibrated disk risk

## Record check
[Design](DESIGN.md), [screen](bibliography/), [EC](ALL-SEPARATIONS.md), [DW and DX](TWO-OUTPUTS.md), [DQ](FLAG-COUNTER.md). Direct score normalization exposed a common missing factor. The prior, large finite threshold and nuisance interval were chosen after inspection. A wider interval of radius .001 in p failed the chosen constant check. [Exact arithmetic](checks/disk_risk.py), [output](experiments/disk_risk.txt). Priority OPEN.

## AP1827ED · RETRACTED · Absolute normalization, 2026-12-30
Withdraw the interpretation of the DP, DT, DX, DZ, EA and EC scaled trace values as physical Fisher traces and the old numerical risk calculations in DQ and DU. The stored comparisons in scaled units are preserved. In DO the conditional partner slope has modulus (p/q) times the optimized singular amplitude. Squaring and dividing by pq gives p/q³ times the squared amplitude. DP used 1/q². Likewise the two opposite exclusive probabilities in DX have common center c=pq+p²d. Their trace is 2(p/q)² Z/c. Thus the conversion from both scaled traces to physical trace is p/q=2/3. The same factor follows in EA by dividing the four squared gradients by their probabilities. DO's fixed-mode calculation, DW's probabilities and DY's general block formula already have physical normalization. Relative comparisons of traces are unchanged. Historical program outputs are archived as originally computed, including the superseded finite risk calculations.

| Protocol | Physical A | Physical B |
|---|---|---|
| DP designated flags | 7/24 | (.400524,.400526) |
| DT optimized original | (.375972,.375974) | (.400524,.400526) |
| DX restricted | < .586667 | .6103248… attained |
| EA designated arbitrary planes | ≤ 1813/3000 | .6103248… attained |
| EC free references and planes | < .60630 | .6103248… attained |

All quantities below use physical units. Write θ for the disk vector, r its length, p=η/2 and q=1−p. Risk is worst expected squared Euclidean error. Each independent block consumes 20 inputs including padding. Classical adaptation between blocks is allowed, joint quantum decoding between blocks is excluded.

## AP1827EE · PROVED · Repaired one-port finite comparison
For DQ and DU take m=5000 blocks at known p=.4. The slope reversal estimator has risk at most 4/(m I_B) using the physical trace. For the lower bound use density proportional to (1−r²)^k on the disk, k=30. The variable r² has density (k+1)(1−t)^k on [0,1]. Its mean is 1/(k+2), E[r²/(1−r²)]=1/k and the prior score has squared norm expectation 4k(k+1)/(k−1) by integrating 4k²t/(1−t)².

Each history's trace is at most its center cap I_A times f(r)=1/(1−r/3−2r²/3) by the binary denominator in DQ. Expanding the first two terms gives f(r)≤1+r/3+(6/5)r²/(1−r²) by multiplication on [0,1). Hence E f≤1+.177/3+6/(5k). Scores add in conditional second moment. The prior vanishes at the boundary, so integration by parts and Cauchy as in DQ give risk at least 4/[m I_A E f+4k(k+1)/(k−1)]. The replay proves B risk below .87 times A minimax risk for designated flags, and below .97 times **spread** A minimax risk with free flags. Neither finite result concerns the EC two-port class.

## AP1827EF · PROVED · Two-port minimax separation over the entire disk
Use the EC receiver class. At known p=.4 write R_A(m),R_B(m) for the respective minimax risks and

    I_A = 6063/10000,   I_B = 237722428/389501475.

Then m R_B(m) ≤ 4/I_B for every m. Also liminf m R_A(m) ≥ 4/I_A. In particular the risks separate for m≥10¹² by the conservative finite calculation below. No such threshold is claimed at 5000 blocks.

### Upper bound from all outcomes
Use the DX arms with a fair independent quadrature e from the two coordinate axes. Divide flags into 00,11,mixed, ordering mixed with occupied first. For each class let m₁,m₂ be DX's unnormalized arm products (i+aR)(i+bS)/2 at i=1,−1, and N₀=(1+aR²)(1+bS²) their squared normalization divisor. With flag bits F₁,F₂ put

    s(p)=(p/q) Σ (F_i−p)m_i / √N₀,
    L(p)=2(p/q)²(F₁−p)(F₂−p)m₁m₂/N₀,
    d=(m₁²+m₂²)/N₀,   c(p)=pq+p²d.

Choose the port sign convention accordingly. DW gives probabilities of the two exclusive events c+Lr² ± s e·θ. Indeed the off-diagonal coherence in the arm basis contributes −s²r² to the determinant, and removing local determinants adds back the two individual squares. Only their cross term survives. The double probability is p²(1−d)−Lr², and the empty probability q²−p²d−Lr². Let X be the signed port difference, zero on doubles and empties. Thus E[X|flags,e]=2s e·θ and E[X²|flags,e]=2(c+Lr²).

Fix h=s(.4)/c(.4) separately for each class. At nominal p, the score Y=hXe has mean I_B θ/2 and E||Y||²=I_B+Hr² where I_B=E[2hs]=E[2h²c], H=E[2h²L]. Expectations over classes have weights q²,p²,2pq. The replay verifies 4H<I_B². Hence 2 mean(Y)/I_B is unbiased with risk [4/I_B+(4H/I_B²−1)r²]/m. The worst case is exactly the center.

### Lower bound uniform in policy
By DV we may reveal a randomized site tree. Given its two site flags the only parameter-dependent partner inputs are two independent local states, each affine with directional derivative between minus and plus its center in operator order by disk positivity. Equivalently sandwich each derivative by the inverse square root on the center support to obtain a contraction. Tensoring and then measuring shows that each outcome probability divided by its center value is 1+l·θ+θᵀQθ with Q real symmetric of norm at most one, and the ratio is at least (1−r)². Zero center outcomes vanish throughout. The same reasoning works with densities relative to the center measure.

By EC the center mean of ||l||² is at most I_A including the flag average. Minkowski applied to l+2Qθ therefore bounds every history's trace by (√I_A+2r)²/(1−r)². The DQ square prior of width w gives m R_A(m) at least four divided by this expression evaluated at √2w plus 2π²/(mw²) in the denominator. Take w=m^(−1/4) eventually for the limit, or w=1/5000 and π²<10 for the finite replay.

## AP1827EG · PROVED · Unknown common transmission
Now require uniform risk over p in [.3999,.4001] and the closed disk. Write R* for these minimax risks. Then

    limsup m R*_B(m) ≤ 1317/200 < 40000/6063 ≤ liminf m R*_A(m).

The lower bound follows by granting p=.4. For B choose equal deterministic numbers of blocks per coordinate, dropping at most one. Keep nominal weights h and estimate p by the sample mean of Z=(F₁+F₂+C₁+C₂)/4, the four counts in each block. Clip to [.39,.41]. For each axis divide the empirical mean of hX on that axis by the same-axis empirical mean of 2h s(p̂) evaluated on the recorded flags. The latter is uniformly positive, since all three products h s(t) are continuous and positive throughout the clipping interval by the displayed formulas. No extra pilot blocks are needed.

At the true p let T=2hs, G=E T, D=E[2h s′(p)], J=E[T²], V=E[2h²c] and H=E[2h²L]. The derivative in D holds the flags fixed. For axis j the first-order estimation error times G equals

    same-axis mean of (hX−Tθ_j) − Dθ_j mean_all(Z−p).

The remainder is uniformly O(1/m) in root mean square. Indeed all summands and first two derivatives are bounded on the clipping interval, the denominators are bounded below, and centered averages have fourth moment O(m⁻²) by independence. Taylor products of two errors have the stated bound by Cauchy. Clipping changes the expansion only on a uniformly exponentially rare event by bounded independent observations and the fixed interior margin.

The first residual has conditional mean zero given the flags. Its unconditional variance is V+Hr²−Jθ_j². The partner sum has conditional mean 2p and variance 2pq−2p²d−2Lr²≤2pq. Consequently E Z=p and Var Z≤pq/4. Since X(C₁+C₂)=X, the covariance of the first residual with Z equals (1−2p)Gθ_j/4. The cross term in the summed variance is therefore nonpositive for D>0. Thus the asymptotic scaled risk is uniformly bounded above by

    [4V+(4H−2J+D²pq/4)r²]/G² + o(1).

Twenty rational intervals verify D>0, a negative radial coefficient and 4V/G²<1317/200. The replay absorbs √N₀ into paired products so no irrational rounding is needed. This prices one constant nuisance in a narrow interval. Drift, unknown background and experimental controls remain open.
