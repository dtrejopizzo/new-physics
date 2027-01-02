> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). The derivative replay changed. Statistical results are unchanged.

# Finite risk with an unknown preparation scale

## Record check
[Screen](bibliography/), [SG2777](../phase-2777-source-geometry/LAW.md), [CO2773](../phase-2773-coherence-price/LAW.md). Reopen 2777-7. Replace the local offset calculation with a bounded affine experiment. Radius, pilot levels, allocations and temperatures are design choices made in analysis. The error is squared displacement, not an information ratio.

## PV2778A · CONDITIONAL · Contract
Use SG2777A with identical independent preparation physics across 100000 attempts. The unknown target x is in [−R,R], R=.35. Command u=x or any known standard |u|≤L=.8. The actual incident coherence is y=z+vu, with common unknown bias |z|≤.16 and visibility .8≤v≤1. Hence |y|≤.96. Off trials have no preparation information. Keep static θ in the reported interval, ideal calibrated orientation, known transfer model and no label-specific distortion. Only the herald and the declared output modes are available. The comparator may select commands adaptively via classical records and make arbitrary joint measurements on retained quantum outputs. No coherent superposition of commands. Risk is worst-case mean squared error over x,z,v. Bounds hold uniformly at each stated temperature.

## PV2778B · PROVED · Signed record
On SG2777's fixed switched frame return +1 or −1 for the two exclusive single counts in the circular basis and zero otherwise, including failed injections. Orient by the sign of the sharp overlap determinant (compute from the real orthonormalized columns). This sign persists because the compressed contrast is imaginary skew and its amplitude stays away from zero by SG2777E. Reflection interchanges the two endpoints. Thus the mean is α+βu, with α=dηd_L z and β=dηd_L v, where d is herald success and d_L the positive contrast eigenvalue. The second moment d p₁ is independent of u. In SG2777 notation use the uniform bounds

    β≥b=(1−w)·.8²(.07567−r),    Var ≤ V=.078120+c.

Take the errors at the maximum allowed temperature. No estimate of the actual occupancy is required.

## PV2778C · PROVED · Estimator including clipping covariance
Use n target shots and m/2 per standard ±L. For independent sample means T,P,Q respectively put A=(P+Q)/2, S=(P−Q)/(2L), B=max(b,S). Project (T−A)/B to the target interval. Projection contracts distance. Since S is unbiased and β≥b, E(B−β)²≤Var S≤V/(mL²). Also Var A≤V/m. To control the cross term, for fixed Q the clipped function B of P is nondecreasing and 1/(2L)-Lipschitz. The independent-copy formula 2 Cov(P,f(P))=E[(P−P')(f(P)−f(P'))] gives 0≤Cov(P,B)≤Var(P)/(2L) by independence. Similarly −Var(Q)/(2L)≤Cov(Q,B)≤0. Consequently |Cov(A,B)|≤V/(2mL). Expanding the centered target minus centered intercept minus x(B−β) and using B≥b gives the uniform bound

    risk ≤ V/b² [1/n + (1+R/L+(R/L)²)/m].

This includes the possible clipping bias. It requires no division by a random success count.

## PV2778D · PROVED · Quantum comparator away from zero
On the thermal signal plane write p₂,p₀ for double and empty probabilities. Both and the one-sector mass p₁ are independent of y by reflection and linear mixing. In the contrast eigenbasis the normalized one-sector Bloch vector has a fixed transverse part and longitudinal coordinate ay, a=ηd_S/p₁. At either endpoint the unnormalized one-sector determinant is p₂p₀ by the two-mode determinant law, since det(M−det(M)I)=det(M)det(I−M). For a Bloch vector r the symmetric logarithmic derivative lI+h·σ obeys l+h·r=0 and h+lr=r'. Solving gives information |r'|²+(r·r')²/(1−|r|²). Multiplying by p₁ yields

    I(y)=I(0)/(1−κ y²),   κ=(ηd_S)²/[(ηd_S)²+4p₂p₀].

The [replay](checks/control.py) obtains sharp p₂>.01361, p₀>.6228 using the same Gram error budget as SG2777C and subtracting η²d_S²/4 from the determinant of the average covariance. In the thermal comparison both probabilities fall by at most m₀=c+4a₀ with a₀ the eigenline distance bound of SG2777E. The replay checks positive lower bounds, uses d_S≤.1111+r and p₁≥.36348−m₀, and drops the herald factor for an upper bound on information.

## PV2778E · PROVED · Biased estimators and adaptive commands
Restrict to v=.8 and z=−.4x, an admissible path. Holding the observed history fixed, each target or standard has derivative ±.4 in y, and |y|≤.64+.4R. Let J be the upper bound in D at that magnitude. The full information is at most 16000 J, even giving the comparator all 100000 attempts without mandatory monitoring.

For detail, the quantum score norm is the supremum over Hermitian H of 2 tr(ρ' H)−tr(ρ H²), by completing the square around the symmetric logarithmic derivative. It decreases under parameter-independent channels by the adjoint square inequality (compressing a squared operator dominates squaring its compression). For a classical history with conditional quantum memory it equals the history Fisher information plus the mean conditional score norm: each block score adds the scalar log probability derivative to the centered memory score. The same formula integrates for general records with a dominating history measure, which can be obtained from the nominal midpoint since the finite-dimensional input family has common support and bounded likelihood ratios on the path. Appending a fresh conditional product adds at most .16J by the centered product rule. Processing, storing or measuring cannot raise the bound. Induct from empty memory.

Use density cos²(πx/(2R))/R on the path. It vanishes at both endpoints and has prior Fisher information π²/R². For any estimator projected to the interval, integrating the joint density derivative against estimate minus x gives one by parts. The score second moment is at most 16000 J+π²/R² since the data score is centered. Cauchy–Schwarz gives a worst-case risk lower bound of its reciprocal without unbiasedness.

## PV2778F · NUMERICAL · Resource ledger
[Outward arithmetic](experiments/control.txt) uses the sharp moments, thermal endpoint inequalities, 22/7 for π and positive exponential sums. Through θ≤.01, n=39600, m=50400 and 10000 off attempts give switched risk <.001931 versus signal-plane risk >.002044. The off trials monitor the bath but do not identify arbitrary model error. If monitoring is omitted, n=44000 and m=56000 give <.001738 at the same temperature. Through θ≤1/85 the latter allocation gives <.001747 versus >.001816. No experimental observations enter these bounds.

## PV2778G · OPEN · Boundary
The ratio of local information in 2777 is not a factor-two finite-risk improvement. These are inequalities for a bounded unknown common preparation law and declared command range. Larger or structurally different pilot families, physical detector drift, and the best matched marginal measurement require separate checks. Next determine whether the same finite-risk separation survives access to time and energy marginals, explicitly distinguishing incident intensities from conditioned thermal readout.
