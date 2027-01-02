> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). RETRACTED original control certificates in 2777D. Historical text below. Use the revised assumptions in PC2791B–C.

# Source geometry opens a factor-two information window

## Record check
[Screen](bibliography/), [filled-port scope](../phase-2776-filled-loss/LAW.md), [receiver construction](../phase-2774-fisher-planes/LAW.md), [moment and calibration law](../phase-2773-coherence-price/LAW.md), [thermal comparison](../phase-2772-thermal-retention/LAW.md). Reopen 2776-7 by changing incident profiles. The harmonic, coefficient ratio and polynomial frame were selected after an exploratory scan. No global source optimum is inferred.

## SG2777A · CONDITIONAL · Same-resource comparison within the new source
Keep the Paper 02 band, duration T of the observation window, transmission .8, empty registers and CO2773C local experiment (45000 target, 45000 reference and 10000 off attempts). Compare with all measurements on the two-dimensional thermal contrast span after identical attenuation. Allow that benchmark unlimited internal control and collective readout. Assume ideal phase programming and heralding, no access to discarded ports and static common nuisance as in CO2773. A change of source is allowed on both sides. Pulse duration is not held fixed between different sources.

## SG2777B · PROVED · Pauli family and duration
For q in [−1,1] use A_j(q)=cos(jπq/2), zero elsewhere. Replace the first orbital by U=(7A₁+24A₉)/25 and keep W=A₃. Odd cosine orthogonality gives unit orthogonal columns. The continuous state (I+xY)/2 on these columns has identical incident energy and time densities throughout −1<x<1 since both demodulated Fourier transforms are real. The integrated energy scale is unchanged by evenness. The endpoint rays are (U±iW)/√2. By Plancherel the incident second time moment about the aperture center in units T² is

    [(49+576·81)/625+9]/32 = 52330/20000.

Indeed the endpoint-zero profiles have square-integrable weak derivatives, and the odd-index sine derivatives are orthogonal. The original second moment was 10/32. Thus rms duration about the center increases from about .559T to 1.618T. These are not hard supports. Thermal blocking need not preserve the time marginal of an accepted particle.

## SG2777C · NUMERICAL · Two separate computations
[Search](checks/search.py) scans two choices of orbital and eleven rational rotations against the ninth harmonic. Five alternating updates at N=22 produce candidate columns. The t=.75 choice for the first orbital gives (7,24)/25. [Replay](checks/control.py) uses the rounded coefficients in units of 10⁻⁷ in the basis e_j+e_{j+2} of FP2774C. It resolves the full signal span by monomial Hilbert moments, without the search truncation. For the finite frame it uses Legendre moments. Both apply FP2774B including the mixed-state determinant correction. The [output](experiments/control.txt) gives at zero temperature, per accepted input,

    .046927 < I_switched < .046930,
    .021723 < I_signal   < .021726.

For error control the enlarged cosine argument is below 15. The code bounds each profile error by 10⁻¹⁹ using degree 169 cosine and degree 70 exponential Taylor remainders, Machin π error below 10⁻³⁹ as in ER2769D, 85 coefficient truncations at 10⁻³⁵, moment truncation at 10⁻³⁰ and final grid 10⁻²². Mixing costs a factor below two. Both representations integrate these polynomials exactly except for π in the Hilbert form, whose relative error is below 10⁻³⁸. Contraction and column norms below 2 bound each Gram, overlap and sea error by 10⁻¹⁷. Entries have modulus below 2, so products in midpoint matrices err by less than 10⁻¹⁵, determinants and trace numerators by less than 10⁻¹³. Dividing by Gram determinants above .012 (above .99 for the receiver) gives errors below 10⁻⁹ in d² and one-sector probability by quotient subtraction. With one-sector probabilities above .078 the resulting information errors are below 10⁻⁷.

## SG2777D · PROVED · Switched implementation
Real Gram normalization and circular readout leave the row norm unchanged after the Gram correction. The exact Bernstein subdivision in FP2774E gives squared peak and squared slope bounds 3 and 389 including the .999 Gram floor. CP2770C gives coupling peak below 3.5 and derivative below 40+3.5³/2<62, with zero internal Hamiltonian in normalized units. The bound includes switch-on and switch-off. It assumes a programmable complex vector and imposes neither a physical filter nor timing noise.

## SG2777E · PROVED · Thermal survival
At distance y from the lower band edge, both endpoint magnitudes are bounded by 12y by the derivative bounds π(7+216)/50 and 3π/2 in quadrature divided by √2. In TR2772B take w=288θ³E, s=12θ²E+2w, r=4s, c=.8(b+2s), E=exp(−1/(20θ)). For the moving oracle replace .377 in the rotation denominator by .111. With d denoting unattenuated contrast magnitude, the sharp inequalities from C are d_receiver>.07567 and .111<d_signal<.1111. Respective one-sector probabilities are below .078120 and above .36348. Thus FP2774F yields

    I_switched ≥ .64(.07567−r)²/(.078120+c),
    I_signal ≤ .64(.1111+r)²/(.36348−c−4a),  a=1.5r/(.111−r).

The grid uses 40 positive exponential terms and outward rational constants. Through θ≤1/85, by monotonicity of error budgets the ratio exceeds 2.07. At 100 ps this includes 5.64 mK. The common calibration factor is 22500 times acceptance. Including failed attempts gives total local information above 1042 for the switched record and below 503 for the oracle under this allocation. At 1/75 the certificate no longer proves a factor two.

## SG2777F · NO-GO · Absolute and operational controls
The gain is relative to the new source's entire signal plane. Even an oracle that drops off trials and optimally splits target and reference cannot exceed 25000 times its single-copy bound with unknown common additive bias, since the submodel dz/dx=−1/2 limits each active attempt to a quarter of its information. This does not cover extra standards with different bias dependence. The new receiver's sharp absolute information is less than .047, far below the previous .17910. The ratio cannot justify changing the source if the old source is equally available for the same estimation task. The previous filled-port ceiling used a different Gram and is not contradicted.

## SG2777G · OPEN · Physical gate
This is a local information comparison, not a demonstrated finite-sample estimator, a hardware result or a full marginal benchmark after thermal conditioning. Audit the cost of preparing the ninth harmonic and long tails, finite response and calibration errors, reference resources, and the strongest matched time and energy marginal protocols. In particular test whether a finite-trial advantage survives unknown visibility and the loss of trials to pilots.
