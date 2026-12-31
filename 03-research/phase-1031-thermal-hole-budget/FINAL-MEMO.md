# CLOSED · Net energy misses a signed exchange resource

## Record check

[1030](../phase-1030-passive-redistribution-cost/FINAL-MEMO.md) route 1030-1 reopens with both signs of energy. Use [1028](../phase-1028-thermal-source-rotation/FINAL-MEMO.md) for exchange and [1023](../phase-1023-calibrated-soft-phase/FINAL-MEMO.md) for phase risk. [625](../phase-625-hole-access/FINAL-MEMO.md) had an unresolved hole in another experiment. [Design](DESIGN.md), [search](bibliography/), [checks](checks/holes.py), [receipt](experiments/holes.txt). The finite RMS existence proof was added during analysis. Priority OPEN.

## THB1 · PROVED · A negative thermal moment in every open aperture

Keep the centered unit window, fixed k>0 and the thermal vacancy V(x)=1/(1+exp(−πx/k)) on the entire signed line. Let Q be time restriction after inverse Fourier transformation. There are unit smooth compactly supported window waves g of either sign of

    Y(g)=∫ x V(x) |Q* g(x)|² dx.

Here Q* g denotes the Fourier transform of the zero extension. To prove this, the range of those transforms before normalization is dense in L²(w dx) for w=(1+|x|)V(x). Indeed any orthogonal vector h gives the tempered distribution H=w h whose inverse transform vanishes on the window. Put B=H/(1+x²). Cauchy–Schwarz gives B in L¹, with an exponential moment on the negative half-line of every rate below π/(2k). Its inverse transform b(t) with kernel exp(−ixt) is continuous on the real line and analytic in the lower strip of that width by dominated differentiation on compact interior sets. On the window (1−∂²)b=0 in distributions, so b agrees there with a linear combination of exp(t),exp(−t) (integrate the two first-order factors). Subtract that entire function. The continuous zero boundary values permit reflection across the open interval: extend by conjugation across it, with analyticity by splitting triangular contours at the interval and continuity. The identity theorem gives zero difference throughout the strip. On the full real line b is bounded, forcing both coefficients to vanish. Fourier uniqueness gives h=0. Approximating nonzero test functions supported inside either signed half-line now proves the assertion by continuity of Y in that norm. This density does not bound the unweighted cost of approximation.

Choose two such window waves of opposite sign and normalize their straight interpolation g_t, 0≤t≤1. Opposite signs preclude collinearity. This compact path has a finite common RMS bound D_*(k)=max ||g_t'|| and v_t=∫V|Q* g_t|² has strictly positive minimum. Neither bound is claimed uniform in k. The path is fixed before taking the low-energy limit.

## THB2 · PROVED · Exact net energy and charge

Keep the exact q of TSR2, of order 1/L at e decreasing to zero. Start with occupied memory and the thermal line. Use one number-preserving plane rotation into f=Q* g_t with p=q/v_t and d=1−√(1−p), then encode the phase by a memory rotation. For small enough e this is defined uniformly. It belongs to the finite-rank signed analogue of PRC1 with absolute energy weights. The port occupation change has diagonal

    Δ(x)=(2d V(x)−d²v_t)|f(x)|².

Its integral is q. Its net energy is E_t=2d Y(g_t)−d²v_t X_t with X_t=∫x|f|², uniformly bounded in absolute value by D_*. Thus E_t/q=Y(g_t)/v_t+O(q) uniformly. As e/q tends to zero, continuity gives a t(e) with E_t=e exactly, using a known source design independent of the unknown phase. Negative energies label electrons below the chemical potential. Filling existing thermal vacancies there reduces excess energy.

This construction can be charged the very same finite detector bound D≥D_* on the positive-source side of PRC4. It requires a prescribed temporal mode and access to both energy signs. It is not a realization of a causal emitter or a hard band cutoff.

## THB3 · PROVED · Sharp leading phase information

First take ideal transmission. The matched aperture mode g_t reads the entire prepared f because Q* is isometric and QQ*=I. Before exchange the reduced memory and f are an occupied mode and an independent mode of vacancy v_t. Entanglement of f with discarded modes does not change this two-mode calculation. With probability 1−v_t both modes are occupied. With probability v_t the one-charge block is the pure superposition with amplitudes √(1−p) and exp(iα)√p. Balanced quadrature counts therefore have exact information

    J_pair=4v_t p(1−p)=4q(1−q/v_t).

For every preparation with the same memory occupation 1−q and phase encoded solely by its occupation projection N, any record has information at most 4q(1−q). Indeed in a cyclic vector representation center the generator by its mean, differentiate the rotated vector and use Cauchy–Schwarz on each effect square root. Summing bounds the information by four times the squared derivative norm, the variance times four. The argument works on the full CAR algebra and after any phase-independent channel. Independent copies add directional variances, bounding collective records. Consequently the signed optimum is asymptotic to 4q even for one captured mode at some fixed finite RMS cost. The exact finite-q optimum remains open.

For fixed matched transmission η>0 with ideal memory, the measured mode mixes with a thermal counterpart of vacancy v_t. Its output vacancy is (1−ηp)v_t and squared coherence η p(1−p)v_t². By the determinant formula its one-charge weight is v_t+O(q), hence J_pair∼4ηq uniformly. This is an achievable coefficient only when η<1. The ideal upper bound remains valid. For fixed D≥D_* the positive-only optimum in PRC4 is of order eL, whereas this signed strategy yields order 1/L. Even unrestricted positive local information of order e L log(log L) at fixed k is smaller by a diverging factor.

With ideal transmission and common unknown stable phase offset, CSP3 periodic integration using the projection variance bound and CAI3 quadrature with balanced pilots give optimal squared chord risk asymptotic to 1/(N_trials q) if N_trials q diverges. Phase is relational. Neither marginal alone reveals it. The result is not a fixed-shot guarantee.

## THB4 · NO-GO · Net work as a full resource price

The signed strategy uses gross spectral transfer G=∫|x| |Δ(x)| dx of order q. Indeed G/q differs by O(q) from ∫|x| V |f|²/v_t uniformly by the moment bound. The latter is continuous and strictly positive on the compact path. The positive and negative parts of xΔ each integrate to (G±e)/2. Thus the ratio G/e diverges. G is a diagnostic of cancellation, not an assertion about electrical dissipation.

Moreover the initially pure memory ends locally with binary entropy −q log q−(1−q) log(1−q) in natural units. The unitary preserves total charge, while a fresh occupied memory each round is an input resource. No reset energy follows from marginal entropy alone without a bath model, a memory Hamiltonian and rules for correlated side information. At k=0 the negative contribution from filling thermal holes disappears: V=0 below zero, so Δ≤0 there and xΔ≥0. The sign bracket fails. There is no contradiction with positive-orbital passivity or a new uncertainty principle.

Next compare signed and positive preparation at equal gross spectral transfer as well as charge. A sharp result must control how coherences and redistribution affect that price, independently of the cancellation used here.
