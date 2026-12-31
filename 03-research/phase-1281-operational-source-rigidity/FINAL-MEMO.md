# CLOSED · Charge statistics, first-harmonic efficiency and the cost of coherence

## Record check

[Design](DESIGN.md), [screen](bibliography/), [SR1241](../phase-1241-shared-reference-risk/FINAL-MEMO.md), [SP1272](../phase-1272-stopped-phase-cost/FINAL-MEMO.md), [RS1280](../phase-1280-robust-source-span/FINAL-MEMO.md). One source, selectable deterministic invariant preparation, arbitrary finite multiplicities, sharp offsets and neutral ancillas. All retained systems, including available preparation tags, count as the delivered reference. Sensing is independent of preparation conditional on target choice, with n equatorial probes. No correlated bypass. The operational tests are the reference charge law and the collective squared-chord phase optimum. They need not be measured together. The target has nonnegative amplitudes r_j=√p_j on integer charges. All performance statements below concern this first harmonic and the specified calibration.

## OS1281A · PROVED · Alignment and exact operational conversion

For a delivered state ρ write p_j=Tr ρ_{jj}, r_j=√p_j and
A(ρ)=Σ_j ||ρ_{j,j+1}||₁. The reference harmonic norm equals A because the off-diagonal blocks have pairwise orthogonal input spaces and pairwise orthogonal output spaces. By SR1241 the collective risk is 2−2 a_n A, with a_n the adjacent affinity of the fair binomial signal, positive for n≥1 and tending to one.

Embed all charge multiplicities isometrically in a common neutral space, conditioned on j. The embeddings can be chosen successively so the reduced scalar ladder state has real adjacent entries ||ρ_{j,j+1}||₁. Indeed pad to equal dimension, fix the first basis, and choose the next unitary by singular value decomposition to maximize the real trace of the transformed block. No cycle needs to close. This is a charge-preserving isometry followed by neutral disposal. Purify the scalar output as Σ_j r_j |j⟩|u_j⟩, using unit vectors on occupied sites. Then

    2−2A(ρ) = Σ_j (r_{j+1}−r_j)² + Σ_j r_j r_{j+1} ||u_{j+1}−u_j||²

with zero extension. In particular exact pure-target phase performance at the specified diagonal forces identical purifying vectors along each connected run of positive probabilities. Measuring only the run index produces its pure normalized ladder profile.

Let p^a be those normalized component laws with masses λ_a, in the original charge coordinates. A common pure source of probability law s can supply the two operational tests for a target exactly if and only if

    s = Σ_a λ_a (p^a * r^a)

for residual probability laws r^a with freely shifted integer supports. The condition is necessary also for mixed sources. For necessity purify and include the run measurement coherently with orthogonal neutral tags. On each run the pure scalar state factors from the residual, giving the formula by total charge conservation. Conversely use a tagged superposition of the corresponding product vectors with amplitudes √λ_a. Equal sector masses give the isometry of [CF1279](../phase-1279-common-finite-standard/FINAL-MEMO.md). Disposing of the residual realizes the component mixture. For several targets impose the equations on the same s, with separate residuals. For a connected target this recovers the pure conversion condition without requiring target fidelity as input.

## OS1281B · PROVED · Weak charge calibration suffices at the optimal leading coefficient

Now use the two RS1280 profiles on the centered mesh δ=1/√n. The delivered references may be mixed and have arbitrary finite charge multiplicities. Suppose for each profile the difference of its delivered and nominal scaled charge laws tends weakly to zero (bounded continuous tests), and the delivered collective phase risk is at most the nominal one plus o(1/n). It suffices to demonstrate such performance by any admissible decoder. The charge condition can equally be checked on the **combined** total with the independent signal count centered and scaled: that count tends to N(0,1/4) with nonvanishing characteristic function. Tight combined totals imply tight reference labels by subtraction, and characteristic functions identify every subsequential limit.

