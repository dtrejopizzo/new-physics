# CLOSED · A phase absent from both bare densities

## Record check

[529-1](../phase-529-affine-clock-code/FINAL-MEMO.md) reopens with an incoherent mixture of interleaved ladders in one signal rail. Keep ACC1 reference, carrier, phase score, losses and units. [Search limits](bibliography/). Priority OPEN. The mixture, sorter and duration are post-design. This is a mixed-state identifiability theorem for a known family. There is no claim of pure-state phase retrieval or a sea mechanism.

## MAR1 · PROVED · Fixed marginal densities

Set d=256, δ=1/(4d), w=δ/(8d), β_q=2πq/d. Use the normalized cosine f of width w from [CEC1](../phase-523-coded-energy-comb/FINAL-MEMO.md), with Fourier envelope F and negative exponent. In each independent trial discard the label q uniform on 0,...,d−1 of the signal

    ψ_{q,θ}(x) = d^(−1/2) Σ_{j=0}^{d−1} exp(ij(θ+β_q)) f(x−δ(j+q/d)).

The density operator is the equal mixture of these d orthogonal vectors. The reference is independent. No copy of q is given to the apparatus. Absolute energy is positive with the common carrier. All d² cells are disjoint. Consequently the energy density is the sum of their squared envelopes divided by d². In time, the q-dependent translation gives only a common phase within each component. The intensity is |F(t)|² times the Fejér kernel of θ+β_q−δt. Every nonconstant harmonic vanishes on averaging q. Thus even pointwise time intensity is exactly |F(t)|². Every classical record of separate bare arrival or energy measurements on fresh copies is phase independent, including adaptive choices between them. This statement excludes resolving energy sectors and then time on the same particle. Uniform random guessing attains the minimax arc score 1/d by prior averaging.

Within this translated common-envelope offset construction, exact blindness requires every offset moment of orders 1 through d−1 to vanish, by the nonzero Fejér coefficients. At least d distinct offsets are necessary: the d vectors with entries √p_q exp(ijβ_q) indexed by q for each j are orthonormal. At equality the square matrix is unitary, forcing uniform weights by row norms and equally spaced phases by the geometric row inner products. This is not a general rank lower bound outside this construction.

## MAR2 · PROVED · A forward-only passive record

Use d equal arms m=0,...,d−1 with delays D+τ_m, where D=10⁹ and τ_m=2π(m−(d−1)/2)/δ. All are positive. Compensate carrier phases. Use inverse Fourier recombination into ports p with entries exp(−2πimp/d)/√d. At x=δ(j+q/d)+r the arm sum apart from exp(ixD) is

    exp(−iπ(d−1)(j+q/d)) A_{p−q}(r),
    A_b(r)=d⁻¹ Σ_m exp(iτ_m r−2πimb/d).

Thus each port has a common narrow envelope F_b, the Fourier transform of f A_b. Given q the joint density at p and signal arrival t is

    |F_{p−q}(t−D)|² K_d(θ+β_q−π(d−1)−δ(t−D)),

where K_d(z)=|Σ_{j=0}^{d−1} exp(ijz)|²/d. Because w<δ, folding each squared envelope modulo 2π/δ gives uniform mass by ACC2. Hence port probabilities m_b=‖f A_b‖² are phase independent and sum to one. Correct routing probability m₀≥1−ρ follows from the arm variance bound

    1−|A₀(r)|² ≤ r² Σ_m τ_m²/d ≤ π²/(12·64) = ρ.

The port and the bare arrival are separately blind. Even arrival after the sorter with ports erased is blind by summing over b and then q. Their correlations need not be.

On joint survival form s=t−u+ε, where u is reference arrival. As in ACC3 take an input-independent clock error with rms ≤1/2, allowed to correlate with u but independent of q, signal, seed and phase. Round

    Y = δ(s−D)+π(d−1)−β_p

to the nearest of the d equally spaced angles shifted by the shared L=128 seed of ACC2. Keep only the rounded index given the seed. Outside 0≤s<2D use one default index. In the unwindowed comparison the correct port gives exactly the ACC2 score lower bound p_clock for the narrower cells since folding is exact. Incorrect ports contribute nonnegative success. This does not require knowing which events were routed correctly.

