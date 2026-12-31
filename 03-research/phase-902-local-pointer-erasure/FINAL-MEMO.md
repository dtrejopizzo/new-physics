# CLOSED · Distributed neutral pointer and location leakage

## Record check

[901](../phase-901-homogeneous-clock-learning/FINAL-MEMO.md) HCLK1–4 assume coherent flags. [900](../phase-900-single-chain-clock/FINAL-MEMO.md) SCCL4 concerns charge rotations, not readout. Here separate a path-local meter layer from those rotations. [Search](bibliography/), [check](checks/meter.py), [receipt](experiments/meter.txt). Leakage examples chosen after design.

## LPER1 · PROVED · Exact instrument on a path

Assume the 13041 charge sites are represented by a path with one occupied site. At the end of a successful transfer the neutral pointer is an internal label b in Z_d at the occupied site. The desired projectors P_b sum over all positions with that label. For a guard take d=2 with b a deterministic function of the site. For a port take d=4. All meter states below have equal energy. A sink of fixed charge must already be location independent. A location tag in any discarded ancillary system is excluded.

Give each of L sites one meter in the joint cat state d^(−1/2) sum_r |r〉^⊗L. Apply at the occupied site only the diagonal factor exp(2πi r b/d), implementing this by simultaneous on-site controlled phases with identity on empty sites. Measure every meter in the Fourier basis with bra entries exp(−2πi y r/d)/√d. The Kraus operator of string y is exactly

    d^((1−L)/2) P_(sum y mod d).

Indeed exactly one site contributes a phase and the sum over r is a root-of-unity filter. Each sum occurs for d^(L−1) strings. Even the unpooled record leaks no position at fixed b. After learning b, reset its internal label by the same conditioned permutation everywhere. This is the complete projected instrument including coherence with spectators. A local click that resolves position followed by classical forgetting instead dephases the chain. In particular after the last loading click its fourth coherence vanishes. In the ideal HCLK reader the ensemble mean is then zero since each subsequent independent Haar input preserves diagonality after averaging.

## LPER2 · PROVED · Resource cost and causal lower bound

Prepare independent uniform superpositions at all sites. On each edge coherently compute the difference r_(i+1)−r_i into a fresh neutral ancilla and measure it. Two colors of edges and two controlled additions per color suffice. The joint constraints leave an equal superposition of d strings differing by a global translation. At a central root fix offset zero, propagate measured offsets outward and subtract each site's offset locally. This yields the required cat exactly. Charge degeneracy is essential to treating preparation as phase neutral. Every meter read consumes its cat. One implementation uses L data meters and L−1 syndrome meters per layer with reset. Up to 1800 loading ports plus 97000 guards and 97000 reading ports give 195800 layers, assuming ideal heralded transfers and treating a failed transfer as a separate abort flag when required. To include noisy transfer failures explicitly, use d=5 for the joint port-or-failure test with the fifth label assigned to the orthogonal untransferred subspace. Failure aborts without reset. Thus the same layer count suffices, with at most five local states per meter. This assumes the failure branch also has a localized single occupation. It does not implement the separate source arrival flag.

Let one nearest-neighbor classical round carry one modular symbol in each direction per edge. Rooted preparation needs at most R=6520 rounds for offsets, summation R and broadcast R more. Counting local operations separately, a conservative sufficient sequential slot allowance is

    T ≥ t_other + 2(3R t_link + t_local)

for the idle cap of HCLK4. Here t_link is a round duration, t_local covers all local processing per layer including preparation, syndrome operations and reset, and t_other includes remaining idle costs. One can aggregate offsets by outward propagation since each traversed edge knows its own difference. The logical generator and its transfer time T remain as in 897. This sufficient schedule uses no pipelining.

For the full-domain port instrument with arbitrary internal labels at either endpoint, a designated central controller cannot output the exact port in fewer than R nearest-neighbor rounds after label availability. Its backward causal cone would omit an endpoint whose two possible labels require disjoint answers. Pre-shared entanglement does not change this argument: a trace-preserving local change outside the cone leaves its reduced state unchanged. This lower bound concerns a central immediate answer, not a distributed record, a restricted state family or the cost of cat preparation alone. It also does not identify neighboring charge indices with neighboring sites in a real chip.

## LPER3 · PROVED · Residual tags and repeated use

Test a distinct imperfection in the otherwise ideal protocol. After each available reading port let an unobserved meter retain a normalized tag of output position x with common real overlap λ in [0,1] for sites four steps apart. A realization uses √λ times a shared vector plus √(1−λ) times mutually orthogonal site vectors perpendicular to it. The current port distribution is unchanged by tracing these tags. Each surviving fourth off-diagonal is multiplied by λ. Since earlier port values are not fed back, Haar averaging the fresh inputs and applying the guards yields exactly λ^(k−1) times the original expected score on available reading number k conditional on schedule. This follows by induction on the fourth diagonal of the unnormalized live memory. Conditioning on future guard success is not allowed.

Consequently even a perfect initial fourth moment cannot give overall score above

    (3/4) [1−(1−ρ(1−λ))^97000] / [100000(1−λ)]

for λ<1, by averaging the geometric sum over binomial availability with ρ=0.8Q. At λ=1−1/50000 this is at most 0.375. At λ=0 only the first available reading can contribute. These are architecture-specific bounds without refreshing the memory.

Conversely the ideal score loss due to tags is at most (3/4)(1−λ)·97000·96999/(2·100000) by telescoping powers and bounding the number of available attempts. This first conservative estimate failed the 0.48 certificate at 1−λ=10^−7. Post-check refinement: for K available attempts the same bound uses K(K−1) instead of 97000·96999. Its expectation is 97000·96999·ρ² by summing ordered indicator pairs. Thus multiply the original allowance by 0.72² since Q≤0.9. This refinement uses independent pre-read erasures, not conditioning on guard success. The HCLK4 diffusion allowance still applies by inserting the tag channels in the reference reading trajectory: they preserve charge differences, contract trace norm and do not affect the loading prefixes. At λ≥1−10^−7 the [rational check](checks/meter.py) retains mean above 0.48 with the same lifetime ratio, provided the slot cap is met. Meter faults other than these tags are excluded.

## OPEN

The path construction prices one interface. It assumes local access to the input label, coherent sink disposal, a physical encoding and noise-free neutral ancillas. Derive locality costs for distributing incoming rails, or replace the central answer with deferred classical aggregation. No experimental or priority claim. All gates OPEN.
