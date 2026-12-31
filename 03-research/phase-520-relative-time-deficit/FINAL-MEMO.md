# CLOSED · Full relative time is strictly deficient

## Record check

[519-1](../phase-519-relative-arrival/FINAL-MEMO.md) reopens with unrestricted processing of the time difference. [Search](bibliography/). Priority OPEN. Edge intervals, autocorrelation test and alternative chirped input were selected after design. Use the exact EFC1 family, d=16, synchronized product inputs, no loss, one pair and circular success radius π/d. The comparator is the fixed canonical time measurement with arbitrary classical processing, without coherent preprocessing.

## RTD1 · PROVED · Even supplying total energy leaves a deficit test

Let E be the envelope energy sum and z the time difference. Jointly measure E and the canonical Fourier coordinate of x in each total-energy fibre, by zero extension of the allowed first-energy interval. Write

    f_j(E,x)=1_{cell j}(x) ψ₀(x) h(E−x),
    b_j(E,z)=∫ exp(ixz) f_j(E,x) dx/(2π),   a_j(E)=‖f_j(E,·)‖₂.

Use dx/(2π) for the frequency norm and dz for its Fourier image. The joint density with respect to dE/(2π) dz is |Σ_j exp(ijθ)b_j|². Its z marginal is the exact unwrapped relative-time law: in the two-time Fourier amplitude substitute t₁=t₂+z and integrate out t₂ by Plancherel. Thus any classical relative timer, including randomized and lossy postprocessing, can be simulated from this larger record.

Let V be the unrestricted invariant optimum of [EFC2](../phase-518-energy-fibre-control/FINAL-MEMO.md). For an arbitrary reported angle φ(E,z), integrating under a uniform prior on θ gives conditional score contribution

    (1/d) Σ_{j,k} sinc((j−k)/d) exp(i(j−k)φ) b_j conj(b_k).

Replacing cross terms by absolute values bounds this expression also for randomized decoders. The sinc weights are strictly positive. Hence worst success is at most V minus

    (1/d) Σ_{j,k} sinc((j−k)/d) ∫ a_j a_k (1−B_jk) dE/(2π),

where B_jk=∫|b_j b_k| dz/(a_j a_k), with zero contribution for absent cells. Every term is nonnegative by Cauchy–Schwarz. The difference measures distinguishability of the normalized timing profiles of different cells inside an energy fibre. Vanishing of this test alone need not align their phases.

## RTD2 · PROVED · A nonzero gap for the original trapezoid

For a rightmost partially occupied cell j set E=−π+(j+t)Δ−6π/5, 0<t≤1/2. The support of f_j has width tΔ. For every l from 3 to j the cell j−l sees only the reference plateau: in fractional coordinate r in [0,1] the reference argument there is −6π/5+(l+t−r)Δ with 8/5≤l+t−r≤88/5. Thus a_{j−l}=1/√(dγ). On cell j the linear rise has relative amplitude (t−r)/(8/5) for 0≤r≤t. Since sin(πr)≥2r there,

    a_j ≥ √(8/30) t^(5/2)/[(8/5)√(dγ)]

by integrating r²(t−r)². Also |dE|/(2π)=dt/d.

The characteristic function of each normalized timing density |b|²/a² at Δ/2 equals the normalized cell autocorrelation at half a cell. For j it is zero by support. For j−l it is 2∫₀^{1/2} sin(πr)cos(πr) dr=1/π. Thus the L¹ distance of these densities is at least 1/π. Factoring their difference into sum and difference of square roots and applying Cauchy–Schwarz gives distance ≤√(8(1−B_jk)). Consequently 1−B_jk≥1/(8π²).

These E intervals are disjoint for different j and entirely negative. By reflection the opposite edge contributes equally at positive E. Include both index orders as well. The deficit is at least

    4 Σ_{l=3}^{15}(16−l)sinc(l/16) · [√(4/30)/28]
        / [16³ γ (8/5) 8π²].

The bracket integrates √(8/30)t^(5/2) through 1/2. The [rational check](checks/deficit.py) uses the RATX2 sine polynomial and gives [strictly above .000005898](experiments/deficit.txt). This is a lower bound on the score gap, not a measured difference or an estimate of its actual size. V is the ideal fibre optimum, not the lower bound .540332 from the restricted EFC3 implementation.

## RTD3 · PROVED · Chirp stress test with a changed reference

Keep the spectral density but replace h(y) by exp(iBy²/2)h(y) for known B>0. This is a different preparation. The fibre norms and V are unchanged. A known inverse reference phase commutes with energy, so the invariant receiver can still obtain success above .540332. The bare timer need not preserve that performance.

For fixed E put f=ψ_θ(x)h(E−x) without chirp. Change coordinates z=B(E−u). Completing the square makes the joint density relative to dE/(2π) du/(2π) equal to |U_B f(u)|², where

    U_B f(u)=√(B/(2π)) exp(−iπ/4) ∫ exp(iB(x−u)²/2) f(x) dx.

This unitary has ordinary Fourier multiplier exp(−iξ²/(2B)): multiply the kernel first by exp(−δ(x−u)²), evaluate the Gaussian transform with parameter δ−iB/2, and send δ down to zero. Its multiplier modulus is ≤1, giving L² convergence by dominated convergence, and the integral converges pointwise for these compactly supported inputs. From |exp(−iv)−1|²≤min(4,v²)≤2|v| we obtain

    ∫ ‖U_B f−f‖² dE/(2π) ≤ (64+5/(γπ²))/B.

Indeed the squared derivative integral in x is the sum of the two packet derivative energies. The cross term vanishes by ∫h h′=0. By factoring squared moduli and Cauchy–Schwarz, total variation to the θ-independent density |f|² is bounded by the square root of the right side. Arbitrary classical decisions therefore have worst success ≤1/d plus that square root. For B=10000 this is below .1435, giving an invariant advantage above .3968 in this changed experiment.

The physical cost is substantial: the reference second time moment increases by B²∫ y² |h(y)|² dμ(y). No finite-aperture advantage is inferred. An energy-diagonal compensator could simply remove the chirp before timing. This stress test excludes that operation from the bare timer. It is not a lower bound against optimized passive filters.

## OPEN

Can passive, energy-dependent preprocessing followed by relative timing close the original small gap? A hardware claim requires strict resource accounting for phase compensation, time response and the fibre measurement.

