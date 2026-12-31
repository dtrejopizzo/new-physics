# Aperture growth and a sharp recovery exponent
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FA2078A–G](../phase-2078-fast-arrivals/LAW.md), [AE2077B–F](../phase-2077-arrival-envelope/LAW.md), [GAP1](../phase-666-growing-aperture/FINAL-MEMO.md). Reopen 2078-6 by varying the gate. The interpolation scale and exact regular-variation exponent were added during analysis. Priority open.

## AT2079A · PROVED · Statement
Use the nonempty slack classes of FA2078A with finite logarithmic integral, fixed M>M*, positive compact band over a sharp sea and expected source trace distance. Fix a common centered aperture of half-width a=a_N≥1 in inverse half-bandwidth units, containing every trial's observed field. Write L=log N and
    h=a+L/log(2+L/a).
Then the minimax loss r_N satisfies
    −log r_N = Θ(min{L, Φ(h)}).
This holds both with arbitrary collective aperture access and with the calibrated finite-control receiver below. In particular some uniform rate O(N^(−δ)), δ>0, is possible exactly when liminf Φ(a_N)/log N>0.
If Φ(cx)/Φ(x)→c^s for every c>0 with s≥0 and Φ(a_N)/log N→λ in [0,∞], then
    lim (−log r_N)/log N = min{λ/2, 1/2}.
The exponential order here does not remove subpower factors. Exact constants in ordinary risk are open.

## AT2079B · PROVED · Wide-gate construction
Let r be the first dyadic radius ≥1 with Φ(r)≥2L. It is N^o(1) since Φ(x)/log x→∞. Take b=min(a,r), and use this construction for b→∞. Choose a smooth time taper χ between zero and one supported in [−b,b] and equal to one inside [−(1−ε)b,(1−ε)b] for fixed 0<ε<1. It can be obtained by rescaling one fixed smooth cutoff. Let W be multiplication by χ in time compressed back to the band. Then W is a positive contraction and
    ||ρ−WρW||₁ ≤ 2√τρ((1−ε)b)
by factoring through √ρ and using ||(1−W)f||≤||(1−χ) f_time||. Project the source onto the first d=ceil(8b) normalized Legendre polynomials. AE2077B bounds the projection error by O(√τρ(b)+exp(−c b)) with c>0 by the factorial estimate. Thus the projected WρW block has trace-norm error at most the sum of both bounds by trace contraction.
For each source polynomial p use the aperture row χ times its time transform. Its L² norm is ≤1 and its first two derivatives and value are bounded uniformly in d,b for b≥1 by band Cauchy–Schwarz with the fixed carrier and taper derivative bounds. The same bounds up to a factor two apply to pairwise polarization. AE2077C's scalar inverse capture therefore needs only a fixed attenuation. The drive and slew are bounded for fixed response time and the integrated coupling action is bounded by −log(1−||row||²) after attenuation to norm at most 1/2. Source-off subtraction plus known positive efficiency gives unbiased block entries using O(d²) groups within N independent trials. Expected absolute entry error is O(d/√N) by bounded outcomes. The trace norm is bounded by the sum of entry errors. Projecting to a nearest density as in AE2077D gives
    r_N ≤ Cε [exp(−Φ((1−ε)b)/2)+exp(−c b)+d³/√N].
All settings require one programmable complex counter. With sequential independent cycles, fixed reset overhead and physical half-bandwidth W₀ the scheduled exposure is at most 2Nb/W₀ plus O(N) overhead. This charges wall time, without assuming that storage coherence or source stability lasts that long.

