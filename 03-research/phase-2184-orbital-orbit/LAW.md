# A lost azimuth and an invertible continuous orbital record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [full finite risk](../phase-2183-click-extrapolation/LAW.md), [angle calibration](../phase-2182-joint-audit/LAW.md), [conditional multipliers](../phase-2179-singlet-feedback/LAW.md), [uncorrected four cells](../phase-2174-coincidence-inverse/LAW.md), [source](../phase-2167-exchange-standard/LAW.md), [band embedding](../phase-2101-state-budget/LAW.md). All calculations internal. Constants and prior radius exploratory. No priority claim.

## OO2184A · CONDITIONAL · Two calibrations and a continuum
Use CE2183A with N=88000 independent incident pairs. Compare squared Euclidean error for their common marginal Bloch vector s throughout |s|≤R=.15, scaled by 2N. Use the physical full record of CE2183 (including the initial block) and its deletion retaining classical allocation, flags and survival but only complete double-click signal outcomes. For a stronger restricted experiment give the entire quantum state of every complete double-click pair before terminal readout. No other signal-dependent messages, pre-collision encoding or access to hidden occupations. The exogenous labels are independent of the marginal. Distinguish an unknown common orbital rotation π+δ with |δ|≤a=.2 from a reader given all channel parameters. Independent spectator occupations have p in [.47,.53], fixed efficiencies η_i in [.95,1], no false clicks, signal survival q=.9702 per site and independent fair assignment.

Use the isotropic subfamily with fixed known h in [.686,.70],

    ρ_s=[I+s·(σ⊗I+I⊗σ)−h Σ_j σ_j⊗σ_j]/4.

Its singlet weight is (1+3h)/4. Positivity follows from the spectrum below. The two channel registers are embedded by ES2167B into orthogonal chiral channels using the compact-band amplitudes of SB2101B, √2 sin(j(x+π)/2) on [−π,π] with j=1,3, measure dx/(2π) and carrier above π. The known synthesis isometry identifies the marginal density kernel with Σ ρ_ij f_i(x) conjugate(f_j(y)), where here ρ_ij are entries of (I+s·σ)/2. Thus reconstructing s recovers every coherence in this continuously parametrized packet plane. Squared trace norm of marginal error equals squared Bloch error. The bounded-aperture scalar loader, charge sorting, phase control and prepared pair stream are hypotheses. No arbitrary-band completeness is used.

## OO2184B · PROVED · The deletion fibre
Write v=s_x+i s_y. Given a double click, both occupations are certain. The clicked corrections leave a common rotation δ. The isotropic tensor is unchanged, so all quantum data in the restricted experiment depend on s,δ only through

    w=exp(iδ)v,    s_z.

Conversely the conditional cube mean has these components by ES2167E, so for fixed channel rates and h these are exact population coordinates of the restricted record. Equality of them is necessary and sufficient for equal laws. In particular for any fixed transverse radius r>0, height z with r²+z²≤R² and fixed w of modulus r, the entire arc v=exp(−iδ)w is indistinguishable for every sample size, even collectively.

The endpoints are separated by 2r sin a. Averaging their squared errors around their midpoint gives a minimax floor r² sin²a. In the experiment revealing the exact coordinates w,z this is sharp: return (cos(a)w,z), with worst error at the endpoints. This equality concerns the population experiment, not a claim of finite-sample attainment. At r=R and real w the two endpoints also have identical bare time and frequency densities: both frequency amplitudes and their carrier-removed time transforms are real, so conjugating the off-diagonal density entry leaves both intensities invariant. This last equality concerns the endpoints only.

## OO2184C · PROVED · Reflection from a single-click mean
The following inverse works even for arbitrary physical correlation tensors with equal marginals. Use only the cube data in the main block. Condition on a single click with silent detector i. A vacancy there has probability g_i=(1−p)/(1−pη_i). The clicked register has transverse mean w. The other register contributes v on vacancy and −w after a missed occupation. By the antipodal first moment of ES2167E the conditional transverse mean is g_i(v+w)/2. The exchange thinning is independent within this cell. Pooling the two single-click cells with their actual weights therefore gives

    u=g cos(δ/2) exp(iδ/2)v,    g≥.47/(1−.53×.95).

Only the positivity of this unknown scalar and a lower bound matter. Consequently |u|≥.94|v|, and for u≠0

    v=(u/conjugate(u)) conjugate(w).

This is reflection across the unoriented line through u. For u=0 the unique compatible transverse vector is zero. Take s_z directly from the double-click mean. The full law thus identifies s even when nuisance parameters are unknown. No division by a fitted singlet rate or separate estimate of δ is necessary. The earlier CI2174 inverse instead used the uncorrected zero-click and double-click means and fitted vacancy probabilities.

