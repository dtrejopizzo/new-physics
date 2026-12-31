# CLOSED · Interleaving a finite-band contact with unknown response

## Record check

[726](../phase-726-interleaved-drift/FINAL-MEMO.md) treats private interleaving for a different observation model. Use [839](../phase-839-finite-band-terminal/FINAL-MEMO.md) FBT1–3 and the [838](../phase-838-sea-trine-swap/FINAL-MEMO.md) root report. Here a spectral perturbation is propagated through the exact memory before applying a two-dimensional randomized calibration. [Priority limits](bibliography/). Tolerances chosen during analysis.

## DCT1 · PROVED · A finite-band port perturbation estimate

Keep the FBT2 pulse and units. In each trial replace h_t by M h_t, where M multiplies by a complex frequency response fixed within that trial. Require

    || |M|²−1 ||∞ ≤ δ=1/5000 on [−100,100],
    || M/|M|−exp(iγ) ||∞ ≤ 0.04 on [0,3]

for some arbitrary common phase γ. Allow any additional skew-adjoint one-body generator error with integrated operator norm at most 0.01, preserving particle number. Use fresh seas and empty dots. These are sufficient engineering assumptions, not measured tolerances. For example an additive error in b alone costs at most 6 sqrt(1+δ) times its integrated Euclidean norm by the off-diagonal block form.

In the backward row equations compare the perturbed contact to the trial row [F,Y M*] formed from the nominal solution. Its line equation is exact. Its dot equation has residual Y(t)(1−M*M)h_t b(t)*, by substitution. Both terminal rows are [I,0]. Variation of constants against the actual unitary bounds the row error by the integrated residual norm, even though the trial row itself need not be a contraction.

Write q=1−M*M. The vector function Y(t)q h_t equals the future triangular integral of R(s) against kernel h_s* q h_t. The untruncated scalar integral operator on [−28,28] has L² norm at most δ by Plancherel (either Fourier sign), and kernel modulus at most 100δ/π. Bisect the time interval twelve times. At each level take the rectangles with t in a left child and s in its right sibling. Each is a compression of the untruncated operator. Their direct sum has norm at most δ since inputs and outputs are separately disjoint. These levels cover s>t except within final cells. The residual there has norm at most δ by the row and column absolute integral bound (56/4096)(100/π)δ<δ, using Cauchy–Schwarz. The same holds componentwise for vector input. Thus

    ||Y(·)q h_(·)||₂ ≤ 13δ ||R||₂ ≤ 13δ sqrt(2.55).

Using ∫||b||²≤17, the integrated residual is at most 13δ sqrt(17·2.55). The additional generator error contributes ≤0.01 by unitary Duhamel comparison. On the input three-bin subspace the difference of the actual line-to-dot row from the nominal row times exp(−iγ) therefore has norm at most

    r = 13δ sqrt(17·2.55) + 0.01 + 0.04 + δ < 0.068.

Only the magnitude error uses the full band. For pure spectral phase the row formula is exact, and phases off the signal do not affect the sea covariance because the filled projector is diagonal in energy. The argument would fail for a time-dependent spectral phase inside a pulse unless separately priced.

## DCT2 · PROVED · A uniform bound for the average response

The disk state difference from center on a unit direction is the tridiagonal three-bin matrix with zero diagonal and opposite complex links of modulus 1/4. Its eigenvalues are 0 and ±sqrt(2)/4 by the characteristic polynomial. Its trace norm is 1/sqrt(2). Both actual and nominal capture rows are contractions. Thus their root-report signal observables on these bins, obtained by sandwiching a diagonal unitary between a row and its adjoint, differ by at most 2r in operator norm. Trace pairing bounds each real two-coordinate response matrix deviation from the same nominal matrix by sqrt(2)r. Offsets can vary.

For every realized history let B_i be the response matrix fixed before trial i's private choice and a_i the offset. The conditional mean report at input x is a_i+B_i x. By FBT3 and the triangle inequality the average B̄ over any sequence satisfies

    σ_min(B̄) ≥ 0.85(0.5−0.036)−sqrt(2)·0.068 > 0.298.

The common nominal anchor is essential: lower bounds on individual singular values alone do not prevent cancellation.

## DCT3 · PROVED · Risk without waveform identification

At each of N=100000 trials privately draw one of five roles uniformly after the port is fixed: unknown disk input x or a trusted standard ±e_j, j=1,2. Retain every root report Y_i as a real two-vector of length ≤1. Form each role total T_k by summing its reports times 5/N, without random count denominators. Set y=T_unknown, â the average of the four standard totals and B̂_j half the corresponding signed difference. Invert B̂ on y−â and project to the disk if its minimum singular value is at least 0.20. Otherwise report zero.

The residual y−â−B̂x is an average of vector martingale differences. Conditional means cancel because the reference weights 1/4±x_j/2 sum to one and reconstruct x. Conditional second moments are at most 5(1+1/4+||x||²/2)≤8.75. Hence its unconditional squared norm has expectation ≤8.75/N by orthogonality, without conditioning on calibration success.

Each entry of B̂−B̄ is the average of centered increments from a raw variable between −2.5 and 2.5. Its conditional centered log moment generating function is at most 6.25 times the squared argument divided by two, since the tilted variance is at most 6.25. Iteration and exponential Markov optimization give entrywise two-sided tails 2 exp(−N u²/12.5). At u=0.045 all four good entries imply matrix error ≤0.09 and guarantee inversion. Charging fallback loss one and using projection contraction gives worst expected disk loss at most

    8.75/(100000·0.20²) + 8 exp(−16.2) < 0.0022.

Indeed exp(16.2)>10⁶ by exp(7)>1000. Total cost is fixed. The 80000 standard and 20000 signal trials are expectations only. The rule needs no online fit of the waveform. It still requires a nominal pulse, trusted sources and an independent guarantee of the drift class. The bound cannot certify its own premises.

## DCT4 · NO-GO · Role leakage defeats reference-only validation

Outside the phase tolerance, a contact allowed to distinguish the unknown role can apply the spectral sign pattern (+,−,+) on the three bins only for that role. It commutes with free evolution and the sea. The exact phase formula of DCT1 then replaces x by −x in every dot statistic, since it conjugates the complete injected density and leaves the sea unchanged. All standard trials remain unchanged. Opposite unit inputs in the honest and switched worlds are indistinguishable, forcing worst squared risk at least one by averaging the two losses. This does not refute DCT3 inside its assumptions.

## OPEN

Test whether independent source and port checks can replace the assumed phase anchor and exclude role-dependent response within a fully priced schedule. Thermal occupation, nonlinear interactions, detector reset costs and a matched coherent comparator remain open.
