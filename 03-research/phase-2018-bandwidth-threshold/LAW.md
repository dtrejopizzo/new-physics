# A bandwidth transition in calibrated paired reconstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CR2017A–H](../phase-2017-calibrated-rate/LAW.md), [paired likelihood](../phase-2016-paired-fibres/LAW.md). The explicit stress point in F was chosen after the analytic bounds. No priority assertion.

## BT2018A · PROVED · Model and threshold
Keep exactly the state, aperture, background, single-rail count, calibration and risk definitions of CR2017A. Each selected complex temporal gate h is now normalized in L²[−1,1], belongs to H¹₀ and obeys ||h′||₂≤Ω. This is rms angular frequency about a fixed carrier by zero extension and Plancherel. For physical aperture length T the dimensional cap is 2Ω/T with the band rescaled reciprocally. There is no hard spectral cutoff, per-gate precision floor or joint two-rail readout.

Write λ=π²/4, s=Ω²−λ and n=N min(s,1)² for s≥0. The normalized Dirichlet eigenfunctions sin(jπ(t+1)/2) have eigenvalues j²λ. Expanding the zero-boundary gate in this basis (odd periodic extension and Parseval for the derivative) shows s<0 is infeasible. For e(t)=cos(πt/2) the orthogonal component h⊥ satisfies

    ||h⊥||² ≤ s/(3λ).

For s≥0 the minimax expected half trace loss has order one on bounded n and order log log n / log n as n→∞, uniformly over sequences of caps with the fixed CR2017 promises. In particular consistency is equivalent to n→∞. B–F prove this. At zero slack only e up to phase is available.

## BT2018B · PROVED · Simulating polynomial gates
Fix m and let P range over the m² unit Legendre polarization tests of CR2017B, of degree <m. Put w=1−t², z=wP. Then ||z||≤1 and ||z′||≤D=4m 8^m by the coefficient sum bound of CR2017C. Take δ=√min(s,1)/(2D) for s>0. Use e and both normalized gates (e±δz)/||e±δz||. The latter have squared derivative norm minus λ equal to

    δ² (||z′||²−λ||z||²) / ||e±δz||² ≤ s,

by integration by parts against e and ||e±δz||≥1/2. Complex conjugation for hole gates preserves this bound. For each signed excess quadratic form Q the exact identity

    Q(z) = [ ||e+δz||² Q(normalized plus)
           + ||e−δz||² Q(normalized minus) − 2Q(e) ] / (2δ²)

eliminates the unknown interference. This is postprocessing of independent counts, not coherent mixing between trials.

Use q=floor(N/[6(2m²+1)]) shots per gate, rail and setting (off, pilot, signal), reusing e and off estimates. For N≥12(2m²+1), each Q(z) estimate has root mean square error ≤C δ^(−2)/√q by triangle inequality. Polarization now measures the outer product of the m coefficients of wWg for each of the four band products g of CR2017. The expected Hilbert–Schmidt error is ≤C m δ^(−2)/√q by summing squared entry errors. The positive rank-one fit and phase inequality of CR2017B give expected vector error ≤C m D n^(−1/4) up to phase. Shared data require no independence across matrix entries.

## BT2018C · PROVED · Recovering the Taylor polynomial
Let Π be projection onto degree <m and G=ΠwΠ on that space. Every unit polynomial there has sup norm at most 8^m. Edge strips each of width b=1/(4·64^m) carry together at most half the mass. On the remainder w≥b, so G≥b/2 and ||G⁻¹||≤8·64^m. For the degree <m Taylor polynomial T of Wg the deterministic discrepancy ||ΠwWg−GT||≤4/m! by CR2017C. Apply G⁻¹ to the fitted vector. The expected polynomial error relative to T is at most

    C 64^m (m D n^(−1/4)+1/m!).

Following CR2017C and H, extraction of k moments and projection of the signal and mask costs at most a further C k^(3/2) 8^(m+k) k! in norm. In particular the fixed pilot √15(1−x²)/4 still works. With m=3k and k=floor(log n/(16 log log n)) for sufficiently large n, all new exponential factors contribute O(k) to log error while factorial separation contributes −2k log k+O(k) for bias and the statistical term has log (−3/16+o(1))log n. Both are o(1/k). The O(1/k) tails, clipping, phase locking and division are unchanged by CR2017D,H. This proves the upper bound including calibration. For small n use loss ≤1. The construction is asymptotic and deliberately conservative in its constants.

