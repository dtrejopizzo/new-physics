# CLOSED · Paired calibration before band reconstruction

## Record check

[506-2](../phase-506-calibration-coverage/FINAL-MEMO.md) reopens with the same two ports for probe and source. [Search](bibliography/). Priority OPEN. The tapered kernel, two regularity classes and numerical allocations are post-design. The comparison concerns sufficient resource orders, not a certified device.

## DPC1 · PROVED · Observable scores

Keep [DLY3](../phase-503-delay-complexity/FINAL-MEMO.md) with envelope band [−π,π], known carrier, N≥2 integer cells of interest [0,N], leakage ε, padding P≥1 and precise tags on I=[−P,N+P]. Keep [BPS1](../phase-504-blind-phase-sampling/FINAL-MEMO.md) including independent attempts, constant port efficiencies per setting with unknown mean ≥η₀, full detection including a coarse outside flag and four randomized commands. Allow an arbitrary repeated unit multiplier q_d(x) per positive lag d=1,...,N−1, identical for source and probe at that lag. At lag zero use unsigned tags. Assume the calibrated input paths share the same time origin and delay. We do not assume the modulated output stays in the band.

Use b source attempts per lag and a trusted probe attempts per positive lag. Keep the first m and M detections respectively including outer flags. For m<bη₀ and M<aη₀ charge any shortage by

    L=N exp(−2(bη₀−m)²/b)+(N−1) exp(−2(aη₀−M)²/a).

As in BPS1, conditioning on sufficient detections leaves independent marked samples. For either input, the score Z twice the signed unit command phasor has first-moment density q_d times the input slice and time density equal to the average of the path densities. Write f_d(x)=ρ(x,x−d), p(x)=ρ(x,x).

Use the normalized real envelope u(x)=sinc(x/H)/√H, H=2(N+P), sinc(v)=sin(πv)/(πv). Fourier transformation gives support [−π/H,π/H]. For x in I both u(x) and u(x−d) are ≥2/(π√H). Put r_d=u(x)u(x−d), w_d=(u(x)²+u(x−d)²)/2. Thus w_d/r_d²≤G=5(N+P), since π²<10.

Partition I into equal bins of width h. At each positive lag estimate the bin mean of q_d by the average over M retained probe shots of Z times the bin indicator divided by h r_d(x), with zero outside. Call the resulting piecewise constant function Q. Its expectation is the Lebesgue bin average, of modulus ≤1. Its vector covariance is bounded by 4G/(Mh) times identity by disjoint bin support and the second moment. Do not normalize Q to unit modulus.

## DPC2 · PROVED · Reconstruction and noise

Use the shifted cardinal grid x_i=i+U of DLY3. For each entry i−j=d≥0 average over m retained source shots the kernel K(x−x_i) times Z conj(Q(x)) in I, zero outside. For d=0 replace the score product by one. Use

    K(t)=3 sinc(3t) sinc(t).

Its Fourier multiplier in cycles per unit time is the convolution of the indicators of [−1.5,1.5] and [−.5,.5]. It equals one through absolute frequency one and drops linearly to zero at two. Its squared integral C is 8/3 by Parseval. Thus convolution reproduces the unmasked f_d, since its frequencies are band differences. Use reflection and Frobenius projection as in DLY3.

The error from clipping this ideal integral has Frobenius norm ≤N/(π²P²), by |K(t)|≤1/(π²t²) and ∫|f_d|≤1. Let

    E² = 2 Σ_{d>0} ∫_I |f_d|² |q_d conj(E Q)−1|²

where EQ denotes the expected bin estimate. The mean-square Frobenius cost of the interior bias over the shift is at most E²: averaging sample locations tiles a subset of the line and convolution by K contracts L². The expected squared Frobenius noise about the conditional-on-grid mean is at most

    W = C [4(2N−1)/m + 4G/M + 32G(N−1)/(m M h)].

Indeed expand each diagonal into source fluctuation at mean probe, probe fluctuation at mean source and centered product. Independence and centering make these pairwise uncorrelated. At fixed x the expected sum of squared kernel weights over U is at most C by tiling. Thus source noise costs ≤4C/m per diagonal. For the probe term its bin coefficient at entry i is the integral of K(x−x_i) q_d(x) f_d(x) on that bin. Squared modulus is at most h times the integral of the squared integrand. Apply the covariance bound, sum and average U. The cost per diagonal is ≤4GC∫|f_d|²/M. Both triangles together satisfy

    2 Σ_{d>0} ∫ |f_d|² ≤ ∫ p(x) Σ_{d integer} p(x−d) dx = 1

by positivity, Hermiticity and the shifted cardinal identity. For the product, condition on the probe fluctuations and use the source second moment with pointwise expected squared probe fluctuation ≤4G/(Mh). This gives 16GC/(mMh) per positive diagonal before reflection. The many cross pairs are not independent samples.

By DLY3's compression and density projection proof, expected trace distance is at most

    L + √ε + ε + √N/2 [ N/(π²P²) + E + √W ].

All reconstruction acts on the original band. No analytic continuation or collective measurement occurs.

## DPC3 · PROVED · Two phase regimes

For individually Λ-Lipschitz q_d the bin oscillation gives E≤Λh by the summed slice bound. For common endpoint response q_d(x)=v(x)conj(v(x−d)) with unit v of total chord variation V on [−N−P,N+P], jumps are allowed. Let l(x) be variation within the bin of x, and l_d(x−d) variation in that bin translated by −d. The squared phase error is bounded by 2l(x)²+2l_d(x−d)². Because d is integer, choose h=1/J for integer J and P integer, so both partitions lie on a common lattice. Extend l over that lattice, with consistent one-sided values at boundaries irrelevant to integration. Summing over all signed lags bounds the first contribution by 2∫p l²≤2hV² using p≤1 and Σ l_bin≤V. For the second, substitute y=x−d, extend to all signed lags and use the same bound. More explicitly the factor two for reflection in E² can be absorbed by adding the transposed region with both endpoint terms exchanged. Hence E≤2√h V.

At fixed phase budgets choose P proportional to N, h reciprocal of an integer of order N, and m,M of order N² with constant reserve in attempts. Then W=O(1/N) and E=O(1/√N). Constants can be chosen for every fixed target above √ε+ε by first making h small then increasing m,M. This retains the linear fixed lag count and cubic sufficient total attempts, including calibration, under either promise. DLY2 still obstructs shorter menus in order since a common identical instrument gives identical probe records.

## DPC4 · PROVED · Paid example and limits

Use the nonempty DLY4 class N=4, ε=.0025. Choose P=4, η₀=.8, Λ=.1 per normalized unit. Each of three positive lags takes 16000 probe attempts, each of four lags 13000 source attempts. Retain M=12200 and m=9900 respectively. With 240 bins the [check](checks/ports.py) and [receipt](experiments/ports.txt) give expected trace distance below .295541. The bound is for the Lipschitz case and includes 48000 probe and 52000 source attempts. The score is not a probability of correct classification. The previous collective calibration example has a different target and aperture.

## OPEN

Can clipping and time resolution be priced without an outside detection flag or a shared perfect clock? The sinc probe has temporal tails. Source preparation, hardware transfer, phase matching between input types and thermal backgrounds remain unverified.
