# CLOSED · Streaming signed matchings with bounded coupling

## Record check

[666-1](../phase-666-growing-aperture/FINAL-MEMO.md) left mode access unpriced. Extend [453](../phase-453-local-scattering/FINAL-MEMO.md) from isometries to weighted gated rows. [Search limits](bibliography/README.md). Chunk sizes, pooled calibration and the common-clock comparison were selected during analysis. [Checks](checks/stream.py), [receipt](experiments/stream.txt) test scheduling only.

## STM1 · PROVED · Capture the effect instead of sorting the band

Use GAP1's single excess electron with vacuum in unused rails and dimensionless retarded time Wt. All derivatives below refer to the carrier-removed frame. For a≥2 replace Q by a real multiplier q supported on the aperture, one on the middle half, tapering linearly to zero at the ends. Then |q'|≤1 almost everywhere. For τ=PqρqP the GAP2 splitting gives squared HS bias ≤16M²/a² because (1−q)² is supported outside the middle half.

Take a Hermitian matching contraction H of rank ≤2u in the incident band. Draw a fair sign b and let E be the positive part of bH. In its positive spectral subspace of dimension l≤2u write eigenvalues μ_j and orthonormal band packets f_j in time representation. For fixed 0<η<1 define a column

    R_j(t)=√(η μ_j) q(t) conjugate(f_j(t)).

Its integrated outer product is at most ηI by orthonormality and contraction. By Bessel applied to the Fourier evaluation and derivative kernels on the normalized band, Σ|f_j(t)|²≤1/π and Σ|f'_j(t)|²≤1/(3π). Thus ‖R‖≤A=√(η/π), ‖R'‖≤B=A(1+1/√3), independent of rank and window length.

At one point on a chiral line use l initially empty levels x with drive v and input y,

    x'=−vv* x/2+v y,    y_out=y−v* x.

Differentiation gives norm flux |y|²−|y_out|² and substitution of y_out gives a backward inverse. Solve U'=RR* U^(−*)/2 backward from terminal I and set v=U^(-1)R. Then UU*=I−∫_t^end RR*≥(1−η)I, giving bounded inverse and global continuation by the ODE on invertibles. Since U'=Uvv*/2, terminal x equals ∫R y for zero initial x. Thus the probability of any stored electron equals η Tr(Eτ). Empty positive subspaces simply idle. Writing c=A/√(1−η),

    ‖v‖≤c,    ‖v'‖≤B/√(1−η)+c³/2,
    ∫‖v‖²=−log det(U_start U_start*)≤l log(1/(1−η)).

The derivative follows from v'=U^(-1)R'−vv*v/2 and the action from the log determinant derivative. Physical peak and slew scale by √W and W^(3/2) respectively. For fixed W both bounds are independent of N. This is a slew bound, not strict Fourier support of the control.

## STM2 · CONDITIONAL · Binary charge readout and paid standards

Assume a nondestructive binary total-charge meter on the l-level bank with fixed click probabilities e on one electron and f on vacuum, Δ=e−f≥δ>0. A model realization couples total number (norm one on the accessible sectors) to a dual-rail Y pointer with a fixed π/2 area, starting in rail zero. On the occupied sector this maps the pointer to rail one up to phase. A triangular pulse of fixed duration with fixed area has finite peak and slew; use an independent noisy rail meter. This assumes a common capacitive interaction and size-independent read time. Pad the bank to the largest size across all settings. Swap into a fresh empty bank by simultaneous disjoint hopping pulses of area π/2 and discard the old contents. This costs a constant duration at bounded one-particle operator norm and O(l_max) parallel connections, with a fresh sink and pointer supply per trial. No exact emptying by finite-action decay is assumed.

For physical click Y, the score 2bY/η has mean Δ Tr(Hτ) by subtracting spectral parts. Use n₀ fresh occupied and n₀ vacuum bank standards, clip the difference of click averages to the interval from δ to one, and divide scores by this estimate. Calibration squared error is ≤1/(2n₀) by independence. The same drift-free Δ is required throughout. For a randomized matching sign times the score averaged over n visits the conditional variance after division is ≤4/(η²δ² n). The conditional mean is the target entry component times Δ divided by the estimate. Across all kept entries the squared bias from calibration is therefore ≤1/(2n₀δ²) in expectation since ‖τ‖_HS≤1. Reflect and symmetrize before this comparison. No assumption of independent entry errors is needed.

## STM3 · PROVED · A logarithmic squared memory budget suffices in this model

Use D=2^L and the dyadic upper blocks r=2^i≤s with rs≤D of GAP2. For each of s cyclic matchings split its rows into chunks of u=min(r,m), with m defined below. To fix the schedule unambiguously take

    m=4^(floor(log₂(L+1))+1),   (L+1)²<m≤4(L+1)².

Each chunk's signed partial permutation has rank u. Its Hermitian real and imaginary parts have rank at most 2u and norm at most one. For each part randomize the signs independently on each visit. Multiplication by a given sign isolates that entry by zero cross moments as in GAP2. Every ordered entry occurs once per quadrature before repetitions.

