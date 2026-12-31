# CLOSED · Two compact rows, one occupied port

## Record check

[Inverse memory](../phase-085-capture-action/FINAL-MEMO.md), [compact partner](../phase-198-compact-sea-witness/FINAL-MEMO.md), [test](../phase-199-sea-correlation-test/FINAL-MEMO.md), [sources](bibliography/). Route 199-1 reopens with explicit detector controls. Priority OPEN.

## OLL1 · PROVED · Exact register transfer

Use units of W=40Δ for time, translating the midpoint packet into the center of an interval of length 81. Let u,v be the rescaled CSW1 modes at D=20. Set η=0.99 and R(t)=√η (conjugate(u(t)),conjugate(v(t)))ᵀ. Use the one-input two-level Markov register of CACT1 with no internal Hamiltonian. Its terminal propagator U(t) and column b obey

    U'=RR* U^(−*)/2,    U(end)=I,    b=U^(−1)R.

Indeed UU*=I−∫_t^end RR*≥(1−η)I by orthonormality. This identity prevents singularity and bounds the solution of the locally Lipschitz terminal equation on the compact interval. Substitution gives U'=Ubb*/2 and terminal capture rows U b=R. The terminal annihilators therefore equal √η times the desired two annihilators plus √(1−η) times a unitary rotation of the initial memory modes. No other incoming coordinate contributes, irrespective of correlations with the rest of the sea. This follows from equality of one-body rows in the CAR algebra, without a vacuum assumption on the line. The determinant identity in CACT1 gives action 2 log 100 exactly for these prescribed rows.

The inverse is computed before the experiment from the fixed envelope. Actual register dynamics use only the current incoming field and the stored amplitudes. In retarded arrival coordinates place the port downstream with delay greater than 81W/2+πΔ measured from the midpoint reference, so even the earliest selected coordinate reaches it after the exposure ends. This assumes a dispersionless line with access to the entire interval and isolated storage of the system partner until readout. The extended bilocal source interaction is still an assumption.

## OLL2 · PROVED · Finite control norms

In W units ||f'||₂=π. The signed multiplier preserves that norm. The cutoff has derivative at most 1/20 almost everywhere and its product with Jf has norm at least 0.99 by CSW1. Thus ||g'||₂≤(π+1/20)/0.99. The unitary change of modes gives ||R'||₂<5 and ||R||₂<√2. Zero extension and integrating the derivative of ||R||² from both ends give sup ||R||²≤||R||₂ ||R'||₂<8. Hence sup ||b||²≤800. Differentiation gives b'=U^(−1)R'−bb*b/2 almost everywhere. With ||b||₂=√(2 log 100)<4 this implies ||b'||₂<1650 in scaled units. The column vanishes at both ends. The physical peak rate is at most 800/W and the time L² norm of physical slew at most 1650/W. These are sufficient bounds. No pointwise slew limit follows from H¹ alone.

## OLL3 · CONDITIONAL · Isotropic thermal initialization

Use an independent gauge-invariant register of covariance p I for any 0≤p≤1. A passive analyzer difference is a traceless one-body observable. Its pullback after tracing the initial register is exactly η times the corresponding input difference: cross terms vanish by gauge invariance and the added trace term is zero. This identity also holds in correlation with any even system observable. With independent transmission 0.99 on the other side the SCTEST2 factor 0.99² is unchanged, including for p=1/2. For the Gaussian null use quasifree initialization so that the full transfer is Gaussian. All local outcomes, including double counts, remain in the score.

Thus SCTEST3 applies with an explicit bounded-action causal receiver under its remaining assumptions. Equal thermal occupation is essential to this cancellation in every axis. A nonscalar covariance gives a nonzero additive term on an axis parallel to its traceless part. Next test whether the extended source interaction can be replaced by local charge coupling after loading and whether repeated intervals need fresh seas.
