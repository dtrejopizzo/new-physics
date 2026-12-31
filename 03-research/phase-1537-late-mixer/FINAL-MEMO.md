# CLOSED · One protected mixer and the cost of self-calibration
## Record check
[Screen](bibliography/). DERIVED. Reopen 1536-3 before the private twirl. The four signs, optimization criterion and clipping argument are post-design. Use the [1471 disk](../phase-1471-joint-disk/FINAL-MEMO.md) and [1535 collection](../phase-1535-private-audit/FINAL-MEMO.md). Let every earlier controller tag be public, even a nominal role. Replace the old encoder schedule by a fixed public mixer on one rail pair and a protected late choice on the other. Any nominal label is now independent of that choice. Require no irreversible upstream state damage, no side record of the late choice and the same protected F and collection as before. The controller can retain quantum memory and depend on the past. This relocates a trust requirement. It does not undo an already completed erasure.

## LM1537A · PROVED · Passive realization
Write the complementary input words as occupying both upper or both lower rails of two pairs. In each pair take one output in L and one in R=(b,S). For the L outputs use normalized rows (cos α,sin α) and (cos β,exp(iφ)sin β), completed by orthogonal rows. Put c=cos 2α, s=sin 2α and n=(sin 2β cos φ,sin 2β sin φ,cos 2β), choosing phase orientation for the disk convention. The two overlaps of the LL determinant have moduli a=cos α cos β and d=sin α sin β for angles in [0,π/2]. Its probability is 1/8+(a²+d²)/8+ad(z₁ cos φ+z₂ sin φ)/2 by the disk density. RR interchanges the moduli with the same interference term. Each spectator value has probability 1/2. Hence the conditional small-sector weight is

    w=3/8 + (c n₃ + 2s n₁ z₁ + 2s n₂ z₂)/8.

After F and the hidden channel the conditional collected score mean is
E[X|n,past]=B+H g f·(z₁,z₂,1), f=(2s n₁,2s n₂,c n₃).
Indeed output small weight is L_transfer+g w by [1536 A](../phase-1536-role-leakage/FINAL-MEMO.md), and conversion has slope 8H. B absorbs the constant, H=1/25 and E[X²|n,past]≤C=572/1250.

Take α=π/8. Draw independent fair signs a₁,a₂ after disclosure and use n=(a₁/2,a₂/2,a₁a₂/√2). Thus β is π/8 or 3π/8 and φ is a diagonal azimuth. Then f=(a₁/√2,a₂/√2,a₁a₂/2). Multiply X/H by the vector h=(√2 a₁,√2 a₂,2a₁a₂) to obtain (U₁,U₂,V). The three sign columns are centered and mutually orthogonal, giving conditional means (g z₁,g z₂,g). No external pilots are needed. F randomness is additional.

## LM1537B · PROVED · Exact rank test and failure at fixed mixing angle
Within this parity experiment the rows (1,f) must span four dimensions to identify every interior disk point in the presence of unknown intercept and gain in an open physical range. Full rank recovers the affine coefficients and division works for nonzero gain. For deficient rank perturb the coefficients along a nonzero null vector. Its last three entries cannot all vanish. Choose an interior z so the change of the signal coefficients is not z times the gain change. Sufficiently small perturbations change z while preserving every mean. Physical openness follows by varying both transfer probabilities independently inside (0,1/2) using [1536 C](../phase-1536-role-leakage/FINAL-MEMO.md) fresh work states, identically for both spectators. The map from transfers to intercept and gain is invertible since the small output is L_transfer+g w. With final sector twirling the matching means give identical labelled electronic states for these two worlds. Thus even collective readout cannot rescue this deficient design. Fixed β with only phase switching has a constant last column. Four protected choices suffice and are minimal for this single fixed public first angle and stationary unknown channel. Zero gain still destroys the signal.

## LM1537C · PROVED · Sharp second-moment price
Optimize over designs and linear scores hX/H with E h=0 and E h fᵀ=I. The cost E||h||² is the worst over unit z of E||h_signal−z h₃||² when cross moments vanish, and a lower bound on that worst value otherwise by averaging opposite points. It prices the uniform raw second moment via C/H². It is not an optimum over nonlinear risks.

With one fixed first mixer let p=E(n₁²+n₂²). Cauchy–Schwarz applied to E[h_signal·f_signal]=2 and E[h₃ f₃]=1 gives cost at least

    1/(s²p)+1/(c²(1−p)) ≥ (1/|s|+1/|c|)² ≥ 8.

The middle inequality is weighted Cauchy and the last follows from s²+c²=1 and |sc|≤1/2. Zero denominators preclude full rank. A attains eight with zero cross moments.

With both mixers adjustable use ||f_signal||/2+|f₃|≤1 by Cauchy on the absolute sines and cosines. Then E[h_signal·f_signal/2+h₃ f₃]=2 forces E||h||²≥4 by Cauchy. Equality follows from the [1535](../phase-1535-private-audit/FINAL-MEMO.md) design with both mixers protected. Balanced choices have f_signal=±2e_j and f₃=0, pilots have f_signal=0 and f₃=±1. Choose h equal to twice the corresponding signed unit vector. Thus removing one variable mixer doubles the optimal score cost in this class.

## LM1537D · PROVED · Continuous risk with arbitrary history
Use sample means U,V and average predictable slope G. Suppose G≥g₀>0 almost surely. Project U/max(V,g₀) to the disk. Before projection the numerator of its error is U−max(V,g₀)z. If clipping occurs this is a convex combination of U−Vz and U−Gz. Its squared norm is always bounded by the sum of their squared norms. Martingale orthogonality and the sign moments give expected bounds 8C/(NH²) and 4C/(NH²) respectively. Therefore

    R ≤ 3432/(N g₀²).

For N=100000 and the [1535 RMS hopping cap](../phase-1535-private-audit/FINAL-MEMO.md) giving g₀=.98 this is below .036. This includes all calibration shots. For any known fixed positive floor the bound tends to zero despite arbitrary upstream tag disclosure. It does not certify such a floor from data.

## LM1537E · NUMERICAL · Checks
[Exact arithmetic](experiments/local.txt) verifies the sign moments, substitutions in scaled coordinates and risk fraction. No hardware switching or continuum propagation is simulated.

## Decision
The ideal late switch restores consistency. Next price the two polar rotations and phase changes under finite time and bandwidth, including possible tag leakage during the switch. Priority, hardware and all gates OPEN.
