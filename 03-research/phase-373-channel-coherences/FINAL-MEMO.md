# CLOSED · Two quadratures over a sea without source-reference correlations

## Record check

[372-1](../phase-372-aperture-information/FINAL-MEMO.md) reopens with one finite schedule. [Search](bibliography/). Priority OPEN. This is a two-channel experiment. The quadratures are interchannel coherences, not a general single-channel Wigner function. Temperature and gain stress were added after the sharp calculation. [Certificate](checks/) uses rational arithmetic, positive exponential series and a geometric bound for the remaining terms.

## CHR1 · PROVED · Positive-energy source at fixed nonzero aperture fraction

Use two independent copies of the one-particle line as parallel channels. Use [G6a](../phase-004-global-modes/SPECTRAL-CHECK.md) on a time interval of length T, with spectral coordinate z=2πs, Lebesgue measure dz after unitary rescaling and orientation chosen so the compressed negative sea A=QP₋Q multiplies by λ=1/(1+exp(−z)). Let a,h be positive normalized square roots of Gaussian densities of variance .64 with respective means

    μ=log(94/3)−.32,     ν=−12.

Their inner product ρ=exp(−(μ−ν)²/5.12) is below 10⁻¹⁰ since 3<log(94/3)<4. Set s=(a+h)/√(2+2ρ), W=span(a,h), and

    g=(1+exp z)s,    u=1/〈s,g〉,    f=√u P₊ g.

Here g is transformed back and extended by zero before the full-line positive-frequency projection. As in API4, Qf=√u s and ||f||=1. Completing the square gives E exp(tz)=exp(tμ+.32t²) for the first density and analogously for the second. The product ah is ρ times the midpoint density. Thus the first exponential moments are 94/3 and below .00001, and the cross integral is at most ρ. Consequently

    .05999 < u < .06001,      .469 < m=〈s,A s〉 < .50001.

For the latter use 1−λ≤exp(−z) on a, giving deficiency ≤3 exp(.64)/94<.061, and λ≤exp z on h. The A cross term is between 0 and ρ. Also u||g||²<70 by the second exponential moments (first below 32²·2, second below one and cross below one).

The source on the two f orbitals has gauge-invariant quasifree covariance I/2+θ₁σ_x+θ₂σ_y with the usual Pauli matrices and ||θ||≤.35. On their orthogonal complement take the independent filled negative sea and positive vacuum. Fresh copies use no other prepared correlation. The two signal directions do not commute. On the aperture the covariance is

    I_channels ⊗ A + (I/2+θ₁σ_x+θ₂σ_y) ⊗ u |s〉〈s|.

In particular the whole aperture derivative span is exactly the two s orbitals. The reference is the other direction of W per channel, carrying no incident excitation.

## CHR2 · PROVED · Common schedule and exact finite risk bound

For each axis j use 50000 fresh copies. Rotate the two channels into the ± eigenbasis of σ_j. Count an orthonormal basis of W for each output, four compatible counts in total. Independent half-occupied memory replacement gives transmission η=.995 as in DPA4. Let Z be half the difference of the two total counts. Its mean is ηuθ_j. No reference occupation needs to be estimated because both arms see the same background.

Write B for the compression of A to W and C=B+(u/2)|s〉〈s|. For the total number in a Gaussian bank the variance is Tr C(1−C) by diagonalizing C. In the basis a,(h−ρa)/√(1−ρ²), dropping off-diagonal squares bounds Tr B(1−B) by .061+.00001+3·10⁻¹⁰, using the first mode's hole probability and second mode's occupation. Thus

    Tr C(1−C) = Tr B(1−B)+u/2−um−u²/4.

Replacing C by ηC+(1−η)I/2 adds at most 1−η since each of two eigenvalues adds at most (1−η²)/4. The resulting central variance is at most v=.0678796903.

For the difference observable H=σ_j⊗I_W/2, the covariance perturbation is ηu(θ·σ)⊗|s〉〈s|. Linear terms in Tr K H(1−K)H vanish by tracelessness. The quadratic term is (ηu)²(θ_other²−θ_j²)/2 by Pauli multiplication. It cancels on summing over the two axes. This cancellation requires identical model parameters across the two settings. Dividing each sample mean by ηu gives an unbiased estimator of the complete disk, with total risk ≤v/[50000(ηu)²]. Both coordinates use the same prescribed schedule for every θ.

