# CLOSED · Two interlaced innovation clocks
## Record check
[Coverage](bibliography/). Reopen [1683 D](../phase-1683-sector-refresh/FINAL-MEMO.md) with geometric band residence. The parity score split and unmonitored endpoint were selected during analysis. Priority OPEN.

## GS1684A · PROVED · Hidden process
Retain the continuous calibrated square, active slot access, one memory qubit, fixed departing observations, proportional gain pilots, rotations and M binary partial instruments of 1679. In each gap the bath spin rotates by θ_t=u+π b_t/2 before CZ. Discard a bath Z measurement after every gap. The exogenous stationary fair bit b_t changes by iid XOR innovations ξ_t with probability p in [0,1/2]. Thus residence lengths are geometric for p>0. The offset u in [0,w], w≤π/4, stays fixed during the run. Neither u nor the path is observed. Assume p,w known for scheduling. Take worst risk over offsets and independent initial bath spin states. This includes arbitrary mixtures of offsets, with spin states depending on u, independent of the bit path.

An infinite-dimensional realization uses multiplication controls on the offset interval and on the two-sided stationary path space. Translation of paths preserves stationary measure, so composition with the shift is unitary with inverse the reverse shift. Starting with constant unit path wave function, translating after each interaction presents successive bits. Integrating the resulting cylinder effects gives exactly the stated classical law. The offset can have any normal density on the interval. Endpoint lower bounds extend to this formulation by continuity at fixed n (finite channel products vary continuously in trace norm uniformly over intervening instruments by telescoping). This construction transports a classical label. It does not derive electronic interactions.

Once the bath is diagonal, its Z bit s_t after gap t applies memory Z to power s_t. Conditional on the old bit, its flip probability is sin² θ_t. Equivalently, with ⊕ denoting XOR,
    s_t = s_{t−1} ⊕ b_t ⊕ e_t,    b_t = b_{t−1} ⊕ ξ_t,
where e_t are fresh independent Bernoulli(q) errors, q=sin²u. This follows from squared rotation entries, since CZ preserves the measured bit. It holds branchwise for correlated classical spin and memory. For an arbitrary initial spin discard the first arrival and gap, then prepare a clean memory. For lower bounds take the spin initially maximally mixed.

## GS1684B · PROVED · Attainment without a switch clock
Place active arrivals four gaps apart. Use zero coupling and no intervening rotations in the three idle slots. In a group labelled locally 1 through 4 the phase exponent is
    s₁ ⊕ s₂ ⊕ s₃ ⊕ s₄ = ξ₃ ⊕ ξ₄ ⊕ e₂ ⊕ e₄.
Thus even with hidden initial bits, the active link has independent phase noise conditional on u, with transverse multiplier
    η=(1−2p)²(1−2q)².
No path timing is supplied. Since 1−η≤4(p+sin²w), [1674 B](../phase-1674-coherence-law/FINAL-MEMO.md) works uniformly for small positive p+sin²w with T its reciprocal divided by four, using Θ(n) active arrivals. At zero use the noiseless schedule, and above a fixed small threshold use individual readings. This yields O(1/n) summed squared risk with O(log n+n(p+sin²w)) readings. [Checks](experiments/local.txt) cover the XOR identity and adjacent moments.

## GS1684C · PROVED · Adaptive converse
Work on the silent line of [1676 A](../phase-1676-markov-memory/FINAL-MEMO.md). First reveal the entire band trajectory. Undo its known cumulative contribution by memory rotations. The remaining phase signs form the 1676 chain of switch probability q. The revealed path is independent of the signal and of the residual noise. Hence at u=w the Fisher bound is O(M/sin²w) for positive w.

For the other lower bound take u=0. Now s_t ⊕ s_{t−2}=ξ_t for t≥2. The sequences starting at s₀ and s₁ are independent stationary Markov chains of switch probability p: their initial pair is uniform because s₀ and b₁ are independent fair bits, and later innovations are independent. The following argument avoids revealing both chains at once.

Split the full transcript derivative at each x into two derivatives by varying only signals immediately following odd gaps or only signals immediately following even gaps. Include the initial unpreceded signal in the latter class. Freeze all other signal maps at x. Both paths through parameter space have the same original nominal transcript law. In each experiment reveal the opposite gap chain as independent side information. Its phases are now known rotations. Between readings all frozen conditional signal maps can also be replaced for this bound by known randomized rotations: on the silent line their transverse multiplier is a complex number of modulus ≤1, hence a convex combination of opposite phases with the same fixed axis. The departing probabilities themselves are independent of the state and signal on this line. These extra choices have no derivative and can be sampled in advance using independent seeds.

After removing those known rotations into the controls, each block between readings contains an ordered segment of just one Markov gap chain and at most one varying signal after each such gap. A leading varying signal may lack a gap inside the block, and a final gap may lack a signal. This is exactly the boundary convention of 1676 A: carry the most recent retained bit through readings, charge unpaired leading signals separately, and allow identity signal maps for empty positions. Blocks containing no retained gap have at most one varying signal and satisfy the same additive bound by the binary mixture argument of 1674 A. Thus for p>0 each partial derivative has Fisher information O(M/p), also after forgetting the independent labels. The triangle inequality for scores in the common nominal measure gives O(M/p) for the full transcript. This step would fail if both gap chains were revealed in the same derivative experiment.

Apply the cosine prior of 1674 A to each bound, take the larger necessary count and add the silent-line logarithmic floor up to a constant factor. Together with B the optimal order is
    M = Θ(log n + n(p+sin²w)).
Uniform constants apply also when either rate vanishes. In the point-offset case u=0 this law holds at every discarded monitoring strength including zero: both possible rotations permute Z basis vectors up to signs, and CZ is diagonal there. Off-diagonal bath blocks never feed diagonal blocks, so tracing the bath gives precisely the same transcript.

## GS1684D · NO-GO · Instantaneous law
Take w=1/√n for large n, with identical fair one-time band weights and common offset range. For p=1/n the required order is logarithmic and for p=1/4 it is linear, although neither switch clock is available. This compares minimax classes with identical one-time specifications. At u=0 even the same fixed instantaneous distribution separates the orders.

For nonzero offsets and incomplete monitoring the spin can preserve coherence between switches. The classical recursion is then unjustified. Next test that regime without assuming a classical path for the spin. Priority and all gates OPEN.
