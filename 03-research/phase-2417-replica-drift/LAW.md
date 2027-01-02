# Visibility and the singular origin
## Record check
[Design](DESIGN.md), [screen](bibliography/). [RP2416B–F](../phase-2416-replica-pairing/LAW.md) isolate products but divide by a signal anchor. Here the target is the source before drift.

## RD2417A · CONDITIONAL · Experiment
On the same continuum aperture take any even source. Each trial independently rotates two otherwise independent copies by global pair phases α,β with real v=E exp(i(β−α)) in [b,1], 0<b≤1/2. Allow arbitrary common rotation. N signal pairs and M separately prepared pilot pairs see the same distribution independently. The trusted pilot on two modes is (vacuum + occupied pair)/√2, with known pair amplitude 1/2. Its preparation is an additional resource. No phase labels or auxiliary environment are observed. Upper bounds use passive counters only. Lower bounds even allow joint measurements on the delivered systems.

## RD2417B · PROVED · Fibres
Conditional factorization and averaging multiply the entire RP2416 product array by v. The pilot diagonal gives v/4. Thus all aperture coefficients are identified modulo phase with exact pilot laws. Without pilots the extracted data identify √v F modulo phase, with all physically feasible rescalings equivalent. Zero visibility collapses this harmonic. These statements concern the extracted array, not all statistics.

## RD2417C · PROVED · Anchor-free upper bound
Take D≥1 distinct pair indices and vector x of conjugated amplitudes. Loss is squared Euclidean distance minimized over common phase. Split N evenly over three settings per upper triangular entry, discarding remainders. Hermitianize by reflection and taking real diagonals. For n=floor(N/[3D(D+1)/2])≥1 the resulting matrix Y has E‖Y−vxx*‖²_F≤4D²/(3n) by RP2416F. Fit the nearest positive rank-at-most-one yy* by keeping the largest positive eigenvalue alone (expand the square and maximize the Rayleigh quotient at fixed norm). Its matrix error is at most twice the observed error by triangle inequality.

For vectors of lengths a,c and absolute overlap h, squared orbit distance is (a−c)²+2(ac−h). This is ≤3 times the Frobenius product difference since (a−c)²≤|a²−c²| and ac−h≤√(a²c²−h²), and the squared matrix difference is (a²−c²)²+2(a²c²−h²). Hence expected squared distance to √v x is ≤6 times the RMS matrix error.

Estimate v by four times the real pilot diagonal clipped to [b,1], with mean squared error ≤64/(3 floor(M/3)) for M≥3. Return y/√v̂. By squared triangle inequality its risk is at most
    12 √(4D²/(3n))/b + 2 ‖x‖² 64/(3 floor(M/3) b²),
using |√(v/v̂)−1|≤|v−v̂|/b. Use ‖x‖²≤D and switch to zero when cheaper or counts insufficient.

## RD2417D · PROVED · Signal lower bound
Select one listed pair, vacuum elsewhere. Use equal vacuum and pair populations with real off-diagonal t in [0,1/2], positive by eigenvalues 1/2±t. Take α uniform and β−α equal to zero or π with sign mean v. Common averaging leaves four joint diagonal entries 1/4 and only the pair-exchange off-diagonal vt² and its adjoint. Thus the delivered state is diagonal in a fixed basis with probabilities (1/4,1/4,1/4±vt²), the last notation denoting two entries. Even collective measurements are stochastic maps from these labels by taking diagonal effects.

Set v=b and compare zero with t²=min(1/4,1/(8b√N)). Relative to zero the one-pair chi-square is 8b²t⁴≤1/(8N). Independent likelihood ratios multiply, so product chi-square ≤exp(1/8)−1≤1/7 by geometric series. Total variation is ≤√(1/7)/2 by Cauchy. Pilot laws coincide. Nearest-target testing forces maximum risk ≥t²(1−TV)/8 since an error requires distance ≥t/2 and summed testing error is ≥1−TV.

## RD2417E · PROVED · Calibration lower bound
Compare (v,t)=(b,1/2) and (b(1+δ),1/(2√(1+δ))) with δ=min(1/2,1/(4b√M)), taking 1/2 at M=0. Signal states coincide exactly. Pilot exchange changes by bδ/4 and both affected baseline probabilities are ≥1/8. Hence pilot chi-square ≤b²δ²≤1/(16M) for positive M. The same testing bound applies with amplitude separation ≥δ/8 by rationalizing the difference. Without pilots even infinite signal data fail to identify scale. At v=0 all t give identical delivered states in this subfamily.

## RD2417F · PROVED · Consequences
Taking the larger lower bound and the upper bound gives fixed-D minimax squared risk of order
    min(1, 1/(b√N) + 1/(b²M))
with infinite reciprocal at zero budget. Thus M of order √N/b suffices and is necessary up to constants to preserve the known-visibility worst-case rate when b√N diverges. For a full aperture class with total squared norm ≤1 and ordered squared tail ≤D^(−2s), s>0, zero extension adds that tail. Taking D of order (b√N)^(1/(2s+2)) gives upper order (b√N)^(−s/(s+1))+1/(b²M) in the consistent regime. No matching growing-D lower bound or hardware guarantee is claimed.

## RD2417G · NUMERICAL · Controls
[Exact arithmetic](checks/control.py) checks probability normalization, scale collisions and pilot divergence on a rational grid. These finite checks do not establish the rates.
