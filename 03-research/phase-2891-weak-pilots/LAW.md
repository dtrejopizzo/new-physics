# A calibration obstruction with two weak rows
## Record check
[Design](DESIGN.md), [screen](bibliography/), [direct calibration](../phase-2890-pooled-calibration/LAW.md), [finite gate](../phase-2882-uniform-design/LAW.md). Reopen 2890-7 by removing certain-event injection at the detector. The extra-direction bound is a post-design extension.

## WP2891A · CONDITIONAL · Experiment
Keep the target and nominal transfer of PC2890A. Survival η∈[.99,1] is common and unknown. Each signal trial may use either PC2890C row (√u,−√v), (0,√τ), with u=.055, v=.14, τ=.195. Each of M independent pilots may use any known single-electron state with any weak measurement having pre-loss click probability at most τ and no false positives. Only the recorded click or null is available, with any known conditional click label independent of η. Allow arbitrary classical feedback, randomization, interleaving, and joint decoding of the N signal and M pilot records. The source is unknown and the protocol must cover identical product inputs. There is no coherent pooling across trials or direct measurement of the loss port.

## WP2891B · PROVED · Identical signal laws
Let h=.99. In world one take η=h and the second orbital projector Z. In world two take η=1 and

    ρ = [[1−h, c],[c,h]],     c=(1−h)√(u/v)/2.

The determinant is positive since c²<h(1−h). The second row clicks with probability τh in both worlds. The first clicks with hv because u(1−h)+vh−2√(uv)c=vh. At any common history both signal laws thus coincide. In particular allowing unlimited further uses of only these two rows cannot distinguish these worlds without calibration.

## WP2891C · PROVED · Pilot ceiling
A pilot of nominal probability b≤τ is simulated by retaining a Bernoulli(τη) success with probability b/τ and drawing any conditional label. Consequently the entire adaptive history is a common random transformation of M independent Bernoulli(τη) bits: generate the signal steps from the shared kernels in B and pad unused pilots. This transformation need only work on the two specified worlds. The bit sum is sufficient because conditional arrangements are uniform. Thus history total variation is at most

    U_M=TV(Bin(M,τ),Bin(M,τh)).

This ceiling is attained for testing the two worlds by known second-orbital pilots measured with the second row.

## WP2891D · PROVED · Required separation
In the target gate the double effect differs from bZ by a positive operator bounded by εI, where b=.79·.19 and ε=10⁻⁹, by NR2887A and the determinant formula. Nominal double probabilities are b and bh. The actual target transcript distance is at least

    L_N=TV(Bin(N,b),Bin(N,bh))−2Nε

by counting doubles and coupling each leakage perturbation. If a single protocol has uniform transcript error δ, the triangle inequality and C imply 2δ≥L_N−U_M. This comparison concerns released probability laws, even if all calibration records are discarded.

## WP2891E · NUMERICAL · Finite certificates
[Exact replay](checks/control.py) gives the [following bounds](experiments/control.txt).

| Signals | Pilots | Target TV above | Accessible TV below | Uniform error above |
|---:|---:|---:|---:|---:|
| 80000 | 20000 | .448364 | .272678 | .087843 |
| 80000 | 55000 | .448364 | .436891 | .005737 |
| 60000 | 40000 | .393858 | .378065 | .007897 |

For binomial size n the script sets the mode floor((n+1)p) to scale S=10²² and propagates exact adjacent mass ratios in both directions with downward integer division. Each outward ratio is at most one, so a cell at distance j loses at most j scaled units. Total loss is at most n(n+1)/2. Normalization alters TV by at most the lost fraction of the exact mass, whose denominator is at least S. Two laws therefore cost at most n(n+1)/S. No Gaussian approximation is used. Monotonicity under dropping samples implies that even 55000 weak pilots cannot meet .003845 for 80000 signals, and within 100000 total trials at least 60000 signals already preclude that tolerance under this interface.

## WP2891F · PROVED · Minimum use of other directions
Grant up to K arbitrary alternative weak signal measurements along every history. Their positive click effects sum to trace at most τ. The difference of the survival-weighted incident states is, up to sign, [[1−h,c],[c,0]], of operator norm (1−h)(1+√(1+u/v))/2. Summing absolute click differences bounds full TV including the null by

    e=τ(1−h)(1+1.181)/2.

Maximally couple the two pilot bit strings in advance. Conditional on equality, use identical randomness for all common steps and maximal coupling at each exceptional signal step while histories agree. At least (1−U_M)(1−e)^K probability remains coupled. Thus 1−(1−U_M)(1−e)^K must reach L_N−2δ. At 80000 signals and 20000 pilots the rational check excludes K≤123 for δ=.003845. This is a necessary count, not a construction. It counts trials, not distinct new axes.

## WP2891G · OPEN · Consequence
The direct pilot assumption was material. A third independent response can remove this particular ambiguity, but identifiability alone does not control the distribution of a long synthetic record. Next test a direction-complete schedule for finite record accuracy at fixed weak resources. No obstruction for every possible pair of redesigned rows is claimed.
