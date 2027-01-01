# Finite decisions with a correlated exterior
## Record check
[Design](DESIGN.md), [screen](bibliography/), [memory law](../phase-2216-memory-pressure/LAW.md), [selection dual](../phase-2215-coherent-selection/LAW.md), [quota rule](../phase-2214-loss-access/LAW.md). Internal derivations. Priority open.

## BT2217A · CONDITIONAL · What may cross the boundary
Retain LA2214A–B's hidden padding, losses independent of the private shifted labels, raw nonblank selection and independent uniform physical assignment per window. Replace flagged access by a finite chain of all lost shifted labels in chronological order, with fixed physical lane order within windows. Conditional on the occupancy pattern the labels on this chain are iid uniform on four values. Probes can depend on these labels but not directly on control roles, masks or unshifted values. Assume no other side records except the occupied shifted labels and independent records. The reader may measure the entire chain collectively before committing all answers. For one bank bound we may also give it all shifted labels outside the window. This is a separate enlargement per probability bound, not simultaneous disclosure of the labels under test. The M losses of the full window are contiguous, M≤5n. The bank/control union need not be contiguous.

## BT2217B · PROVED · General finite-block certificate
Assume MP2216A's upper cut bound b for the joint classical-quantum chain. Two cuts dominate the whole state by b² times the product of the left, window and right states. Positive tests preserve this order even with exterior label access. This is an averaged probability statement. Conditioning on a rare exterior outcome could cost more. In the product bound outside systems provide independent ancillas.

Write z≥1 for the reward per correct answer and W_M(log z) for the optional value on the entire window. For any m≥1 use the computable upper certificate

    C = max over 0≤M≤5n of b² b^max(0,l−1) W_m(log z)^u W_v(log z),
    M=um+v, 0≤v<m, l=u+1{v>0}, W_0=1.

This follows by splitting the middle state into l blocks. Upper bounds on each W from feasible decision duals suffice. For any fixed r=h−t selected ranks on each side, let i,j count the live ranks. For the k=2r−i−j specified lost guesses, their subnormalized probe operator is at most z^(−k) Y_M where Y_M is a common optional-answer dual for all subsets. Thus the same positive operator dominates all choices of raw answers, including adaptive abstention. Its trace after the cuts is at most C with the tilt removed as shown. This also holds when the dual is built by tensoring block certificates and charging cuts.

Under the normalized dominating measure, condition on the physical loss pattern, roles outside the union, roles of all lost lanes, live shifted labels and raw transcript. Freeze the live assignments outside the two selected rank subsets and the union of their live positions. Among the i+j live selected positions the i block locations are uniform: exchanging such assignments leaves occupied label likelihoods and ordered quota denominators unchanged. At most one split gives the required two offsets. Hence a sufficient bank charge is

    choose(h,t)² C / min{ z^r, choose(2r,r) }.

Indeed minimize z^(2r−i−j) choose(i+j,i) over 0≤i,j≤r by the coordinatewise successive-ratio argument of UR2213D. The squared binomial counts the rank choices. Directly cutting out each scattered bank would in general charge more than two exterior cuts.

## BT2217C · PROVED · Difference probes and gap operators
For a sharper bound suppose each adjacent difference d in Z/4 emits a density σ_d on its own link, independently conditional on all labels. The σ_d need not commute. Expose the neighboring labels at both ends of the window, adding independent uniform exterior labels and discarding unused links at a physical endpoint. This extension is valid for the Bell chain with maximally mixed end halves. Write ρ=Σ_d σ_d/4 and require σ_d/4 ≤ τρ for every d, with 1/4≤τ≤1. Work on the support of ρ. The four effects E_d=ρ^(−1/2)(σ_d/4)ρ^(−1/2) sum to identity. With g independent uniform differences, the unnormalized probe state for a specified sum modulo four obeys

    A_g(s) = Σ_{d₁+…+d_g=s} ⊗_j (σ_{d_j}/4) ≤ τ ρ^⊗g.

