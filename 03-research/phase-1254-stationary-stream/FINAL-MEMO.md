# CLOSED · Stationary charge routing without overflow aborts

## Record check

[Design](DESIGN.md), [screen](bibliography/), [edge decoder](../phase-1244-recycled-stream/FINAL-MEMO.md), [cut converse](../phase-1253-suffix-information/FINAL-MEMO.md). Work in the noiseless invariant model with N equatorial launches of fixed phase θ, independent flagged survival p, one independent sine reference of d levels kept intact until readout and no other asymmetric resource. Count the reference in every cut. Unlike the absorbing window, the signal ladder never aborts. Ideal feedback with unrestricted classical computation is assumed.

## SS1254A · PROVED · Causal implementation

Let q=0,…,W be the memory weight, L=W+2≥8, h_i=[i(L−i)]² for i=0,…,L, Z=Σ h_i² and π_q=h_{q+1}²/Z. Draw the initial sharp q₀ from π and keep its label. This can use a diagonal supply of charge without phase coherence. At each survivor the combined weight z=q+x includes the incoming bit x. Emit a bit y on the outgoing electron with square-root amplitudes

    u_z = (h_{z+1},h_z)/√(h_z²+h_{z+1}²),     y=0,1,

and leave charge z−y. Availability is automatic at z=0,W+1. Measure y. Erasures leave memory unchanged.

The rule is a unitary on the promised conditional states as follows. At fixed prior history the memory amplitude at q is a known nonnegative coefficient times exp(iθ(q−q₀+Σy)). This holds initially and the sum includes only previous emissions. Within z the two parent amplitudes therefore have a common phase after including x. Rotate their real normalized vector to u_z in the two output basis states, completing orthogonally. At extreme weights the sole allowed output suffices. Zero-probability blocks may use any unitary. Squared coefficients update by adding the two incoming probabilities divided by two and multiplying by u_z(y)², before conditioning on y. This proves the phase assertion inductively. No input bit x is measured. The controller can keep the unnormalized probability array and offset instead of the entire history. Rational updates admit common integer denominators by multiplying all block denominators at each step. This does not bound hardware precision for implementing rotations.

For the associated classical calculation, input bits are independent fair coins. The memory stays distributed as π since z has probability b_z/(2Z), b_z=h_z²+h_{z+1}², and the update resamples the pair conditional on its sum. This is an unconditional statement. Histories need not have stationary conditional laws.

## SS1254B · PROVED · A uniform risk bound

Fix n survivors. For a binary string x let P_x be the distribution of the initial label and all output bits in the classical calculation conditional on x. For each history the final memory probabilities combine the squared amplitudes of strings of each input weight j, with actual charge j plus a known offset. Use the invariant lowering shift paired with reference raising as in ST1242A. Its expected cosine reward is c=cos(π/(d+1)) times the sum over histories of adjacent products of the unnormalized memory amplitudes in modulus.

For adjacent layers j and j+1 take the uniform coupling on strings differing by one added one. Both marginals are uniform. Cauchy-Schwarz at each history bounds the product of the two root-mean-squares below by the coupled mean product. Thus the loss from ideal reward is at most c times the sum over oriented cube edges x→x' of

    2^(−n) [1−affinity(P_x,P_x')] / √((j+1)(n−j)),

where j is the lower weight. This follows by dividing the adjacent binomial affinity by the number of edges in that layer. At n=0 the loss vanishes.

Write e_z=1−u_z·u_{z+1} for 0≤z≤W, zero elsewhere. The path affinity loss telescopes over levels of the output tree: the root overlap mass minus leaf overlap equals the sum of each prefix geometric mean mass times its local loss. For the two inputs sharing a history, combined charges coincide until the changed bit and thereafter differ by one. Replace each prefix geometric mean by the arithmetic mean. The lower endpoint then pays e_z/2, the upper e_{z−1}/2 at each step from the changed bit onward. Prefixes impossible on one side have zero overlap and can be dropped before this bound.

At a string of weight j in [n/4,3n/4], summing all upward edge coefficients apart from 2^(−n) gives √((n−j)/(j+1))≤2, and the downward sum is also ≤2. Outside this range both are ≤√n. Extending the nonnegative local charges to all steps, averaging fair strings and using stationarity bounds excess chord risk by

    2n C_W + 4n√n exp(−n/8),
    C_W = Σ_{z=0}^W (b_z+b_{z+1}) e_z /(2Z).

Indeed the atypical contribution uses e≤1 on both sides and the two-sided fair binomial tail ≤2 exp(−n/8) by the cosh bound in DS1243B. For random n use the trivial excess bound four when n<pN/2. This event has probability ≤exp(−Np²/2) by the bounded Bernoulli exponential inequality (the log moment of a centered Bernoulli has second derivative a tilted variance ≤1/4). Thus the average excess is ≤2NC_W+4N√N exp(−pN/16)+4 exp(−Np²/2).

### Scaling

Put m=max(1,min(z,W−z)). For an interior edge the angle of u_z is arctan(h_z/h_{z+1}). Differentiating its continuous interpolation, the absolute derivative on [z,z+1] is at most 1/[t(t+1)]+1/[(L−t−1)(L−t)]≤2/m², since the derivative of arctan(exp s) is at most 1/2. Boundary angle changes are ≤π/2. Thus e_z≤2/m⁴. Each of h_z,h_{z+1},h_{z+2} is at most (3mL)² by distance to the nearer endpoint. At least L/3 indices in the middle half give Z≥L⁹/3000. Substitution gives C_W≤2000000/L⁴.

For d/√N→λ>0 and fixed p>0, W/√N→K>0, the upper limit of N times risk is at most π²/λ²+1/p+4000000/K⁴ by SR1241B. Thus width proportional to √N suffices for inverse-launch risk with any prescribed positive excess coefficient. The full retained width is W+d−1. Exact convergence to the ideal coefficient follows for W/√N→∞, however slowly. Whether a fixed K suffices for equality remains open. SI1253A excludes sub-square-root total width for the ideal coefficient at interior cuts. Its bound does not require this particular split between reference and signal memory.

## SS1254C · PROVED · Finite check

For sharper arithmetic use e_z≤1−(u_z·u_{z+1})², the squared two-dimensional determinant. The [check](checks/stationary.py) rounds each summand upward and bounds both exponential tails by 8N² exp(−100) at N=100000,p=0.8. With d=1391 and the [ideal upper bound](../phase-1241-shared-reference-risk/experiments/threshold.txt), W=12100 passes 0.0000176. This post-scan choice needs 12101 signal levels plus the separate 1391-level reference throughout. The [receipt](experiments/stationary.txt) includes smaller widths whose bounds are inconclusive. The finite construction is not a memory improvement over phase 1242 at this N. Its benefit is asymptotic scaling with no abort. Pulse synthesis, storage noise, optimal constants and priority remain open.
