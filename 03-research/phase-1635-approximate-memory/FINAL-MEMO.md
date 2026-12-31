# CLOSED · Accuracy versus auxiliary charge memory
## Record check
[Screen](bibliography/). Reopen [1634 C–D](../phase-1634-compensation-memory/FINAL-MEMO.md) by allowing approximation. Sharp-edge constants selected after analysis. No novelty assertion.

## AM1635A · PROVED · A finite causal generator
Keep the four-rail rows and known covariance of 1634 A. Use C for the full direct sum of four line covariances and b for the certified uniform bound there. The target is the complete retained channel produced by the independent dot state of covariance A=x(bI−C)/d. Measure error by the supremum of output trace distance over all input states including references. The upper bound also holds for any adaptive recording protocol interacting with the same environment by contraction. The lower bound below uses a vacuum signal test and unrestricted collective access to retained modes. It need not apply to the restricted ensemble detector.

Count only coherent auxiliary memory crossing time cuts in a charge-conserving sequential generator. The delivered dot, classical seed and computation, upstream source, receiver storage and pulse controls are separate. Fresh preparations must be charge invariant and independent conditional on the classical history. Neither analyzer sees the hidden preparation labels or remnants.

In a natural orbital basis sample independent Bernoulli occupations with means the eigenvalues of A. If their number J exceeds k, substitute vacuum. Otherwise generate the selected determinant exactly. The trace distance to the target dot state is Pr(J>k), since mass on orthogonal number sectors moves to vacuum. With μ=4Nxb/d, counting subsets of size k+1 gives
    error ≤ Pr(J>k) ≤ E binomial(J,k+1) ≤ μ^(k+1)/(k+1)!.
The last inequality expands the power of the sum of eigenvalues and drops repeated indices. Thus the same error controls total variation of the entire record. For any fixed rule with loss in [0,64] its risk changes by at most 64 times this error.

To realize J≤k selected orthonormal columns V in time order, start J memory orbitals occupied. Maintain their residual transfer matrix R into memory, initially identity. For the next output row v of V, v* v≤R*R by the remaining column Gram identity. There exists a row w of norm ≤1 with wR=v: define the contraction Rz↦vz on the range and extend by zero. Append a fresh empty orbital and use (w,√(1−||w||²)) as the emitted row of a unitary; the other J rows stay in memory. Their new Gram is R*R−v*v. At the last emission this vanishes, leaving the selected occupied columns entirely in the output. Later gates never touch emitted modes, so their use by the channel can be interleaved. This uses at most k memory orbitals plus one fresh output at a time. The preparation can require coherent storage for the entire schedule even for k=1.

## AM1635B · PROVED · An inverse witness and sharp powers
For a cut take r=k+1 singular pairs of its early-to-late C block with positive singular values σ_j. In corresponding orthogonal modes the cross moments are σ_j δ_ij. Write T_j for early creation times late annihilation on the returned modes, U_j for the analogous dot operator. Different pairs are disjoint, so the even products commute. On vacuum signal, for every subset S,
    E Π_{j in S} T_j = Σ_{A⊆S} d^|A| E[Π_{j in A} U_j] Π_{j in S∖A} x σ_j.
Indeed normal ordering has no contractions between disjoint early and late modes. In the independent gauge-invariant Gaussian bath, any term surviving Wick expansion must select matching early and late subsets by the diagonal cross block. Whole even pairs can then be grouped without signs, and vacuum terms vanish. The dot state need not be Gaussian.

By subset inversion the expectation of Π_j(T_j−xσ_j I) is d^r E Π_j U_j. The latter vanishes under the memory cap by the charge-transfer argument of 1634 C, including arbitrary classical branching. The product-noise target on vacuum signal instead gives (−x)^r Π_j σ_j because its cross moments vanish in all these directions. Bounding operator norm by Π_j(1+xσ_j) yields
    error ≥ (1/2) Π_j [xσ_j/(1+xσ_j)].
This witnesses a channel discrepancy without inversion of the whole many-body channel.

For fixed N, line covariance, capture power t and fixed k below the cut rank, let δ tend to zero in 1612 with x=tδ/(1−δ), d=η−t/(1−δ), t<η. Then d stays bounded below. The optimal k-memory error is Θ(x^(k+1)). The constants depend on the finite cut spectrum. By 1634 B this applies for k<4(floor(N/2)−5) on the repeated pulse. No uniform-in-N rate or bounded-control limit as δ→0 is claimed.

## AM1635C · PROVED · A finite nonzero obstruction
For D=4 and sharp sea use one nearest-window pair per rail. The four largest singular values are each at least the modulus of that entry by direct sum. Explicitly the entry, up to phase or conjugation, is
    c²/(2π) ∫₀^∞ exp(−3λ)(1−exp(−λ))²/P(λ+iΩ)² dλ
with c²=(256/70)(9/4)(2π)^8 and P,Ω from 1634 B. On [0,100] the reciprocal square has negative real part of magnitude ≥half its modulus: its phase deviates from −5π by at most 10·100/1500 and cos u≥1−u²/2. Each factor has modulus ≥1500 everywhere and ≤1700 on [1/2,1]. Restrict the negative contribution to that interval using exp(−3)>1/27 and 1−exp(−1/2)>1/3. Subtract the absolute tail from 100 onward using exp(−300)<2^−300. The positive difference times the lower bound on c²/(2π) exceeds 8.816·10^−30 by [exact arithmetic](checks/local.py). The witness is very conservative.

## AM1635D · NUMERICAL · 100000 slots
Use the 1634 waveform at t=.95, δ=1/1250, η=.999. Upper bounds cover the specified thermal range. Lower bounds use the sharp case above. Values are outward rounded from [output](experiments/local.txt).

| Auxiliary orbitals | Channel lower | Channel upper | Bounded risk change upper |
|---:|---:|---:|---:|
| 0 | 3.352·10^−33 | 2.241·10^−11 | 1.435·10^−9 |
| 1 | 2.248·10^−65 | 2.511·10^−22 | 1.607·10^−20 |
| 2 | 1.507·10^−97 | 1.876·10^−33 | 1.201·10^−31 |
| 3 | 1.011·10^−129 | 1.051·10^−44 | 6.723·10^−43 |

At tolerance 10^−10 in total variation no auxiliary storage is needed. This illustrative tolerance is not a measured laboratory resolution. One orbital suffices for 10^−20, but necessity at that tolerance is not established. These bounds do not transfer the strict, unquantified unbiased gap of 1631, since even a small perturbation may introduce bias.

## AM1635E · CONDITIONAL · Physical scope
Assume exact classical sampling and ideal memory. Each emitted row can be completed by rotating its memory direction onto one axis with at most J−1 two-mode rotations, then coupling to the fresh port and correcting phases. A two-mode unitary over duration Δ can use the 1634 D generator with peak 2π/Δ and slew 2π²/Δ² in angular units. The ports must be scheduled before capture and isolated once delivered. Classical computation may require the full 400000-dimensional covariance description, although the four rails repeat the same block. No full eigensystem, long-lived dot or error-tolerant implementation was tested. A direct comparison on the raw channel remains the decisive question for an experimentally meaningful gain. All gates OPEN.
