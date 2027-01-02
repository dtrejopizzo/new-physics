# Population-weighted neutral references
## Record check
[Design](DESIGN.md), [search](bibliography/). Extend [NP2469C](../phase-2469-neutral-pairs/LAW.md) to unrelated directions by sampling [BT2468B](../phase-2468-band-training/LAW.md) rows. This targets the weak scale in [CF2472F](../phase-2472-complement-fit/LAW.md).

## RF2473A · CONDITIONAL · Experiment
Keep BT2468A's three batches, continuum shell, known visibility and unit efficiency. Replace its clique envelope by rank(T)=d≤q for fixed known q and nonzero eigenvalues in [λ/H,λ], H fixed, λ=‖T‖ unknown. The orientation is arbitrary at each resolution. Write V=ran T. By xx*≤T, x belongs to V and ‖x‖²≤λ. The zero case needs no clique estimate. We claim squared orbit risk O(ε), constants depending on q,H and the earlier design constants.

## RF2473B · PROVED · Neutral rows
Condition on successful first-batch BT2468B bands of ranks k_i and ceilings b_i. In repetition j draw one independent complex Haar center per band. Let J_i map a partner to its wedge with that center, using partners in the same and lower bands orthogonal to the center. Put A_i=J_i* T J_i. Its trace is at most b_i. In batch two spend floor(cN/(j² m b_i)) trials per band per repetition, summable by BT2468B. Use j≤J=ceil(log²(2D)) and skip empty rows.

For independent unit sign partners u,v in dimension n, use a uniform cube root z and measure the pair with partner (u+zv)/‖u+zv‖. Multiply its indicator by n² conjugate(z) ‖u+zv‖² u v*, taking zero on cancellation. Character selection and isotropy give mean A_i. For a unit test vector f the quadratic second moment is at most
    4 n⁴ E |f*u|² |f*v|² (u*A_i u+v*A_i v) ≤ 24 n b_i
by RR2465C's fourth moments. Fit positive rank ≤q matrices by minimizing maximum real quadratic discrepancy on the BT2468D median net with 32m blocks. Thus ‖Â_i−A_i‖≤C j ε b_i except with probability exponentially small in m uniformly over centers, since n≤m and m³/N≤C ε². There are enough blocks even at J. The rank constraint is feasible and bounds trace error by 2q times operator error.

## RF2473C · PROVED · Directional coverage
For any unit v in V put Y=Σ k_i ‖J_i* v‖². Averaging contractions counts each cross-band edge once and each internal edge twice, hence 1≤EY≤2. For a positive quadratic form B on a Haar center of dimension k, its second moment is ((tr B)²+tr B²)/(k(k+1)) by the uniform complex sphere moments (squared coordinates are independent exponentials normalized by their sum, giving diagonal and mixed moments 2 and 1 over k(k+1) by simplex integration). Therefore EY²≤8 by the triangle inequality in L². Cauchy applied on Y≥1/2 gives probability ≥1/32. Also EΣ k_i tr A_i≤2qλ by eigenvector expansion. With probability at least 1/64 both Y≥1/2 and Σ k_i tr A_i≤128qλ hold by Markov.

For each fitted eigenpair (l,h') use wedge h=J_i h' and weight k_i l. Draw one wedge proportionally to weights, skipping zero total. Define B_i=J_i* P_V J_i and let P_i project onto the fitted positive range. Since A_i≥(λ/H) B_i, the compression of B_i off P_i has norm ≤CH j ε b_i/λ. Thus
    Σ k_i ‖P_i J_i* v‖² ≥ Y−11CH j ε/λ.
Here J_i*vv*J_i≤B_i. In particular the left side is ≥1/4 on the event above if λ≥C₀ j ε for sufficiently large C₀. The fitted total weight is ≤C₁ λ there.

## RF2473D · PROVED · Sampling with noise normalization
For each candidate write t=h*Th and define w=T h/√(λ(t+b_i/m)). Then ‖w‖≤1. To cover a prescribed unit u in V use C with v=Tu/‖Tu‖. Discard in the analysis eigenvalues l<c₀ λ b_i. Their total contribution to Σ k_i |h*v|² is ≤11qH(c₀+C j ε/λ) since |h*v|²≤Ht/λ and |t−l|≤C j ε b_i. Choose small c₀ then large C₀ so at least 1/8 remains.
For retained terms t+b_i/m≤C₂ l(1+1/(mλ)). This would lose coverage at λ below 1/m. Accordingly use instead
    w'=Th/√(λ(t+λ b_i)).
It has norm ≤1 and t+λ b_i≤C₃ l on retained terms. Conditional on the good event the weighted average of |u*w'|² is at least
    ‖Tu‖² Σ_retained k_i |h*v|² /(C₁ C₃ λ²) ≥ 1/(8C₁ C₃ H²).
Thus even unconditionally over one repetition given the first fit, |u*w'|≥c with probability ≥c for some fixed c>0, including row failures as misses. Normalization is analytical only.

## RF2473E · PROVED · Lifting and validation
Group consecutive repetitions into blocks of q. Whenever λ≥C₀ j ε through a block, its first d normalized vectors span V with smallest singular value ≥c' with probability ≥p>0. Indeed at each draw choose any unit direction in V perpendicular to earlier vectors. With conditional probability ≥c its overlap exceeds c, so the Gram volume is ≥c^d and the other singular values are ≤√d. This argument only conditions on earlier repetitions, never on later estimates.

In batch three spend floor(c₄N/j²) independent trials on NP2469C's neutral column for each draw. Conditional on training the squared noise divided by t+λ b_i is bounded by
    C j² D²/N (1+1/(mλ)) ≤ C' j² ε
for λ≥C₀ j ε by D²/N≤C min(ε,m ε²). In a successful block x/√λ has bounded coefficients in the w' basis. Using the same coefficients on measured columns divided by √(t+λ b_i) therefore costs O(j² ε) squared projection loss for block ending at j. The estimator only keeps their span, so no hidden normalization is required. Charge the first successful block, summing against geometric survival. If none succeeds through floor(min(J,λ/(C₀ ε))/q) blocks, charge λ times the survival probability. This is O(ε) since z exp(−cz) is bounded and exp(−cJ)=o(ε). First-fit failure costs exponentially little after clipping.

Use independent preassigned PA2420C records concurrently in batch three to fit a single line within the O(J)-dimensional span. Polarization gives expected Frobenius error O(J√(D/N))=O(ε). Rayleigh comparison adds this order to missed mass. Validate with the concurrent RL2464 star estimates on a fresh fraction as in RR2465E. This gives A's rate. The star converse matches fully sequential designs only for s≤1/4. This continuum result restricts neutral rank and does not settle unrestricted backgrounds.

## RF2473F · NO-GO · Uniform coverage fails for unbalanced sampling
Even with exact row fits, take a single band containing all modes and T diagonal on disjoint determinants e=12 and f=34 with populations 1/(4m), 1/(4m²). Use remaining vacuum and x along f with squared norm 1/(16m²). The minor and early tail hold eventually and the marginal is below the low-band threshold. The two contracted partner vectors have disjoint supports. Selection probability for f is E[B/(mA+B)] where A,B are independent sums of two unit exponentials from the Haar center. It is ≤2/m by E(1/A)=1 and EB=2. Only f contributes to that direction. Thus a uniform directional success constant for this sampling rule cannot follow from rank alone. This example does not rule out benchmark risk.

## RF2473G · NUMERICAL · Controls
[Exact checks](checks/control.py) test character filtering, budget powers and the geometric charge. Priority remains open.
