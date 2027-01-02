# A distributed single-pass reference under flagged erasures

## Record check
[Design](DESIGN.md), [screen](bibliography/), [absolute phase](../phase-3009-collective-offset/LAW.md), [unary obstruction](../../05-meta-and-planning/42-MATCHED-AUDIT.md). Reopen 3009-7 with an explicit tracing channel. The 32 and 33 loss checks are post-exploration. The phase optimization and the downstream numerical risk comparison are distinct.

## DR3010A · CONDITIONAL · Reference task
At one station take n orthogonal dual-rail electron slots from CO3009A, one electron each, a single common phase δ applied once to each rail-one occupation, and an arbitrary parallel input with a phase-independent ancilla. After encoding, trace a subset E of whole slots, revealing its positions. Its size m has known law π, uniform subset conditional on m, independent of the state. No access to erased rail values. Allow an arbitrary joint POVM on survivors and ancilla. Estimate a unit complex phase with squared chord loss 2−2cos(error). No postselection. The proof uses the fixed-occupation slot tensor factors in canonical fermionic order. Erasing slots cannot expose rail-dependent exchange signs because each traced slot originally holds one particle.

## DR3010B · PROVED · Optimality over parallel inputs
Define P_j(l|m)=binom(j,l) binom(n−j,m−l)/binom(n,m), with impossible entries zero. Set

    w_j = sum_m π_m sum_l √(P_j(l|m) P_{j+1}(l|m)),  0≤j<n.

The minimax cost equals the smallest eigenvalue of the symmetric tridiagonal matrix with diagonal 2 and adjacent entries −w_j.

Proof. Purify the input into the allowed ancilla and write its charge components as b_j ψ_j with b_j nonnegative, sum of squares one and normalized ψ_j. After encoding each carries phase exp(ijδ). At fixed E expand ψ_j in the erased computational strings z with remaining vectors v_{j,z,E}. Tracing E sums only same-string cross terms. Under uniform δ only adjacent charges contribute to mean cosine. Each such term is at most b_j b_{j+1} times the sum over z of the products of the corresponding vector norms. Indeed the first moment of any POVM has matrix elements bounded by the product of the vector norms by positivity and Cauchy on the outcome integral. This holds even if the measurement depends on E.

Average over uniform E and group strings by weight l. The average sum of squared norms at charge j in this group is P_j(l|m): every basis string of weight j has the same count law under uniform sampling and the statistic is diagonal. Cauchy within each group including E gives exactly the stated affinity as an upper bound. Therefore the uniform mean cosine is at most sum_j w_j b_j b_{j+1}. The worst loss is at least the uniform loss. The Rayleigh minimum can use nonnegative amplitudes because taking absolute values only lowers the quadratic form. C attains the bound.

## DR3010C · PROVED · Construction and adversarial positions
Use the minimizing amplitudes on normalized symmetric Dicke vectors of weights j. For fixed E and erased string z of weight l the remaining component is the survivor Dicke vector of weight j−l times √(binom(n−m,j−l)/binom(n,j)). The probabilities over z give exactly the hypergeometric law and are constant within each group. Apply a discrete inverse Fourier measurement on survivor Dicke weights padded to at least n−m+2 levels. As in CO3009B, only adjacent weights contribute to the first moment, without wrap. For each δ the mean exp(i(error)) is real and equals the adjacency sum above conditional on m. Thus the cost is constant in δ after averaging losses and the converse is sharp.

For each j the affinity decreases weakly in m: dropping a uniformly random sampled bit maps the larger hypergeometric count to the smaller by the same stochastic kernel for both charges. Cauchy gives affinity monotonicity. Hence a design optimized at a fixed maximum m works for every subset of size at most m, by symmetry and nonnegative coefficients. Uniform loss of exactly m gives the matching minimax converse against arbitrary fixed subsets. Likewise designing at an upper independent erasure rate works at all lower rates by coupling. These statements do not cover coherent state-dependent filtering.

## DR3010D · PROVED · Computation and memory
For independent erasure probability r the erased ones and zeros have independent binomial counts. Their joint affinity gives w_j=F_j F_{n−j−1} where F_i is the affinity between Bin(i,r) and Bin(i+1,r). This avoids summing over subsets.

At n=500 a sequential preparation needs at most 251 coherent bond levels in addition to the output slots. Across cut t the state lies in symmetric subspaces of dimensions t+1 and 501−t, so its Schmidt rank never exceeds 251. Expand an orthonormal right Schmidt basis into the next qubit and the following right basis. These coefficient columns are isometric by orthonormality and successively generate the state from the initial one-dimensional bond. In readout, fold surviving qubits into a Dicke count register by reversing the recursion for appending a qubit: at length t the normalized weight-j state splits into previous weights j and j−1 with factors √((t−j)/t) and √(j/t). The orthogonal columns allow a unitary extension at every step. The register needs at most 501 levels, padded to 512 for Fourier measurement. This charges coherent dimensions, not gate fidelity or delay. Collective gates are not assumed realizable by passive rail rotations alone.

## DR3010E · NUMERICAL · Certified loss costs
[Exact integer replay](checks/control.py), [output in trillionths](experiments/control.txt). Each affinity term is rounded down in units of 10⁻²⁴ by integer square root. The independent product loses at most 1001 units per entry, the fixed-count sum at most 501. The maximum absolute row sum bounds the eigenvalue error below 10⁻¹². Downward rounding increases the minimum by the nonnegative-amplitude variational formula. For the rounded matrix test positive definiteness after subtracting a trial value: consecutive leading determinants satisfy d_i=(2−trial)d_{i−1}−w²d_{i−2} with leading empty determinant one, implemented after scaling the matrix to integers. Positive leading minors are equivalent to positive pivots by elimination. Bisection plus the one-sided allowance yields:

| Loss at one station | Lower cost | Upper cost |
|---|---:|---:|
| Independent 1% | .000063698698 | .000063698700 |
| Independent 5% | .000164060202 | .000164060204 |
| 32 missing | .000200013448 | .000200013450 |
| 33 missing | .000205245432 | .000205245434 |

At nominal CO3009E, remove the old additive (22/7)²/502² from its .001441 upper bound before adding the new cost. This subtraction is justified by the explicit additive term in the [previous replay](../phase-3009-collective-offset/checks/control.py). Rotation back costs at most the unit chord risk because the real first moment is independent of the unknown phase and the graph disk radius is at most one. Assume independent reference and graph errors. The total worst disk risk is below .001566 for independent 5% loss, or below .001604 for up to 32 missing at each station, against the compressed oracle lower bound above .001604. Use the corresponding reference design for each loss model. The 100000-pair budget and graph score are unchanged. This is a nominal result, not the whole gain box.

## DR3010F · NO-GO · Boundary of the calculation
At 33 missing slots the optimal reference cost already exceeds the remaining slack in the rounded additive comparison. This defeats that certificate, not all joint estimators. At 1% independent loss the unary design's standalone unit loss exceeds .02, over 300 times the distributed upper bound. The factor concerns reference error alone.

## DR3010G · OPEN · Physical tests
Price imperfect Dicke preparation, slot mismatch, coherent storage time and collective decoding. The minimax theorem does not optimize protocols with sequential phase access, correlated noise or an unbounded reference. Priority and physical validation remain open.