For a noisy input define D(u)=u/conjugate(u) when nonzero and D(0)=1. For nonzero u, |D(u')−D(u)|≤2|u'−u|/|u| by expanding the numerator after adding and subtracting u' conjugate(u'), or directly by the area of the two complex vectors. The zero case satisfies the same bound. Thus the transverse error using sample means is bounded by

    |w'−w|+(2/.94)|u'−u|.

At v=0 the error is just |w'|. Project the three-vector to the ball. This uniform stability at the origin concerns the vector, not its polar angle.

## OO2184D · PROVED · A record simulation distance tending to one
For any growing main block of n independent pairs, double and pooled single cube probabilities exceed .18 and .36 respectively (see replay). Conditional readings W equal twice a unit vertex or zero. Their sample-mean squared vector error at positive count K is at most 4/K. Output zero on either empty cell. Using C and the shifted reciprocal bound of SA2180C gives unscaled risk at most

    8 f(n,.18)+(32/.94²) f(n,.36)+R²(.82ⁿ+.64ⁿ),
    f(n,b)=(1+3/(nb))/(nb).

This supplies uniform consistency without the finite-risk tuning. It also gives the order 1/n for minimax squared error: for a lower bound restrict to a small interior prior of fixed radius, even give the original unrotated inputs and fixed channel parameters, and use F–G below with retention probability one.

Consider a randomized simulator of the full classical record from the restricted experiment, including any preliminary collective measurement. On the arc of B with r=R its output has a single law independent of δ. Let ε be its worst total variation error and M the actual full estimator's uniform unscaled risk. For each δ score estimates by (1−|ŝ−s|²/b²)_+ with 0<b≤R/10. Actual expected score is ≥1−M/b². Under the common simulated law average over uniform δ in [−a,a]. Any fixed estimate lies within distance t≤b of an arc subset of angular length at most 2 arcsin(t/R), since the extreme points have chord at most 2t and 2a<π. Integrating the score's level sets and using arcsin x≤1.01x for x≤.1 yields

    ε ≥ 1−M/b²−2×1.01 b/(3Ra).

This applies also to estimation procedures using extra private randomness. Taking b proportional to n^(−1/3) eventually gives ε≥1−O(n^(−1/3)). The reverse deletion from the full classical record to its classical restriction is exact. The asymptotic maximal loss is driven by an unknown rotation co-varying with the marginal, not a known-channel conclusion.

## OO2184E · PROVED · Spin-one information at known calibration
Now grant the restricted reader h, p, both efficiencies and δ. Conditional rotations can be inverted. A complete retained input occurs with probability τ=q²p²η₁η₂. Rotate coordinates locally so s=(0,0,r) for calculation. The singlet sector is constant. In the ordered triplet basis (00,(01+10)/√2,11) the state has eigenvalues

    λ₊=d+r/2,   λ₀=d,   λ₋=d−r/2,    d=(1−h)/4.

The three derivatives are J_j/2, where J_z=diag(1,0,−1) and J_x+iJ_y has √2 on the upper adjacent entries. All derivatives vanish on the singlet. These are bounded finite matrices on the entire register space. Work at r<2d. The symmetric logarithmic derivative (SLD) for tangent D has entries 2D_ij/(λ_i+λ_j), solving D=(ρL+Lρ)/2. Thus the real SLD information matrix is diagonal in these coordinates by disjoint supports and real versus imaginary entries, with

    F_rad=(1/4)(1/λ₊+1/λ₋)= [2/(1−h)]/[1−(2r/(1−h))²],
    F_tan=(1/2)[1/(λ₊+d)+1/(d+λ₋)]=[2/(1−h)]/[1−(r/(1−h))²]

on the axis and each perpendicular direction. At zero take any frame. No SLD assertion at a rank-changing endpoint is used.

## OO2184F · PROVED · Exact local Holevo functional
For identity weight define the local functional as the infimum of tr Re Z+‖Im Z‖₁, Z_ij=tr ρ X_i X_j, over centered Hermitian X_i with tr(∂_jρ)X_i=δ_ij. Here the real skew matrix uses the sum of singular values. Its trace norm is at least 2|Im Z_xy| by compression (or the explicit singular values of a three-dimensional skew matrix). Put W=X_x+iX_y. The transverse contribution with the signed term +2 Im Z_xy is tr ρ WW†. Local unbiasedness requires tr[(J_x−iJ_y)W/2]=2, hence W_12+W_23=2√2. Weighted Cauchy–Schwarz on those entries costs at least 8λ₊d/(λ₊+d). Radial cost is at least 1/F_rad by SLD Cauchy–Schwarz.

