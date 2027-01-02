# Limited mode access and rough pairing
## Record check
[Design](DESIGN.md), [search](bibliography/). Reopen [PA2420F](../phase-2420-pair-alignment/LAW.md). [CP2419B](../phase-2419-capped-pairing/LAW.md) held the entire neutral block fixed. Here all accessible changes of that block count against the lower bound.

## RF2421A · CONDITIONAL · Access
Keep PA2420A's shell order and phase quotient loss. Fix k≥2 independent of N. Allow k passive orthonormal output modes per signal trial, including empty inputs, schedules fixed conditional on independent pilots and external randomness. No signal feedback or mixing across trials. The signal lower bound even permits arbitrary effects on these k modes. For calibration retain RD2417A's independent matched pilot pairs. The visibility floor 0<b≤1/2 is fixed in the rate assertion.

## RF2421B · PROVED · Changing the neutral state
On vacuum and the d pairs joining orbital zero to modes 1,…,d take vacuum mass 1/2, vacuum-pair coherence tw and pair density
    B=(1/2−λ)I/d + λ ww*,   λ=2t²,   t²=(2d)^(−2s)/16,
where w has independent fair signs scaled by 1/√d. This is positive because the vacuum Schur complement is (1/2−λ)I/d. Trace is one and the pairing column tw satisfies the tail budget since it ends before slot 2d. All other modes are empty. Use a uniform common pair phase and relative sign of mean b independently per trial as in RD2417D. The neutral perturbation is visible, even if b vanishes.

## RF2421C · PROVED · Compression
On each rail retain orbital zero and the span of the k output vectors projected to its d partner coordinates. Enlarge each span to dimension k for d≥2k. The remaining components of the outputs outside the populated input modes use only independent vacuum. Hence the joint reduced state plus vacuum determines all statistics. Reduction of the conditional product factors by rails since each state is even. This follows first on products of local monomials, which span the finite mode algebra.

For a span projection P write u=Pw and a=‖u‖². Dropping unobserved partners sends their population to the singly occupied distinguished orbital. Thus the neutral reduction S has blocks vacuum 1/2, pair PBP on the span, and single mass 1/2−tr(PBP). The coherence is tu up to its phase. The zero-signal baseline Q has blocks 1/2, I/(2d), (d−k)/(2d). These formulas follow by tracing in an occupation basis adapted to P. By the sign fourth moment bound in AR2418D and Cauchy, E a²≤3k²/d² for arbitrary complex P.

## RF2421D · PROVED · Divergence including all neutral data
S commutes with Q. Its chi-square X=tr[(S−Q)² Q⁻¹] on this support obeys
    X = λ²(2d ‖uu*−I/d‖²_F + 2d/(d−k) (a−k/d)²)
      ≤ 12d λ² (a²+k²/d²).
Here use squared triangle, k≥1 and d≥2k. In particular E X≤48 λ² k²/d and X≤24d λ². For the two rails the neutral product chi-square is X₁+X₂+X₁X₂. To avoid a loose worst-case product, E X₁X₂≤1152 λ⁴ k² by the preceding estimates, but a sharper bound is needed. For each unit vector the eighth sign moment is ≤105/d⁴ by covering every even index tuple by a pairing of eight slots and summing absolute products for each pairing. Consequently E a⁴≤105 k⁴/d⁴ by convexity. Thus E X²≤30528 λ⁴ k⁴/d² and Cauchy gives the same bound for the product.

After common averaging the only additional block connects pair-vacuum to vacuum-pair with matrix bt²u₁u₂*. Both baseline sectors have weight 1/(4d), so the joint state commutes with Q₁⊗Q₂. This off-diagonal correction is orthogonal to the neutral difference in weighted squared norm. Its chi-square contribution is 8d b²t⁴a₁a₂, in expectation ≤24 b²t⁴ k²/d. Simultaneous diagonalization for each alternative and its baseline reduces every POVM to a stochastic map of eigenvalue laws. Cauchy bounds output chi-square by input chi-square and log x≤x−1 bounds KL. Thus sign-averaged KL per trial is ≤C_k t⁴/d with C_k=400000(k+1)^4, using λ=2t² and t²≤1/16. No assumption of independence between the two projections of w was made.

## RF2421E · PROVED · Lower bound
Condition on schedule and pilots, which are independent of w. Summing over trials and subtracting the mixture divergence gives I≤C_k Nt⁴/d. Choose
    d=ceil(32(k+1+√C_k) max(1,N^(1/(4s+2)))).
Then d≥2k, d≥32 and I/d≤1/1024. The nearest-orbit sign test in AR2418E implies risk at least t²/32, of order N^(−s/(2s+1)) for positive N. This covers every s>0. The baseline may depend on the schedule but never on w. For zero signal budget the same test gives a constant bound.

## RF2421F · PROVED · Fixed-floor rate
The two-counter PA2420F upper bound remains available by ignoring extra outputs. Combining E and the RD2417E indistinguishable-signal calibration alternatives gives, for fixed k,b and all s>0, minimax squared risk of order
    min(1, N^(−s/(2s+1)) + 1/M).
Constants depend on k,b,s. Thus the apparent half-regularity threshold is absent at fixed floor. In particular under this access law a bounded particle budget improves the worst-case exponent compared with AR2418F for k=2. This compares parameter classes, not two detectors on a given source.

For variable b and s<1/2 the proved signal lower terms are the maximum of N^(−s/(2s+1)) and (Nb²)^(−1/4) from CP2419D, clipped at one. The upper term remains (Nb²)^(−s/(2s+1)). The neutral perturbation prevents simply inserting b² in E. Adaptive settings, increasing k and energy restrictions remain open.

## RF2421G · NUMERICAL · Controls
[Exact controls](checks/control.py) test sign moments and compressed divergence on noncoordinate projections. They are finite checks only.