Set h=2^ceil(log₂(u)/2), and allocate n=floor(Nh/(20D)) visits per chunk per quadrature from N live copies. The weight sum Σ s(r/u)h over blocks is at most 10D. Indeed rows r≤m cost at most 8D by GAP2's geometric sum. For r>m the sum over s at fixed r costs ≤2D/√m because h=√m. There are at most L+1 such row groups. Hence 2Σ s(r/u)n≤N. If N≥40D, n≥Nh/(40D), and

    Σ rs/n ≤ (40D/N) Σ s(r/u)h ≤ 400D²/N

by u≤h². Quadratures and reflection increase the variance sum by at most four. The omitted squared mass is ≤(4M²/π²)²/D² by GAP2. Combining the taper bias, calibration, variance and the trace completion of GAP2 yields squared HS risk

    O_M,η,δ( D^(−2) + a^(−2) + D²/N + 1/n₀ ).

Take D the largest power of two ≤N^(1/4) and n₀=ceil(√N). The bank has at most 2m active levels and can also be capped at twice √D. Ideal waveform synthesis is precomputed for the random settings. Continuous precision and classical program storage have not been priced.

## STM4 · PROVED · Common-window clock converse

Charge elapsed dimensionless time Z, including nonoverlapping equal centered apertures for all live trials. Require at most fixed k≥2 outputs per live copy and classical feedback only. Assume independent preparations, constant overhead per standard and per live trial (or at most a constant times 1+a), including the STM2 resources and a streaming source. For fixed W,M,η,δ the optimal squared HS risk in this model has order Z^(−2/5).

Indeed take N comparable to Z^(4/5) and a comparable to Z^(1/5), with small enough constants for the budget. STM3 gives the upper bound. For the converse fix the common aperture before observing data. If planned N≤Z^(4/5), GAP4 gives the statistical bound even with whole-line access (pad to the threshold). Otherwise 2aN≤Z implies a≤Z^(1/5). Give the receiver this larger half-window Z^(1/5). For N bounded by a constant times Z the delayed packets of GAP5 have vanishing N-copy distinguishability there, with squared separation of order Z^(−2/5). For this last step require a positive fixed minimum per-shot handling time, so N=O(Z). Independent calibration cannot increase distinguishability. Both cases give the same lower order. Stopping within the fixed capacity can be padded.

## OPEN

The unequal centered case is addressed below. Movable windows remain open. No claim follows for a live Fermi sea, a growing carrier, fixed total wiring, arbitrary program errors, coherent inter-copy memory or an experimentally validated device.

## STM5 · PROVED · Unequal adaptive durations cannot improve the power

Post-design strengthening. Allow each centered aperture to depend on previous classical data under the same hard total clock, positive minimum handling time and outcome cap. Keep each aperture committed before that shot. The STM4 lower bound still holds.

Construct d+1 orthonormal late modes as follows. Reserve a small open subinterval of the band near an endpoint disjoint from a smooth spectral unit vector u with derivative norm below M (choose u first as in GAP5). In that subinterval take a real smooth compact bump b positive throughout a closed interval of length p>0. Divide by the square root of p times the sum of squared translates b(ω+np)² over all integers n. The denominator is smooth, periodic and bounded away from zero. The resulting f has squared periodization 1/p. Therefore the functions

    v_j(ω)=f(ω) exp(i 2π(d+j)ω/p),    0≤j≤d,

are orthonormal by integration over one period. Choose Fourier sign so the packets are late. Every unit combination has derivative norm ≤C d: the differentiated exponentials obey the same orthogonality with coefficients multiplied by at most 4πd/p, while the f' term costs at most √(d+1) ‖f'‖. For half-windows below πd/p the norm of Q restricted to their span is O_m(d^(−m)) for every m, by integration by parts for the fixed bump, a window length O(d) and Cauchy–Schwarz over modes.

Take ψ=√(1−t²)u+√(t²−‖z‖²)v₀+Σ z_j v_j for j from 1 to d, t=c/d and real |z_j|≤h=t/(2√d). Small fixed c>0 ensures the time moment budget by the derivative estimate. Its parameter derivative J lies entirely in the late span and has norm ≤2 since ‖z‖≤t/2. For long shots GAP4 gives conditional Fisher trace ≤16k. At most pZ/(2πd) such shots fit.

For short shots the local input is the unnormalized vector Qψ plus an incoherent vacuum of weight w=1−‖Qψ‖². The vector branch contributes at most 4k‖QJ‖² by the same effect inequality as GAP4. The vacuum contribution is ‖∇w‖²/w≤4‖QJ‖²/w. The two branch informations upper bound the actual information by Cauchy–Schwarz applied to the summed probabilities. Uniformly w≥t²/2 for large d since ‖Qψ‖≤√(1−t²)+t O_m(d^(−m)). Thus even O(Z) short trials contribute o(1) for d comparable to Z^(1/5). The adaptive score sum is centered conditionally, including when the duration depends on history. Pad stopped experiments with null records.

Use the GAP4 cosine prior on the z cube. First-column entries against u have derivative √(1−t²)≥1/2. The same integration by parts gives risk at least a constant times

    d²/(Z/d + d⁴ + o(1)).

With d of order Z^(1/5) this proves the asserted converse. A movable short aperture far from zero, time-separated coherent gates charged only for active time, and quantum storage across copies are outside the model.
