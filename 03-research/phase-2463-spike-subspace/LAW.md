# Two batches without spike alignment
## Record check
[Design](DESIGN.md), [screen](bibliography/). Extend [AO2462](../phase-2462-aligned-occupation/LAW.md) at depth two. Use the notation and star task of [GA2461](../phase-2461-growing-anchor/LAW.md).

## SS2463A · CONDITIONAL · Experiment
Let B=2, p=max(4s+3/2,2s+2), D=ceil(A N^(1/p)), ε=D^(−2s), l=ceil(√D), q=l/D. Keep known visibility bounded below, unit efficiency and the continuum star tail. In the first D partner coordinates assume
    R=S+E,   S≥0, rank S≤k,   E=E*, ‖E‖≤C/D
with fixed k≥1,C≥1 and physical occupation R. No eigenvectors, eigenvalues or decomposition are given. The vacuum minor gives xx*≤R because each pair coincidence involving the distinguished orbital is bounded by the partner occupation. In particular tr S≤2+C. We prove order ε at two batches.

## SS2463B · PROVED · Random compression
Let U embed l random orthonormal columns in D dimensions, J=U*/√q, μ=tr E/D, z=Jx. Except with probability exponentially small in l,
    1/2 ≤ ‖Jv‖ ≤ 2 for unit v in span(x,ran S),
    ‖U*EU−μI‖ ≤ C'√q/D.
For the first assertion use GA2461B's exponential estimate on a fixed 1/16-net of this fixed-dimensional sphere, extending first the upper bound and then the lower by triangle. For the second, for a fixed unit test the quadratic form minus μ has law Σ(e_i−μ)X_i/Σ X_i where e_i are eigenvalues and X_i independent mean-one exponentials. The denominator is ≥D/2 except with exponentially small probability by the exponential moment. For b_i=D(e_i−μ) bounded by 2C, log E exp(t Σ b_i(X_i−1))≤t²Σ b_i² when max |t b_i|≤1/2, by expanding −log(1−t b_i). Taking t of order K√q with constant depending on C yields a two-sided tail ≤2 exp(−c K² l) for threshold K√q/D on the original form, apart from denominator failure. A complex quarter-net of size ≤9^(2l) by ball packing, and the Hermitian net factor two, give the assertion for fixed large K and large D.

## SS2463C · PROVED · First batch
The compressed R has trace O(q) by B. Fit H=U*RU/q and zz* separately to operator error C₁ ε. For zz* use GA2461C divided by q. For H use the same quadratic median net, measuring a random sign direction u and an independent sign direction v through the normalized single orbital u+ζv, with uniform cube root ζ. The score l² conjugate(ζ) ‖u+ζv‖² times its click times uv* has mean U*RU by phase selection. At a zero orbital return zero. For unit f its quadratic second moment is O(l²/D): bound the fourth power of the normalization times the hit probability by 4 times the unnormalized occupation, average phases and use E |f*u|² u*(U*RU)u≤3 tr(U*RU)/l² by sign fourth moments and E|f*v|²=1/l. Hermitianize. The CP2419F median construction fitting positive matrices of bounded trace after rescaling gives error O(√(l³/(DN))/q)=O(ε) off an exponentially small event. Write the fits as Ĥ and Z. Choose Z rank at most one.

Let δ=ε+1/l. Take high eigenvectors h_i of Ĥ with eigenvalues λ_i>Kδ for a fixed sufficiently large K depending on the bounds. There are at most k by the rank of S and ‖E‖/q≤C/l. Cap at k even on failure. Let P be the complementary projection. Then PHP≤C₂δ P. All subsequent estimators use independent second-batch records with fixed positive fractions depending only on k.

## SS2463D · PROVED · Low occupation branch
Use a unit leading direction h in P of PZP, arbitrary in the complement of the high space at ties. If ‖Pz‖²≥4C₁ ε, then |h*z|²≥2C₁ ε by Rayleigh comparison. Use AO2462C's exchange column at full dimension with anchor Uh. Its mean is x times the conjugate of √q h*z. Its squared fluctuation is at most C D²(1/D+qδ)/N by the bound on PHP. The expected squared mass missed by its span is at most this divided by q times the lower bound on |h*z|², hence
    O(D²δ/(N ε))=O(ε)
since N is comparable to max(D²/ε,D²/(l ε²)). This uses projection of the mean perpendicular to the observed column, including a zero observation.

## SS2463E · PROVED · High occupation branch
If ‖Pz‖²<4C₁ ε, put c_i=h_i*z and b_i=c_i/(λ_i−μ/q). These coefficients serve only in the proof. Since zz*≤H, |c_i|²≤λ_i+C₁ε and |b_i|²≤C'/λ_i. Define v_i=S U h_i/√q. Then
    ‖Jv_i−(λ_i−μ/q)h_i‖ ≤ C'(ε+√q/l)
by B and C. Consequently
    ‖x−Σ b_i v_i‖² ≤ C'[ε+(ε²+q/l²)/δ] ≤ C'' ε.
Indeed apply the lower embedding bound in B to this difference, expand z in the high and low spaces and use fixed k, δ≥1/l and 1/D≤ε. This step needs no spectral gap between spikes.

For every high direction use AO2462C's neutral column divided by √q. Its mean differs from v_i by at most C/(D√q). Its squared fluctuation is O(D² λ_i/N) since h_i*Hh_i≤λ_i+C₁ε and 1/l≤λ_i/K. Thus the expected squared error of their linear combination with coefficients b_i is O(D²/N+1/(D²qδ))=O(ε) by squared triangle. Their observed span therefore misses expected mass O(ε). No knowledge of μ or of the c_i is needed.

## SS2463F · PROVED · Joint validation and converse
Keep the span of all high estimates and the low estimate. Conditional on these columns project independent full-band CP2419E scores onto this at-most-(k+1)-dimensional space using data drawn in parallel. Hermitianized entries have variance O(D) by polarization of the uniform quadratic bound on sums and imaginary sums of basis vectors. Hence the average after visibility correction has expected Frobenius error O_k(√(D/N))≤O(ε). Nearest positive rank-at-most-one fitting and RD2417C's orbit inequality cost O(ε). Add missed mass by orthogonality, tail by the shell assumption and exponentially rare failures by unit-ball clipping. This achieves the stated order. FD2460's hard states belong to A with S=2xx* and scalar residual. Its depth-two and sequential bounds at D supply the matching converse for large A. The argument does not treat rank growing with resolution or the full non-star block.

## SS2463G · NUMERICAL · Controls
[Exact controls](checks/control.py) test scale absorption and the high-space scalar weight bounds. The Haar statement is analytic.
