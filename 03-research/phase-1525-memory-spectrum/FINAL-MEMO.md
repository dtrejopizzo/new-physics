# CLOSED · Spectrum, transfer and observable contrast
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1524-4. Post-design extensions include the full contrast curve and entropy optimization. Use [1524](../phase-1524-transfer-budget/FINAL-MEMO.md) with D=L⊕b, dim L=r, S untouched of dimension r−1, total charge r. Noise is a mixture of joint unitaries on D and one d-level memory initially in state ρ, independently of the input and of all external coins. The memory carries no electronic charge. No purification, intermediate measurement, reset or state-dependent classical controller is available. Discard memory only at the end. Independent random block unitaries and all b-preserving Hamiltonians remain free. Bound the integrated off-block norm by τ on every branch. This is a resource comparison, not a total work budget.

## MS1525A · PROVED · Sector law
Write p₁≥...≥p_d for eigenvalues of ρ and F(x) for the linear interpolation of F(j/d)=Σ_{i≤j}p_i, including F(0)=0. Put s=sin²(min(τ,π/2)). In D charge k=1,...,r, the b=0 and b=1 dimensions are C(r,k) and C(r,k−1). Let M be the larger and m the smaller. Set

    x_k=m/M=min(k/(r−k+1),(r−k+1)/k),
    λ_k=[1−s(1+F(x_k))]_+.

For a uniform input within the larger sector, transfer probability is at most s F(x_k). Indeed the transition block T maps Md dimensions into md. By 1524 A every unit vector transfers squared norm at most s. Thus T* T≤s I and rank is at most md. Diagonalize the incoming I_M/M ⊗ρ. Its md largest eigenvalues sum to F(m/M) by repetition, with fractional last group. The diagonal of T* T in this basis is bounded by s and sums to at most s md, proving the claim by allocating weight to the largest entries. From the smaller sector the bound is s. Hence the slope of the two-state transition is at least 1−s(1+F(x_k)), possibly negative.

Both bounds are simultaneous. Pair the md leading eigenvectors of the large input with a full basis of the smaller sector. Rotate each disjoint pair through an angle whose squared sine is min(s,1/(1+F(x_k))). Use all k in direct sum, with duration one and constant generators. The integrated off-block norm is the maximum angle, at most τ. Uniformize before and after by independent L signed permutations and b sign as in 1524, tracing memory after the final rotation. The resulting slope is λ_k. This construction uses general charge-preserving many-body controls, not necessarily passive hopping.

## MS1525B · PROVED · Exact minimax contrast
For the orthogonal complementary pair of 1524 A, the optimal guaranteed output trace distance before collection is

    C(τ,ρ)=Σ_{k=1}^r C(r−1,k−1) λ_k / 2^(r−1).

For the lower bound use the balanced passive encoder, privately averaging L signs and permutations and b sign. In each spectator word the two parity inputs occupy opposite b sectors with equal total weights 2^(1−r). This follows by expanding the balanced products, whose coefficients differ just by parity. Conditional D populations are uniform in their sectors after averaging. Measure total charge k in D and parity. Use the original orientation where λ_k>0 and give zero score otherwise. The difference in expectations divided by two is at least the stated sum by A.

For the converse take the particular randomized channel of A. For any passive encoder choose principal bases l_i in L and u_i in R=b⊕S so the two determinant planes have bases c_i l_i+s_i u_i and −s_i l_i+c_i u_i up to overall phases, c_i²+s_i²=1. This is the projection singular value decomposition of 1523 C with r pairs. Uniformizing L traces out its word at fixed charge j and reinserts the normalized identity there. In |A><B| each surviving matched L subset gives the same coefficient (−1)^j ζ with |ζ|=∏ c_i s_i≤2^(−r); exterior ordering signs square to one. Summing the complementary R words gives the identity on charge r−j in R, independent of its basis. This uniformization is implementable by finite signs and permutations even though evaluated in principal bases, since its partial trace formula is invariant. For each fixed spectator word with D charge k the resulting cross operator is therefore ±ζ times the difference of the two normalized b-sector identities. The channel multiplies that difference by λ_k. Adding the adjoint and taking half trace norm gives at most 2|ζ| λ_k per word. Summation proves the upper bound also for tagged randomized encoders. No claim of optimality for an arbitrary multiparameter loss follows from trace contrast alone.

## MS1525C · PROVED · Sharp erasure and initial entropy price
Every encoded complementary coherence is erased by one common channel exactly when the budget permits

    τ ≥ arcsin(1/sqrt(1+F(1/r))).

Indeed all weights in B are positive, the smallest x_k is 1/r, and the construction acts on the full complex cross operator. Below threshold a parity witness survives. A maximally mixed memory gives arctan sqrt(r); a pure d-level memory has F(1/r)=min(1,d/r). Thus π/4 erasure requires and suffices that d≥r rank(ρ). A pure r-level memory suffices, without copying a whole occupation word.

For r>1 and π/4≤τ≤arctan sqrt(r) set y=cot²τ. The smallest possible initial entropy deficit log d−S(ρ) over arbitrary finite dimensions enabling erasure is the binary relative entropy

    y log(ry)+(1−y) log((1−y)/(1−1/r)).

Logs are natural with zero terms by continuity. Split the ordered spectrum at d/r, fractionally splitting the boundary atom in both it and the uniform law. Relative entropy is unchanged by proportional splitting. Summing into two bins decreases it by convexity of t log t. The first bin has mass F(1/r)≥y and the binary expression increases above 1/r by differentiation. Equality is attained at d=r with probabilities y and (1−y)/(r−1) repeated r−1 times. This is a preparation resource. It is not dissipated heat or a lower bound on reset work for every realization. Above the passive threshold a uniform register suffices and below π/4 no spectrum suffices.

## MS1525D · PROVED · Continuous experiment and scope
At r=2 both sector slopes have the same lower bound 1−s(1+F(1/2)). Under a fresh memory and the same iid noise law on each trial, [1524 D](../phase-1524-transfer-budget/FINAL-MEMO.md) therefore gives uniform disk risk ≤.01144/C² at 100000 trials when C>0, using half the trials to calibrate and the rest to estimate. The zero estimator also gives one. At C=0 the constructed channel removes all dependence on the disk before collection, so the worst risk is exactly one. At τ=π/6 a two-level memory with probabilities 3/4 and 1/4 yields C=9/16 and risk below .037. At τ=π/4 the same memory still leaves C=1/8 whereas a pure two-level memory can erase. These statements compare unobserved environments; the receiver does not receive the memory.

The independence restriction matters. Supplying a classical eigenlabel correlated with an initially maximally mixed register permits branchwise purification by a controlled permutation and defeats the mixed-state threshold. A free intermediate reset has the same defect. The charged transfer model does not establish the time or energy needed to synthesize the paired rotations or refresh a register in a chiral device.

## Decision
Test whether the spectral threshold survives a restriction to charge-conserving two-body couplings with a reusable memory. Price the reset or prove an obstruction to reuse without a fresh environment. Priority, hardware and all gates remain open.
