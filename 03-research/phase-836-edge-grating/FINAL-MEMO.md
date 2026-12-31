# CLOSED · Threshold-sensitive reconstruction with a travelling grating

## Record check

[835](../phase-835-travelling-aperture/FINAL-MEMO.md) left a small correction to a timing simulator. [501](../phase-501-continuous-pauli-disk/FINAL-MEMO.md) and [502](../phase-502-carrier-cancellation/FINAL-MEMO.md) already exploit cancelling coherences. Here the compression of a travelling multiplier to the positive half-line supplies a boundary term in the pointer law. [Search limits](bibliography/). Priority open.

## EDG1 · NO-GO · The exact 835 binary laws are timing postprocessings

In the units of TRA1, fold free position x modulo the phase u=x/2 modulo 2π. On either single half-band packet the resulting law is uniform: all nonzero integer harmonics translate the energy support off itself. The upper packet is the lower multiplied by exp(iu) in position. Thus on the superposition the folded law is (1+cos(θ+u))du/(2π). Position here is the free Fourier density, equivalently ideal free crossing time up to orientation and translation.

For an affine sign mean with offset b and coefficient vector length r, timing can realize any r≤(2/π)cos(πb/2) when |b|≤1. Return +1 on a rotated arc of length π(1+b), otherwise −1. Integrating gives precisely that maximal first harmonic, with arbitrary orientation. Mixing with a constant-mean coin fills the smaller radii.

TRA2 gives |b|≤0.056 and r≤c+0.056. With a=π/2, c≤a/2−a³/16+a⁵/384<0.57 by the sine upper Taylor bound and cosine moments. Thus r<0.626 while the arc radius exceeds 0.63 by cos z≥1−z²/2 and π<22/7. This reproduces each actual binary law, including the positive-energy correction, given its response coefficients. It is a statistical comparison with ideal timing, without an implementation cost comparison.

## EDG2 · PROVED · An invisible disk at the positive threshold

Reset units to bin width W>0, time ℏ/W and length ℏv/W. Keep TRA1's exact half-line free generator and compression. Use f_n(E)=sqrt(2) sin(π(E−n)) on [n,n+1], zero elsewhere, n=0,1,2. The state is an equal mixture of two trace-one matrices on overlapping ordered pairs (0,1),(1,2), respectively

    [1, ±conj(z); ±z, 1]/2,      |z|≤1,

with plus on the first pair. Each is positive by its eigenvalues. The diagonal energy law is fixed since supports are disjoint up to endpoints. The free position amplitudes differ only by factors exp(inx), so the opposite neighboring terms cancel pointwise. Thus the full free timing density is fixed as well. Fresh independent copies with any adaptive choice of those two marginals, and parameter-independent postprocessing or reference shots, have z-independent transcripts by induction. Their minimax squared disk risk is exactly one by averaging opposite unit inputs and using zero reporting. This does not include coherent filtering before timing.

First use the infinite periodic profile cos(x+φ). Its positive compression Cφ acts on all translates n≥0 by the unilateral nearest-neighbor matrix with upward entry exp(iφ)/2 and conjugate downward entry, since the downward translate at zero is removed. With area 5/2, ready +Z and readout −Y the mean is the expectation of sin(5Cφ), by the pointer rotation identity. At φ=0 the sine basis sqrt(2/π) sin((n+1)u) on (0,π) diagonalizes C₀ as multiplication by cos u by the addition identity and Fourier sine completeness. Therefore diagonal entries of the response vanish by reflection and the (n+1,n) entry is

    h₁−h_(2n+3),     h_k = (1/π) ∫₀^π cos(ku) sin(5 cos u) du.

Conjugation by diagonal exp(inφ) restores the upward phase. The two links differ by h₅−h₃. For odd k, expansion of exp((5i/2)(exp(iu)+exp(−iu))) in absolutely convergent series and taking the imaginary part gives

    h_k = (−1)^((k−1)/2) sum_{j≥0} (−1)^j (5/2)^(2j+k)/(j!(j+k)!).

For k=3,5 the unsigned-by-prefactor sums exceed 364/1000 and 261/1000 respectively: truncate at j=9 for lower bounds by the term ratio 25/[4(j+1)(j+k+1)], then clear denominators. Thus h₅−h₃>0.625. At φ=0,π/2 the sign means are respectively (h₅−h₃)/2 times Re z and Im z. Removing the threshold would make both link responses identical by bilateral translation symmetry.

## EDG3 · PROVED · Finite aperture and calibrated minimax guarantee

Use the TRA1 travelling prescription with profile χ(x−t) cos(x−t+φ), χ one through radius 6000, tapering to zero over four units by the same cosine square. Use angular envelope (5/6)sin²(πt/6) on [0,6], zero otherwise. Its integral is 5/2. The precompression spatial span is 12014 length units including travel. Peak energy is at most 5W/6 and the lab derivative bound is (5/6)(π/6+1+π/8)W²/ℏ. The interaction picture is constant apart from the envelope.

Every ideal periodic intermediate vector stays in the span closure of all translated bins tensor the pointer. Its position second moment equals π² for any normalized input there: the energy derivative has norm π by disjoint interiors and vanishing boundary traces, first for finite sums and then by Sobolev convergence. Hence norm outside radius 6000 is at most π/6000. Duhamel comparison using the ideal intermediate vectors and the contractive positive projection bounds the final vector difference by (5/2)π/6000. Sign mean error is at most 5π/6000, also for mixtures. The exact affine response matrix has least singular value at least

    0.625/2 − sqrt(2)·5π/6000 > 0.30

by antipodal subtraction. No outgoing energy filter is applied.

Use [CPP2](../phase-834-calibrated-pulse-pair/FINAL-MEMO.md) with m=3125, four trusted cardinal disk inputs, 75000 calibration and 25000 unknown electrons in total. Use inverse threshold 1/5 and report zero on fallback. The reference squared weight sum is 1/4+|z|²/2≤3/4. The two-row unconditional residual bound is therefore 1/m. Entry errors ≤1/25 imply matrix error ≤2/25 and ensure inversion. The same centered-sign exponential bound gives fallback probability at most 8 exp(−3m/625). Projection to the disk contracts error. Thus worst expected squared loss is at most

    25/3125 + 8 exp(−15) < 0.00801,

using exp(15)>800000 by the Taylor sum through order 18. This is a continuous two-parameter result with all outcomes retained.

## Scope and next dependency

The settings use separate electrons. The reference phases, stability, perfectly linear positive half-line, synchronized coupling to a shared pointer over a very long interval and absence of sea, temperature and detector noise are assumptions. The spectral projection makes the interaction nonlocal. A positive threshold is not automatically a filled Fermi sea. The marginal baseline is blind by preparation and cannot bound coherent measurements on the signal span. In fact ideal projections onto superpositions of the first two bins already read a coherence. No superiority to all signal-plane strategies or evidence of a fundamental uncertainty reformulation follows. OPEN · Test whether a genuine filled-sea embedding produces this boundary response or cancels it.