Claim: after invariant alignment and neutral disposal the delivered state has fidelity tending to one with the nominal pure profile. Work along any subsequence on which the nominal mixture parameters converge. The limiting root f is continuous, positive on (−16,16), zero outside the closed interval, with squared derivative integral E. The nominal scaled difference energy tends to E by RS1280B. Since a_n→1, the assumptions and OS1281A bound the limsup of the delivered scaled total energy n(2−2A) by E.

Interpolate the delivered values r_j/√δ linearly at jδ, denoting the interpolant by f_n. Its derivative energy is exactly n Σ(r_{j+1}−r_j)². Its L² distance squared from the left step function is Σ(r_{j+1}−r_j)²/3. Thus the functions are bounded in H¹ with tight squared mass. They are locally uniformly precompact by the derivative Cauchy-Schwarz modulus and the L² bound. Any limit is f by nonnegativity and weak charge calibration (the step densities spread each atom over a mesh cell). Weak lower semicontinuity of derivative energy now gives liminf at least E. Consequently

    n Σ_j r_j r_{j+1} ||u_{j+1}−u_j||² → 0.

On a compact interval strictly inside the support each r_j r_{j+1} is bounded below by a positive constant times δ eventually. The sum of their reciprocals along the interval is O(n). Weighted Cauchy-Schwarz therefore makes the diameter of the purifying vectors on that interval o(1). Take a central vector as representative, exhaust the interior by compact intervals and use tight convergence of mass. The joint purification differs by o(1) in norm from the product of this vector and the ladder with amplitudes r_j. Those amplitudes converge in ℓ² distance to the nominal ones by local uniform interpolation convergence and tight tails. This proves the claim by subsequence extraction. The aligning map may depend on the prepared state. This is a resource converse, not a calibration algorithm.

Composing the extraction with preparation invokes RS1280C. Even with only the two operational requirements, the minimum asymptotic common span ratio is two for that family. Exact preparation gives the matching upper bound. No continuity at the phase-risk scale is inferred from ordinary fidelity in the reverse direction.

## OS1281C · PROVED · What a genuine gap hides

On removing all cross-component coherences from a pure ladder one retains the entire finite SP1272 stopped charge-phase frontier, including its adaptive interior. Indeed the diagonal calibration is unchanged. In SP1272A every positive edge weight joins labels in the same run. Conditional on the run, realize the given feasible stop measures by its square-root protocol and the terminal Fourier decoder. The classical mixture gives exactly the original two costs on summing the run weights. Conversely a pure input can be dephased by an invariant operation before any such protocol, with no change to its calibrated label experiments. Thus cross-run coherence cannot be priced by these tasks.

For a concrete control, place two equal copies of any connected target of span W at offsets 0 and L>W+1, using a coherent equal superposition. A source of span W prepares the run mixture by a fair classical choice of sharp translation. No smaller span works for the two exact tests by OS1281A, since every positive summand has span at least W. Pure conversion instead requires span at least L+W by total charge convolution, attained by the target itself. The mixture has fidelity 1/2 to that pure state. The contrast is arbitrarily large as L/W grows, even though the entire specified finite frontier agrees. Sharp translation supplies are explicitly unpriced.

In fact the duplicated frontier equals the original connected one: subtract the known run offset from charge reports when reducing each strategy to its original copy, retaining the tag for randomization. Conversely add it when lifting an original strategy. Hence duplicating both separated targets in this way preserves their performance separation, and the original width-2W convolution source serves both duplicated operational tasks while pure preparation requires at least L+W for either. This control is outside the connected limiting hypothesis of OS1281B.

## OPEN

Determine whether finite precision control of a few low moments can substitute for weak histogram calibration. Price sharp offsets and ask which additional harmonics detect disconnected coherences. The [checks](checks/alignment.py) test finite energy and gap bookkeeping only. Priority and device performance remain open.
