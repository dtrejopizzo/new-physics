# CLOSED · A marginal criterion for reliable quantum storage

## Record check

[Marginal model](../phase-183-correlated-memory/FINAL-MEMO.md), [full load](../phase-186-contrast-scaling/FINAL-MEMO.md), [sources](bibliography/), [integer check](checks/). Route 186-1 reopens with coding redundancy. Priority OPEN.

## RSTG1 · PROVED · A single common failure survives every code

Use n slots of the JMC1 joint channel with identical marginal contrast floors c_n≥1/2 and stable unknown sign. Use one parallel block, arbitrary trace-preserving encoding and decoding, no bypass or prior entanglement. Shared private classical randomness is allowed. The target now is the identity on k logical qubits with arbitrary reference. Write ε=1−c_n.

Consider the channel that applies identity to all slots with probability 1−2ε and applies the product of the ALC1 measure-and-prepare boundary channels to all slots otherwise. Its marginals have positive contrast c_n. In the second branch the entire output is separable from a reference even after decoding. Testing a maximally entangled logical input yields worst half diamond error at least

    2ε (1−2^(−k)).

This pre-sampled common fault is causal. In particular no increase of n alone permits vanishing worst error even on one logical qubit at fixed c<1.

## RSTG2 · PROVED · A high-rate bound with arbitrary temporal dependence

For integer t between 0 and n put V=Σ_{j=0}^t binomial(n,j) 3^j. For any integer r in [0,n−1], one can transmit k=n−1−r logical qubits with worst error at most

    min(1, nε/(t+1) + V 2^(−r)).

**Bit reduction.** Choose one uniformly random input doublet per slot independently and privately. Embed a bit in each chosen doublet. At output project onto that same label, retaining its bit on success and replacing by a maximally mixed bit otherwise. Average over these choices. For the resulting n-bit channel, each marginal's real coefficient of |0〉〈1| on that same matrix unit equals C_i: spectator bits are maximally mixed for this calculation, their random labels give the full maximally mixed spectator input, and tracing their outputs ignores their local decoding. The failed label contributes no off-diagonal entry. The real part of the chosen orientation averages to the two-orientation definition by Hermiticity.

Twirl by independent uniform bit Paulis before embedding and undo them after decoding. As in ECS1 this yields a joint random Pauli with arbitrary dependence. Its local coefficient is Pr(I)−Pr(Z), since X and Y reverse the matrix unit. For positive orientation each bit is identity with probability at least c_n. For negative orientation factor out a global Z on all bits, leaving the same bound. Thus the residual weight W satisfies E W≤nε and Pr(W>t)≤nε/(t+1). This calculation is for the averaged channel, valid even on entangled inputs because the randomization is private and independent of the code.

**Code and syndrome count.** Impose the global Z product as a positive stabilizer. It acts trivially on the code and commutes up to a scalar with every residual Pauli. Ignore scalar phases and write Pauli labels as binary pairs (x,z), with commutation given by x·z'+z·x' modulo two from XZ=−ZX. The form is nondegenerate by testing single-coordinate labels. The orthogonal space of the global stabilizer label modulo its span is nondegenerate of dimension 2(n−1), since the orthogonal space has codimension one and its radical is precisely the span.

Choose uniformly an r-dimensional totally isotropic subspace of this quotient, independently of the physical noise. Such spaces exist by choosing r members on one side of a symplectic basis. To construct a basis starting with any nonzero vector, pair it with a vector of pairing one and recurse on the nondegenerate orthogonal complement of the pair. Thus form-preserving maps act transitively on nonzero vectors. Lift a basis of the chosen subspace and use the r resulting commuting Hermitian Paulis together with global parity. The joint positive projector has trace 2^(n−1−r) by expanding its product of half-projectors: independence makes every nonempty product traceless. An isometry into this code is therefore available under the specified controls.

Measure stabilizer signs and correct by one fixed weight-at-most-t representative with that syndrome if any. For an actual residual of weight at most t, a competitor differing by global parity acts equivalently. A difference anticommuting with parity is distinguished immediately. Otherwise a nonzero quotient vector must lie in the random subspace's orthogonal space for a collision. By transitivity and counting nonzero vectors its probability is

    (2^(2(n−1)−r)−1)/(2^(2(n−1))−1) ≤ 2^(−r)

for n≥2. The n=1 target has k=0. A union bound over at most V competitors suffices for each actual error, without requiring simultaneous correction of the entire ball by a single seed. Finish by inverting the isometry on the code and replacing any remaining outside state by a fixed logical state. In every good branch the composed map is the identity with any reference. The bad branch mass bounds the half diamond error of the randomized protocol. This is not a deterministic code guarantee against an adversary who sees the seed.

## RSTG3 · PROVED · Rate criterion

Vanishing minimax error at any positive rate is possible exactly when c_n→1. Necessity follows from RSTG1. For sufficiency choose t=ceil(n√ε), r=ceil(log₂ V)+ceil(√n) for all sufficiently large n. The tail term is at most √ε and the collision term at most 2^(−√n). Since t/n→0, log₂ V=o(n): for t>0 bound the sum by (t+1)(3 e n/t)^t using j!≥(j/e)^j from integration of log and monotonicity of (3 e n/j)^j up to n. At t=0 use V=1. Thus k/n→1. This rate counts logical qubits per sector use, not bits per physical electron.

The rate cannot exceed one asymptotically even at perfect contrast. Product doublet pinching is allowed. Conditional on each output label tuple its transmitted dimension is 2^n. Hence each decoded pure Kraus branch on a maximally entangled input has Schmidt rank at most 2^n and overlap squared at most 2^(n−k) for k>n by projection of the target. This excludes vanishing error above one.

For example c_n=1−1/√n eventually obeys the floor. CSL2 forces full-load error to one, yet the coded rate tends to one qubit per sector with vanishing error. No contradiction arises: the code gives up the label information and some bit dimensions.

## RSTG4 · NUMERICAL · Integer resource check

At c=0.9999, n=1000, t=10 and r=ceil(log₂ V)+20, the [receipt](experiments/packing.txt) gives 885 logical qubits and error at most 0.009092. The standard-library check uses exact integer binomials and rational bounds, no stochastic simulation. These are code-resource illustrations, not a priced physical device. General collective gates, fresh private seeds and a trusted marginal promise remain assumptions. Next test whether the promise can itself be certified if the memory correlates calibration and data.
