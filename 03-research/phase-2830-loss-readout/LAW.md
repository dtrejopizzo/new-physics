# Statistical recovery under independent loss
## Record check
[GS screen](bibliography/), [terminal cost](../phase-2829-terminal-loss/LAW.md), [bank](../phase-2812-tail-design/LAW.md), [pilot perturbation](../phase-2810-selective-storage/LAW.md), [estimator](../phase-2809-plane-deformation/LAW.md), [score](../phase-2807-sine-quantum/LAW.md), [adaptive information](../phase-2826-clock-offsets/LAW.md). Reopen 2829-7 by changing the effective response. Constants selected after inspecting the arithmetic. Exploratory reuse of TD2812's .066 single-count floor failed after loss. Recompute both masses and the smoothing constant below.

## LR2830A · CONDITIONAL · Scope
Keep the finite 23601-slot bank and source of TD2812, fixed 43000 targets, 47000 standards equally split at ±.8, 10000 monitors, and independent .8 intensity transmission. Optimize terminal processing within the span of the two original bank rows. Passive mixing with inaccessible rows outside that span changes this experiment. Use the sharp member θ=0 for a local comparison in incident coherence y at zero, and 0≤θ≤.01 for the finite risk guarantee. The guard cap is measured on the effective transfer after loss.

## LR2830B · PROVED · Two metrics
Let G be the raw aperture Gram, J its carrier derivative Gram, Λ=(a+c)² and D=2ab² in TL2829 notation. The baseline uses the original rows followed by transmission, hence ideal amplitude .8 on columns normalized by G. Define

    H=.8(ΛG+J)/D + 10⁻⁹ G.

Instead normalize the same raw rows by H, applying the positive inverse square root before the circular readout. For either metric M the ideal amplitude is .8 on raw columns times M^(−1/2), with effective intensity factor .64. Let F be the exact Gram of the original finite terminal rows before normalization and independent loss. TL2829B–D give

    .83G < H ≤ (1+10⁻⁹)G,     (1−7·10⁻⁷)H ≤ F ≤ H.

Indeed .8Λ/D>.83, the derivative slack is positive, the omitted weighted cost is bounded by TL2829D times .8/D, and dividing the full cost by τ increases it by less than 10⁻⁹G. Thus H defines a contraction. Relative to TD2812's effective response the new map has norm multiplier at most √(.8/.83)<1, preserving the two-row guard and the full error bound. The same is true of G.

## LR2830C · PROVED · Best access in this span
Whitening by F makes the bank rows orthonormal. Every passive contraction supported on this span factors through those two modes by taking its coefficients in that orthonormal basis. Uniform vacuum attenuation commutes with the subsequent passive contraction by composition of the one-particle maps. Thus even arbitrary joint measurements after such processing are bounded by access to the F-normalized pair. This is an exact access statement, independent of the choice of estimator.

Up to a unitary, replacing H normalization by F normalization changes the two-row transfer in Hilbert–Schmidt norm by at most √2(1−√(1−7·10⁻⁷))<.51·10⁻⁶ by polar decomposition and contraction. Its guard norm is at most TD2812's bound times √(.8/.82). Relative to the ideal H kernel the total error is below 6.941·10⁻⁶. As in TD2812F the ideal occupied trace is below .09 (checked using the mass bound below and eigenvalues ≤.8). Thus endpoint state trace distances from the corresponding ideal kernels are ≤4 ppm for G,H and ≤4.3 ppm for F compared to ideal H. This uses the two-mode covariance inequality of CO2826F.

## LR2830D · NUMERICAL · Ideal local scores
With W the raw overlap, A the sea compression and M either metric, put Z=.64(A+WW*/2), t=tr(M⁻¹Z), d=det(W)²/det M, e=.64²d/4 and f=det Z/det M−e. The ideal nonzero signed mass is p=t−2f. The two successful endpoints have equal determinant f by reflection. SQ2807B gives the ideal quantum Fisher information

    I(y)=.64² d / [p(1−ρ y²)],    ρ=e/(det Z/det M−ft+f²).

The [replay](checks/control.py) bounds ρ<.63 for both. TD2812's degree-70 profile error below 10⁻¹⁹ and raw coefficient sums below 100 give entry errors below 10⁻¹⁶, including the sea formula's π truncation. The metric floor above .7 limits inverse norm to 10/7. For example each overlap column has norm ≤√2 before normalization by G<2I, so the induced Z error is below 10⁻¹⁴. Expanding two-by-two products with normalized entries bounded by 3 gives errors below 10⁻⁹ for d,p,e and the denominator of ρ. The [output](experiments/control.txt) reports ideal midpoint values near .029394 and .030235.

## LR2830E · PROVED · Strict improvement on the actual bank
For a binary mixture at y every POVM score is bounded by L=1/(1−|y|). Its information is the supremum of 2∫s dp'−∫s² dp over functions bounded by L, by completing the square. Endpoint trace distances ≤h therefore perturb the information by ≤2h(2L+L²), since both mixture and derivative have signed measure difference of total absolute mass ≤2h. Taking the supremum over POVMs gives the same quantum bound by CO2826G.

For the H signed count itself, midpoint information is at least the squared derivative of its mean divided by its second moment by Cauchy. The derivative drops by at most 2h and mass increases by at most h. The certificate gives >.0302216, versus ≤.0294201 for even the quantum information of the original G pair after independent loss. This is over 2 percent gain at the sharp midpoint. All passive in-span readouts are bounded by the F pair, below .0302629 there. These are single-parameter local bounds before nuisance calibration.

## LR2830F · NUMERICAL · Finite risk
Use PD2809D–E with PS2810F's unequal-mass correction, clipping threshold b+δ with δ=.00067 and b the certified lower command slope. For either metric the map from the original normalized target is a contraction by B. Thus TD2812E's trace-norm thermal error bound on the original target still applies by sandwiching its covariance difference. The ideal sharp slope is .64√d. For the thermal endpoint slope perturbation retain .8r from TD2812, with r its unattenuated contrast allowance. Charge rejection w, then increase and decrease slope bounds by 2h and mass bounds by h with h=.000004. Both new nonzero masses satisfy 2p(1−p)>.099, giving smoothing atom ≤.014 by the same Fourier integral. The replay checks valid replacement ternaries and applies the covariance correction to the pilot ratio. The worst squared risk bounds are .002531897 for G and .002462292 for H. Comparing upper bounds alone does not prove a finite-risk improvement.

## LR2830G · OPEN · Remaining gap
For the sharp member, C–E bound information at |y|≤u by

    Q(u)=.030237/(1−.63u²)+.0000086(2L+L²),  L=1/(1−u).

With z=−.30x, visibility .8, the target slope is .50 and standard slopes have magnitude .30. Path information is at most 43000·.50²Q(.175)+47000·.30²Q(.745) by CO2826G. The cosine prior adds π²/.35². Thus the fixed-allocation in-span minimax squared risk lies between .001639472 and .002462292. The .002028031 target remains undecided. Next test other terminal planes under the derivative cost with independent loss.
