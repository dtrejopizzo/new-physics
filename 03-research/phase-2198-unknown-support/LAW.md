# The price of an unknown support in rare quantum detection
## Record check
[Design](DESIGN.md), [priority and GS source comparison](bibliography/), [SC2197D–G](../phase-2197-storage-clock/LAW.md). Rank tests and orthogonal Poisson limits have prior literature. The arguments below are internal derivations. Priority unresolved.

## US2198A · CONDITIONAL · Honest calibration
On a separable Hilbert space of dimension at least two take an unknown density operator ρ. There are m independent trusted reference copies of ρ and N independent test copies, all uncorrelated. The null test state is ρ, the alternative σ=(1−C/N)ρ+(C/N)τ with fixed C>0 and fixed density τ. Assume joint tensor measurements, including permutations, are accessible. Put P=supp ρ, r=tr τ(I−P), and fix size 0<a<1. Call a test honest if its size is at most a for every null at each N. The target for every fixed finite-rank ρ and every τ is

    1−(1−a)exp(−Cr).

By SC2197D this is an upper bound even with references since known ancillary states can be supplied by the oracle. The theorem below concerns unknown rank with uniform size, pointwise limiting power and a full type-I signal register. It makes no assumption of a common positive eigenvalue floor.

## US2198B · PROVED · A basis-independent exclusion bound
On n registers let K(n,k) project onto the common kernel of all antisymmetrizers on k+1 distinct registers, taking K=I when n≤k. Each antisymmetrizer is the signed permutation average, an orthogonal projection by the permutation group law. K accepts every tensor supported on one k-dimensional subspace. It is permutation invariant and K(n,k)≤K(m,k)⊗I for m≤n.

Consider a distinguished eigenvector j of ρ and b disjoint groups of k fresh copies. Let A_i antisymmetrize j's register with group i. Tracing a group against ρ copies leaves a diagonal operator with entry

    d_j = e_k(spectrum excluding j)/(k+1),

where e_k is the elementary symmetric sum. Indeed only distinct eigenvector tuples contribute, each with diagonal coefficient 1/(k+1)!, and there are k! orderings. Off-diagonals vanish by phase invariance. Thus in this product input E A_i=d_j and E A_i A_l=d_j² for distinct groups by tracing them separately. With Z=Σ A_i, KZ=0, so Cauchy–Schwarz gives E(I−K)≥(E Z)²/E Z². Hence for d_j>0

    E K ≤ (1−d_j)/(1+(b−1)d_j) ≤ 1/(b d_j).

Unused registers may be discarded for this upper bound. For eigenvalues sorted in descending order and j>k, d_j≥e_k/(k+1)². Indeed the fraction of the symmetric sum containing j is nonincreasing in j by pairing subsets, and these fractions sum to k. For rank exactly k and a vector outside the support, d_j=det(ρ on P)/(k+1). The bound holds for any outside vector by choosing the kernel basis accordingly. All sums converge by positivity and trace one.

## US2198C · PROVED · Known rank costs no reference copies
For rank k known, split the N test copies into blocks of length L tending to infinity with L/N tending to zero. Discard an incomplete block. Reject on any failure of K(L,k), otherwise randomize with probability a. Size is exact. A block containing exactly one τ occurs with probability L(C/N)(1−C/N)^(L−1). The acceptance projection is identity on the all-support subspace, so cross terms between it and its orthogonal complement vanish. By B the conditional rejection probability is at least r times one minus the miss bound for floor((L−1)/k) groups. Independence now gives the target lower limit, matching A. Even arbitrarily slowly growing block length suffices pointwise. No trusted copies or support eigenvectors are needed.

## US2198D · PROVED · Necessary reference ratio without rank information
Suppose along a subsequence m/N tends to γ finite. Take ρ and τ orthogonal pure states. Oracle attainment forces rejection tending to a on the all-ρ string and to one on average conditional on each fixed positive number j of τ positions among the test copies, references all ρ. Indeed each such count has positive limiting Poisson mass and neither part can exceed its upper bound. The conditional distribution of positions is uniform.

Now impose honesty at the drifting null (1−d/N)ρ+(d/N)τ for arbitrary fixed d>0. Retain only events with no τ among the references. By the preceding count argument, summing first over any finite set of counts and then increasing it, the limiting lower size is

    exp(−γd)[1−(1−a)exp(−d)].

At d=0 this equals a, with derivative 1−a−γa. Hence liminf m/N must be at least (1−a)/a. This obstruction already holds for commuting states. With m=o(N) even the alternative itself can serve as the drifting null, changing the reference law by variation at most mC/N. No uniform gain above size is then possible. If the null class excludes such drifting states this lower bound need not apply.