## MAR3 · PROVED · Finite-window separation

Write a for the normalized outgoing signal before the timer mask. Its rms time about D is at most π/w+πd/δ by the weak derivative norm on disjoint cells and the largest additional delay, using unitary recombination. This holds for any normalized superposition of the cells since all have identical derivative norm and zero boundary traces. Including u and ε costs at most 3/2 more by the rms triangle inequality. The outside probability is at most

    b = ((π/w+πd/δ+3/2)/D)² < 0.000055.

For B(z)=16z/25+9/(25d) the [check](checks/masked.py) uses the rational bounds of ACC2–3 and OBB1. It gives worst score B((1−ρ)p_clock−b)>0.382601. Giving q even to the port-only comparator leaves the within-ladder gaps kδ−w unchanged. Its uniform-prior ceiling at speed 0.004 is therefore

    B(1/d + 2/d² Σ_{k=1}^{d−1}(d−k) min(1,0.008/(kδ−w))) < 0.143055.

The [receipt](experiments/masked.txt) certifies a gap above 0.239547. The port-only comparator excludes classical access to the signal timestamp. The new receiver itself is passive. At zero speed the integrated port record carries no phase, so the ACC3 counting argument still excludes seven timing bits for 0.327108. Eight suffice with the independent seed and the port used in computing the index. This excludes internal timer, path and seed costs from the retained bit count.

## MAR4 · PROVED · Stable continuous identification

Let Z be the unit complex number of the reported angle, using independent uniform fallback on flagged loss. First remove the window and condition on survival. Averaging the rounding grids is convolution of the Y density with a width 2π/d box followed by equal sampling over dL points. Explicitly each grid point contributes its exponential times the probability of its centered cell divided by L. Since the density has degree d−1, multiplying the box-smoothed density by the first exponential gives degree at most d<dL. The grid sum therefore integrates exactly. The mean is C exp(iθ), with

    C = (1−1/d) sinc(1/d) E exp(iδ(ε−u)) Σ_b m_b exp(−iβ_b).

Here b in the sum denotes a port difference. The modulus is bounded below by replacing the expectation with 1−(3δ/2)²/2 and the sum with 1−2ρ, by the cosine and triangle inequalities. The clock law must be fixed across θ.

A small uniform error alone would not ensure injectivity. Differentiate the unnormalized outgoing vector for each q with respect to θ. Its norm is ≤d−1 and the same tail estimate applies after normalizing it, since differentiation only reweights cells. On the outside event the two reports differ by at most two. Differentiating their integrated difference therefore costs at most 4(d−1)b by Cauchy–Schwarz on the restricted vectors, including reference and clock variables. Here b again denotes the tail bound. This differentiation is legitimate for a finite trigonometric vector and a bounded θ-independent reporting rule. For circular distance r≤π the first-harmonic chord is at least 2|C|r/π. Consequently the actual mean μ obeys

    |μ(θ)−μ(θ′)| ≥ (16/25)(2|C|/π − 4(d−1)b) r > 0.359 r.

An initial D=200000000 made this derivative certificate negative. Increasing D to 10⁹ recovers a positive bound. This is a sufficient delay, not an optimal one. For independent trials with a known mean curve, nearest-curve projection of the sample mean has expected squared circular error ≤4/(0.359² N): its fitted mean is within twice the sampling error of the true mean by minimality, and |Z|=1. Choose the least minimizing angle on the compact parametrization for ties. The error rate presumes calibration. A drift that rotates the unknown mean curve can confound the phase.

## OPEN · Interpretation and next dependency

The source embeds a randomly offset phase in spectral sectors of the same electron. Summing over sectors cancels the phase, and the stationary delay network approximately reads the sector while retaining within-sector interference. The result neither identifies an arbitrary density operator nor implies sharp joint energy and arrival values. Ideal coherence over long delays, accurate carrier compensation, a fresh uniform mixture and the independent reference are charged assumptions. No novelty or device verdict follows. Next price calibration of the mean curve and test phase identifiability against unknown timing origin and preparation drift.
