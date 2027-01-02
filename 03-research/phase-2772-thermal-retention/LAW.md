# A thermal interval against reoptimized retained capture
## Record check
[Screen](bibliography/), [2771](../phase-2771-linear-capture/LAW.md), [2634 B](../phase-2634-packet-windows/LAW.md) and [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex). Reopen the sharp comparison with a moving benchmark. The rational temperature grid is a post-design choice.

## TR2772A · CONDITIONAL · Common source
Use dimensionless frequency z=νT, energy hz/T, and θ=k_B Θ T/h with physical temperature Θ. Use the scaled Paper 02 inputs f_± supported on [1/20,41/20], a fresh equilibrium sea F(z)=1/(1+exp(z/θ)), vacancy L=1−F and restriction Q to the unit time interval after inverse Fourier transformation. The sharp limit is θ=0. Equal prior attempts create one orbital by a*(f). On success the covariance on the aperture is

    K=QFQ*+|u><u|,   u=QLf/√d,   d=<f,Lf>.

Indeed the Wick determinant for a normal-ordered string bracketed by a(f) and a*(f) has the endpoint contraction d. Contracting the endpoints into the string gives the rank-one cofactor update with vectors Lf, exactly the determinant expansion since terms with two updated columns vanish. Gauge invariance kills unbalanced strings. Thus the conditional state is quasifree. Both labels have identical d. Include a heralded failure as a random guess with no additional observation. Keep the same η=.8 empty-register capture, temperature-independent transfer and ideal counting. The retained class may select either best thermal single mode and any partner, with no slew cap.

## TR2772B · PROVED · Thermal distance on the aperture
Let E=exp(−1/(20θ)), w=32θ³E, s=4θ²E+2w. At z=1/20+x the two cosine envelopes vanish at x=0, so |f|≤4x by their slopes and the quadrature normalization. Integrating against E exp(−x/θ) gives 1−d≤w and ||QFf||≤4θ²E by the unit interval and Fourier L¹ bound. Since ||QLf||≤√d, renormalizing adds at most 1−√d≤w. Thus ||u−Qf||≤s, both norms are at most one and the rank-one change is ≤2s.

The background difference multiplier is odd. Its aperture kernel at difference t is bounded by 4π|t|θ² by pairing opposite frequencies, using |sin z|≤|z| and integrating z exp(−z/θ) over positive z. The operator norm is at most the Hilbert–Schmidt bound b=4πθ²/√6. Accordingly each K moves by at most b+2s, but their difference moves by at most r=4s since the sea cancels.

## TR2772C · PROVED · Uniform readout continuity
For two-mode gauge-invariant quasifree states the trace distance is at most the trace norm of the covariance change. Interpolate linearly between positive contractions. At each point diagonalize the tangent, then use linearity of the density derivative in its two diagonal entries. For a unit change in the first entry with the second entry m fixed, the density derivative has diagonal entries m,1−m,−m,−(1−m) in word order, zero off diagonal by the one-particle block formula. Its half trace norm is one. The other direction is symmetric. Integrate the bound, valid also at singular points by polynomial continuity.

Thus any fixed two-mode decision has absolute success change ≤c=η(b+2s), including arbitrary output measurements. Taking suprema preserves the bound for any common control set, so it also brackets the temperature-dependent optimized frontier at every feasible slew cap. It does not by itself establish a loss of order 1/D at fixed nonzero temperature.

## TR2772D · PROVED · Moving eigenline
The sharp contrast operator has simple eigenvalues ±d₀ with d₀>.377 and remaining spectrum zero. The thermal contrast is rank at most two and has these two eigenvalues perturbed by at most r by the Rayleigh principle when r<.377/2. The two absolute values agree since the orbitals are conjugates in frequency, the multiplier real and the aperture symmetric, so the rank-one traces coincide. Projecting the perturbed eigenvalue equation perpendicular to the corresponding sharp line bounds the angle sine by r/(.377−r) using the other sharp eigenvalues. After phase alignment a plane rotation carrying one line to the other has distance from identity ≤a=1.5r/(.377−r). Apply it to the entire thermal frame. Rotating the sharp covariance changes its compression by at most a: subtract I/2 before telescoping, since the sharp covariance is a positive contraction. By C that costs ≤ηa in success. The resulting sharp frame qualifies for Paper 02's retained optimum, including arbitrary basis on the plane. Consequently

    polygon success ≥ .667412−c,
    thermal retained optimum ≤ .664869+c+ηa.

This also covers a competitor constrained to the original eigenline by omitting a. The per-attempt gap is at least (1−w) times the positive difference under A.

## TR2772E · NUMERICAL · Finite comparison
[Exact output](experiments/control.txt) uses π<22/7, √6>2.44 and the first forty positive exponential terms for an upper bound on E. All error bounds increase with θ here. At θ≤1/75 the polygon reaches at least .666646 and every retained competitor at most .665893 conditional on success. The independently rounded per-attempt difference exceeds .000754 using unrounded inputs. Blocking is below 1784 parts per billion. At T=100 ps this covers Θ≤6.398 mK by the SI defining constants. This is a sufficient range, not a critical temperature. CP2770C controls are unchanged because the transfer depends on the designed frame, not the incoming covariance.

## TR2772F · NO-GO · Nonuniform aperture limit
At any fixed positive physical temperature let T grow in this scaled family. Then θ diverges and the background multiplier difference tends pointwise almost everywhere to one half times sign(z). Bounded convergence on each Fourier vector gives strong convergence after compression. The compressed sign has norm one: modulate any fixed unit window function to arbitrarily high positive frequencies and its negative-frequency mass vanishes by translation of an integrable density. The difference norm is always ≤1/2, hence tends to 1/2. Taking zero temperature first instead gives zero by B. This defeats a uniform cold-background approximation over durations, not the possibility of a warm receiver.

## TR2772G · OPEN · Operational frontier
The comparison is binary and assumes an ideal herald. It supplies no finite-trial macroscopic gain. Next test whether a continuously varying coherence in the same packet span can beat the entire thermally matched signal-plane experiment in Fisher information, including off-source calibration. The retained success ceiling cannot be reused as a Fisher bound.
