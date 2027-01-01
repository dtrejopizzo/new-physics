# Global contrast on a single interrupted stream
## Record check
[Design](DESIGN.md), [screen](bibliography/), [hidden path](../phase-2224-hidden-phase-information/LAW.md), [time cells](../phase-2223-memory-phase-stream/LAW.md). Unlike the local derivative calculation this uses no prior angular lock or independent block resets. The overlapping grid and parameters were selected during analysis.

## GS2225A · CONDITIONAL · Experiment and loss
Use N=100000 consecutive cells of HP2224A. Brightness B is stationary with bright probability .1, dark-to-bright probability 1/9000 and bright-to-dark probability 1/1000 per step. It is independent of the chosen roles. Given the path each cell is an independent orbital qubit with equatorial Bloch vector B(cos φ,sin φ), where φ=λ+θ on signals and λ on references. Both angles are unknown constants modulo 2π. Minimize worst-case probability of circular distance at least π/2 between estimate and θ. Count every cell including references, discarded data and unsuccessful acquisitions. Assume the analyzer can switch roles and quadratures with known relative π/2 spacing, no switching dead time and no additional phase drift. No environmental flag is available.

## GS2225B · PROVED · A lower bound for every predetermined single cut
Give the reader the whole brightness path. Put independent uniform priors on λ and θ so the two role phases are independent uniform. Whenever either role has only dark cells the conditional state averaged over λ is independent of θ. Any estimate then fails with probability one half. With x=8999/9000 and cut lengths j,N−j both positive the prior risk is at least

    .45 (x^(j−1)+x^(N−j−1)−x^(N−1)).

The subtraction counts the all-dark event only once. The minimum of this bound is at equal lengths by arithmetic-geometric means. Empty roles give failure at least one half. The same lower bound applies to mixtures of cuts independent of the path and angles and either role ordering, even with arbitrary joint POVMs. Worst-case risk dominates prior risk. The cut must be committed before seeing the path.

## GS2225C · PROVED · A compatible global estimator
Repeat signal X, signal Y, reference X, reference Y. Each measurement is a balanced orbital mixer with a phase setting followed by occupation counting. Separate cells give commuting even effects. For each 512-cell window starting at 1+128j within the stream form two planar vectors of X,Y sign sums, one per role (m=128 samples per coordinate). Accept if both lengths are at least h=99. Use the earliest accepted window and subtract the reference direction from the signal direction. With no acceptance output an independent uniform angle. The final 32 cells count toward N even though ignored. There are 778 windows. Only classical data are reused. If both individual directions err by less than π/4 the contrast succeeds by the circle triangle inequality.

## GS2225D · PROVED · Wrong accepted directions
Condition on any path. For any fixed unit projection of either vector, the one-sided tail at distance t≥0 from its conditional mean is at most exp(−t²/(2m)). Indeed the centered log moment generating function of a sign weighted by w has zero value and derivative at zero and second derivative at most w² (tilted variance). Sum over independent cells and optimize the exponential Markov bound using sum of squared weights m.

With at most six internal transitions there are at most four bright runs. In each run the counts of X and Y cells of a given role differ by at most one by periodicity. Hence its mean vector (n_X cos φ,n_Y sin φ) has nonnegative forward component and absolute perpendicular component at most |n_X−n_Y|/2≤2. A length at least h and error at least π/4 implies either perpendicular projection of magnitude at least h/√2 or backward projection at least h/√2. In each of three one-sided tests the required deviation is at least (h−4)/√2. Union over roles and windows gives at most

    6 × 778 × exp(−(h−4)²/(4m)).

For seven or more transitions specify the first seven transition locations among 511 steps. Conditional on the initial state the seven transitions alternate, with at least three rises and at most four falls, and intervening stay factors are at most one. The exceptional probability is therefore at most 778 times binom(511,7) times (1/9000)^3 (1/1000)^4. No independence across overlapping tests is invoked.

## GS2225E · PROVED · Missed acquisition without resets
On a fully bright window each role has forward mean m. The chance either length falls short is at most e=2 exp(−(m−h)²/(2m)). To bound no acceptance, privately partition the path into 781 chunks of 128 cells. Greedily select four consecutive wholly bright chunks, reset only this run counter on selection or a non-wholly-bright chunk, and continue. This is a proof device. Given the path these selected tests are disjoint and independent. If there are J selections the conditional probability of no acceptance is at most e^J.

Compute E e^J by weighted forward propagation. Before the first cell use a stationary predecessor. Keep weight u for a dark endpoint and v_0,...,v_3 for a bright endpoint with pending run length 0,...,3. Initially u=.9,v_0=.1 and the others vanish. For c=128, q=(899/900)^c, g=.999^(c−1), the c-step probability to end bright from state i in {0,1} is .1+(i−.1)q by iterating the affine brightness recursion. The probability of an entirely bright chunk from i is T_i1 g. Send all dark endpoints to u. Send the difference between bright endpoint and entirely bright probabilities to v_0. Entirely bright chunks advance the counter by one from its previous value (zero for u), with a fourth advancing to v_0 weighted by e. Sum final weights. This calculation retains the uninterrupted path across every boundary.

## GS2225F · PROVED · Risk certificate
Total failure is bounded by the two terms in D plus half the final weight in E, since the fallback is uniform. The risk upper bound is uniform in both angles. The [replay](checks/control.py) rounds nonnegative probabilities outward on a 10^−22 grid. Upper powers use repeated squaring with upward rounding, lower powers reverse it. Subtractions use opposite endpoints. The wholly bright probability uses the exact rational power rounded down and its successor. The reciprocal degree-64 exponential Taylor sum at positive argument bounds exp(−x) above by positivity of the omitted tail. All transition weights used as upper coefficients are nonnegative. No sampling or floating point enters.

## GS2225G · NO-GO · Limits of the comparison
A predetermined single cut cannot match this interleaving guarantee under the stated path law. The conclusion cannot cover arbitrary signal-subspace readouts because the proposed strategy itself uses only the two orbitals of each cell. For iid brightness any fixed role ordering with equal role counts gives states related by a parameter-independent permutation, so no such ordering separation against arbitrary joint readout is possible there. Also the risk at π/2 does not bound small-angle efficiency. This is a scheduling effect in a classical mixture. Positive-energy realization, switching costs, uncertain transition law and competition with adaptive cuts remain open.

## GS2225H · NUMERICAL · Separation
[Output](experiments/control.txt) certifies interleaved worst-case risk below .001345 and every fixed single-cut worst-case risk above .003471, a factor exceeding 2.5 in failure probability. These bounds do not give exact achieved risks. A preliminary disjoint grid at m=128,h=89 yielded overlapping bounds and was superseded by the overlapping grid and h=99. The selection changes the deterministic design, with no empirical fitting or conditional exclusion of dark records.
