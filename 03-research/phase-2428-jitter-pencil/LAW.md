# Nonzero gate leakage need not cost the alignment rate
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [JP2427B–E](../phase-2427-jitter-price/LAW.md) by varying passive loading and the scored occupation cell. The gate leakage definition there is unchanged.

## JX2428A · CONDITIONAL · Resources
Keep FM2424A and the shell class of AP2423, with clean passive alternatives. For the final cross measurement permit an arbitrary calibrated passive U(4) loading **across** the four selected modes, after an exact phase shift on the two selected modes of rail two. Then use one JP2427D pulse (r=1/2, positive hopping, θ=π(1+δ)), and resolve the four occupations. Use only the indicator of exact left double occupancy, zero on all other records. Assume independent scale errors supported on at most two known values in [−1/20,1/20], independent of source and settings. Their probabilities may be unknown but must match separate pilot uses. No realized error flag. Preassignment concerns the measurement settings, not score computations.

## JX2428B · PROVED · A common loading
Let ψ_j be the pulled-back left determinant in the four-mode two-particle space at the possible errors j=1,2, duplicating a singleton. For a unit orbital h, contraction ι_h ψ is the vector of coefficients with first orbital h, orthogonal to h. There exists h such that both contractions are collinear. Indeed a homogeneous quadratic (αψ₁+βψ₂)∧(αψ₁+βψ₂) in a one-dimensional top exterior power has a projective zero over the complex numbers, including the identically zero case. At that zero the skew coefficient matrix has zero determinant since its determinant is the square of the coefficient of the wedge square divided by two before squaring (direct four-index expansion). Choose h whose conjugate lies in its kernel. Then α ι_h ψ₁+β ι_h ψ₂=0.

Choose a unit partner p along that common contraction line, and complete by q,r'. Thus for each j the coefficients on h∧q and h∧r' vanish. Load the distinguished orbital into h, the random sign partner into p, and the two random clique orbitals into q,r'. This basis depends only on the known support of the pulse errors. The next bound excludes zero contractions. No selection based on the unknown electronic state occurs.

## JX2428C · PROVED · Transfer does not vanish
At δ=0, ψ₀ is an equal-modulus superposition of the two site pairs by RV2407B. Its contraction with every unit h has norm 1/√2 since its skew matrix is a scaled unitary. For any j,
    ‖ψ_j−ψ₀‖ ≤ (3π/2)|δ_j| ≤ 3π/40
by integrating the exponential, using the two-sector generator eigenvalues π(1/2±1), π and zero. Consequently the contractions cannot vanish. To bound the cross coefficient in the chosen basis, use the sharper comparison after removing a global phase: subtract π/2 times identity from the generator on this sector, leaving norm π. Each ψ_j is then within ε=π/20 of ψ₀ up to phase. The ideal contraction along the two forbidden entries therefore has norm ≤ε. In the ideal state the squared coefficient of h∧p is ≥1/2−ε². The squared coefficient of q∧r' equals it, since the summed ideal occupations of h,p are one and the total particle number is two. Thus the ideal projector cross modulus is ≥1/2−ε². The operator distance between unit rank-one projectors is √(1−|overlap|²) by restriction to their span, at most the phase-adjusted vector distance. Hence for the averaged cell effect E,
    |κ|=|⟨h∧p,E(q∧r')⟩| ≥ 1/2−ε²−ε > 0.31.
Even error probabilities chosen adversarially within the fixed support cannot cancel it.

## JX2428D · PROVED · Filter and noise
Apply exp(iφ N₂) before loading for uniform fifth roots exp(iφ), where N₂ counts the two chosen clique orbitals. Multiply the cell indicator by exp(−2iφ). Only the matrix element κ of E from clique pair to first pair survives, giving κ times the expectation of T in FM2424C. This also holds in the presence of unmeasured spectators by restriction to the selected CAR algebra. The squared absolute score is the indicator. Phase averaging leaves same-rail pair events plus the split block, whose support by B is contained in span(p∧q,p∧r'). The latter probability is bounded by occupation of the random partner p before loading, expressed in input coordinates. This bound survives arbitrary split coherences since the effect is a contraction supported on that span.

Use the independent random wedges and unit test lines of FM2424D. For the raw DL-weighted matrix score, the two same-rail terms cost at most 3L+36D in projected second moment. The extra partner term costs at most
    D²L² · (6/D²) · (1/L) = 6L
by CP2419E and isotropy. Therefore the projected moment is O(D) despite physical leakage. The removed channels are specifically those containing the distinguished orbital and a clique electron.

## JX2428E · PROVED · Calibration and rate
Use half the M pilot pairs for the usual clipped visibility estimate and half for this fixed loaded cell with the RD2417 trusted pair on each rail. Four times the mean filtered indicator estimates κγ with complex squared error ≤16/floor(M/2), where γ≥b is visibility. Rotate the raw projected cross estimate by the negative argument of this pilot estimate (arbitrary at zero). The expected squared chord error of this correction is O(1/(Mb²)) by the unit-direction inequality in CR2426D and C. Thus use CR2426D's modulus and phase fit: before pilot rotation the cross argument estimates the desired phase plus arg κ, with squared chord loss weighted by the smaller squared projected modulus at most O(√(D/N)/b) by D and |κ|>0.31. Pilot rotation adds O(1/(Mb²)) since the squared modulus is ≤1. At zero amplitude that phase is immaterial. All other settings are unchanged. For small budgets use zero.

The joint order min(1,U) in FM2424E is attained and its unrestricted retained-effect lower bound still applies. For equiprobable errors ±1/20 the gate's JP2427 leakage is (3/4)sin²(π/20)≥3/400, independent of sample size. Thus a vanishing gate leakage requirement would be false for this class. The rate comparison prices neither implementation of the loading nor learning the support locations.

## JX2428F · NO-GO · Three-point obstruction for this cell
Include 0 and ±d, 0<d≤1/20, each with positive probability. In the symmetric pair, symmetric separated and antisymmetric pair coordinates the pulled-back determinant is proportional to
    (cos θ+i sin θ/2, i√3 sin θ/2, exp(iθ/2)).
These vectors span all three directions: the sum at ±d has zero middle coordinate and first-to-last ratio differing from the central one since cos(πd)≠cos(πd/2). The difference has nonzero middle coordinate. Thus the span contains both site determinants and the symmetric separated vector. If contractions of the two site determinants with h are collinear, h must lie entirely on one site because their images are on orthogonal sites. Contraction of the symmetric separated vector then gives a nonzero vector on the opposite site. No common line exists. The same obstruction holds for interval support containing these three points by continuity. This excludes exact rejection by this single loaded cell, not other measurements or approximate rate recovery.

## JX2428G · NUMERICAL · Controls
[Exact checks](checks/control.py) test the skew determinant identity, projector margin, and phase filter. No physical data or priority certification.
