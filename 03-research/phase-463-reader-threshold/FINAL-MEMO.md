# CLOSED · Which register directions protect the thermal law?

## Record check

[462-1](../phase-462-occupied-resonance/FINAL-MEMO.md) reopens with partially populated and correlated inputs. [Search](bibliography/). Priority OPEN. The equality-boundary argument and correlated example were added after the compression calculation.

## RTH1 · PROVED · Exact protection criterion

Use the minimum-action two-stage family of OCR1 in aligned bases. Fix finite rank, active transfer amplitudes 0<s_j<1, Λ=diag(s_j), E=I−Λ and the initial joint covariance 0≤S≤I in these bases. The initial registers are independent of the incoming sea but can be mutually correlated. Put

    L = [−√E, I],     Z = (I+E)^(−1/2) L,
    ρ = ‖Z S Z*‖.

Call the floor protected if for every family of matched envelopes on the given interval with common finite bounds on amplitude, first slew and generator, and every finite Θ, the lower limit of ν²Δ−C_θ(a) is nonnegative uniformly over that family and 0≤θ≤Θ. Bounds may differ between families. The actual waveform may vary with ν. This definition does not require equality. Then

    protection holds exactly when Z S Z* ≤ I/2.

Indeed OCR1 gives U=U_r L, with U_r the reader columns. Therefore U S U*≤ρ U U*, also after linear transformations of the output rows. The OCR2 proof applies with this ρ, even at ρ=1/2. This proves sufficiency.

## RTH2 · PROVED · Exposing a violating direction

Suppose ρ>1/2 and take a row v with v L S L* v* > v(I+E)v*/2. We construct an allowed family, choosing the code freely. In the notation of TSP1 choose the first part of the active frame w(t) as a smooth real scalar pulse f(t) times a unit row proportional to v√E Λ^(−1/2). Take f supported on an initial subinterval and strictly positive inside it with unit squared norm. Complete the row directions by an orthonormal basis and multiply each remaining row by a different unit smooth pulse on disjoint later subintervals. Then ∫w* w=I. Use the matched inversions and align initial reader coordinates so its initial-to-final propagator is √E. This is possible because its terminal Gram is E. A constant rotation of the physical initial basis is understood in the specified aligned covariance convention.

At the beginning of the first pulse the reader coupling satisfies b_r(t)=U_c(t)^(−1)√Λ w(t)* with U_c the reader propagator to the end. The initial reader field column row is −b_r(t)* times its forward propagator from the start. Consequently U_r(t)/f(t) tends to a nonzero multiple of v as the first pulse starts. Meanwhile the row energy identity is

    a(t)=‖U(t)‖² + ∫ |K(t,s)|² ds.

It follows from finite-time register coisometry by multiplying by B(t)*, as in STG2. The integral is bounded by a(t) times the integrated coupling up to t by contractivity. Hence U(t) S U(t)* > a(t)/2 throughout some initial open interval. Choose a nonzero smooth real window g supported there.

Modulate the joint coupling by exp(−iα g(t) sin(2π(ν+J)t)/ν), where α≠0 and J>0 are fixed for the carrier limit. This keeps amplitude, aligned terminal matrix and action unchanged and has uniformly bounded first envelope slew for ν≥1. It rotates the common transmitted frame without altering the relative matching. The first-order expansion of OCR3 now leaves, on the negative output half-line, the field row correction −(α/2) (gK)̂(x+J,y−ν) and register correction −(α/2) (gU)̂(x+J). Here g multiplies the output variable. To justify the dropped terms, the positive sideband shifts the output of the fixed square-integrable windowed kernel to 2ν+J and thus loses its negative tail. Input-side modulation acts on a row whose negative-output norm tends to zero before modulation. The Taylor remainder is bounded in operator norm by α²‖g‖∞²/(2ν²). The translated correction is weakly null in the input frequency and the baseline converges strongly in the absolute thermal weight as in THD2. Thus the limiting correction to C_θ is α²/4 times

    ∫_{x<0} [ f_θ(x)(∫|(gK)̂(x+J,y)|²dy + ‖(gU)̂(x+J)‖²)
                  − (gU)̂(x+J) S (gU)̂(x+J)* ] dx.

For fixed J take θ large after the carrier limit. Dominated convergence replaces f_θ by 1/2. Then let J increase. By Plancherel the bracket integral tends to ∫g²(a/2−USU*)dt<0. Hence one can first choose a finite J and then a sufficiently large finite θ giving a strictly negative correction. This disproves protection. Since C_θ tends to zero, a large enough fixed θ even reverses the signed mean at sufficiently high carrier. This is an existence result with no assertion about a particular laboratory temperature.

## RTH3 · PROVED · Threshold and boundary

For an uncorrelated full writer and reader occupancy pI the condition reduces to

    p ≤ min_j s_j/2.

For a writer only known to lie between zero and identity the same condition is necessary and sufficient for protection uniformly over independent writers. Thus a weakly transferred direction can determine the threshold. For correlated registers equal marginal occupations do not suffice: with one s=3/4 and both diagonals 1/2 the independent covariance is on the boundary. Off-diagonals −1/2 give a rank-one projection with ρ=.9. The [check](checks/) tests the diagonal criterion and the scalar instantaneous fraction for normalized cumulative pulse power u from SEP3. The ratio to total instantaneous intensity equals ρ E(1−su)/(E+su) in the full writer case. See [receipt](experiments/threshold.txt).

At ρ=1/2 even uniform equality retains the STG2 octave test on R and U′ at fixed finite rank and bounded Θ. Indeed the register residual is bounded below by the integral weighted by f_θ(x)−1/2 on x<0. On x≤−η this weight has a strictly positive uniform floor for every η>0. In (−η,0) the residual unweighted mass is O(η) uniformly because the time derivative rows have bounded L¹ norm by fixed duration and the control bounds, hence bounded Fourier sup norm. Take the carrier limit first, then η to zero. Together with the positive regular term in OCR2 this forces both weighted tails to vanish, and STG2 gives necessity and sufficiency. This argument cannot be used for unbounded temperature.

## RTH4 · PROVED · Reader occupation and the record are different costs

For the equal-amplitude LSC2 transfer with ε=10⁻¹⁶, keep the final release rail empty and the fresh Slater source independent of all noise at each history. The reader register itself may have arbitrary occupation. The output row from the writer is still λ^(3/2)I since its coefficients are set by the passive unitary. The remaining row still has Gram (1−λ³)I. Its normalized CAR modes have occupations in [0,1] in any reader and sea state, even if correlated with each other. Thus the per-coordinate wrong occupation, the determinant union bound and the conditional record comparison of [LSC2](../phase-453-local-scattering/FINAL-MEMO.md) are unchanged. This does not apply to the correlated writer example in RTH3. Uniform reader filling p costs an additional expected 299970p initial particles summed over the registers of that protocol if freshly supplied. The 99990 incident source count alone does not cover that cost. The result is stability of a record bound, not a free implementation or a sign guarantee for the field.

## OPEN

The criterion ranges over freely designed matched envelopes. It does not determine the threshold for one fixed electronic code, an unmatched interface or a prescribed upper slew too small for the construction. A finite-temperature multi-block field disturbance still needs accounting.