## AT2079C · PROVED · Narrow-gate synthesis
Put x=L/a. For x above a sufficiently large fixed X use d=floor(κL/log(2+x)) with a sufficiently small fixed κ>0. Then d/a can be made arbitrarily large uniformly by increasing X after fixing κ. Use AE2077C's moment construction in the variable u=t/a on [−1,1]. For target polynomial coefficients b_l prescribe moments √(2π) l! b_l/(ia)^l up to J=4d and return the test g(t)=q(t/a)/a where q includes the taper. Carrier modulation is restored after scaling. For d≥a the moment magnitudes are at most exp(Cd)(d/a)^d by the Legendre coefficient bound and l!≤d^l. The fixed weighted Gram inverse and derivatives thus give
    ||q||₂ + ||q||_{C²} ≤ exp(C' d)(d/a)^d.
The physical test norms obey the same bound up to fixed factors as a≥1. Taylor error on the band is at most a constant times this bound times a^(4d+1)/(4d+1)!, hence at most exp(C''d)(a/d)^(3d) and exponentially small for large X. Rescale rows by the reciprocal norm budget before capture as in AE2077C. Including squared attenuation inversion, group splitting and trace projection, the stochastic error is bounded by
    exp(C''' d log(2+d/a))/√N ≤ N^(−1/4)
by choosing κ small independently of X. Since h is comparable to d and Φ is sublinear and doubling, AE2077B's projection bound gives the upper risk order in A. When x≤X, h is comparable to a and B applies with ε=1/2. If the gate is capped at r, doubling gives Φ(r/2)≥2L/D. This completes the two regimes with constants independent of the gate sequence.

## AT2079D · PROVED · Two converse mechanisms
Choose n=ceil(C h) with C large. FA2078D gives packets of weight p=exp(−Φ(C₀ n))/4 independently of a. In AE2077F the aperture factor b_n is bounded by 2√a (e a/(2n))^n. Uniformly N b_n→0. Indeed for x=L/a large, log(2n/(e a))≥(log x)/2 once x is sufficiently large, and n≥CL/log(2+x). For bounded x, n≥Ca, so increasing C makes n log(2n/(e a)) dominate 2L plus log a. FA2078E's fixed positive dilution thus yields r_N≥c exp(−C' Φ(h)).
Independently take two orthogonal smooth packets from FA2078C with disjoint spectra. Form two mixtures with weights 1/2±η/√N interchanged and dilute both by a fixed fraction into a common strict-slack state. Their source distance is a fixed positive multiple of N^(−1/2). Even granting the preparation labels, the single-copy classical affinity is at least √(1−4η²/N). Product affinity is at least 1−4η² for large N by Bernoulli's inequality. Total variation is at most the square root of one minus squared affinity by Cauchy–Schwarz on square roots. Fix η=1/8. Conditional states given the labels are identical between hypotheses, so the common-law bound yields r_N≥c'/√N even for collective access. Together these prove A's order. If Φ(a)/L tends to zero along any subsequence then so does Φ(h)/L there, by h≤a+2L, doubling and sublinearity. This proves the threshold in both directions.

## AT2079E · PROVED · Sharp exponent by a delayed packet
For 0<λ<∞ fix ε>0. Use FA2078C to choose disjoint compact spectral packets u,v with arbitrarily strong fixed decay coefficient B. Translate v in time to center (1+ε)a, preserving orthogonality. Its aperture norm is at most C exp(−B Φ(εa)/2), hence o(1/N) by regular variation and sufficiently large B. Choose
    p=exp(−Φ((1+2ε)a))/4.
Up to radius (1+2ε)a the weighted translated tail is bounded by the desired envelope. Beyond that radius the unshifted argument is at least εR/(1+2ε), so doubling and sufficiently large B control the rest uniformly. The two superpositions and fixed dilution of FA2078D–E therefore apply with constants independent of N. AE2077B's cross-term bound gives r_N≥c√p. Thus the limiting upper exponent is at most λ(1+2ε)^s/2 as well as 1/2 by D. In B, Φ(b)≥min(Φ(a),2L), b/L→∞ and d=N^o(1). Hence the lower exponent is at least min{(1−ε)^s min(λ,2)/2,1/2} for ε<1. Let ε decrease to zero after taking the limits. For λ=∞ use B and the statistical converse, and for λ=0 use D. This argument allows mixed excess densities and assumes slack as in A.

## AT2079F · PROVED · Exposure frontier
For Φ(R)=R^s with 0<s<1, a=c(log N)^(1/s) gives exponent min(c^s,1)/2. For square-root decay the saturation scale is (log N)². With fixed bandwidth and sequential shots at this scale, exposure grows as N(log N)² up to constants. For Φ(R)=R/log^q(e+R) at large R with q>1 the analogous scale is log N (log log N)^q by substitution. These conclusions are for full-state loss. They do not imply a macroscopic improvement over optimized signal receivers, and stationary source-off calibration remains an assumption.

## AT2079G · PROVED · Finite collective obstruction
Keep the explicit loose envelope of FA2078G. Use n+2 equally spaced spectral translates centered at the midpoints of equal cells in [−1,1] for 1≤n≤14. Their half-width 1/16 allows boundary contact only on null sets. Take the last as anchor and the normalized order-n binomial difference of the others as the hidden packet. At p=1/2, the squared amplitude prefactor in the FA2078G argument is at most n+2 instead of nine. The sufficient comparison 4(n+2)·4·68<2^16 still holds. H checks the collective bound with all 100000 trials. At a=4 the worst expected trace distance exceeds .488602. This strengthens the earlier example by changing the witnesses within the same class. It does not estimate practical error for a narrowly triggered source.

## AT2079H · NUMERICAL · Replay
[Control](checks/control.py), [output](experiments/control.txt). Rational translated moments, support widths and outward square roots using π>3. Rows give half-width, best tested order and lower millionths of risk. The asymptotic theorem is independent of this search.
