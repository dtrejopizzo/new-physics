# Rare switching, lost time stamps and accessible support
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RE](../phase-2196-rail-errors/LAW.md), [SG](../phase-2195-staggered-gain/LAW.md), [thermal dynamics](../phase-2194-thermal-write/LAW.md). Internal derivations. Priority and independent proof review open.

## SC2197A · CONDITIONAL · Two read schedules
Retain RE's early and late pointer pulses separated by forty widths. The early pointers no longer interact after the first pulse. Compare holding them until the end with reading immediately into a stable classical register. Assume the early instrument acts only on those pointers and late operations on the complement, with no feedback or read-induced change of dot rates. Use independent vacuum erasure after each early pulse with survival s and an independent whole-early-bank survival R per site. No erasure creates a hit. Late reads are prompt. Site masks are independent and fresh. In D–G the bank erasure is flagged, all writes are active, and the stationary symmetric clock is studied separately from the finite heterogeneous test.

## SC2197B · PROVED · Moving the measurement
For each early outcome effect E and later complement effect F, the joint probability is the expectation of E⊗F in the state at the end of early writing, with F pulled back through the later channel. Indeed summing the early Kraus operators in the adjoint on identity gives E. This argument also holds for commuting even operations on disjoint CAR registers and survives entanglement. Therefore immediate detection and classical retention reproduce the ideal delayed record, including conditional signal statistics. Only local detection latency is exposed to pointer storage loss. If early readout changes the charge trajectory this interchange need not hold.

For equal exponential leakage κ on all three pointer rails, conditional survival leaves the one-electron state unchanged. The survival Kraus operator on that sector is exp(−κt/2)I and the remaining Kraus operators transfer each rail to vacuum with amplitude √(1−exp(−κt)). Hence s=exp(−κt). The finite delayed design uses t=41D/42 for total duration D, ignoring additional detector latency. Reading immediately removes that term. A shared outage with independent exponential hazard κ_c gives R=exp(−κ_c t). A loss already incurred during writing is outside this model.

## SC2197C · NUMERICAL · Finite storage tolerance
Use the entire RE design including the two 8 and 7 pointer groups per site, 100000 pairs, h=.00005 at the switching alternative, one percent wrong-rail cap, original gain, mask and capture budgets. Require s≥.99 and R≥.9998. Sufficient dimensionless conditions are κt≤.01 and κ_c t≤.0002 by exp(−x)≥1−x. With r=.99 and e=.95 replace early correct majority probability by R times the upper tail at five of Binomial(8,srer). For clarity the success parameter is s × r × e × r. In the skip alternative replace the blank tail by R times that for parameter s × e × r. The early outage factor occurs once per bank. False-vote upper bounds can only decrease when hits are erased. The same coupling holds because erasure is independent of true occupancy. Late factors and the count threshold 19200 are unchanged.

[Exact control](checks/control.py), [output](experiments/control.txt). The unrounded union bound yields simultaneous power ≥.951131 at the three alternatives and family size ≤.049973. The scaled unconditional risk ceiling 3.323271 remains below the restricted separable floor 3.326019. This is a sufficient box, not a sharp lifetime. It requires 3000000 prepared pointer electrons and 200000 signal electrons. Neither immediate nor delayed readout here prices signal storage.

## SC2197D · PROVED · Rare contamination on a general accessible algebra
Let ω,τ be fixed normal states of any von Neumann algebra M, P the support of ω and r=τ(1−P). Under the null take N independent ω copies. Under the alternative take N independent copies of

    σ_N=(1−ε)ω+ετ,    ε=C/N,    C≥0 fixed.

For size a in [0,1] the optimal power tends to

    1−(1−a) exp(−Cr).

The same holds with o(1/N) per-copy predual norm error by telescoping. No faithfulness, trace, finite dimension or eigenvalue gap is needed. The result is pointwise in the fixed states. For the lower bound detect any failure of P, randomizing with probability a otherwise. For the upper bound the essential step is to justify why coherences with the excluded support cannot increase limiting power.

Take a faithful normal representation with unit vectors ξ,η implementing ω,τ, for example the direct sum of their normal cyclic representations and a faithful normal representation. Identify M with its image. The projection onto the closure of M'ξ belongs to M by the bicommutant property, fixes ξ and is below every projection of M fixing ξ. Hence it equals P. Approximate Pη by bounded commutant images Bξ. With Q=1−P, normalize Bξ+Qη to obtain unit vectors η_j converging to η. For each fixed j write η_j=Aξ+ζ, where A lies in M', ζ lies in Q and ||ζ||²=r_j. Replacing τ by the vector state of η_j costs at most 2Nε||η−η_j|| in product predual norm.

On two copies of the representing Hilbert space the vector
    v=(√(1−ε) ξ, √ε (Aξ+ζ))
implements the approximated mixture for the diagonal representation. The unit vector
    w=(√(1−εr_j) ξ, √ε ζ)
implements a mixture of ω and its orthogonally supported alternative with weight εr_j. The skew-adjoint block operator K with first row (0,−A*) and second row (A,0) commutes with the diagonal action. Thus exp(√ε K)w still implements the latter state. Expanding the bounded exponential to first order gives ||v−exp(√ε K)w||≤c_j ε for small ε. Indeed the lower component gains √ε Aξ and the upper change is O_j(ε). The exponential remainder is bounded by ε||K||² exp(√ε||K||)/2. For N tensor copies the vector-state norm difference is at most 2√N c_j ε by aligning the one-copy overlap phase and using 1−x^N≤N(1−x) on [0,1]. This tends to zero for fixed j.

