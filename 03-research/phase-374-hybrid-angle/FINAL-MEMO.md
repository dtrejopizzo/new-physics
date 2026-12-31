# CLOSED · Phase-only lower bound for hybrid records and an edge cost

## Record check

[373-1](../phase-373-channel-coherences/FINAL-MEMO.md) reopens for hybrids. [Search](bibliography/). Priority OPEN. This is a second design, deliberately decreasing transmission to stress relative recovery. It does not improve absolute risk over CHR4. [Rational checks](checks/) certify the constants.

## HYA1 · PROVED · Radius oracle

Keep CHR1's two-channel disk. A benchmark may allocate fresh copies adaptively between full coherent aperture-signal access and classical records from any channel-phase-invariant measurement, including time and energy counts that do not mix channels. It can store signal states and process them jointly. The invariant branch returns only a classical record and cannot interfere with a stored phase reference. More generally allow invariant joint measurements on separate fresh groups. Rotating channel two by any phase rotates θ, leaving the background fixed. Thus every invariant record law depends only on the radius when nuisance is fixed. Grant the exact radius, fix the sharp nominal nuisance and give the benchmark all N signal copies. This dominates those allocations because the conditional classical records can be sampled from the radius and the extra signal copies discarded. It does not dominate coherent return of the unused modes from a measured copy.

At known radius r let θ=r n(φ), n=(cos φ,sin φ), t=n′. Suppose the one-copy signal eigenvalues lie within d of half filling. On the uniform angular prior the joint score S has mean square at most 2Nu²r²/(1/4−d²) by CHR3 since the tangent squared Hilbert–Schmidt norm is 2u²r². For error e=estimate−θ, integrate the derivative of (e·t) times the likelihood around the circle. The boundary cancels, t′=−n and e′=−rt for fixed report. Hence

    E[e·(t S−n)] = r,      E||e||² ≥ 1/[2Nu²/(1/4−d²)+1/r²].

The last step uses Cauchy and pointwise orthogonality. Finite partitions and bounded estimates suffice by clipping and approximation as in DPA3. This lower bound applies on the full disk even if the assisted strategy gets no radius oracle.

## HYA2 · PROVED · Explicit finite experiment against the hybrid

Repeat CHR1–4 with first modular Gaussian mean μ=log(98)−.32, hence E exp z=98 on a. Keep the second mean −12, variance .64 and all other parameters including the stationary common temperature and gain tolerances. Use the new fixed gain divisor .995·.02. The overlap is still below 10⁻¹⁰. In the CHR1 notation the first hole bound is exp(.64)/98<.0194. The same Gaussian integrals give

    .01999<u<.02001,    .4902<m<.50001,    u||g||²<225.

For clarity the numerator of E_s exp z lies between 98 and 98+.00001+2ρ before division by 2+2ρ. The second exponential moment numerator is below 98²·2+1+2 since the midpoint mean is negative. The sharp signal eigenvalues m+u/2±u r therefore lie within d=.018 of half filling at r=.35. The compressed thermal error is bounded by 2·.00002(1+.142·15)²<.0004. CHR2's total variance bound after thermal replacement becomes

    v=.0194+.00001+3·10⁻¹⁰+.02001/2−.01999·.4902+.0051+.0008.

With γ=.995·.02, summing risks over two settings as in CHR4 gives

    v/(50000γ²)+r² max |ηu/γ−1|² < .00129.

At N=100000, HYA1 gives a hybrid minimax lower bound above .00304. The ratio of the certified bounds is below .44. No extra copies are charged for design parameters fixed by the model. Instrument certification, unknown arm imbalance and mixed-channel marginal interferometers remain outside this result.

## HYA3 · PROVED · Centered frequency cost of the selected port

For the direct capture basis beginning with a, the temporal waveform has an enormous rms frequency spread even after optimizing a constant carrier. In the inverse G6a coordinate x=log((1+y)/(1−y)) with y=2t/T, its squared amplitude times dt is a centered normal measure in x of variance V=π²/.64: Fourier inversion of exp(−(z−μ)²/(4·.64)) with phase zx/(2π) gives amplitude proportional to exp(−.64 x²/(4π²)). The unitary Jacobian is positive. Its physical phase derivative is ±μ x′/(2π), where T x′=2+2 cosh x. For frequency in cycles per time, Plancherel applied to the carrier-subtracted derivative gives

    T sd(frequency) ≥ |μ| sqrt(Var(2+2 cosh x))/(4π²)
                    = |μ| √2 (exp V−1)/(4π²) > 600000.

Indeed squared amplitude-derivative and phase-derivative contributions add, and optimizing the constant phase slope leaves the latter variance. The Gaussian exponential moment gives the identity. Endpoint regularity is CHR5. The numerical check uses μ>4 (since exp(4.32)<98 by exp(4)<55 and exp(.32)<1.4), π²<10 and V>15.4.

This is a bound on the rms bandwidth of a selected aperture waveform, not a lower bound on every electronics architecture or on a bandwidth containing a prescribed fraction of power. It is dominated by rare edge tails. At T=1 ns the direct waveform requires rms spread above 600 THz. With τT≤.00002 the dimensionless ratio of that spread to a positive thermal frequency exceeds 3·10¹⁰. Thus mathematical smoothness alone does not establish a realistic device.

## OPEN

Test tapering or redesign under a hard slew constraint. Uniform perturbation of signal modes alone need not control the ideal comparison unless the incident source and its derivative span are held fixed. Preserve the hybrid benchmark.