For equality take W zero except for these two real positive upper entries proportional to 1/λ₊ and 1/d with the required sum. Use its Hermitian real and imaginary parts and X_z=L_z/F_rad. The four transverse derivative constraints follow from the sum and the absence of lower entries. All radial cross terms vanish. Also Im Z_xy=[(λ₊−d)|W_12|²+(d−λ₋)|W_23|²]/4≥0, so the signed term exhausts the trace norm. Thus

    C_H=1/F_rad + 8λ₊d/(λ₊+d).

For the independent erased experiment the value is C_H/(Nτ). Indeed with the inner product tr ρ UV† the transverse constraint functional has representer K given by K†ρ=(J_x−iJ_y)/2, squared norm (1/λ₊+1/d)/2 and zero mean. In a flagged trial extend it by zero on erasures, scaling its squared norm by τ. Across N independent trials the representer is the sum of the local copies by the product derivative, with cross terms zero. The radial SLD adds the same way. These give the two lower bounds divided by Nτ. The matching X_i are sums of the one-input solutions extended by zero and divided by Nτ, giving the same Gram scaling. Classical ancillary flags independent of s can be kept as extra blocks. This evaluates the variational functional, without asserting an attainable finite-sample POVM or using local unbiasedness for the minimax result.

## OO2184G · PROVED · Finite collective converse for biased estimates
For a POVM effect E the tangent probability derivative is Re tr ρ E L. Hilbert–Schmidt Cauchy–Schwarz gives its square at most (tr ρ E)(tr ρ L E L). Summing gives the SLD upper bound on classical information. For general outcomes take the effect density relative to the trace measure in finite dimension. Product SLDs add with zero cross terms, including the independent flags, so the trace ceiling is Nτ(F_rad+2F_tan) even for a collective POVM.

Use density proportional to (1−|s|²/r₀²)² on radius r₀=.06. The prior score has total second moment 42/r₀² by radial integration (the normalized radius t has density 105 t²(1−t²)²/8). Put x=(2r₀/(1−h))² and f(x)=1+x/3+5x²/[33(1−x)]. The normalized radius has second and fourth moments 1/3 and 5/33. Expanding 1/(1−xt²) through its linear term and bounding the remainder gives integrated trace at most

    J=2[f(x)+2f(x/4)]/(1−h).

The joint prior-data score has squared norm expectation ≤NτJ+42/r₀². Its expected dot product with estimation error is three by integration by parts with zero boundary term. Projection first bounds the estimator, and the state on the prior support is uniformly full rank for each fixed N on all positive-probability blocks. Cauchy–Schwarz gives scaled worst risk at least 18/[τJ+42/(Nr₀²)]. This argument imposes no unbiasedness condition.

## OO2184H · NUMERICAL · Separation and scope
[Replay](checks/control.py), [results](experiments/control.txt), [inherited full certificate](../phase-2183-click-extrapolation/experiments/control.txt). Integers are millionths except for the h column in thousandths. At R=.15 the unknown-angle orbit forces scaled risk ≥156.295040 using sin a≥a−a³/6. The CE2183 estimator has scaled risk ≤3.222339 throughout the class. D with b=.012 gives simulation error ≥.603522, and ≥.608251 at h=.70. The calibration is unknown in those comparisons.

Even with calibration revealed to the restricted reader, the collective floor is at least 3.231145 uniformly for all the stated rates and fixed isotropic h in [.686,.70]. Indeed G's denominator increases with h and τ, so use h=.70 and p=.53 with perfect spectator clicks. The full procedure with unknown calibration still beats this bound. At p=.47 and both efficiencies .95, the floor is at least 4.508775. This compares estimation of the same continuous vector in both experiments.

An independent check giving calibration to both sides uses the main block alone. From SC2179D–F divide the transverse cube mean by its known complex multiplier m_signal, retain the axial mean and project. Set zero on no data. Its squared gain is at least .99×.94², coordinate second moments are at most V=1−.686+(14/15)(.06+.0064), and data probability is at least .90q². Thus scaled risk is bounded by 2N V(1+2/(.99×.94²)) f(n,.90q²) plus 10⁻⁹ for emptiness, with n=N−1800 and f as in D. This gives ≤2.978013. No source audit is required of the restricted reader.

The loss concerns indexed subrecords of this apparatus. A different gate before the collision, an external phase reference or a different family of wave packets changes the experiment. Next test which parts of the reflection inverse and of the deletion obstruction survive unequal site rotations and finite control errors. Hardware, broader identifiability and independent priority remain open.
