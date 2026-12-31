# CLOSED · Peak coupling limits observable temporal memory

## Record check

[Resolution converse](../phase-212-resolution-converse/FINAL-MEMO.md), [passive input-output law](../phase-085-capture-action/FINAL-MEMO.md), [construction](../phase-211-logarithmic-apertures/FINAL-MEMO.md), [sources](bibliography/). Route 212-1 reopens by bounding the actual capture operator. Priority OPEN.

## PML1 · PROVED · Direct bound on the detector state

Use one free chiral input as in RFM1, with β=ℏ/(k_B Θ) in seconds and β infinite for the sharp sea. On each side of a time cut operate an independent passive one-port CACT1 register during at most R seconds measured from the cut. Allow at most n output modes per side, arbitrary integrable internal one-body Hamiltonians and measurable coupling columns with squared norm ≤Γ almost everywhere. Permit unused levels and previously loaded levels isolated within the same side. Initial register states are independent gauge-invariant quasifree states independent of the stream. Retain the register outputs only, with no direct access to the outgoing field, no adaptive change of the loading kernels and no apparatus memory crossing the cut. Subsequent local processing may be non-Gaussian.

The output covariance is quasifree in the sense that the output state obeys Wick, by linear CAR transfer. Write C for its cross block. Each input-to-retained-register map L has operator norm ≤1 by passivity. Its integral kernel column l(x) has norm ≤√Γ since a terminal propagator contracts and the output projection is a contraction. Use distances x from the cut as in RSC1. For any 0<a≤R,

    ||C||₁ ≤ 2Γ a/π + 2 ∫_a^R k(2x) dx.

Indeed factor the incident cross kernel by the Laplace features v(x) of RSC1. The near part of each resulting feature operator has Hilbert–Schmidt norm at most

    ∫₀ᵃ ||l(x)|| ||v(x)|| dx ≤ √(Γ a/π).

The far part has squared Hilbert–Schmidt norm at most ∫_a^R k(2x) dx by composition with L or its adjoint. Squaring the triangle inequality costs a factor two. The cross trace norm is bounded by the product of these Hilbert–Schmidt norms. The finite near integral justifies the factorization at contact by truncation. Register noise contributes no cross term.

Define S=min(R,β). For positive Γ take a=min(R,1/Γ). The sharp-sea bound k(2x)≤1/(4πx) integrates up to S when a<S. If β<R, the rest from max(a,β) to infinity contributes at most log(coth π)/(4π) before doubling by APR2. Consequently at all temperatures

    ||C||₁ ≤ 2/π + [log max(1,Γ S) + log(coth π)]/(2π).

Zero coupling gives zero cross covariance directly. No smoothness or endpoint vanishing was used. Large static carrier offsets cannot evade the estimate in this model.

## PML2 · PROVED · Scaling with physical resources

Apply RSC2 directly to the retained state of at most 2n modes. At fixed approximation error, log max(1,Γ S)=o(n) suffices for a simulator needing only exp(o(n)) quantum dimension across that cut. In particular increasing observation duration indefinitely with fixed positive temperature and peak coupling cannot force exponential approximate dimension in n. This is a statement about the selected detector outputs, not arbitrary dynamics inside the sea.

Conversely fix R≤β/100 and the LAP1 windows. Realize each mode by a single level activated on its interval, independently initialized half full. In CACT1 the squared coupling is 0.99 times the squared normalized waveform divided by a survival denominator at least 0.01. Since the squared waveform is at most 2/(64a_j) for a_j=R exp(−64j), the simultaneous peak obeys

    Γ R ≤ (198/64) exp(64n).

Only one level is active at a time. Thus exponential peak-duration product suffices for the robust LAP2 lower bound, while subexponential product is excluded. No optimal exponential coefficient or practical feasibility is asserted. At fixed peak one may instead increase R exponentially only if the thermal time also grows sufficiently or the input is at zero temperature.

The inference concerns simulator dimension and a single cut, not a bound on all parameter Fisher information. The unresolved issue is whether an analogous restriction survives a protocol that chooses later coupling kernels from earlier counts without an unpriced memory link.
