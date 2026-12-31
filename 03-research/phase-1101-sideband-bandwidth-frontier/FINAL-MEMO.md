# CLOSED · Sharp logarithmic time across laboratory bandwidths

## Record check

[1100 IBC1](../phase-1100-iterated-bandwidth-cuts/FINAL-MEMO.md) gives the converse and [1099](../phase-1099-bandlimited-ladder-barrier/FINAL-MEMO.md) defines the interval convention. The ingredient of photon-assisted tunnelling is familiar. Here the test is uniformity in the carrier order, accumulated gate error and global support of the laboratory controls. [Literature screen](bibliography/) incomplete. [Finite checks](checks/) do not certify laboratory implementation.

## SBF1 · PROVED · Envelope

Keep IBC1's independent complex nearest-neighbor links, real diagonal controls, fixed positive amplitude and slew caps, tridiagonal laboratory Hamiltonian and unrestricted decoder. Frequencies and time are dimensionless in ground units. For L=log(1/δ) tending to infinity and B≥B₀>0, the least preparation time for a sufficiently small fixed fraction of the mixed-clock linear gain satisfies

    log(1+T) ≍ log L + L log L/(1+B).

The constants may depend on B₀, the caps and the fixed noise bounds, not on B or L. The lower bound follows immediately from both IBC1 inequalities. The upper bound below uses only one diagonal modulation and independently programmable links. This is an order result on the logarithm, not matching multiplicative constants on time. In particular the bandwidth order for the [1098](../phase-1098-uniform-order-control/FINAL-MEMO.md) time envelope is √(L log L) in this class. At linear bandwidth the log law implies polynomial time; [1100 IBC4](../phase-1100-iterated-bandwidth-cuts/FINAL-MEMO.md) separately gives time O(L²) with a sufficiently large linear prefactor.

## SBF2 · PROVED · Extracting a slow resonant term

Use B'=min(B,L), ν=B'/2 for large L. Add the diagonal entries (−1)^j a cos(νt) on every level with a=c/(1+ν), where c>0 is fixed small enough to leave strict room under the caps and give z=2a/ν≤1. Move to the exact interaction picture of drift plus this bounded diagonal. On the upper entry of link j the phase factor becomes

    exp(−i k t + i (−1)^j z sin(νt)),     k=2j+1.

Multiply the laboratory link by exp(i r t), where m is the nearest nonnegative integer to k/ν and r=k−mν, so |r|≤B'/4. The resulting periodic factor has mean of magnitude J=|J_m(z)|. Indeed multiply the exponential series for exp((z/2)e^(iνt)) and exp(−(z/2)e^(−iνt)) and extract harmonic m. The sign change in z contributes only parity. The alternating series starts at (z/2)^m/m! and its successive absolute ratios are ≤1/4. Hence

    3(z/2)^m/(4m!) ≤ J ≤ 1.

For all j through C₀ L as needed by [1094 SLC4](../phase-1094-slew-limited-clock-code/FINAL-MEMO.md), m≤C(1+L/B') and log(1/J)≤C(1+L/B') log L by m!≤max(1,m)^m and 1/z=O((1+L)²). High harmonics appear in the interaction picture only.

## SBF3 · PROVED · Calibration before filtering

First design disjoint compact slots without requiring strict bandwidth. Put R=ceil(L²), w=32/B₀, and let f be a translated convolution of a normalized box of width H and R normalized boxes of width w. It has integral one, support length H+Rw, sup norm ≤1/H and total variation ≤2/H. Its derivative sup is ≤2/(Hw). Take

    H=C₁ (1+L)² J^(−2).

Turn on just the addressed laboratory link, with value A f(t) exp(i r t+iφ), for 0≤A≤π/(2J). Its amplitude and derivative are bounded by A/H and (|r|+2/w) A/H. These obey the caps with slack, uniformly. Outside this pair the interaction picture is exactly idle.

Write the two-level skew generator as A f(t) (G₀+G₁(t)), with constant mean part of norm J and zero-mean periodic remainder. The primitive of G₁ starting at slot entry has norm ≤4π/ν since its integrals over full periods vanish and its norm is ≤2. Uniformly in slot entry time the propagator difference from pure mean evolution is ≤C(A+A²)/(ν H). To see this, integrate the Duhamel difference by parts using the primitive between the two unitary propagators. Endpoint terms vanish, the derivative on f costs its variation and derivatives on the propagators cost at most 2A times the integral of f²≤1/H. No long-time rotating-wave approximation is assumed.

At A=π/(2J) the mean evolution gives unit transition amplitude. The bound makes the actual amplitude greater than 1/√2 for sufficiently large C₁. It is zero at A=0. Continuity therefore realizes every magnitude through 1/√2 exactly, with no monotonicity assumption. Changing φ conjugates by a diagonal phase, preserving this magnitude. A two-level special unitary with first row (u,v) can be written as a left diagonal times an equatorial rotation with sine |v| and cosine |u|, after choosing the relative phase. Thus any prescribed rotation of angle at most π/4 is achieved up to a known left diagonal. Split larger angles into at most four such rotations. Track resulting diagonal frames as in SCD3, adjusting the next link phase. The free diagonal at the end is also known and commutes with waiting noise. Calibration is an existence argument under exact known Hamiltonians. No bound on empirical calibration shots is inferred.

There are O(L) slots. Their total time has logarithm O((1+L/B') log L). The error estimate above is used only to bracket reachable angles; summing that coarse estimate as a gate error would not suffice.

## SBF4 · PROVED · Global spectral support

Replace each unmodulated envelope f by its inverse Fourier integral over |ξ|≤B₀/4. Its transform has modulus ≤(2/(w|ξ|))^R outside this band. Integrating the omitted spectrum with weights one and |ξ| gives sup errors ≤C_(B₀) 4^(−R) in value and derivative, since w B₀/4=8. Sum all filtered terms on each link, keeping the diagonal modulation unchanged. After remodulation all Fourier supports are inside [−B,B]. On the entire real line the entry and slew errors are at most

    O_(B₀)(L (1+L) max A · 4^(−R)).

Here max A is at most exp(O_(B₀)(L log L)), so the strict slack survives. Even multiplying by the full preparation time gives exp(−Ω(L²)). The tridiagonal norm bound and unitary Duhamel comparison thus preserve the leading gain. Unlike the ideal disjoint train, the filtered signal is not compactly supported. The bound applies under the single-interval restriction of BLB1, not to noiseless physical switching. All programmed links stay within the finite code cutoff, so even level-weighted endpoint errors remain negligible; the uncontrollable exterior has only diagonal evolution. This proves SBF1 because B≥B₀ and B'≤L.

## Next decision

This closes the logarithmic-time frontier for an independently driven ladder. The common staggered diagonal and individual complex links are not established consequences of a single spatially local scalar potential. The code still needs an initial rail instrument and an ideal memory interval. Test which conclusions remain for local gating, finite command precision and a noisy preparation interval. Priority OPEN.
