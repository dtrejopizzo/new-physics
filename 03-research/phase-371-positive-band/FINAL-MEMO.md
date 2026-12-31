# CLOSED · Exact excess-band synthesis over a sharp sea

## Record check

[370-1](../phase-370-differential-pauli/FINAL-MEMO.md) reopens for an actual filled negative-frequency subspace. [Search](bibliography/). Priority OPEN. Retain DPA1–4 including all nuisance ranges. The exact inverse construction replaces the planned approximation after inspecting the spectral slack. It defines a source family, not a claim that known drives generate it. Frequencies are cycles per unit time, with Fourier kernel exp(−2πiνt). Energies relative to the edge are Planck's constant times ν.

## PBL1 · NO-GO · Unshifted ports

Let P₋ project onto negative frequencies. For any normalized real even aperture mode its sea occupation is 1/2. In fact the compression to the six original modes is I/2 since products of their Fourier transforms are even. An electron-only excess R supported at positive frequencies satisfies 0≤R≤1−P₋. Its compression cannot lower any occupation. The desired incoming signal block has minimum eigenvalue 1/2−||θ||/η, impossible for θ≠0. Even at zero, unchanged signal diagonals force R to annihilate the signal modes by positivity, excluding the required cross term. This obstruction concerns the unshifted DPA ports.

## PBL2 · PROVED · Exact lifting with a finite positive band

Let V map the six coordinate vectors to the DPA1 aperture modes multiplied by exp(2πi·129t/T). Let P project onto [1/T,257/T], G=V*PV, H=V*P₋V and z=(19/128)⁴. Then

    0≤H≤I−G≤z I,    z<1/2000.

Indeed before modulation every unit combination f on the aperture is a finite trigonometric sum of harmonics at most 19 in absolute value. Both endpoint traces f,f′ vanish, so its zero extension has weak second derivative equal to the ordinary interior derivative extended by zero. Orthogonality over the interval gives ||f″||²≤(2π·19/T)⁴. Plancherel outside the centered band gives the bound uniformly, including complex combinations. Both G,H are real symmetric since the shifted Fourier profiles are real.

Let M=C_in as specified by DPA1, and put U=PV G^(−1/2), an isometry. Prepare the gauge-invariant quasifree covariance

    K=P₋+U R U*,      R=G^(−1/2)(M−H)G^(−1/2).

For both M and I−M the DPA1 two-by-two lower comparison matrix after division by η has determinant at least .002244/η² and trace at most one. Thus its smaller eigenvalue is at least that determinant. This exceeds z, so M−H≥0 and G−M+H≥0, giving 0≤R≤I. The occupied sea is unchanged, the excess has rank at most six and is entirely above the edge. Since V*U=G^(1/2), V*KV=M exactly. No accumulation of approximation error over copies occurs. A mathematical preparation is to occupy the eigenmodes of R independently with their eigenvalues as probabilities over the filled sea. The covariance family is affine in the unknowns. Preparing its members and reading them are separate tasks.

The same four-port settings and independent half-filled replacement memory therefore produce exactly the DPA2 likelihoods, with total risk below 1.81·10⁻⁶ at 99999 copies. In DPA4 modulation leaves M there (the waveform norm) unchanged and increases the derivative cap by at most 2π·129/T times that norm. The input band condition applies to the incident excess, not to the compactly supported coupler. The band-limited incident packets have temporal tails.

## PBL3 · PROVED · Genuine marginal blindness and two signal comparisons

In energy the profiles of U are real. In time they are a common carrier times real even envelopes, because P is symmetric about the carrier and G is real. The θ-dependent part of R is imaginary skew since the congruence is real. Its contribution to either excess density vanishes identically. At w=0 sign reversal conjugates R. The carrier cancels in the time determinants, so DPA1 gives identical full marginal counting laws for the **isolated positive-energy excess** including coincidences. This does not imply identical full time counting laws with the sea present. Its off-diagonal kernel can change interference, and the unbounded sea has no finite total count. The excess density is defined by subtracting the sea covariance before taking diagonals.

For the first three modulated aperture modes, even ideal access before capture has exactly the DPA3 signal lower bound. Also consider the incident signal defined intrinsically as the span of the ranges of all θ derivatives of K. If J embeds the first three coordinates into six, this span is U ran(G^(−1/2)J) because the three skew generators together span all signal directions through their ranges. Thus it need not equal the first three columns of U.

Write B=G^(−1/2), W=BJ(J*B²J)^(−1/2). Its columns are orthonormal. With t=z/(1−z), ||B−I||≤t, ||B||²≤1+t and the normalizing factor in W lies between √(1−z) I and I. Consequently ||W−J||≤2t by expanding (B−I) times the normalized right factor and adding the normalization error. Also ||R−M||≤2t by expanding BMB−M (bounded by (||B||−1)(||B||+1) since B≥I) and BHB. Thus

    ||W*RW−I/2|| ≤ r/η+4t = d,

using ||M−I/2||≤1/2 for the change of isometries. Each θ derivative of W*RW has squared Hilbert–Schmidt norm at most 2/[η²(1−z)²] by the two factors B. The DPA3 product prior and symmetric score bound give for any joint receiver confined to that entire incident signal subspace

    minimax risk ≥ 3 / [2N/(η²(1−z)²(1/4−d²)) + 30/r²].

The [rational certificate](checks/) puts the four-port risk below 54% of this bound as well. These are separate comparisons. Neither allows joint access to both signal definitions or extra marginal samples.

## PBL4 · NO-GO · The sea cannot supply this cross block

The required incoming signal-reference cross norm is b/η. The sea contribution is at most z. By the reverse triangle inequality the excess must supply at least b/η−z>.484 in operator norm in these aperture coordinates. In particular a source whose compressed excess is signal-only fails. More generally for any two orthogonal aperture banks V_S,V_E the sea cross norm is at most ||P₋V_S|| ||P₋V_E|| by factorization. Moving both banks far above the edge defeats a sea-only explanation. This is not a prohibition near the edge.

## OPEN

Can the source cross term be removed by redesigning the aperture near the edge while keeping an advantage over the entire incident derivative span? Distinguish a gain from aperture loss from a gain over unrestricted positive-energy signal access. Hardware generation, thermal robustness, mixed marginal schedules and priority remain unaudited.
