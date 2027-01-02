# Detecting the operation versus certifying its delay
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SL](../phase-2372-shot-latency/LAW.md), [LL](../phase-2368-log-law/LAW.md), [PL](../phase-2370-pair-latency/LAW.md). Moment method, threshold and cutoff selected after design.

## UC2373A · CONDITIONAL · Comparisons
Use SL's fresh single electrons and ideal outcomes. Fix original n=1, p=1. First compare against identity with equal priors using only the terminal reduced state of the pair per trial. Then allow full output measurements against a composite faster null. Classical adaptation means fresh input chosen from previous classical records with immediate readout. Also allow joint measurement for predetermined product inputs. No entangled or coherent adaptive queries.

## UC2373B · PROVED · Exact sea vacancy
Write L(v)=1/(1+exp(−2πv)), R=exp(2π), A=2πR/(R−1)² and B=1/(R−1). Partial fractions give
    L′(v)L(v−1)=A(L(v)−L(v−1))−B L′(v).
The difference is the density L′ averaged over translations by t uniform on [0,1]. The moment generating function of L′ is (z/2)/sin(z/2) for |z|<2π by substituting y=L(v) and using the beta integral and reflection formula. Its moments μ₀ through μ₆ are 1,0,1/12,0,7/240,0,31/1344. Put
    M_k=A Σ_{j=0}^k binom(k,j) μ_j/(k−j+1) − B μ_k,
    I_j=(30/4)(M_{j+4}+M_{j+2}/2+M_j/16).
By SL2372B the sea vacancy b is (28/9)(I₀ I₂−I₁²), strictly between .0014158539 and .0014158540. This is the maximum vacancy over a single added electron. In any open positive band choose a normalized smooth packet orthogonal to both plane functions by taking a null combination of three disjoint smooth spectral bumps. This leaves the Gram determinant unchanged. Actual source synthesis is not costed.

## UC2373C · PROVED · Terminal optimal experiment
In the pair algebra the input commutes with number, so has empty weight b_f≤b, a one-particle block and a full weight. At p=1 the map transfers the empty weight to full and leaves the other blocks unchanged. Consequently the two states share the same positive substate of trace 1−b_f obtained by dropping empty input. For N predetermined product probes the tensor product of these common parts gives trace distance ≤1−(1−b)^N. For adaptive records couple on the common substate at each matched history with probability at least 1−b. The same bound follows. It is attained by B's probes and declaring identity iff at least one pair is empty. Target error is zero, identity error (1−b)^N. Therefore optimal equal-prior error is (1−b)^N/2. The first N with both errors ≤.01 for this zero-target-error rule is 3251. No minimax optimality for unequal conditional errors is asserted.

## UC2373D · PROVED · A shorter simulator
For 0<δ<1/2 taper each original mode by the same real multiplier equal to one up to 1−δ, linear to zero by 1−δ/2 and zero thereafter. This preserves H¹. The total squared norm removed by projection outside the unchanged interval is at most
    ∫_{1−δ}^1 30 t²(1−t)² (1+28(t−1/2)²) dt ≤80δ³ = z.
For z<1 orthonormalize the tapered columns by positive inverse Gram square root. In principal coordinates the map from original to new frame is the polar isometry of the tapered column map. Its distance from the original frame in Hilbert–Schmidt norm is at most 2√z by triangle inequality: the polar frame minimizes this distance to the tapered map (diagonalize its singular values and bound each unit-vector inner product by one). Hence the sum of the two individual errors is at most 2√(2z). A sharper estimate follows by comparing subspaces instead. Rotate the new frame to principal vectors against the old one, rotating both bases together as necessary. The sum of squared sines is at most z since the tapered columns are approximants in the new span. Squared frame distance is at most twice this by 2(1−cos θ)≤2 sin²θ. Thus the sum of individual norms is ≤2√z. Pair phases from rotations do not affect the channel.

By CAR telescoping, the jump J changes in norm by ≤2√z and J*J by ≤4√z. Stack J and 1−J*J as orthogonal environment branches. The two isometries differ in norm by ≤√(20z). The simulator stores only through 1−δ/2, applies the tapered pair map and releases the remaining stream unchanged with the same uniform delay. PL's ideal storage model therefore realizes latency (1−δ/2)T. No finite coupling guarantee is used.

## UC2373E · NO-GO · Full-output resolution
For any common input purification the real overlap of isometry outputs is at least 1−10z by the squared difference identity. For small z, SL2372C's product or classical adaptive affinity argument bounds distance by √(20Nz). At δ=.0015 and N≤100000 this is below √.6, far below .98 required for two errors ≤.01. Thus any null allowing latency .99925T includes a simulator defeating that target even on full outputs. This is a sufficient obstruction, not an optimal boundary. It is consistent with strictly positive gaps at every fixed shorter latency.

## UC2373F · NO-GO · Empty event alone
A zero-delay device supplying a preprepared state with the pair filled always passes the no-empty criterion. It need not reproduce other statistics. C therefore cannot certify latency. The full composite test at substantially shorter delays such as .2T for the unshifted pair remains open.

## UC2373G · NUMERICAL · Controls
[Checks](checks/control.py) use Machin's arctangent identity with alternating bounds, the exponential Taylor sum with geometric tail, rational moment enclosures and integer powers. Independent priority and validation pending.
