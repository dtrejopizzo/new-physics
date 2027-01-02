# Three kicks, one shared record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2545](../phase-2545-interacting-echo/LAW.md), [2544](../phase-2544-binomial-reconstruction/LAW.md), [2531](../phase-2531-joint-budget/LAW.md). Reopen the two-kick simulation by changing the number of conditional interventions, retaining the continuum bath.

## TK2546A · CONDITIONAL · Protocol and null
Use the IE2545 bath, K and W with λ=3π/8. In time order apply
    exp(iπKn/2), W, exp(iπ(K+r)n), W, exp(iπKn/2).
Here r is a fresh fair bit implemented by an auxiliary electron routed into a coupled or shielded path in a definite occupation state. Pay one such electron per group, 198656 for the two groups of 99328 bundles. Assume no other bit-dependent disturbance. Use BR2544 allocation on one preselected reader. Refine the JB2531 word-pair measurement to keep K modulo two on mean hits, denoted L. Both branches differ by two, so the projectors commute with that parity and no which-branch readout is needed. Include all misses. Assume independent trials and conditional TV ≤1/25000 for the refined record at each bit and setting relative to the corresponding ideal readout including CC2536 noise.

The null allows any joint real random phase values at the three kicks, applied linearly to K, K+r, K respectively, independent of the randomized bit and input, with arbitrary within-trial correlations. Keep the same source, hit rule and reader. The term involving r is a global scalar for each realization. Consequently even the parity-resolved ideal sign record is independent of r given the setting. This null is narrower than all classical controllers.

## TK2546B · PROVED · Echo identity
For K eigenvalues k,l on a mean pair, k−l=2. The middle bath operation is the same on both branches, Z^u with Z=1−2n and u=(L+r) mod 2. Cyclicity as in IE2545C combines the two outer differences into Z insertions at both ends of the intervening V=W Z^u W. The multiplier is τ(V* Z V Z). Since Z reverses the sign of the hopping generator, WZW=Z, giving multiplier one for u=1. For u=0 the two hops add, giving 1−2p by the flip probability of IE2545B at 2λ. Thus
    p=1/4+1/(6π),    F(u)=1−p−p(−1)^u.
Contrast pairs have k=l and are unchanged. Diagonals are unchanged. Even at fixed r the full reduced channel cannot be a mixture of linear K rotations because coherences (2,0) and (3,1) have equal difference but different multipliers. This channel observation alone need not be accessible from coarse counts.

## TK2546C · PROVED · One data table
Write Y for the signed mean hit or zero. Averaging over r before summing word pairs gives the original nominal mean multiplied by 1−p. For Y'=(−1)^(L+r)Y the multiplier is −p, regardless of spectator frequencies. Define L=0 on misses. Thus the ordinary BR2544 algorithm estimates both angles while the standard-role complex score of Y' tests the null. Under the null its expectation has modulus at most 4ε by conditional TV. Under the interacting alternative it is at least qRp(W₀−C₀)−4ε by the reverse triangle inequality with W₀=.965^9 and C₀=.259^9. Here q,R are the original mean-class hit probability and visibility. Unknown absolute offsets cancel from this bound.

## TK2546D · NUMERICAL · Finite guarantees
Reject for standard score modulus greater than t=.006. Write B(d)=exp(−49664 d²/[4(q+ε)+8d/3]) for d>0. BR2544C's one-sided projection bound applies since squaring the corrected hit preserves its hit indicator. Under the null one of eight equally spaced projections must exceed .923t on rejection, since cos(π/8)>.923. The false rejection probability is ≤8B(.923t−4ε)≤.024311. Under the alternative project along the expected score. Failure to reject costs ≤B(qR·.303(W₀−C₀)−4ε−t)≤.000943. With .303<p<.304, the ordinary mean gain exceeds .696. Using the BR2544 bounds for radii (.22,.08) gives joint angular failure ≤.006711. Thus failing either reconstruction or rejection costs ≤.007654 under the alternative, without independence between tests. This is a power calculation, not observed rejection.

## TK2546E · NO-GO · A rival survives
All operations commute with the spectral projections of X. Conditioning on its uniform value x replaces the bath hopping by a quadratic rotation through λx, shared between the two intervals. Integration reproduces every system measurement in this protocol, even for arbitrary system inputs. The controlled system-bath kicks are still interactions. Hence these data cannot certify the quartic internal generator against classical mixtures of quadratic bath motion. Even a classical controller allowed to read r and select the parity-dependent response can simulate the coarse table by sampling word-pair hits and the specified conditional signs. The result neither excludes unrestricted hidden variables nor proves contextuality or a unique microscopic cause.

## TK2546F · NUMERICAL · Replay
[Control](checks/control.py) implements the threshold on standard rows, tests two synthetic extremes and checks the parity identity and Bernstein bounds by rational arithmetic using 3.14<π<22/7. Ordinary role tables feed [the angle routine](../phase-2544-binomial-reconstruction/checks/control.py). [Output](experiments/control.txt) reports upward ppm bounds. Hardware and priority open.
