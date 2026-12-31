# CLOSED · A shorter threshold for a phase score

## Record check

[906](../phase-906-burst-clock-links/FINAL-MEMO.md) BCLK1–2 concern faithful transmission of a full payload. [891](../phase-891-finite-clock-band-cost/FINAL-MEMO.md) FCBC1 allows a synchronized finite reference. Here discard the kinetic packet after the positive-band source and transmit the four-rail label coherently. [Search](bibliography/), [check](checks/phase.py), [receipt](experiments/phase.txt). Resource examples chosen after design.

## BPBR1 · PROVED · Two complementary outputs

The input is sum_{j=0}^3 exp(ijθ)|j〉/2 with uniform θ and integer energy j in step units. A clock-free isometry sends |j〉 into two systems A,B at total energy E+j for a fixed supply offset E. A private classical coin may select an isometry per trial, with the support cap imposed per setting. There is no coherent system retained, kinetic reference, classical side channel or feedback. The outage cannot depend on the coin. For each j assume at most M distinct A energies in that vector, equivalently M energy splits. Degeneracies are unrestricted. This is a conditional support constraint, not the number of levels of either whole output. On a surviving system allow an arbitrary invariant POVM with an independent, synchronized K-level consecutive ladder, optimized over its state. The receiver knows which output survived. Score is expected cosine of estimation error, worst over either loss chosen independently of θ and the measurement.

The exact optimum is

    (3/4) cos(π/(2M+1)) cos(π/(K+1)).

For a converse decompose the jth encoded vector by A energy x, writing u_j(x) for each component norm, zero off support. Each u_j is a unit vector. Haar averaging selects only adjacent j,j+1. With A surviving, tracing B forces x to pair with x+1. With B surviving, tracing A forces the same x. In either case the local energy rises by one. For a pure reference with amplitudes b_n, invariance therefore pairs n with n−1. The first Fourier operator of the reporting POVM is contractive by dilation or effect Cauchy–Schwarz. Taking absolute values bounds each pair contribution before the factor 1/4 by

    C_K sum_x u_j(x) u_{j+1}(x+1)    or    C_K sum_x u_j(x) u_{j+1}(x),

where C_K=cos(π/(K+1)) bounds sum |b_n b_{n−1}| by diagonalizing the path with off-diagonals 1/2 in the sine basis. Mixtures obey the same bound. This argument works also for degenerate energy spaces by leaving the erased system untouched in the contraction.

The lesser score is at most the average. For each adjacent pair connect the two supports as separate vertex sets by exactly those two pairing rules. Each component is a path: within a residue modulo one the ordering is second-set x, first-set x, second-set x+1, first-set x+1, and missing vertices delete edges. At most 2M vertices occur. On the concatenation of the two norm vectors divided by √2, the path Rayleigh quotient with off-diagonals 1/2 is exactly half the sum of the two overlaps. It is bounded by cos(π/(2M+1)). Sum three pairs.

## BPBR2 · PROVED · Saturation by randomized routing

Let z_i be the positive normalized sine eigenvector on i=1,...,2M. For r=0,...,M−1 put a_r=√2 z_(2r+2), b_r=√2 z_(2r+1). Each has unit norm by reflection. Use the following encoding for l=0,1:

    |2l〉   → sum_r a_r |r+l〉_A |M−1−r+l〉_B
    |2l+1〉 → sum_r b_r |r+l〉_A |M−r+l〉_B.

The offset is M−1. Different total energies give orthogonality. Both outputs fit levels 0 through M+1. For even-to-odd transitions the A overlap is sum a_r b_(r+1) and the B overlap is sum a_r b_r. For the odd-to-next-even transition they interchange. Both together attain the path sum.

Use a fair private switch to exchange the physical output assignments before each trial. No advance shared randomness is needed. Each surviving port now attains the arithmetic average: use the positive sine clock and in every fixed receiver total-energy sector measure the canonical angle, with matrix entries exp(i(x−y)α) on local energies x,y with their complementary clock levels, relative to Haar measure. The matrix is positive of rank one at each angle and integrates to identity. Its first moment aligns all the nonnegative adjacent terms for either assignment. Therefore the decoder need not learn the switch. The same encoder without randomization attains the equal-prior loss average. The worst-loss theorem assumes an oblivious outage. For M=1 a deterministic energy assignment cannot balance three unit steps equally, illustrating why the distinction matters.

**Failed variant.** Coherently storing two orthogonal neutral switch flags and superposing the swapped encoders does not meet the per-vector cap in general. On an odd input the union of the two A supports has M+1 energies. The randomized construction instead bounds each pure setting separately. No bound is asserted on coherent support of a purification of that coin.

## BPBR3 · PROVED · Latency and resources

For one blackout of at most B consecutive slots, send A at 1 and B's output (the second system) at slot B+1. At least one survives. If both arrive, discard one by a fixed rule. With ≤B slots a full blackout leaves only the independent receiver reference and score zero. Thus B+1 slots are necessary and sufficient for a positive score when K≥2, and suffice to approach the unrestricted input optimum 3/4 as M,K grow. The latter ceiling follows directly from the three adjacent input terms and contraction. The matched finite-resource bound applies at B+1 because erasing the first B or last B slots leaves only an endpoint. For general encodings with additional interior systems the two-system upper bound applies when the M-split constraint holds across an endpoint versus its complement: give all interior systems to the other endpoint for the converse. At K=1 all scores vanish under invariant decoding. An external phase measurement at the transmitter followed by classical repetition would change the model.

With the independent source availability 0.8Q of 891 (0.899<Q≤0.9), taking K=6, the least M giving mean above 0.48 per attempt is 10. For M=9 the upper bound using Q=0.9 is below 0.48. For M=10 the lower bound using Q=0.899 exceeds it. The [check](checks/phase.py) uses alternating cosine bounds with 3.14159<π<3.14160, also certified by the alternating arctangent series and π/4=4 atan(1/5)−atan(1/239) (tangent addition gives one and the angle lies in the first quadrant). This uses a fresh synchronized receiver ladder and does not replace the 905 coherent hop inside a sequential memory protocol. In particular it preserves one average score, not coherence with arbitrary spectators or the joint error law.

## OPEN

Remove receiver refresh and quantify the cost when burst timing can depend on the routing choice. The phase score and full-payload tasks have different closure criteria. All gates and priority remain open.
