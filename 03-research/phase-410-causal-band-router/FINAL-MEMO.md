# CLOSED · Causal finite-delay tomography

## Record check

[409-1](../phase-409-passive-band-tomography/FINAL-MEMO.md) reopens for realizability. [Search](bibliography/). Priority OPEN. Keep PBT1's ideal excitation selection, linear dispersion, prepared translated rectangles and port-resolved detector including thinning. Replace the step splitter and allow a classical clock shift. The delay lines below are continuous-time transfer elements. Absolute preparation time, exact constant mixers and synchronization apart from the stated shift remain model assumptions. [Exact check](checks/).

## CBR1 · PROVED · Finite passive dilation with linear phase

Let x=(E−E₀−Δ/4)/(nΔ) modulo one. The nth-root centers j/n have occupied half-width 1/(4n). Let h(x) be the real PBT1 column h_j on the Voronoi arc nearest j/n. It has norm one. Convolve it on the circle with the probability kernel proportional to

    |(1/L) Σ_{k=0}^{L−1} exp(2πikx)|^(2r),     L=4n, r a positive integer.

The resulting vector H has norm at most one and Laurent degree D=r(L−1). On |x|≤1/(2L) the normalized geometric sum has modulus at least 2/π by the sine chord bound. On 1/(4n)≤|x|≤1/2 its modulus is at most 1/(L sin(π/(4n)))≤1/sqrt(8) by the chord on [0,π/4]. Hence the normalized mass outside the guard is at most L(π²/32)^r. Only this part can mix different columns on the occupied bands. Thus

    sup_bands ||H−h||₂ ≤ ε_f = 8n(π²/32)^r.

With z=exp(2πix), z^D H is a causal polynomial of degree ≤2D. The nonnegative trigonometric polynomial 1−||H||² has order ≤2D. Append one unobserved output equal to its polynomial spectral factor. The [TPR1 factor and peeling proof](../phase-284-three-path-router/FINAL-MEMO.md) gives a unitary cascade on n+1 rails with at most 2D rank-one delay sections, each of duration T/n and a fixed phase for the energy origin. Only n rails are monitored. The multiplier z^D shifts the intended waveform by DT/n since the time kernel has negative exponent. Shift the aperture accordingly. Maximum path delay is 2DT/n. No negative delays, time reversal or control based on input energy is used. The dump rail restores passivity, and its loss is included in null.

Some delay is necessary for this approximation task. In a serial cascade of constant unitaries and projected delays of summed duration S, the operator change between two energies is bounded by S times the energy difference divided by ℏ by telescoping. Across the neighboring edges of bands zero and one (gap Δ/2), the ideal monitored vectors differ by at least sqrt(2−2b) even with arbitrary common phases at the two energies, since their inner product has modulus b. Therefore S/T≥(sqrt(2−2b)−2ε_f)/π. This is not a lower bound for all possible tomography.

## CBR2 · PROVED · Stability of the complete response

Allow an independent random time origin displacement of absolute value at most J T, with fixed law. Use the displaced clock both for the aperture and all within-window decisions. After removing a global phase at the midpoint of the occupied energy span the multiplier changes by at most π n J by |exp(ix)−1|≤|x|. This argument uses translations of the entire waveform, not Lipschitz continuity of a bin indicator. An adversary moving individual time stamps independently of any common clock translation is outside the bound.

Write ε=ε_f+π n J. Before aperture measurement the ideal and actual monitored one-particle maps are contractions at operator distance ≤ε on the prepared subspace, by the uniform band estimate and Plancherel. Let A₀ and A be their linear maps from n-by-n Hermitian input matrices to the n² retained probabilities at unit efficiency. For every Hermitian X,

    ||(A−A₀)X||₁ ≤ 2 ε ||X||₁ ≤ 2 ε sqrt(n) ||X||_HS.

Indeed subtract the two output operators by changing one contraction at a time and use trace-norm contraction of the final submeasurement, then average shifts. All clicks including rejected ones use the same classical rule.

By PBT2–3 each column of A₀⁻¹ has Hilbert–Schmidt norm at most

    L₀ = 3 sqrt(n) (π/2) sqrt(2n−1)/c,   c=2/5.

A unit letter enters at most 2n−1 harmonics counting conjugates and each Fourier divisor costs at most π/2. Also Tr(A₀⁻¹ y)=Σ y_j/c. Thus β=2 ε sqrt(n)L₀<1 ensures invertibility by the geometric series on the letter space for I+(A−A₀)A₀⁻¹. The actual inverse columns have norm ≤L₀/(1−β) and absolute trace ≤1/[c(1−β)]. This proves injectivity for each **known** response since A⁻¹ applied to the probabilities yields ηρ. Its trace gives η. A simple accepted fraction alone no longer suffices.

## CBR3 · PROVED · Finite cost and mismatch

Assume N iid shots with η≥η_min>0. Apply A⁻¹ to unconditional retained frequencies with null contributing zero. Denote the result by X̂ and clip its trace into [η_min,1] to give η̂. Project X̂/η̂ onto density matrices in Hilbert–Schmidt norm. Before normalization X̂ is unbiased, and each shot has nonzero contribution with probability at most η(c+2ε). Bounding second moments by the column bounds and using the triangle inequality in root mean square gives

    RMS_HS ≤ (L₀+1/c) sqrt(η(c+2ε)/N) / [η_min (1−β)].

Indeed the numerator error after division is bounded by ||X̂−ηρ||_HS + |η̂−η| since ||ρ||_HS≤1. This preserves order n²/N for squared risk at fixed β below one and fixed positive efficiency floor. The sufficient serial depth is O(n log n) for J=1/(1000 n³), by the exponential ripple bound and L₀=O(n). The jitter contribution to β is bounded by 3π² sqrt(2)/(1000 c sqrt n)<1/4.

If only the error envelope is trusted, use A₀⁻¹ instead. The same argument with ideal column bounds adds bias at most 2εη(L₀+1/c) before division. Hence

    RMS_HS ≤ (L₀+1/c) [sqrt(η(c+2ε)/N)+2εη] / η_min.

This permits common uncertainty without claiming exact inversion of an unknown apparatus. A sufficient mismatch scale for shot-order performance is ε=O(N^(−1/2)) in addition to the conditioning budget.

The [receipt](experiments/causal.txt) uses η=η_min=.8 and N=100000 for the **calibrated** squared error. For n=3 it gives 198 sections, aperture shift 33T, maximum delay 66T, J=1/27000 and upper risk .016186. These are constructive sufficient costs, not minimal clock requirements. They charge no characterization shots for A. They do not assert a hard Fourier cutoff, controllable delay accuracy in a device, or a macroscopic gain over all competitors. The infinite temporal tails of the input rectangles also prevent assuming independent trials at spacing 66T solely from the network delay.

## OPEN

Price acquisition of A itself using specified source standards and shots. Test whether the channel structure permits fewer calibration degrees of freedom than arbitrary measurement tomography, especially with unknown band phases.
