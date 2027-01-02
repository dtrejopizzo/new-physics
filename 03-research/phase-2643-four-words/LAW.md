# One setting for continuous packet tomography and signed discrimination
## Record check
[Comparison](bibliography/), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [004](../phase-004-global-modes/checks/certificate.py), [TM2641](../phase-2641-third-mode/LAW.md), [TC2642](../phase-2642-third-certificate/LAW.md). Reopen 2642-6 with four words and arbitrary density matrices. No claim of priority.

## FW2643A · CONDITIONAL · Experiment
Prepare one extra electron above the sharp sea in any density matrix ρ=(I+r·σ)/2 on the two orthonormal positive-band incident packets A₁,A₃ of Paper 02. Each shot has the same unknown ρ. The old labels are ±Y. Keep its aperture, common η=4/5, ideal optimal plane and the additional spectator and phase of TC2642. Keep both output bits after the opposite-angle gate, without measuring the spectator. The signal setting is fixed after calibration. This is ensemble identification of a continuum, not recovery of the state from one draw.

## FW2643B · PROVED · Observable coordinates
Let N=n_x+n_y, J=n_x n_y and Z=n_x−n_y. The four probabilities in order 11,10,01,00 are recovered from their means as J,(N+Z)/2−J,(N−Z)/2−J,1−N+J. Their means are affine in r because the added electron is prepared in a band orthogonal to the sea. In particular, mix pure-state laws, not Gaussian laws calculated by inserting a mixed covariance into Wick determinants. For a pure column (a,b), add the outer product of the restricted profile a b₁+b b₃ to the aperture sea and use the two-mode determinant rule at zero gate angle.

Write the three means as c+M(θ)r. The first two rows are invariant under both controlled rotations. The last row is its zero-angle value times cos(2θ) plus a fixed row times sin(2θ), since in each spectator sector the traceless occupation difference rotates with opposite sign on the transverse component. Thus

    det M(θ) = d₀ cos(2θ) + d₁ sin(2θ).

This does not require the three-mode output to remain quasifree.

## FW2643C · PROVED · Certified transfer from trial to optimum
The control computes M(0) transposed for the free trial by half differences of ±X, ±Y and ±Z incident probes. The enclosed determinant is below −0.0001715 (D). To transfer it, Paper 02's uniqueness radius bounds the graph-column change in operator norm by 2·10⁻¹², and the Gram entry changes by 2·10⁻¹² as in TC2642. In the explicit eigenbasis formula of the 004 counts routine, the unnormalized coefficient columns are

    (1,−conj(w)t/(1+t(1+K))),   (−wu/(1+u(1+H)),1),

where w is the graph Gram off-diagonal. Throughout the padded box |w|<0.1, H,K<0.3, t,u≤1. For either trial-to-optimum displacement the raw discriminant S in TC2642 changes by less than 10⁻¹⁰: subtract its squares, use 2+H+K<3 and S≥2. The graph determinant changes by less than 10⁻¹¹ by its product formula and stays ≥1. The formulas for t,u then give changes below 10⁻¹⁰. The coefficient ratios change by less than 10⁻¹⁰ by subtraction with denominators ≥1. The graph norm is below two and each coefficient column has norm below two. Physical columns therefore change by less than 3·10⁻¹⁰ before normalization and 6·10⁻¹⁰ afterwards since their initial norms are at least one.

The CAR norm bound gives occupation changes ≤ twice the mode change; sums, differences and products therefore change by less than 10⁻⁸, also after attenuation and taking half differences. All response coefficients have absolute value ≤1 by their observable ranges. Telescoping six triple products gives determinant error ≤18·10⁻⁸. Hence |d₀|>0.000171. In particular the old passive receiver already identifies every r from repeated full-word data.

## FW2643D · NUMERICAL · Two explicit candidates
[Replay](checks/), [results](experiments/control.txt). Take tan θ₁=3/50 and tan θ₂=3/20. Let C_i,S_i denote cos and sin of twice these angles. Eliminating d₁ gives

    max_i |det M(θ_i)| ≥ |d₀| (S₂ C₁−S₁ C₂)/(S₂+S₁) > 513/7000000.

Both settings beat the passive binary ceiling in success by more than 0.0025. Indeed TC2642 gives p>0.302, q<0.892, w_cond>0.0976, so the increment is bounded below by 0.151 [0.892(C_i−1)+2·0.0976 S_i]. Thus one fixed design achieves both complete reconstruction and success above 0.6712342. This is an existence bound for two specified alternatives. It does not certify injectivity at the exact peak angle.

## FW2643E · PROVED · Learning the setting and the state
For each candidate use m independent trials per signed axis (12m trials total). Estimate M by half differences and c by averaging a pair. Each observable lies in an interval of length at most two. By the bounded-sample Hoeffding inequality all 36 sample means are within δ with probability at least 1−72 exp(−mδ²/2). Choose the larger absolute fitted determinant. Each determinant error is ≤18δ by the same product bound. With d=513/7000000 and δ≤d/72 the chosen true determinant exceeds d/2 and the fitted one exceeds d/2 as well. This sufficient budget is conservative and may be impractical.

All fitted entries have magnitude ≤1, so the fitted inverse norm is ≤18/d by the product of singular values and the Frobenius bound. On n fresh unknown shots estimate r by fitted inversion and Euclidean projection onto the unit ball. If the signal means are within ε coordinatewise, error is ≤(18/d)(√3 ε+(√3+3)δ) by nonexpansion and ||r||≤1. The extra failure probability is ≤6 exp(−nε²/2). With fixed fractions this gives root-sample consistency in probability. For known calibration the full classical Fisher matrix is Σ_j ∇p_j ∇p_jᵀ/p_j on the interior. It is positive definite by the invertible affine coordinates (no outcome can vanish identically without losing rank). No efficiency advantage over all passive designs follows.

## FW2643F · NO-GO · Coarse data
Grouping the four words into three or fewer categories at a single fixed setting leaves at most two independent affine coordinates. A nonzero null direction through the Bloch center then supplies distinct indistinguishable mixed states even at infinite sample size. This includes the old binary decision. It does not apply to a recorded schedule of different settings. The 2642 testing limit on correctness bits does not establish the power of a test using all four outcomes.
