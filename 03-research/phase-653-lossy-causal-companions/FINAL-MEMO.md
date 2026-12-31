# CLOSED · Two causal ports with distributed decay

## Record check

[652-1](../phase-652-finite-companion-controls/FINAL-MEMO.md) reopens at the physical loading interface. [085](../phase-085-capture-action/FINAL-MEMO.md) and [200](../phase-200-occupied-line-loader/FINAL-MEMO.md) already supply the lossless inverse. [Search limits](bibliography/README.md). Numerical budgets and the detuning envelope were selected during analysis. [Rational certificate](checks/loader.py), [receipt](experiments/loader.txt). Priority open.

## LCC1 · PROVED · Exact scalar-decay frontier in a passive Markov model

Let x be two memory amplitudes, y one incoming chiral field and z two independent reservoir rails. On [0,T] set

    x′ = (−iH−bb*/2−γI/2)x + b y + √γ z,

where b is a complex column, H Hermitian, γ≥0 a prescribed scalar rate. Output fields are y−b*x and z−√γ x. Take H,γ integrable and b square integrable. Direct differentiation gives input minus output flux equal to register norm-squared derivative. The terminal rows therefore preserve CAR including the initial memory and baths (also seen by integrating the terminal propagator Gram identity below). This is a passive linear wide-band assumption, not an interacting channel derivation.

Prescribe terminal column R(t) multiplying y(t), e.g. √η times the conjugates of the two orthonormal FCC2 gates. Write Γ(t)=∫_t^T γ, F=exp(Γ/2)R and G(t)=I−∫_t^T FF*. Let W be the terminal propagator and U=exp(Γ/2)W. Then

    U′=U(iH+bb*/2),    F=Ub,    UU*=G.

Indeed W′=W(iH+bb*/2+γI/2), W(T)=I. Integrating (WW*)′=RR*+γWW* supplies the missing reservoir and initial rows. Invertibility on the finite interval forces G(0)>0. Conversely when this holds choose H=0 and solve U′=FF*U^(−*)/2 backwards from I. The Gram identity bounds U and its inverse, giving global existence by continuation with integrable coefficients. Set b=U⁻¹F. This is computed before the run and applied forward without measuring future inputs.

Consequently for R=√η r the exact efficiency supremum is 1/λ_max(∫ exp(Γ)rr*), with strict inequality required for finite action. For any internal Hamiltonian the squared coupling and action are fixed:

    ||b(t)||²=F*G⁻¹F,    ∫||b||²=−log det G(0).

The second follows by differentiating log det G. Thus a peak cap is decided exactly by the essential supremum of the first expression. For absolutely continuous F the zero-H realization has b′=U⁻¹F′−b||b||²/2, providing a sufficient slew test. The scalar weighting need not work for unequal memory loss.

## LCC2 · PROVED · One line, two simultaneous capture rows

Use all original-code settings of FCC2, including the polarities, with η=.95 and constant γT≤.02 (known for synthesis). Each pair is orthonormal and in the first six normalized Dirichlet harmonics, with both rows zero at the boundaries. Since exp(.02)≤50/49, G≥dI with d=3/98. The action is ≤2 log(98/3). By Bessel applied to the harmonic evaluation and derivative vectors,

    ||r||≤√12/√T,   ||r′||≤π√182/T^(3/2).

The receipt bounds the scaled coupling by √(12(1−d)/d)<20 and scaled slew by

    √((1−d)/d)(π√182+.01√12) + (12(1−d)/d)^(3/2)/2 < 4300.

Thus ||b||≤20/√T and ||b′||≤4300/T^(3/2) almost everywhere including zero extension. These conservative simultaneous upper bounds are not minimum required hardware specifications. Duration T is the entire storage-through-readout interval here; no extra dwell is free.

Assume independent fresh gauge-invariant quasifree memory and reservoir inputs with the same scalar occupation ν≤.05, independent of the occupied line. The auxiliary input rows have Gram (1−η)I; after normalization they are two independent modes with covariance νI. On the ideal line number record this implements independent binary channels with vacuum click (1−η)ν and occupied click η+(1−η)ν. Indeed each beam-splitter readout has diagonal reduced effects after averaging its independent bath, so the result holds for correlated line inputs too. Independent subsequent electronics with occupied response ≥.95 and empty response ≤.005 put the net occupied response above .90 and false response below .01, common across settings if ν and electronic rates are fixed per run. Thus FCC4 applies at nominal controls. The terms from the initial memory and reservoirs cannot simply be deleted.

## LCC3 · PROVED · A detuning allowance with a protected calibration stage

Assume FCC4's 30000 standard attempts have nominal controls (or equivalent calibrated binary channels). Retain its static unknown logical phase offsets shared by coherent references and live copies, modeled as a common code-frame rotation, with the programmed physical gates trusted. On each of the 10000 references and 60000 live attempts allow a further Hermitian memory perturbation ΔH(t), possibly different each run and setting, with ∫||ΔH||≤τ=.001. Allow dependence on previous classical outcomes, but require a fixed linear evolution for each selected setting and fresh inputs. This perturbation is additional to distributed decay.

For any normalized vector of initial and incoming amplitudes the nominal memory norm never exceeds one by flux balance. Variation of constants with the perturbed contraction propagator bounds the terminal amplitude difference by τ. Hence each normalized total row changes by at most τ in one-particle norm. Its occupation projection changes by at most τ in CAR operator norm: reduce to the span of the two rows, where the difference vanishes on vacuum and double occupation and has norm √(1−|overlap|²) on the single sector. This is ≤ the row distance. Subsequent binary electronics cannot increase this difference.

For the reference phase vector of FCC4 each signed component mean thus shifts by at most 2τ even after polarity averaging. Centered observations are martingale differences with variance ≤1. The normalization argument of FCC4 bounds each mean squared chord error by

    R_ref=8(1/√5000+2τ)²/(.89·.65)².

For a live Pauli word of weight j=1,2 let W=1.1/(.89·.65), ε=.8/(.89·122). After electronic averaging the corrected signed observable at one site changes by at most 2τ/(.89·.65). The ideal and perturbed site observables each have norm ≤W. At fixed setting the joint moments are products because the actual rows are orthogonal and the electronics independent. Telescoping the product bounds the change by jW^(j−1) times the site error even if mixed intermediate products do not commute. The inverse match probability cancels on averaging over fresh settings. The empirical word RMS error is at most

    √((3W²)^j/60000) + 2jτ W^(j−1)/(.89·.65) + (1+ε)^j−1.

The first term uses conditional second moments of the matched and rescaled word, hence martingale orthogonality; the last is the nominal calibration bias from CRR4. Project as in FCC4 and add √(2R_ref) to the state RMS before squaring. The resulting worst squared Hilbert–Schmidt risk is **below .051** versus the unchanged .5 smaller-plane lower bound. This certifies a sufficient error budget in a specific model. Nominal calibration, common bath occupation, source preparation and full complex waveform control remain assumptions.

## OPEN

Can interleaved standards tolerate the same perturbation as the live copies? Determine the effect of unequal losses, non-Markovian bath correlations, source synthesis and dynamic logical phase errors. Neither experimental feasibility nor universal optimal slew follows.
