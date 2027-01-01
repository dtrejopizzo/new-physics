# The unflagged causal phase value
## Record check
[Design](DESIGN.md), [screen](bibliography/), [one-switch hardware](../phase-2231-adaptive-phase-cut/LAW.md), [harmonic benchmark](../phase-1282-harmonic-connectivity/FINAL-MEMO.md). The hidden-burst correction and symmetric-subspace receiver were developed after the design. Independent priority remains open.

## CV2232A · CONDITIONAL · Experiment
Use AC2231A at zero drift on the exact same clock. After 64 empty cells there are 333 blocks with 288 consecutive active cells and 12 overhead cells each, then 36 unused cells. The next role is selected classically before each block using previous systems, with no future access or brightness flags. Allow ideal instruments and unrestricted quantum memory within these decision deadlines. One switch or any number can be imposed by pruning the role tree. This is an information bound with ideal processing latency, not a synthesis of the electronics.

The unobserved stationary path has transition probabilities dark to bright a=1/9000 and bright to dark b=1/1000. Each active cell gives one two-rail electron. In the ordered one-electron-per-cell sector, conditional on the path the qubits are independent, I/2 in darkness and (|0⟩+exp(iφ)|1⟩)/√2 in brightness (pure vector convention). Orthogonal disjoint temporal cells realize this tensor product by ordered wedges. The role phases are signal s and reference r, target θ=s−r. For any fixed path of roles h, the input density is ρ_h(s,r)=U_h(s,r)ρ₀U_h(s,r)*, with ρ₀ the same mixture for every h at zero angles. U multiplies each occupied rail-one amplitude by its role phase factor. Both total rail-one number Q and signal rail-one number S_h are bounded integer charges on this fixed sector. Minimize worst-case probability of circular error ≥α for 0<α<π.

## CV2232B · PROVED · Exact causal variational law
For each allowed nonempty role prefix h of length j introduce a positive C_h on the first j−1 blocks. Sum the first-role scalars to one. At each nonterminal prefix require

    Σ_child C_(h child) = C_h ⊗ I_j,

with I_j the identity on block j. At each leaf h introduce a positive seed D_h on all blocks. Require [D_h,Q]=0 and

    Σ_k P_(h,k) D_h P_(h,k) = C_h ⊗ I_last,

where P_(h,k) is the spectral projection of S_h at k. Require C_h invariant under both prefix phase rotations on its first j−1 systems. Define L_h by multiplying the (k,l) block of ρ₀ in signal charge by α/π if k=l and sin((k−l)α)/(π(k−l)) otherwise. Then exactly

    minimax failure = 1 − max Σ_leaf tr(D_h L_h).

This is a finite semidefinite program even though both angles and the report are continuous. No assertion of practical matrix size is made.

Proof. Any policy induces positive effects on the past input for each role prefix, by pulling its instruments back from the identity, summing all private branches. The next instrument acts after receiving block j, so summing its role effects gives the displayed consistency relation. Terminal report measures sum to the parent tensor identity as above. This calculation on fixed role histories is valid on correlated inputs by linearity. Conversely maintain the unnormalized post-filtered past using the positive square root of C_h. With B=C_h ⊗ I_j, implement the child by the Kraus map with operator √C_child B^(−1/2) on the support of B. Their adjoint products sum to the support projection. Complete arbitrarily on the unreachable complement. Composition yields √C_child because the child is supported in B. At leaves normalize the report measure by the same support inverse on both sides. These operations use only available systems and the resulting joint probabilities are the required traces.

## CV2232C · PROVED · Removing the continuous nuisance
Randomly rotate incoming blocks by independent uniform offsets for the two roles, using the same two offsets throughout a trial, and undo their difference on the final estimate. This uses only the role already chosen. Its constant success equals the original uniform-prior average. Hence optimizing the twirled experiment gives minimax success. Prefix effects commute with the prefix rotations. For terminal effects, averaging the original report measure over the two rotations and translating the report gives density

    exp(iφ S_h) D_h exp(−iφ S_h) dφ/(2π).

Indeed integration over the common rotation projects onto total charge blocks. Translation by a uniform difference sends each original report to uniform measure with a conjugated seed (conjugate the original effect at report x by exp(−ix S_h) then average common rotations and integrate x). Normalization is the leaf pinching in B. Conversely these densities are covariant by the total-charge condition. At s=r=0 the interval integral over (−α,α) gives precisely the stated coefficients. Endpoints have zero measure. Feasibility is compact by trace bounds from the tree and pinching, and nonempty by a uniform report. Thus the maximum exists. The proof also explains why independently optimizing the measurement on every realized role string would ignore causality.

