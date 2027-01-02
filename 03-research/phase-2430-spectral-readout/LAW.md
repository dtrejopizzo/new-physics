# A passive output rotation removes the single-pulse jitter penalty
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [JL2429E](../phase-2429-jitter-law/LAW.md) by allowing a passive change of output basis. Reuse [JX2428D](../phase-2428-jitter-pencil/LAW.md) for the transfer filter. No change to the interaction or input family.

## SR2430A · CONDITIONAL · Resource comparison
Keep JL2429's four retained modes, separate matched visibility pilots, two copies with at most two particles each, shell ordering, 0<s<1/2, preassigned passive settings and optional single repulsive revival. Add an exact passive rotation before direct occupation readout. The iid scale jitter δ is independent of the state and settings, supported on [−1/20,1/20], with unknown law. It multiplies both hopping and repulsion. Loading and phase controls remain ideal. Only the cross-estimation batch needs the interaction.

## SR2430B · PROVED · Two energies in one occupation cell
In RV2407B flavor order identify a two-site coefficient matrix M with Σ M_ij e_i↑∧e_j↓. Write I,X,Z for the real identity, swap and diagonal sign matrices on site indices. The dimensionless generator at angle θ=π(1+δ) on I/√2,X/√2 is θ times [[1,√3/2],[√3/2,0]]. Thus E=(√3 I+X)/(2√2) has eigenvalue 3θ/2 and F=Z/√2 eigenvalue θ. These have unit Frobenius norm and are orthogonal. Put
    D± = √(2/3) E ± F/√3 = I/2 + X/√12 ± Z/√6.
Each has trace one and determinant zero, hence is a real orbital projector d± d±ᵀ, with d+=(a,b), d−=(b,a), a,b positive, a²=1/2+1/√6, b²=1/2−1/√6. In this coefficient representation each projector is a normalized two-electron determinant. Their orbital overlap is 2ab=1/√3.

Apply the same real site rotation to both flavors so that the exact event of one particle of each flavor in d+ and no others measures D+. Score all other outcomes zero. Up to a global phase the pulled-back vector is
    ψ = ((z+1)D+ + (z−1)D−)/2,   z=exp(iθ/2).
Only two energies enter even for a continuous jitter distribution. This does not require resolving the energy.

## SR2430C · PROVED · Fixed rejection and nonvanishing phase
Let J(x,y)=(−y,x). Map the distinguished star mode, random partner, first and second clique orbitals into h=(Jd+)↑, p=d−↓, q=d+↑, r=(Jd−)↓ respectively. These are orthonormal. Write t=a²−b²=√(2/3). In wedge order hp,qr the amplitudes are t(z−1)/2 and −t(z+1)/2. Both hq and hr vanish, the former by flavor and the latter because each determinant is killed on one side. Consequently the projector entry
    ⟨hp, |ψ⟩⟨ψ| qr⟩ = −i sin(θ/2)/3
has constant phase and modulus ≥cos(π/40)/3>0.33. This orientation fixes the sign of the readout. There is no unknown rotation to learn. The remaining split amplitudes can involve p but never h.

## SR2430D · PROVED · Uniform estimation
Use JX2428D's independent phase φ on the second rail, uniform on five roots, before loading. Multiply the indicator by i exp(−2iφ). Its mean is the transfer expectation times H=E cos(πδ/2)/3. The exact occupation condition and number conservation restrict the cell to the selected two-sector. The phase average of its probability is bounded by the two same-rail pair probabilities plus occupation of the random partner, by C. Therefore the DL-weighted projected score has second moment ≤9L+36D exactly as in JX2428D. In particular it has no term proportional to D^(3/2).

Use the angle only of this cross mean. Conditional on the independently fitted lines of AP2423E, the target mean has modulus Hγ pq for projected moduli p,q and actual visibility γ≥b_floor. The chord inequality of CR2426D bounds expected squared phase loss weighted by min(p²,q²) by O(√(D/N)/b_floor), uniformly since H>0.33. A missing component has no relative phase cost. Estimate both moduli by the independent passive diagonal settings and use RD2417C's visibility pilots. All other costs are unchanged from FM2424E. No jitter calibration batch is needed.

## SR2430E · PROVED · Strict comparison
For X₀=N b_floor² the squared orbit minimax order is therefore
    min(1, N^(−s/(2s+1)) + X₀^(−2s/(6s+1)) + 1/(M b_floor²)).
The FM2424E lower bound covers arbitrary retained effects, hence also this subclass. For any fixed law with at least three support points, JL2429E charges direct output counting the additional term of order X₀^(−4s/(8s+3)), even with known law and arbitrary passive input loading. For s=1/8, b_floor=N^(−1/4), M=N and fixed uniform jitter on [−1/20,1/20], the direct and rotated risk orders are N^(−1/16) and N^(−1/14). Their ratio grows as N^(1/112). A passive rotation after the interaction changes the measurement class because it acts before the classical record is made. The comparison does not price that rotation. At fixed positive visibility floor no exponent improvement follows.

## SR2430F · NO-GO · Relative errors
Keep the same loading and output but replace the symmetric generator divided by θ by r₀ I+r₀ Z+√(1−r₀²)X in the symmetric pair and separated basis. Here r₀ is the interaction ratio and the antisymmetric eigenvalue is 2r₀. At θ=π the symmetric propagator is scalar −exp(iπr₀) in the pullback. Both portions of D+ separately have zero hr amplitude since (Jd+)ᵀ Z (Jd−)=ab−ab=0 and D+ has zero hr amplitude. To test leakage one must take sin θ nonzero. Then the hr amplitude from the symmetric traceless generator acting on E is proportional to
    (r₀√3+√(1−r₀²))/√3 − (√3√(1−r₀²)−r₀)
    = 2r₀−2√(1−r₀²)/√3,
using (Jd+)ᵀ I (Jd−)=1/√3 and (Jd+)ᵀ X (Jd−)=−1. Thus for 0≤r₀≤1 and sin θ≠0 exact rejection by this fixed basis requires r₀=1/2. This does not preclude recalibrating for another fixed ratio.

## SR2430G · NUMERICAL · Controls
[Exact checks](checks/control.py) verify determinant coefficients and transfer signs using rational arithmetic. Priority, physical loading and output rotation errors remain open.
