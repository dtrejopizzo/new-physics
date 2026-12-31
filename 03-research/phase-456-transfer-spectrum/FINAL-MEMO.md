# CLOSED · The transfer spectrum fixes the best leading sea price

## Record check

[455-1](../phase-455-sharp-edge-price/FINAL-MEMO.md) reopens for an arbitrary finite register and a single continuous transmission rail. [Search](bibliography/). Priority OPEN. The fixed-frame formula was added after the free-frame construction.

## TSP1 · PROVED · Minimum action and equality

In the two-stage [LSC](../phase-453-local-scattering/FINAL-MEMO.md) model take source and receiver of equal finite dimension r, no direct memory link, a single lossless chiral field, and duration D in the common retarded clock. Exclude the final release from the price. Let E map initial source amplitudes into the outgoing field and C map field inputs into terminal receiver amplitudes. The register transfer is T=CE. Specify its singular amplitudes s_j (not probabilities), all below one, at least one positive. Free register basis changes are allowed and do not act on the sea.

For action A the capture determinant identity and time-reversed emission give

    A=−log det(I−CC*)−log det(I−E*E) ≥ A₀=−2 Σ_j log(1−s_j).

Indeed rotate terminal and initial bases to make CE=S diagonal nonnegative. Put X=I−CC*, Y=I−E*E. Then

    (X+Y)/2=I−S−(C−E*)(C−E*)*/2.

The negative log determinant is strictly convex and strictly decreasing under nonzero positive increments on positive definite matrices. Along a line with direction H these follow from first derivative −tr(X⁻¹H) and second derivative tr((X^(−1/2) H X^(−1/2))²), obtained by diagonalizing the normalized increment. Apply convexity then monotonicity. Equality holds exactly for C=E* in these aligned coordinates. Equivalently E=W√S, C=√S W* for an orthonormal field frame W on the active coordinates. Zero singular directions are unused at equality. The [rational fixtures](checks/) verify the exponentiated comparison and equality on [118 examples](experiments/spectrum.txt).

## TSP2 · PROVED · Joint sharp infimum with free waveforms

For the leading high-carrier coefficient of [ESC2](../phase-454-edge-scattering/FINAL-MEMO.md),

    inf C_edge = A₀²/(2π⁴ D²).

The infimum ranges over fixed compact Lipschitz envelopes realizing the specified amplitudes. The carrier limit is taken for each envelope first. TSP1 and SEP1 give the lower bound. To prove sharpness start on [0,1] with orthonormal columns exp(2πijt), one per active mode. Prescribe E and C by TSP1. The kernel inversions in LSC1 apply since S<I, including for unequal singular values. Their coefficients are smooth up to the endpoints on the closed interval before extension. The initial combined intensity a₀ is smooth and strictly positive there, since the prescribed capture row has constant positive norm and the terminal propagator is invertible.

Choose any SEP2 approximating intensity a of mass A₀ on the target interval. Define an increasing clock φ by

    ∫₀^{φ(t)} a₀(v) dv = ∫_{−D/2}^t a(v) dv.

Replace each coupling b by √φ′(t) b(φ(t)). This joint rescaling preserves the entire transfer: set the register trajectory to x(φ(t)) and transform each incident and outgoing field amplitude y to √φ′ y∘φ. Substitution proves both differential equations, and change of variables proves field unitarity between the intervals. In particular the columns stay orthonormal and no independently optimized, incompatible clocks are used. The new intensity is exactly a. Since √φ′=√a/√(a₀∘φ) is Lipschitz and vanishes at both endpoints, the actual couplings are compact Lipschitz despite the auxiliary interval frame having nonzero endpoints. SEP2 now gives convergence and excludes attainment. A common finite slew cap instead forces a strictly positive excess by SEP2 using A≥A₀.

## TSP3 · PROVED · A fixed-frame price

Suppose minimum action is required and the aligned active frame W is prescribed. Write w(t) for its row, G(t)=∫_start^t w* w and H(t)=√S G(t)√S. Then the simultaneous intensity is forced almost everywhere:

    a(t)=tr{[(I−H(t))⁻¹+(I−S+H(t))⁻¹] H′(t)}.

Indeed the capture terminal propagator has product with its adjoint I−S+H by integrating the row Gramian. The derivative of its log determinant equals the capture intensity. Reverse the emission clock to obtain the negative log determinant derivative of I−H for emission. This proves the formula without commuting S and G. Under the compact regularity hypotheses the price is therefore the free infimum plus exactly C_edge(a−ku) from SEP1 at A₀. This is an identity at minimum action, not a lower bound against other controls using more action at the same fixed frame beyond the universal floor.

## OPEN

Retiming preserves register transfer but changes the photon or electron waveform. It need not preserve the integer-delay readout harmonics, carrier-relative bandwidth or detector timing of CEC. The result is a structural law for the ideal causal interface, not a universal uncertainty relation. Determine whether the actual six-mode-per-pair code admits a stronger price and whether it persists away from the high-carrier limit.