In the orthogonal mixture the all-null component has weight (1−εr_j)^N, so every size-a test has power ≤1−(1−a)(1−εr_j)^N. First send N to infinity, then j to infinity. The approximation cost vanishes and r_j tends to r, proving the upper bound. Constants need not be uniform over a sequence of changing algebras or states.

## SC2197E · PROVED · Which part survives restriction?
For an accessible von Neumann subalgebra N₀⊂M with the same unit, the support P₀ of the restricted null is the least projection in N₀ above P. This follows since ω(E)=1 for a projection exactly when E≥P. Applying D to the restricted pair gives exponent Cτ(1−P₀). The lost exponent is exactly Cτ(P₀−P), with equality of powers for 0≤a<1 and C>0 precisely when this vanishes. In particular a faithful restricted null gives asymptotic power a at this exposure, even for globally distinguishable alternatives. This is a decision law at one scaling. It does not equate preparation variance, relative entropy and joint estimation loss.

## SC2197F · PROVED · Exposure law for an erased early record
Take independent pairs with independent fair initial spectator bits x=(x₁,x₂), and accessible signal normal states ω_x conditional on those bits after the original collision. The signal is retained and does not interact again with the dots. Write P_x for its accessible support, x^i for flipping bit i and

    λ = (1/8) Σ_x Σ_{i=1,2} ω_x(1−P_{x^i}).

Each site flips with the same constant rate in either state, C/(2ND) for total duration D. Thus the pair has Poisson mean C/N. Given one flip the site is uniform and its time uniform on [0,D]. Let b be the late pulse fraction (1/42 in B). With common-bank retention R independent per site, the optimal limiting size-a power for the noisy count experiment of G plus unrestricted accessible signal testing is

    1−(1−a) exp(−C [1−(1−R)(1−b)(1−λ)]).

For an upper bound give an observer a fixed classical register of survival masks, initial bits on surviving early sites and bits at the start of both late pulses. Additionally reveal a flag for any flip from the start of the earliest retained pulse at that site through the end. The flag is impossible under the null. One can grant all details on flagged paths. On unflagged paths retained pulses see only the recorded constant bits. The actual record is obtainable by randomization from this extension since erased early pointers have no feedback. Use a fixed flag sector with a single dummy state there if desired, since granting automatic rejection there can only help. Two or more flips have probability O(N⁻²) per pair and may be replaced arbitrarily. The zero- and one-flip experiment is D up to that error.

A single flip is visible to the flag except when the early bank is erased and the flip precedes late writing, a fraction (1−R)(1−b). In that case the classical record agrees with a null string labelled x^i, and the conditional signal lies outside its support with probability ω_x(1−P_{x^i}). All such null strings have positive probability for every mask that occurs. The direct-sum support thus gives exactly the stated exponent by D. If all signal states have the same support, no additional first-order evidence remains from those hidden flips. Orthogonal flip partners instead recover the entire exposure.

## SC2197G · PROVED · Attainment with actual counts
For F take fixed known nonzero independent pointer survival on retained banks, known independent hit efficiency, ideal pulse area π/2 and a known symmetric substitution probability below 1/2 after rail randomization. There are no additional common skips or outages. Assume strictly increasing pulse area across each open pulse. Let each bank have k_N pointers with k_N/log N tending to infinity, and retain the early erasure flag. Only classical pointer counts are available. Conditional on the path the three-label frequencies have a known invertible linear response after dividing by positive survival and efficiency. The symmetric confusion matrix has eigenvalues one and 1−3e/2 twice for total substitution probability e. The inverse therefore has bounded norm.

Estimate all rail probabilities by this inverse. Hoeffding and a union bound give simultaneous component error ≤δ_N with probability tending to one, for δ_N=(log(N+1)/k_N)^(1/4) times a fixed sufficiently large constant. Reject any retained bank whose estimate is farther than 2δ_N in sup norm from both frozen logical vertices. Reject conflicting frozen labels at the same site. For a single flip strictly inside an observed pulse, DW2193B gives positive probabilities for both logical labels, so the distance to the vertices is strictly positive for almost every flip time. Dominated convergence over the one-flip time gives vanishing miss probability on these cases. Gap flips with both banks retained give opposite labels. Across all pairs the expected number of single flips is bounded and the probability of any multiple flip in a pair is O(1/N).

On remaining strings use the inferred late bits to test P_x on each signal, rejecting on any failure. This implements the support test of F with vanishing probability of discrepancy under both hypotheses. To keep finite size ≤a for 0<a<1, reserve a vanishing allowance for count error from the union bound and randomize on nonrejection to use the remaining size. For a=1 always reject. At a=0 this argument guarantees only asymptotic size zero, not exact zero false alarms with full-support confusion. The noisy formula in F at that endpoint is interpreted with asymptotic size. D itself holds at exact zero size. The growing record does not enter D directly, since its upper bound uses the fixed register in F.

## SC2197H · NUMERICAL · Scale and limits
[Replay](experiments/control.txt) encloses the limiting expression using alternating Taylor bounds after range reduction. For C=5, b=1/42, size .05 and identical signal supports, losing every early bank gives limiting power between .156622 and .156623 versus .993598 to .993599 with complete retention. Retaining half gives .926525 to .926526, as does losing all early banks but having λ=.5. These are separate from C's finite three-decision calculation. The asymptotic result assumes a fixed known signal family, allows its support projections and does not bound the cost of learning them. Unknown support and vanishing eigenvalues require an additional analysis.
