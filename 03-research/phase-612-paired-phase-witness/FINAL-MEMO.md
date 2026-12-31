# CLOSED · A drifting reference and a paired witness

## Record check

[611-1](../phase-611-coherent-mask-witness/FINAL-MEMO.md) reopens with drift and failures. [531](../phase-531-paired-clock-calibration/FINAL-MEMO.md) treats a different phase protocol and [412](../phase-412-band-reference/FINAL-MEMO.md) treats phase standards. [Search limits](bibliography/README.md). The six-role independence condition, analyzer budget and numerical choices were made after design. The initial 0.18 radian sufficient inequality failed after adding analyzer error. The [corrected check](checks/pairs.py) uses 0.19 in its [receipt](experiments/pairs.txt).

## PPW1 · PROVED · Paired estimand and nulls

Use two independent copies of the [611](../phase-611-coherent-mask-witness/FINAL-MEMO.md) apparatus per pair, P bypassing the unknown phase and S sampling it. For each copy choose three fresh independent fair axis bits (0=X,1=Y) after preparation, independent across copies and of hidden variables. Define U=2 i^k times the product of the three signed count differences, where k is the number of Y choices. Record zero for flagged preparation failure, with no resampling. By expansion E U=Z. Record V=U_S conjugate(U_P). Allow arbitrary past-pair history. The following bounds apply conditional on that history.

* For a six-role local model, responses factor across the six party-copy roles given shared randomness independent of the current axes. Hence |E V|≤1/2 by multiplying two CMW2 bounds before averaging. This permits arbitrary shared classical drift and correlations of the two success flags set before the axes.
* For a mixture of products of two convex Gaussian preparations, including shared classical variation, assume each has a common capture before its axes and separate readout. Permit each local signed observable to deviate in operator norm by at most 1/1000 from its nominal Pauli count difference, still contractive. Each triple mean moves by at most 3/1000 by telescoping, hence each complex mean by at most 9/2000. Therefore |E V|≤(1/2+9/2000)²<1/2 by CMW2. Preparation flags here must leave the accepted states convex Gaussian under the null. This is not a bound on a general entangled Gaussian state spanning both copies.

The test excludes each joint null, without locating which copy violates it.

## PPW2 · PROVED · Finite confidence with arbitrary common offsets

Let N=50000 pairs (100000 attempted preparations, including 50000 references).

For a fixed direction the raw projection Y has conditional second moment at most 8 because the real and imaginary axes occur equally often. In the two nulls the conditional mean modulus is ≤1/2. In the alternative below it is ≤(1+9/2000)²<2 since the ideal Z is twice a density matrix entry of modulus ≤1/2. Thus the centered bound 6 holds in every tested model. For 0≤λ<1/2 the conditional exponential moment of the centered projection is bounded by exp(8λ²/(2(1−2λ))) by Taylor expansion, using j!≥2·3^(j−2) for j≥2. Iterate conditional expectations and use λ=t/(8+2t). The one-sided tail for the mean minus its average predictable mean is ≤exp(−Nt²/(2(8+2t))). Among sixteen equally spaced directions one projects at least cos(π/16)>49/50 of any vector length. With e=13/200 and t=49e/50 the union probability is <1/10000 by the exact exponential series check.

Reject both nulls for |mean V|>1/2+e. False rejection has probability below 0.0001 under either specified null. No per-pair phase estimate is used.

## PPW3 · CONDITIONAL · Power and angle under transferable calibration

Assume the CMW3 pulse model, guard and independent uniform transmission 0.95. On joint preparation success the two copies are independent conditional on their common hidden parameters. Assume each pair has conditional joint success probability at least 0.99², for example independent 1 percent erasures. All other preparation faults must fit the phase model below. The phases are γ and γ+θ+δ with arbitrary shared γ changing every pair, fixed unknown θ and |δ|≤0.01 radians. The two local analyzer sets satisfy PPW1. Errors may depend on the past. These are assumed tolerances, not estimates extracted from the witness data.

Put a=0.95³ and b=36/1024+(9/2000)/a. Each conditional mean Z differs from a times its unit phase by at most ab by CMW3. Multiplication, followed by |exp(iδ)−1|≤|δ|, gives an error at most a²D from a² exp(iθ), with D=2b+b²+0.01. Averaging the joint successes makes the predictable average lie within RD of R exp(iθ) for some R≥0.99²a². On the single concentration event of PPW2 the observed modulus exceeds 1/2+e because R(1−D)>1/2+2e. Its argument estimates θ modulo 2π with error below 0.19 radians since D+e/R<sin(0.19). Both promises thus hold together with probability above 0.9999. No count was dropped. Extra hardware qualification trials, source fabrication, timing and verification of the bounds are outside this allocation.

## PPW4 · NO-GO · Two distinct transfer failures

If the differential offset is unrestricted, θ→θ+c and δ→δ−c leave all phases unchanged, so no shot budget identifies θ. Even a radius d≤π/2 permits identical data for θ=±d, δ=∓d and hence worst expected circular distance at least d by triangle inequality.

If each party can remember its own pilot axis p when its signal axis s arrives, let its pilot response be one and its signal response be minus one only for (p,s)=(1,0). Its local weighted average of i^(s−p) times both signs is (1+i)/2. The three-party product gives |E V|=4|(1+i)/2|³=√2 with no interparty communication. Thus fresh private settings alone do not justify the six-role bound. Separate isolated readouts or an independently justified reset are essential.

## OPEN

Find a reference protocol whose witness is valid against within-party memory. Measure analyzer and differential transfer costs independently. Compare resource-matched sources before a device claim.