## CV2232D · PROVED · Exact block outage
Call a block occupied if any of its active cells is bright. Under independent uniform s,r, zero or one occupied block leaves at least one independent uniform angle unobserved because roles are fixed throughout each block. At α=π/2 the risk includes half the probability of this event. An oracle receiving an exact angle on each occupied block attains that floor by switching after its first occupied block and using uniform fallback. Here the oracle respects the block clock. The following correction shows that this oracle value is unattainable for hidden quantum records.

## CV2232E · PROVED · Hidden short runs
Consider exactly two occupied blocks. Select the shorter eligible block (earlier in a tie), where eligibility means its only bright cells form a single internal run of length k from 1 to 9, with both endpoint cells dark. If only one qualifies select it. Conditional on all other cells and this length and selection, its M=287−k starts are uniform by the Markov product. No information is released to the policy. For fixed role angle the weak density is an equal mixture over starts of a pure k-site product with the other cells maximally mixed. Relative to the normalized identity on the block, its squared density deviation in normalized trace is

    χ = [M(2^k−1)+2 Σ_(j=1..k−1) (M−j)(2^(k−j)−1)]/M².

Indeed each overlap site contributes two to the normalized product trace and each nonoverlap contributes one. By Cauchy–Schwarz the trace distance from the all-dark block is at most √χ/2. This bound is uniform in the chosen role. Replacing just that block changes event probability by at most this much, even with feedback: the past and next role choice have identical laws before replacement, the preexisting conditional memory tensors with the weak input, and the rest is a trace-preserving measurement process at fixed angles and fixed outside path. In the replaced experiment there is only one occupied block, hence average failure one half. Each selected stratum therefore contributes its probability times max(0,1−√χ)/2 in addition to D. Revealing the start would invalidate the mixture step.

## CV2232F · PROVED · A causal collective receiver
Split every active block into two disjoint halves of m=144 cells. On each half take the POVM with density (m+1)|u⟩⟨u| raised to the m-fold tensor power with the prefactor applied once, for uniform Bloch-sphere u, plus rejection on the complement of the symmetric subspace. The integral equals the symmetric projection: azimuth integration kills unequal weights in the normalized symmetric weight basis, and each remaining diagonal is (m+1) binom(m,j) times the integral of t^j(1−t)^(m−j) over [0,1], equal to one by integration by parts. This is a joint orbital measurement on a fixed charge sector, with no assumed realization by passive linear optics.

Use the first reporting half in the first reporting signal block, then change to reference for subsequent blocks and keep the first reporting half there. Return the azimuth difference or a uniform fallback. A wholly bright half reports with certainty. For a half with l bright cells, fixed path and role, the density is (m+1)t^l 2^(l−m), t=(1+u·v)/2 for incident equatorial direction v. Under sphere measure t is uniform. An azimuth error ≥π/4 requires t≤c=(1+1/√2)/2. For t≥1/2 the density is bounded by (m+1)t^m, and for t below 1/2 it is at most (m+1)2^(−m). Thus the unconditional probability of a wrong report is at most c^(m+1)+(m+1)2^(−m). This holds given any past history and path since unused halves are conditionally independent. Union over 666 halves and add half the probability that fewer than two blocks contain a wholly bright half. No flag enters the receiver.

## CV2232G · PROVED · Clock propagation
Let T be the two-state transition matrix, x=1−a and y=1−b. From the previous final active cell there are 13 steps to the next first active cell. Initialize the fictitious predecessor at stationarity. The all-dark active transfer Z has only column zero, (T^13)_(i0) x^287. Put A=T^300−Z. The eligible transfer W_k has only column zero, (T^13)_(i0) M x^(286−k) y^(k−1) a b. Count zero, one and two occupied blocks by advancing three endpoint vectors through Z and injecting the preceding count through A. For exactly two replace the two injections by W_k then A minus all shorter eligible transfers, or by A minus all eligible transfers through k then W_k. These cases implement the tie rule without double counting.

For F the good transfer has entries

    (T^13)_(i1) y^143 (T^144)_(1j) + (T^157)_(i1) y^143 1_(j=1) − (T^13)_(i1) y^287 1_(j=1).

This is inclusion-exclusion for the two full halves. Use its complement as Z and itself for each injection. Powers are elementary since (T^n)_(i1)=.1+(i−.1)(899/900)^n.

## CV2232H · NUMERICAL · Certified bracket
[Exact replay](checks/control.py) forms the transfers in rational arithmetic and rounds nonnegative entries and updates down for lower bounds and up for upper bounds on a 10^−30 grid. Square roots use integer upper endpoints. [Results](experiments/control.txt) put the block oracle near .00001846308 and the corrected lower bound above .000018929. The feasible upper bound is below .000181452. The ratio is less than ten for both one switch and unrestricted causal switching. This does not order their exact values. AC2231 remains the separate electronics construction. The present receiver needs a fast 144-electron joint measurement and does not establish feasibility. Neither the huge SDP nor the ideal upper bound resolves the bandwidth-priced frontier.