## US2198E · PROVED · Uniform rank selection and size control
Assume liminf m/N≥(1−a)/a. Discard any references beyond ceil(N(1−a)/a), so the retained ratio converges to the threshold. Reserve t=floor(√N) trusted copies for an independent pilot and call the remaining count M. For small N with insufficient counts simply randomize at a. For large N put J=floor(log N), δ=N^(−1/10). For each k from 1 to J use floor(t/(Jk)) disjoint groups of k pilot copies to estimate e_k by their mean antisymmetrizer outcomes. Its expectation is e_k by the same permutation calculation as in B. Choose the largest k with estimate ≥2δ. The probability of any error exceeding δ is at most

    η=2J exp(−2 floor(t/J²) δ²)

by Hoeffding. On the good event e_k≥δ, and for fixed finite rank the chosen k equals that rank eventually on this event. Use pure randomization at a if no k qualifies.

Condition on the pilot. Let q be the mass outside the leading k eigenvectors, padding with zeros as needed (if k exceeds dimension the estimate is zero). Put s=floor(√M). For the reference-only kernel K_M=K(M,k), inspect the first M−s eigenvector labels in the spectral mixture. If there is a tail label, use its first occurrence as the distinguished register with the final s untouched copies in B. The measurement need not know its location, since the kernel lies inside every such constraint. Thus

    E₀ K_M ≤ (1−q)^(M−s) + (J+1)²/[δ floor(s/J)].

For the joint kernel K_T=K(M+N,k), E₀ K_T≥(1−q)^(M+N). Suppress the tensor identity on the test copies. Use the rejection effect K_M−(1−a)K_T, positive and bounded by I by nesting. Its size is at most a plus

    b_N=η+(J+1)²/[δ floor(s/J)] + max_{0≤x≤1} [x^((M−s)/(M+N))−(1−a)x−a].

The maximum tends to zero since the exponent tends to 1−a and the limiting concave function has maximum zero at one. Both other terms vanish. Scale the whole effect by a/(a+b_N) to ensure exact finite honesty. This is a conservative construction. A finite implementation may round b_N upward.

## US2198F · PROVED · Sufficiency and threshold
For a fixed rank-k null the pilot chooses k with probability tending to one. On that branch K_M accepts the reference string surely. Conditional on j≥1 contaminations in the test block, divide the M references into j disjoint groups and pair each contaminated position with one group. The joint kernel is bounded by the product of these disjoint group kernels because it satisfies every group constraint. Each accepts τ with probability at most 1−r+o(1) by B and the vanishing cross terms of C. Thus for each fixed j the acceptance probability of K_T is at most (1−r+o(1))^j. The j=0 case is one. Truncating counts and then taking the Poisson limit gives limsup E K_T≤exp(−Cr). The pilot and size scaling cost o(1), proving attainment.

Consequently the necessary and sufficient condition for honest oracle attainment for every fixed finite-rank state is

    liminf m/N ≥ (1−a)/a.

This is an asymptotic resource threshold. In particular at a=.05 the ratio is 19. The threshold is discontinuous in prior rank information: C has exact level for the class of rank at most k and targets the rank-k stratum, whereas E–F protect all ranks simultaneously. Neither theorem promises a uniform convergence rate as eigenvalues vanish.

## US2198G · PROVED · Transfer to the switching signal
In SC2197F–G with finite-dimensional accessible post-collision registers the fixed null register consists of the masks, late labels, retained early labels, a flag sector and the signal. Use a canonical dummy letter on detected visible flips. The zero-flip and one-flip register states have exactly the support leakage of SC2197F. The probability of a multiple flip within any pair is O(1/N) after summing over pairs. The count procedure of SC2197G recovers the canonical register except with probability o(1), without measuring the signal. The same decoding works on O(N) trusted zero-flip copies. Thus C with known total register rank, or E–F with unknown rank and trusted copies, attains the same limiting power through a common quantum measurement. At finite N reserve an extra null allowance for the known union bound on decoding error by scaling the test. Classical labels need no coherent rewrites: dephase the effect between label strings without changing probabilities. The conditional quantum effects may require collective signal storage.

This applies to the finite orbital planes embedded in the positive-band continuum of the prior model. It does not establish necessity of 19 references per test in that structured family. D is a converse for unrestricted rank uncertainty. It also does not supply permutation operators inside an arbitrary type III subalgebra or any hardware timing guarantee.

## US2198H · NUMERICAL · Accounting and limits
[Exact control](checks/control.py), [output](experiments/control.txt). Permutation checks evaluate first and cross moments through rank three. A rational grid exercises the ideal size envelope, including failure just below ratio 19. For rank four with each occupied eigenvalue ≥.2, the displayed finite reference examples use only the determinant lower bound .2⁴. They exclude pilot overhead and are not full finite power guarantees.

At 100000 test pairs the threshold ratio would correspond to 1900000 additional trusted pairs. With a fixed total of 100000 pairs the nominal split is 5000 test and 95000 reference pairs. This changes physical exposure and provides no transfer of the earlier finite triple-power certificate. A gap or a structured signal model may reduce the price. No claim of priority.
