# Passive real readout by mixing in a reflected sea band
## Record check
[AR2667](../phase-2667-absolute-risk/LAW.md), [SA2661](../phase-2661-slew-aperture/LAW.md), [PC2658](../phase-2658-passive-contrast/LAW.md), [PW2634](../phase-2634-packet-windows/LAW.md), [GS](bibliography/). Reopen 2667-4 with two concurrent modes. Change the short separated slots to overlapping real coupling envelopes on a longer common aperture. Do not compare the resulting numbers as if the two clocks were the same. Priority open.

## SQ2668A · CONDITIONAL · Model
Keep SA2661's p=2 disk of radius b=0.3 with code basis e₀,e₁,e₂ on [−1,1], no phase screen. Angular frequency offsets are in incident half-bandwidths, time in reciprocal units. Use a chiral Markov field with Fermi occupation F at chemical potential −2, temperature in energy units at most 1/24 (including zero). Thus on the code and [3,5] occupation is ≤ε=10⁻¹⁰, and on [−5,−3] vacancy is ≤ε. Incident trials use independent heralded addition as in PW2634, success d=tr((I−F)ρ)≥1−ε, with no other failure information. Since F is real and the packet matrix variation imaginary antisymmetric in real spectral coordinates, d is constant on the disk.

Allow two simultaneous real coupling envelopes, two independent diagonal reset levels, zero detuning, perfect downstream counting and no additional transmission loss. Use nominal capture weight η=0.8 before taper, not an assertion of total efficiency. Compare with all adaptive settings of at most two simultaneous occupations with real rows in the span of the symmetrically restricted signal modes, real passive electronics and identical resets. Independent resets may have nonzero known or fixed unknown populations. No coherent auxiliary input. These are conditional engineering assumptions.

## SQ2668B · PROVED · Response from the sea
Use the unitary Fourier correspondence, writing e_j also for its real even temporal image. Let r₊ and r₋ be translates of the spectral e₀ centered at ±4. Then C=(r₊+r₋)/√2 and D=i(r₊−r₋)/√2 are real in time. In setting j=1,2 use rows

    g=(e₀+C)/√2,   h=(e_j+D)/√2.

They are orthonormal. Taper both by the real even function χ equal to one through |t|≤256, decreasing linearly to zero at 512. Actual rows are √η times these tapered modes. Each unscaled taper error is ≤δ=1/40 by Parseval on spectral derivatives: squared temporal second moments are at most 13(π/2)² by disjoint supports, including the translated reference. The row operator before √η remains a contraction.

Write K for the two-level covariance on the off state, including reset. For pure injection the conditioned state is quasifree with covariance update (I−F)|f〉〈f|(I−F)/d before capture: in the Wick determinant with the two external fields, the scalar Schur complement gives exactly that rank-one update, as in PW2634B. Equivalently expand the four-field count with the two external fields: the direct contraction gives d det K, and contracting both externally into the counted fields gives the contraction with adj K. Thus for mixtures the joint occupation probability is det K + tr(adj K Δ), where Δ is the compression of (I−F)ρ(I−F)/d by the actual rows. This uses linearity after conditional reweighting. Taking det(K+Δ) for the mixture would be incorrect.

First replace Δ by the compression of ρ alone. Its derivatives have zero diagonal and off-diagonal −iη times real coefficients M_jk (two-row minors on columns 0,k). Before taper M=I/2. A row of M changes in Euclidean norm by ≤2δ: project the difference of the two exterior products onto the orthonormal wedge coordinates 0,1 and 0,2 and telescope. Thus ||M−I/2||≤2√2δ<0.071. Write s_j=−Im K₁₂/η. Reset contributes only a real matrix. The untapered fully occupied lower reference and empty other bands give s_j=1/4. Actual |s_j−1/4|≤2δ+ε by contraction and the band bounds.

