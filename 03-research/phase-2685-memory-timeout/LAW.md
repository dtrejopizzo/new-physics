# One stored qubit with a deadline
## Record check
[Prior experiment](../phase-2684-heralded-pairs/LAW.md), [pair POVM](../phase-2683-disk-holevo/LAW.md), [source](bibliography/). Reopen HP2684 with a finite memory lifetime and a noisy flag. Priority open.

## MT2685A · CONDITIONAL · Interface
Keep HP2684: independent copies, q=η²≥q₀=0.64, b=0.1, g=0.995, 92000 signals and 8000 standards, same aperture, common unknown phase response a and |w−1|≤0.01. Measure the two-particle flag nondestructively, then corrupt the classical label independently with conditional miss probability ≤0.001 and false acceptance probability ≤0.0001. Rates fixed. On true accepts extract the logical qubit of DH2683F by discarding multiplicity. A wrong sector passed to the interface may produce any fixed-channel qubit, with no additional fault on true accepts. This model excludes coherent backaction within the desired sector. All trials within a batch are identically processed.

Between attempts only one logical qubit plus classical records may persist. Its known dephasing channel multiplies transverse means by λ per interval with known phase corrected and preserves the longitudinal mean. Independent memory noise, ideal extraction, joint control and readout. The analysis uses a floor on λ, but the decoder uses its calibrated value. No cost for learning the hardware channel is included. The source calibration remains charged.

## MT2685B · PROVED · Flag errors
Put c₀=0.9999, c=c₀·0.999, p₀=cq₀. By HP2684C the recorded success probability p≥cq. The fraction of wrong sectors among accepts is at most f=0.0001(1−c₀q₀)/p₀. Mixing Bloch vectors changes the HP2684 bounds on distance to the ideal target to

    e_s=0.00021+1.1f,    e_c=0.0004+2f.

Indeed the target lengths are at most b and one, respectively. Thus the accepted transverse complex mean μ has modulus at least m=0 for samples or m=0.99g−e_c for standards. The longitudinal component t has |t|≤e_c. Conditional on the flag record accepted states are independent with the same conditional density within each batch.

## MT2685C · PROVED · Recycle expired captures
Store the first available success. If the next success arrives after j≤d intervals pair it with the stored qubit and empty the memory. Otherwise read the stored qubit individually at d failed attempts, or earlier at batch end. Never pair across batches. For a pair let l=λ^j. The DH2683F triplet output has complex mean (1+l)μ/2 and squared norm expectation (3+t²+l|μ|²)/2. Indeed the two adjacent triplet matrix entries sum to the sum of transverse means conjugated divided by 2√2 (expand the symmetric basis); the triplet probability is (3+Bloch dot product)/4. Multiply by 2/(1+l) to restore μ. Twice its squared fluctuation is at most

    v(j)=4(3+e_c²)/(2−j(1−λ_min))²−m²

because 4l/(1+l)²≤1 and l≥1−j(1−λ_min)>0 in the tested range. For a singleton of age j choose X or Y uniformly and return twice its sign along that axis divided by λ^j. Its mean is μ and variance at most u=4/(1−d(1−λ_min))²−m².

## MT2685D · PROVED · Random time accounting
Use weight two per pair and one per singleton, dividing by total accepts K, returning zero at K=0. Conditional on the flags this is unbiased for K>0. With S singletons, independent readouts and convexity of v on [0,d] give conditional squared fluctuation bounded by

    v(0)/K + (u−v(0)) S/K² + 2(v(d)−v(0)) M/(d K²)

for M attempts: pair ages occupy disjoint intervals of total length at most M. The estimate stays within one-qubit carryover even if the next partner never appears.

Write reciprocal terms as zero at K=0. The following bounds include the factor q:

    H = 1/((M+1)c)+3/((M+1)(M+2)c p₀),
    J ≥ q M E[1/K²] with J=M[1+20/((M+3)p₀)]/((M+1)(M+2)c p₀).

Then q E[1/K]≤H. For k≥1 use 1/k≤1/(k+1)+3/[(k+1)(k+2)] and 1/k²≤1/[(k+1)(k+2)]+20/[(k+1)(k+2)(k+3)] by multiplication. For binomial K the mean reciprocal of (K+1)…(K+r) is ≤1/[p^r(M+1)…(M+r)] by shifting coefficients.

Each expiration requires a success followed by d consecutive failures. At most one further singleton ends the batch. For each potential expiration the remaining n=M−d−1 trials give X distributed Bin(n,p), with K=1+X conditional on that pattern (ignore the start eligibility constraint for an upper bound). Use 1/(1+X)²≤1/[(X+1)(X+2)]+3/[(X+1)(X+2)(X+3)]. Charge the last singleton via 1/K²≤6/[(K+1)(K+2)]. Therefore q E[S/K²]≤W where

    W=M(1−p₀)^d [1+3/((n+3)p₀)]/[(n+1)(n+2)c]+6/[(M+1)(M+2)c p₀].

## MT2685E · PROVED · Minimax test
Set V=v(0)H+(u−v(0))W+2(v(d)−v(0))J/d+10⁻¹² for each batch. The allowance covers the zero-count probability since p>1/2. For the same projected regularized estimator as HP2684E, conditioning on the two flag records gives

    q risk ≤ [V_s+(e_s+b√(V_c+(0.01+e_c)²))²]/g².

The reference error uses |a|≤1 on zero-count failure, and otherwise the squared deviation of its conditional mean from a plus the conditional variance. Similarly the signal zero-count failure costs at most b². The comparison floor for scaled separate risk is 4/[100000/(1−b²)+2400/q₀] by HP2684B. Thus any strict separation requires nonclassical carryover within this sequential architecture: with dimension one, only the already allowed adaptive classical record persists. One qubit is the minimum quantum register dimension in the sense of two levels, not a lower bound on physical implementation size.

## MT2685F · NUMERICAL · Sufficient deadlines
[Control](checks/control.py), [table](experiments/control.txt). Scanning deadlines 1–9 after specifying the comparison, four intervals at λ≥0.999 give ratio ≤0.998374; six at λ≥0.998 give ≤0.996580. The first three deadlines at 0.999 fail this sufficient bound. No necessary deadline follows. Under exponential decay λ=exp(−Δ/T₂), T₂≥1000Δ or 500Δ respectively suffices by exp(−x)≥1−x. The storage deadline differs from the coherence time. Δ is the attempt spacing; no physical duration is assumed.

## MT2685G · NO-GO · Classical memory
Any instrument that measures the stored qubit and later prepares a replacement solely from the classical result, before a fresh copy arrives, reduces to a separate adaptive protocol. Compose the first instrument with that measurement, retain its outcome and simulate the later joint measurement by inserting the known prepared state into its effects. Iterate over arrivals. Thus such memory cannot achieve the strict comparison even with arbitrary classical record size. This does not classify every partially decohering channel.