Fix all but the last difference, dominate the last factor by τρ and sum. For full-rank effects with E_d≥μ I a more distance-sensitive upper coefficient is (1+3(1−4μ)^g)/4. To see this, decompose each E_d into the uniform measurement with weight 4μ and a residual POVM. Any tensor term with at least one uniform measurement yields an exactly uniform sum. The all-residual term is bounded by identity. Conjugate back by the square root of the product state. At μ=1/4 only the uniform part remains. This supplies a gap bound even if individual links carry entanglement.

## BT2217D · PROVED · Exterior anchors cost one factor
Fix both neighboring labels and k prescribed internal labels at arbitrary distinct positions. The M+1 differences are iid uniform conditioned on their total being the exterior difference, an event of probability 1/4. Prescribing the internal labels fixes the sums on k+1 disjoint gaps of positive lengths. Consequently the unnormalized success operator given the exterior labels is exactly four times the tensor product of the k+1 gap operators, hence at most

    4 τ^(k+1) ρ^⊗(M+1).

The bound includes k=0, for which the factor can be loose. Exterior systems factor conditional on the neighboring labels, or on all exterior labels if provided. Apply the same common-operator and live split argument as B. The resulting bank risk bound is

    v* = 4τ choose(h,t)² max{τ^r, 1/choose(2r,r)}.

No stationarity of the role-dependent survival rates or independence of reported answers is needed for size. The prescribed guesses are functions of the transcript and fixed dead assignments, so domination must precede conditioning on the transcript. This bound charges the exterior even for a joint reader that uses every link in the run.

## BT2217E · PROVED · A noncommuting entangled example
Use the MP2216F rotation of the zero-difference Bell vector and let β=(1−q)/3 with q>1/4. Each σ_d has maximum eigenvalue q. The sum of the four states is I+(q−β)(P′−P), where P and P′ are the original and rotated rank-one projections. Their difference has eigenvalues ±.1 in their span by trace zero and squared overlap .99. Hence one may use

    τ = min{1, q/[1−.1(q−β)]},    μ = β/[1+.1(q−β)].

The rotated zero and unrotated first link states do not commute by MP2216F. At q=.55 the maximum overlap with a maximally entangled state exceeds the product-state ceiling .5, so each conditional link is entangled. The upper coefficient τ=55/96 is a certificate, not necessarily the least possible one.

## BT2217F · CONDITIONAL · Decision and resource transfer
Use the four-rail single-pointer design, four n-lane blocks and n controls. If v*≤10⁻⁹, the four visible charges and mask-independent minority randomization of LA2214E apply since the side state sees only shifted labels and padding hides skips. The mask argument is for the actual reader, not a reader told the private masks. For power use an honest reader ignoring the environment, independent survival at least .90 and conditional independent rail confusion at most .01. Keep the quota-failure threshold u<.002, 100000 signal pairs, the original sparse-jump parameters, and matched visible ceiling. Attempt 10n pointers per pair on 20n simultaneous rail modes. These numbers exclude physical preparation of the hypothetical loss environment. Trusted input writing and timing remain assumptions.

## BT2217G · NO-GO · Strong memory remains a failure
The q=.99 noncommuting chain is in this family. MP2216G already supplies a three-pair counterexample for n=66 with hidden assignments and no exterior labels supplied. Since the reader with extra information may ignore it, the same lower bound survives. Thus the positive examples do not reinstate a guarantee based only on finite memory range or individual calibration. This does not exclude a costlier design at q=.99.

## BT2217H · NUMERICAL · Finite points
[Exact calculation](checks/control.py), [results](experiments/control.txt). For q=.55 take n=140, h=111, t=5. The bound on bank error is below 858 per trillion. Power is at least .992176 versus visible upper .991808, at 140000000 pointer attempts. At q=.30 and .60 the reported designs use 49000000 and 209000000 attempts respectively. The search uses the LA2214G pruning criterion with n up to 400. The replay verifies split minima via endpoint counts at each total and rechecks the strong-memory negative control. These are sufficient points. No hardware optimum, priority or macroscopic reconstruction claim follows.
