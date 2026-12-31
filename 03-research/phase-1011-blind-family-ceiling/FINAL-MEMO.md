# CLOSED · A finite-risk obstruction for blind edge sidebands

## Record check

[1010](../phase-1010-blind-plane-separation/FINAL-MEMO.md) route 1010-2 reopens with optimized splitting and arbitrary odd pulses. [1009](../phase-1009-occupied-plane-order/FINAL-MEMO.md) OPO4 supplies the paid rival. [Design](DESIGN.md), [search](bibliography/), [certificate](checks/family.py), [receipt](experiments/family.txt). The enlarged pulse class and numerical bounds were chosen during analysis. Independent proof and priority audit pending.

## BFC1 · PROVED · An experiment bound for all blind pairs

Retain the continuous mixture θ of [999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md), one independent excitation per signal trial. For any two binary counters with both marginals independent of θ, the four probabilities are affine in θ by linearity in the source state. Their derivatives in order 00,01,10,11 are (g,−g,−g,g). The total variation between endpoint laws is therefore 4|g|. This fact does not assume Wick factorization.

For fixed disclosed nuisance let γ dominate every available 4|g|, with γ≤1. A stronger experiment reveals an independent label with mean θ and values ±1 with probability γ, otherwise an erasure. Indeed subtract the componentwise minimum of the two endpoint laws from each. The two residuals have mass 4|g|. Thin the reveals to that probability, sample the corresponding normalized residual on a reveal and sample the normalized common part otherwise. Omit zero-mass branches. The resulting kernel works simultaneously for every θ. It composes by conditioning on the simulated history even for adaptive settings and stopping at a fixed budget. Calibration trials independent of θ can be simulated directly. This assumes no coherent storage of the unmeasured field across trials.

A reveal contributes Fisher information 1/(1−θ²), so N trials have at most Nγ/(1−θ²). Equivalently one can lower-bound risk directly in the stronger experiment. The cos² prior of OPO4 on [−a,a], 0<a<1, gives worst mean squared error at least

    1 / (Nγ/(1−a²) + π²/a²).

This uses the full record, not just coincidence frequency. The unknown parameter is the continuous mixture weight in signed coordinates, not the individual label.

## BFC2 · PROVED · Infinite-dimensional family and slope budget

Use the filled negative sea, zero timing error, duration 12 and η=0.8, a single allowed nuisance point for a minimax lower bound. In y=t/6 suppress the common carrier exp(2it). Write a₀=(1−y²)³, b=12y²a₀. Allow real x,y₁,z and any real odd L² function h on [−1,1]. The two rows in physical time are

    [x a₀ + y₁ a₀ cos(2t)]/√6,      [z b + h]/√6.

For an arbitrary splitter fraction λ∈[0,1], impose squared norms ≤λ and ≤1−λ respectively. These are the two independent capture arms of BPS3, including every such splitter and all loadings. Allow fresh choices on every trial without response, slew or calibration penalties. This relaxation includes the original settings. It does not cover general coherent two-port processing. Both marginal counts are blind because the signal envelopes are real even.

Let N₁,N₂ denote the two row energies. In the notation of BPS1 the determinant obeys

    |J| ≤ 6(46|x|+1.4|y₁|)|z|/(2π·220).

Indeed the odd term has zero overlap with either orbital. The two unnormalized cosine-transform determinants for a₀ versus b and a₀ cos(12y) versus b have absolute values below 46 and 1.4. The product of spectral norms exceeds 220. The certificate reuses the BPS3 Taylor errors of 0.001 for the first determinant and 0.002 for the difference. Relative to BPS3 the two 1/√6 factors divide the time prefactor by six.

For the imaginary sea entry, only h contributes against the real spectrum of the first envelope. On negative physical frequencies the normalized a₀ component has norm below 0.027 by the BPS3 fourth moment. The cosine component has norm below (0.585+0.027)/2=0.306 by its two translated spectra. The centered Fourier energy of a real odd function is even, hence the negative physical part has norm at most ‖h‖/√2. Thus

    |Im B₁₂| ≤ (0.027|x|+0.306|y₁|) ‖h‖/√2.

The certificate integrates the squared profiles, bounding cosine terms at 12 and 24 by the degree-111 expansions with uniform error below 10⁻¹². Using 2|xy₁|≤x²+y₁² and even-odd orthogonality gives

    N₁ ≥ 0.67 x²+0.33 y₁²,     N₂ ≥ 1.15 z²+‖h‖².

Write W=diag(0.67,0.33), p=(46,1.4), q=(0.027,0.306). The product of the two linear forms in absolute coefficients is at most 17 N₁. To see this whiten by W and use the largest eigenvalue of the symmetrized outer product of P=W^(−1/2)p and Q=W^(−1/2)q. It equals (P·Q+‖P‖‖Q‖)/2 by applying the matrix to the sum and difference of their unit vectors. The certificate bounds it below 17. Also |z| ‖h‖≤N₂/(2√1.15) and N₁N₂≤1/4. Thus the detected absolute slope η²|J Im B₁₂| is bounded above by

    G = (16/25)·6·17 / (2·3.14·220·2·1.07·1.41·4)
      = 34000/8685083 < 0.004.

The opposing concentration requirements are explicit: the even component must overlap the excitation while the odd component spends capture energy on the sea.

## BFC3 · NO-GO · Paid comparison

Take a=0.3, γ=4G and N=100000 in BFC1. The exact receipt gives worst squared loss above 0.00053 for every adaptive receiver in BFC2, even with all nuisance disclosed and all trials available for science. In contrast OPO4 achieves worst squared loss below 0.00047 for the tapered plane with one count per trial, 1024 monitor records, 800 orientation trials and 49088 matched blanks included. It works on the same filled sea and over the larger stated nuisance class. The fixed-budget inequality holds even though the blind sidebands can identify θ asymptotically. No conclusion about mean absolute loss follows by comparing these two numbers.

## OPEN · Next dependency

This rules out improving the benchmark by optimizing only the odd reference, splitter, sideband amplitudes and classical adaptation in this family. It does not settle arbitrary even profiles or joint loading into coherent ports. Next test a basis-independent slope ceiling allowing both even envelopes to vary, or identify which constraint must change. This is neither a universal causal bound nor an experimental realization.
