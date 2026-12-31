# CLOSED · A finite calibrated phase certificate on a shared line

## Record check

[1040](../phase-1040-scaled-linewidth/FINAL-MEMO.md) route 1040-2 reopens with a finite covariance calculation. Use [1037](../phase-1037-filtered-causal-transport/FINAL-MEMO.md) for inverse control and [258](../phase-258-causal-source/FINAL-MEMO.md) for cascaded ports. [Design](DESIGN.md), [search](bibliography/), [checks](checks/readout.py), [receipt](experiments/readout.txt). Efficiencies, pulse, linewidth and the occupied-column variance subtraction were chosen during analysis. Priority OPEN.

## FSR1041A · PROVED · Finite two-port schedule

This is a different operating point from the low-energy sequence. Use 100000 unit slots on a single chiral line without feedback, with known propagation delay removed. Use dimensionless time. The line is gauge-invariant quasifree with occupation N(ξ)+N(−ξ)=1 at the rotating-frame chemical potential, including any centered thermal sea. Source memories start occupied. Receiver memories start empty. These modes are fresh independent inputs. The source auxiliary starts independently half occupied. No return of the source auxiliary to equilibrium between slots is assumed.

Use one shared auxiliary at each of the two ports, with constant decay γ=16 during the slots. For instance ramp the corresponding line coupling from zero to √32 before the block over one unit using 3t²−2t³ and reverse after the block. The hopping is zero during ramps. At each slot couple only that slot's memory to its respective auxiliary. Put

    g(t)=√(8/3) sin²(πt),    0≤t≤1,

zero outside. It has norm one, maximum below two, derivative bounded by six and weak second derivative bounded by 34. Its RMS angular frequency about zero is 2π/√3 by integration. For emission use FCT1037A with p=1/2 and this real g. The homogeneous memory column exits as (√(1−p),√p g) with no final auxiliary component. For capture use the reversed inverse drive at p=4/5. Explicitly in the adjoint scattering problem evolving backwards, substitute i=o+√32 y. In reversed time x evolves by u y and y by −u x−16y−√32 o. Changing y to −y gives the original forward equations with reversed real u and input o. Thus the desired terminal receiver row has line coefficient √(4/5) g by symmetry of g and initial receiver coefficient √(1/5), with zero initial auxiliary coefficient. This row identity holds even with an arbitrary incoming auxiliary state. Hopping endpoints vanish.

For both ports the inverse formula has |y|<0.27, x=√B>0.36, |z|<6.1, |z'|<21. Hence |u|<17, |x'|<5 and |u'|<300 in slot units. For physical slot T these correspond to hopping below 17/T and slew below 300/T². These are sufficient ideal control bounds. No material-specific feasibility is inferred.

## FSR1041B · PROVED · Exact covariance without thermal guards

Denote the initial source annihilator by s_j. The two source output rows (retained memory and outgoing g mode) have a normalized linear combination exactly equal to s_j, by the emitted unit column and unitarity. The orthogonal combination h_j is a normalized real input row supported on the shared thermal line and initial source auxiliary. Indeed every other occupied source column has zero projection on this pair by temporal disjointness and zero residual auxiliary. Thus, up to known signs,

    memory = (s_j−h_j)/√2,     outgoing g = (s_j+h_j)/√2.

The h_j are orthonormal but need not be statistically independent. Each has occupation 1/2 by reality, spectral reflection and the half-filled initial auxiliary. Consequently both output occupations are 3/4 and the cross coherence is 1/4. This is a continuous relative phase experiment: rotate the retained memory by θ+δ on signal slots and δ on pilot slots. The offset δ is arbitrary but common. No phase is inferred from the line alone.

Impose uniform vacuum transmission loss 1−t, then the causal capture of efficiency κ=4/5, then equal independent vacuum detection loss 1−d on the two balanced outputs. Equal final loss commutes with the passive mixer by vacuum invariance. Put r=tκ. Before the analyzer, including the commuted detection loss, each pair has diagonal d(3/4,3r/4) and off-diagonal modulus d√r/4. A balanced mixer followed by a count difference therefore has mean A cos(α−β) at setting β, with A=d√r/2 and phase α of that arm. The surviving amplitude of the initially occupied s_j is the column

    v_j=√(d/2) (exp(iα),√r)

on its pair alone. The joint retained covariance C dominates Σ v_j v_j* because the remaining independent input covariance is positive. These equations hold on the entire block. They require neither a thermal correlation length nor an independent-shot approximation.

## FSR1041C · PROVED · Nonasymptotic worst-case risk

Use m=25000 slots for each of cosine and sine in each of the two arms. All settings are fixed before the measurements and act on disjoint modes. For the sum of differences in one group let B be the Hermitian one-body analyzer with off-diagonal phase entries of modulus one on each selected pair and zero elsewhere. The second quantized sum has variance

    Tr(C B²) − Tr(C B C B).

This follows by moving the middle annihilator past the next creator by CAR and using the two-pair determinant identity. If C=D+E with D,E positive, the subtracted term is at least Tr(D B D B): each cross term is a squared Hilbert–Schmidt norm and the E-only term is nonnegative. Taking D=Σ v_j v_j* therefore subtracts at least m d²r cos²(α−β). Adding the two quadrature variances gives at most

    m [ (3d/2)(1+r) − d²r ].

Divide each sum by mA to obtain an unbiased planar vector for each arm. Correlation between coordinates does not enter its squared Euclidean error. Normalize to unit length (choose any unit value at zero). Nearest projection and the triangle inequality increase squared error by at most four. Multiply the signal unit estimate by the conjugate pilot unit estimate. Its squared chord loss is bounded by twice the sum of the two normalized errors, even under dependence. Thus uniformly in θ and δ,

    E |estimate−exp(iθ)|² ≤ 16 [(3d/2)(1+r)−d²r] / (m A²).

At t=κ=d=4/5 this is 487/50000 = 0.00974. The estimator only needs directions when A is constant within each arm. This is an upper bound on expected loss, not a confidence radius or a measured error. It includes all pilot shots. A decoder using only the outgoing line has phase-independent data by partial trace and worst-case risk at least two by uniform phase averaging. This benchmark is intentionally weak: the retained memory is part of the encoded signal. No superiority over all matched signal-subspace strategies follows.

## FSR1041D · CONDITIONAL · Resource interpretation

The finite pulse has equal positive and negative spectral mass, memory vacancy 1/4 before losses, and no small incident-energy parameter. It does not instantiate the shrinking leakage or per-slot budget of 1040. For either port in isolation, endpoint S and P are finite: the jointly shifted kernel derivative is square integrable on a finite cycle by bounded coefficients and slew, since the retarded step is unchanged under joint translation. The atom rows and columns are H¹ after the ramps by the finite-dimensional flux equations. This does not set a numerical transport cap or price empty receiver preparation. The transmission and detector vacuum losses are ideal channels without a switch model. A finite supply of initialized memories and storage until comparison, synchronized phase settings, and a known pulse and centered bath are assumed. No independent verification of these assumptions is included.

The result meets the illustrative statistical target in a continuum model. It does not close the device gate. Next test imperfect initialization and coherent waveform error under the same shot ceiling, and compare against a receiver already allowed the two signal modes.
