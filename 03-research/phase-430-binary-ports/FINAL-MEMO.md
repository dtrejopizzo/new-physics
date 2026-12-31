# CLOSED · Invert the probe distribution given two clicks

## Record check

[429-1](../phase-429-finite-exchange-router/FINAL-MEMO.md) reopens for binary counters with unequal efficiencies. [Search](bibliography/). Priority OPEN. The port distance cut, sample count and gate scan followed the conditional identity. All performance claims are conditional on the explicit physical model.

## BIP1 · PROVED · Exact cancellation for pair-dependent efficiency

Keep the seven-path FER2 sine network, twelve uniform EER2 reference projectors P and independent signal draws with mean ρ. Put X=ρ−I/3, D_P=12(P−I/3), f_P=tr(Pρ), G=cos²(π/8). Each port supplies one bit for the entire attempt. Keep only records with two distinct occupied ports of cyclic distance 1 or 3. A double arrival at a single port cannot pass this cut. The instrument must not create a second occupied port from such an event except within a separately priced error allowance.

First consider whole-line counts, exact optics and probes. For an unordered pair a of distinct ports let c_a be the cosine of its angle difference, g_a=G c_a. The chance of registering both ports given their occupancy is an unknown constant w_a independent of P and of the signal. No model of failed records is required since they are discarded. By FER1,

    Pr(a registered | P) = 2 w_a (1−g_a f_P)/49.

The EER2 identities give E_P D_P=0, E_P f_P=1/3 and E_P D_P f_P=X. Therefore for any retained pair with w_a>0,

    E[D_P | a registered] = −g_a X/(1−g_a/3).
    b_a = 1/3−1/g_a,      E[b_a D_P | a registered] = X.

Every mixture of such pairs works, without estimating their relative efficiencies. For a score scalar times D_P this weight is forced by unbiasedness for all X and arbitrary unknown pair mixtures. If g_a=0 that pair's conditional law contains no signal. At distance two the small cosine leads to a large inverse, motivating its exclusion. This cut is not claimed optimal.

The normalization matters. For X≠0 and a single active pair, multiplying D_P by FER1's full-data score −2c_a/G instead yields 2c_a² X/(1−g_a/3). This multiplier need not be one. In particular for distance three it exceeds one since |c_a|>.9 and 1−g_a/3≤4/3. A count rule that simply deletes unresolved pairs and reuses the previous score is not universally unbiased.

## BIP2 · PROVED · Finite-gate perturbation

Now require w_a∈[.64,1] for each retained pair. Independent port efficiencies at least .8 suffice. Require their product or joint registration probability to be stable conditional on the actual distinct pair, including across arrival times, settings and hidden preparation variables. Use iid attempts. Keep FER3's calibrated slot delay and phase frame, probe trace distance τ, phase increment errors α, path skew hT and displaced gate [−R,7d+R] in units T. For the electronic error model allow a port-pair assignment error of probability at most q given in-gate double capture and setting, before binary saturation and loss. Require no extra clicks on incomplete capture. Define

    v=5πh,   e=v+q,    H=τ+α²,    L=R−1−h,
    l=2[1/L+5/(πβ L²)]/(βπ²).

By FER3, v is the full-record TV allowance for residual delay error and l bounds gate rejection uniformly. Write z₀ for ideal probability of retention including the actual w_a and z for its perturbed counterpart. Set

    z₀ = Σ_a 2w_a(1−g_a/3)/49,   B ≥ max |b_a|,
    C ≥ Σ_a 2w_a |g_a|/49,       Δ = CH+e+l.

Here sums include only retained pairs. At fixed P, replacing the nominal overlap by an imperfect probe and multiplying it by |γ|²/G changes the effective overlap by at most H, since the visibility ratio lies between cos²α and one. This holds even after averaging fluctuations conditional on the probe. Hence |z−z₀|≤Δ. For the unnormalized expected scalar score at each P (zero on rejection), the corresponding perturbation is bounded by

    z₀ H + B(2e+l).

Indeed |b_a g_a|=1−g_a/3, so the first contribution sums exactly with the ideal normalization. Extend mislabelling by identity outside double capture. TV errors use score range 2B and rejection removes at most B per lost trial. These bounds do not assume that gate survival is independent of P.

A scalar response perturbation uniformly bounded by u moves its EER2 matrix average by at most √12 u by duality. The ideal unnormalized matrix average is z₀ X. Since ||X||_HS≤√(2/3), if z≥z_min>0 the conditional score bias is bounded by

    b = √12 [H(1+Δ/z_min)+B(2e+l)/z_min] + √(2/3) Δ/z_min.

The second moment of any retained matrix is at most 96 B². Use the first n=16500 retained records out of 50000 attempts. Report the density projection of I/3 plus the sample average, or I/3 on failure. As in XSC3 the conditional marks are iid and the failure probability is ≤exp(−12) whenever μ=50000 z_min exceeds n and (μ−n)²/(2μ)>12. This gives squared mean-state risk ≤96B²/n+b²+2 exp(−12).

## BIP3 · PROVED · Numerical envelope

The three distinct nontrivial cosines solve 8x³+4x²−4x−1=0 by the seventh-root sum. They lie respectively in (.623,.624), (−.223,−.222), (−.901,−.900) by monotonicity of cosine on [0,π] and the three sign changes in the [check](checks/). Also G>.853. There are seven unordered pairs at each retained distance. Thus

    z_min=.64[4/7+.853(2/7)(.900−.624)/3]−Δ,
    C=(2/7)(.624+.901),
    B=max(1/(.853·.623)−1/3, 1/(.853·.900)+1/3).

With τ=.01, α=.1 radians, h=.0001 and q=.001 the [receipt](experiments/binary.txt) rounds retention down and squared risk up.

| R | Gate duration | Retention lower | Risk upper |
|---|---:|---:|---:|
| 48 | 111.75T | .358379 | .152183 |
| 64 | 143.75T | .361173 | .115800 |
| 96 | 207.75T | .363844 | .086685 |

Seven threshold outputs suffice at R=64 under these assumptions. All 50000 reference electrons and 50000 unknown electrons are counted. The .125 target is a design criterion. This does not compare with all alternative controls or demonstrate laboratory feasibility.

## BIP4 · NO-GO · Unrestricted setting-dependent pair thinning

For the retained-pair experiment alone, unmonitored setting dependence can hide state changes. Start with ρ=I/3 and all w_a=.8. Perturb ρ to I/3+diag(.01,−.01,0) with corresponding f'_P. Set w'_{a,P}=.8(1−g_a/3)/(1−g_a f'_P). Since |f'_P−1/3|≤.01 and |g_a|≤1, these probabilities remain in [.64,1] by bounding the ratio between 1/(1+.015) and 1/(1−.015). All retained probabilities conditional on P agree exactly, as does the aggregate rejection symbol. This counterexample permits arbitrary joint pair efficiencies. It need not factor into seven independent efficiencies and does not address information in resolved single-click failures.

## OPEN

Can the full seven-bit record price setting-dependent loss under a factorized single-port detector model, or does a residual gauge remain?