## BT2018D · PROVED · An interior noisy experiment with no linear interference
Take u=v=1/√2, both efficiencies one, the paired inputs empty off and vacuum outside. For any odd normalized packet f the two signal probabilities are β/2 ± |〈h,Wf〉|²/2 after conjugating the hole gate, with β=||W* h||². This follows from the paired vacuum's half occupation in the band. Off and pilots have identical laws across alternative packets. W maps odd to odd, so signal amplitudes use only h⊥. For s≤1/25,

    ||h⊥||² ≤ s/7,   ||W on odd inputs||² ≤ 2/(9π).

The latter bound integrates sin²(xt)/(2π)≤x²t²/(2π) over the square. Hence any signal increment has magnitude ≤s/(63π)<s/196. For either fixed rail this also bounds the difference across any two odd packets because the increments have a common sign.

For e the transform magnitude on the band is at least (4/π)cos(1)/√(2π) by evenness and positivity. Thus ||W*e||≥2/π^(3/2)>0.35. Using ||W||≤1 and the decomposition of h gives √β≥0.99·0.35−0.08. Each signal probability therefore exceeds 1/32 and is at most β≤2/π<2/3 by projection onto the band and the full Hilbert–Schmidt bound. In particular the rare-event shot noise of an empty channel cannot be assumed.

For two such Bernoulli laws with difference Δ, the sum of squared differences of square roots is ≤(8+3/4)Δ² by rationalizing both components. If this is at most a at every common history, the transcript affinity (integral of the product of square roots) is at least (1−a/2)^N by conditional integration, including randomized design kernels shared by both hypotheses. Use a≤2. Cauchy–Schwarz gives total variation ≤√(Na). This proves the needed adaptive square-root scaling.

## BT2018E · PROVED · Minimax converse
Use the same odd experiment. Let f₀ be Dirichlet mode 2 on the band. Among even indices 4,6,…,2k+4 pick a normalized real combination h₀ cancelling moments through degree k−1, possible by dimension. These modes are odd functions. With ε=1/(2k+4), f±=√(1−ε²)f₀±εh₀ obey squared derivative bound π²+π²/4<16 by orthogonality. Both have overlap norm 1/2. Their ray distance is 2ε√(1−ε²). Taylor cancellation gives ||Wh₀||≤4/k!, and expanding the squares against h⊥ bounds the probability difference by C s ε/k! for small s. Thus D gives total variation ≤C√n ε/k!. For n→∞ take k=ceil(2 log n/log log n), yielding vanishing variation. For bounded n take a fixed k large enough for variation below one half. The triangle inequality on a maximal coupling yields the claimed lower orders. For s>1/25 the unrestricted lower bound CR2017E applies because N and n are within a fixed factor. For bounded N its coupling bound likewise permits a fixed sufficiently large k. This covers all cap sequences, including subsequences on which n stays bounded.

## BT2018F · NO-GO · Finite-budget obstruction
Even at N=100000, s≤1/25 cannot guarantee expected ray loss below 0.29 in this model. Choose the two odd modes of indices 2 and 4 and mix as in E with ε=2/5. Their squared duration is (37/25)π²<16. D gives variation ≤√(100000·35/4)/(25·196)<1/5. Half the ray separation times one minus variation exceeds 0.29. This minimax obstruction covers arbitrary adaptive single counts, including known converter and background. It is not a ceiling on other hardware or a probability of classification error. At s=0 all odd packets have identical records. The same pair gives loss at least 2√21/25 even with unlimited trials.

## BT2018G · NUMERICAL · Exact checks
[Controls](checks/control.py) use rational arithmetic for D and F, polarization and positivity of low-order weighted Gram forms. [Output](experiments/control.txt). The elementary bracketing 3.14<π<22/7 used here also follows from Machin's formula and alternating arctangent sums. No optimization over sampled gates or laboratory validation is intended.