## CHR3 · PROVED · Separate minimax benchmarks

Even with ideal capture the entire aperture signal bank has covariance (m+u/2)I+u θ·σ, with eigenvalues within .052 of 1/2. The derivative in either coordinate has squared Hilbert–Schmidt norm 2u². As in PSC1 and DPA3 the symmetric information of all N=100000 copies per coordinate is at most 2N(.06001)²/(1/4−.052²), including joint measurements. Use the product cosine-squared prior of half-width .35/√2 in each coordinate inside the disk. Integration by parts against each joint score as in PSC3 gives total minimax risk at least

    L = 2 / [2N(.06001)²/(1/4−.052²)+20/.35²] > .000650.

This compares to joint access to all copies of the cropped signal, not the complete incident modes. Relative to the latter there is no gain by API1.

Any record invariant under a sign flip of channel two cannot distinguish θ and −θ since this unitary conjugates the two field covariances. This includes arbitrary adaptive choices of time or energy counting with no coherent interchannel mixing, even coincidence processing and channel-preserving filters. Thus its minimax risk is .35² by the antipodal argument of DPA1. This statement is about defined count effects, not a finite total particle count for the unbounded filled sea. Neither comparison includes protocols combining extra marginal observations with coherent signal access or arbitrary mixers ahead of nominal marginal detection.

## CHR4 · PROVED · A charged loss tolerance and thermal control

Keep the two settings stationary and identical in hardware. Permit unknown common η in [.9949,.9951]. Use fixed gain γ=.995·.06 to divide both sample averages. Also allow the independent complement to have covariance compressed from a Fermi function F with occupation 1/(1+exp(ν/τ)) in cycles-per-time frequency ν, τT≤.00002, including the step limit. This is a replacement source on f with the thermal state restricted to its orthogonal complement, not an unmodified thermal injection process.

For a unit aperture waveform x the Fourier amplitude is bounded by √T. That of f is bounded by 9√T from CHR1, and |〈f,x〉|≤√u<.25. Removing the f component therefore gives amplitude at most (1+.25·9)√T. Since the integral of |F−P₋| in frequency is at most 2τ by the exponential tail, the compressed perturbation on W has operator norm below .00043. For the sharp sea the removal changes nothing since P₋ f=0. The two-mode central total variance increases by at most twice this tolerance, by the eigenvalue perturbation bound from the Rayleigh minimax formula and the unit Lipschitz constant of x(1−x) on [0,1]. The gain change adds at most .0001 to the previous replacement allowance. The common background still cancels exactly from the mean. Thus the total risk is bounded by

    (v+.00086+.0001)/(50000 γ²) + .35² max |ηu/γ−1|² < .000387 < .60 L,

using the endpoints of the stated intervals. The comparator lower bound remains valid for the enlarged minimax class because it includes the sharp nominal instance. No calibration copies are needed within the assumed tolerances. The cost of experimentally certifying those tolerances is not included.

## CHR5 · PROVED · Finite energy and control regularity

Multiplying either profile by exp z translates its Gaussian center and changes a finite prefactor. In the inverse modular Fourier coordinate x=log((1+y)/(1−y)), with y normalized aperture time, each term therefore has a Gaussian envelope exp(−c x²) for c>0 times a phase linear in x. Conversion to physical time multiplies by a constant times cosh(x/2). Each finite differentiation adds at most polynomial and exponential growth in |x| because dx/dy=2 cosh²(x/2). All endpoint jets vanish. Thus a,h,g in physical aperture coordinates extend smoothly by zero and have finite Sobolev norms of every order. Positive-frequency projection of g preserves these norm bounds by Plancherel, giving finite energy moments for f. The DPA4 passive capture construction applies to the orthonormalized pair in each channel with finite peak and slew. It assumes coherent channel rotations and memory control. Finiteness need not mean feasible magnitude, nor does it impose a strict frequency cutoff.

## OPEN

Quantify the actual spectral and slew costs in physical units, charge preparation and calibration, test differential rather than common drift and confront hybrid signal/marginal schedules. The two-channel coherence is not yet a single-channel energy–time phase ambiguity. No statement of experimental readiness, priority or gate closure follows.
