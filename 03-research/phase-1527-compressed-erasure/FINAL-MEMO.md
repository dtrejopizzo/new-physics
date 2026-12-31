# CLOSED · Sequential erasure with vanishing joint error
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1526-4. Post-design choices include systematic thinning, the target family and flag entropy converse. Use [1526](../phase-1526-memory-reuse/FINAL-MEMO.md) sequential resources. Independent external random unitary schedules are free and independent of inputs; no outcome is fed to them. One retained d-level register, no intermediate discard or reset of that register. Logarithms here are base two. Take r≥2 and π/4≤τ≤arctan sqrt(r). Put s=sin²τ, p=1−s and y=p/s.

## CE1527A · PROVED · Target and an ordered transfer
At D charge k let M≥m be the two dimensions C(r,k), C(r,k−1) in descending order, R=M/m. Call the smaller sector B (choose either on ties) and the larger A. Target: trace D at fixed k, keeping its spectator operator, erase cross-charge terms, reinsert uniform states within each sector with probability max(p,1/(1+R)) on B. This factors through the full D twirl and hence erases all complementary directions by 1523 B. At π/4 it is exactly 1524 C's J. Require the N-fold channel on arbitrary joint inputs to trace distance ε including idle references. This is stronger than erasing the phase of one fixed disk. Free F randomization as in 1525 before and after each transfer makes sector words uniform and removes coherences between distinct D words, including when entangled with memory.

If Ry≤1 use no memory. Rotate m disjoint pairs by squared sine R/(1+R)≤s. After F this gives the target. If Ry>1, first describe an unbounded nonnegative memory index j initially zero. Enumerate joint A states in order n=Mj+i with 0≤i<M. For independent uniform θ in [0,1), select n if

    floor((n+1)y+θ) − floor(ny+θ) = 1.

Each n is selected with probability y. Pair the selected states in order with all B states indexed by mj+i, 0≤i<m. Rotate every such pair through τ, leaving unselected states unchanged. The off-block generator norm is τ at unit duration; all charges use a simultaneous direct sum. This is a mathematical indexing rule for the finite truncations below. No measurement of j occurs. The post-rotation F removes the cross-sector coherence. Starting diagonal in j, the joint memory stays classical in this basis conditional on the hidden sector path. Averaging the fresh choice, input A switches with probability ys=p; input B switches with probability s. Both give B probability p, independently of j. Thus the construction simulates the product target even with spectator correlations: after F each word is classical with an associated positive operator on the remaining systems, and each output sector distribution is independent of the memory index and input sector. At finite dimension only finitely many distinct selection patterns occur and their interval lengths specify the classical randomization.

## CE1527B · PROVED · Compression
For a B to A transfer the new index cannot exceed j: among the first M(j+1) positions at least m(j+1) are selected. For A to B the new index plus one is at most ceil(Ry(j+1)), by counting selections in the same prefix. Nontransfers preserve j. Hence with H increasing-direction transfers, j+1≤D_H where D_0=1 and D_{h+1}=ceil(ry D_h). In particular D_H≤(ry)^H(1+1/(ry−1)) when ry>1. For y=1 use exactly r^H. The endpoint ry=1 needs no memory.

Take d=D_h and only rotate pairs contained in that register. The missing edges affect a trajectory only upon an attempted exit, by coupling the same classical word transitions up to exit. Each increasing-direction transfer has conditional probability at most p. Their count is dominated by Binomial(N,p) by coupling fresh uniforms, even with varying sectors. Therefore joint trace distance is at most Pr(Binomial(N,p)>h). One can see this directly on the pre-randomized D words: matching branches have identical spectator operators and outputs, and the total trace weight of mismatches is bounded by the tail. The external random schedule is unobserved. No output-conditioned truncation is required.

Taking h=ceil(Np+N^(2/3)) gives vanishing error and limsup log(d)/N ≤ p log(ry). At the minimum action this is half the exact rate log r. For N=100000, r=2 and h=51000 the error is ≤exp(−20) by Hoeffding. The dimension is 2^51000, still impractical. At s=.6, r=2 the same margin gives h=41000 and log d≤2+41000 log(4/3). These are register capacities; operating and randomizing the index are not priced.

## CE1527C · PROVED · Conditional entropy converse
Use D charge one and supply fresh uniform A inputs (one electron on L, all spectator sites occupied). Condition analytically on the full independent schedule and earlier emitted sector flags. These virtual flags can be measured on departing registers without changing future unconditional laws. Let ω be the current conditional memory marginal and t the probability of switching to B at this step. The fresh joint input has entropy log r+S(ω). Purify it, including earlier systems if needed. For the reference marginal σ the subnormalized reference on a switch obeys σ₁≤sσ: the transition effect is bounded by sI by 1524 A, and sandwiching its transpose by the square root of σ gives the assertion.

The information between reference and binary flag is at most h₂(t)−(t/s)h₂(s), where h₂ is binary entropy. Indeed σ is the sum of σ₁/s and σ−σ₁/s. First keep this binary decomposition label, then produce a switch with probability s on its first component and zero on the second. This gives the same reference-flag state. Data processing from the label to its conditional reference state gives the bound. After projecting on either flag the joint electronic-memory state has the same entropy as its purifying reference on that branch. Tracing out the departing electronic sector costs at most (1−t)log r in average entropy by subadditivity, since B is one-dimensional. The conditional mean memory entropy increase is therefore at least

    f_s(t)=t log r−h₂(t)+(t/s)h₂(s).

Sum over time and average histories. Convexity gives log d−S(ρ) ≥ N f_s(t_bar), where t_bar is the unconditional mean transfer fraction and ρ the initial memory. Joint error ε implies |t_bar−p|≤ε by testing the fraction of B outputs, an observable in [0,1]. At s=1/2, h₂(t)≤1 yields the explicit bound

    log d−S(ρ) ≥ N[(1/2−ε) log r−2ε].

Consequently the minimum asymptotic capacity rate for vanishing joint error at π/4 is exactly (log r)/2 using a pure initial register. Exact simulation requires log r per use by 1526 A. This result does not give a sharp rate at a fixed nonzero error or for a weaker family of test inputs.

## CE1527D · PROVED · Intermediate bounds and disk implication
For intermediate actions the asymptotic lower bound is at least max(0,p log r−(1−y)h₂(s)), also subject to the 1526 uniform-input entropy bound in the vanishing-error limit (the uniform flag frequency differs by at most ε, so the same entropy coarse graining applies by continuity). At r=2,s=.6 the new lower bound is ≥1/15 bit using h₂≤1; the achievable rate is .4 log(4/3)<1/6. The gap remains open. The compact-memory construction simulates one target, not every admissible erasing channel.

For the continuous 1471 disk and passive product encodings without intertrial feedback the ideal target destroys the full dependence on z. Postprocessing including collection cannot increase the joint trace error. Comparing opposite unit disk points gives TV ≤2ε and hence worst squared risk ≥1−2ε from their common mass. This is an erasure guarantee for the constructed channel; the converse in C uses a larger input class. In particular no uniform independent-score approximation was substituted for a correlated output.

## Decision
At intermediate actions test whether retaining the entropy of the no-transfer branch permits tighter compression than the ordered index. Audit the distinction between universal simulation and disk-only resource requirements. Priority, physical implementation and all gates remain open.