For T=−(1−2n₁)(1−2n₂) the resulting response matrix is 8η² diag(s) M by expanding the joint probability. Thermal correction to each unit-direction incident derivative has operator norm ≤(2ε+ε)/(1−ε)<4ε before capture, by telescoping the two vacancy factors and the denominator. Since 0≤adj K≤I, a row error is bounded by 2·2·4ε+4·2·4ε=48ε. Therefore the true symmetric response part is bounded below by

    [8η²((1/4−2δ−ε)/2 − (1/4+2δ+ε)0.071) − 200ε] I > 0.38 I.

At zero temperature both separate occupations are exactly blind. The response lives in their joint law.

## SQ2668C · PROVED · Simultaneous synthesis
Let w(t) be the real column of the two desired row values. In the ideal common-port passive Markov equation dc=−kkᵀc dt/2+k dA, prescribe a terminal transfer U(end)=I and solve backward U′=U kkᵀ/2 with k=U⁻¹w. Then (UUᵀ)′=wwᵀ, so UUᵀ=I−∫_t^end wwᵀ≥(1−η)I. Local existence on invertible matrices extends throughout by these norm and inverse bounds. Variation of constants gives the requested final rows U k=w with real initial transfer. No extra phase drive is used.

By Bessel on [−5,5] the vector of untapered temporal evaluations has norm ≤√(5/π), derivative norm ≤5√(5/π). Hence ||k||≤2√(5/π)<2.6 and ||k′||≤2.6(5+1/256)+2.6³/2<22 a.e. from differentiating U⁻¹w. Both endpoints vanish. This requires simultaneous coupling to the same port, without extra coherent level interactions. A finite derivative cap does not imply a hard Fourier cutoff.

## SQ2668D · PROVED · Absolute pilot budget
Per row use 17999 unknown trials and 8000 for each of ±b times the two coordinate directions. Fit slope columns by signed differences over 2b and intercept by the average of the four standard means. Project the slope matrix in Frobenius distance onto sym A≥0.38I as in PC2658. Call it B. Use B⁻¹ on the unknown mean minus fitted intercept and project onto the disk. Since |T|=1, the expected squared norm of the unknown mean error minus intercept error is ≤2/17999+1/16000. Also b² times the expected squared Frobenius slope error is ≤2/8000, including projection. The triangle inequality in mean square, without assuming fitted intercept and slope independent, gives RMS at most

    (√(2/17999+1/16000)+√(2/8000))/0.38.

There are 99998 accepted trials. Allow two retries total and return the disk center on exhaustion. Three failures among 100000 attempts have probability ≤(100000 ε)³ by the union bound on triples. Conditional accepted samples retain their stated laws by independent heralding. Adding b² times this failure bound to squared risk still gives RMS below 0.077. The bound assumes stable affine response and accurate absolute standards.

## SQ2668E · PROVED · Matched real rival
Every real signal-span row is even in time on the symmetric aperture, hence real in frequency. All off covariances are real for these rows. The idealized compressed ρ derivative in time coordinates is imaginary antisymmetric, so both diagonal response and its adjugate pairing vanish. For nonzero temperature the previous 4ε derivative error bound suffices: each marginal derivative is ≤4ε and the joint derivative ≤8ε. The four words by inclusion-exclusion have total absolute derivative ≤48ε. Between opposite disk points the per-shot total variation is therefore below 200ε, including the common herald law. Adaptive coupling or induction on histories bounds transcript variation by 100000·200ε. The equal-prior posterior squared error at antipodes is at least b²(1−TV) by OS2657E. Thus worst RMS exceeds 0.299. This covers joint processing of two real signal-span counts, including arbitrary classical postprocessing. Separate incident time or energy density samples alone have identical laws.

Complex signal mixing is a serious rival. In the untapered sharp model a single occupation in (e₀+i e_j)/√2 directly reads 1/3+θ_j. The real restriction is essential. No optimality against complex control or unqualified Pillar IV verdict follows.

## SQ2668F · NUMERICAL · Arithmetic
[Checks](checks/), [output](experiments/control.txt). Rational bounds use 3<π<22/7 and the positive exponential series. The long aperture, common-port dynamics, finite temperature and reset model require physical validation. No device result or priority claim.
