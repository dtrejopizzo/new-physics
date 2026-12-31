# CLOSED · A sharp early message rate
## Record check
[Coverage](bibliography/). DERIVED. Keep [FI1417](../phase-1417-fixed-interferometer/FINAL-MEMO.md) with a fixed known r in the same interval. Denote the success word by X (not the Pauli matrix here), and its entropy rate in bits by h. A flag reader sees the word before compression and chooses one of M prearranged passive planes of dimension ≤2n by a fixed-length message. The decoder gets the whole word. Independent shared randomness is allowed. No quantum data enter the message. The resource is log₂ M per train, not the number of flag inspections, latency or gate count. Rates are asymptotic infima for directional trace loss o(n).

**Theorem.** The threshold in bits per attempted slot is exactly

    R* = h − (2/3) H₂(3/4),

where H₂ denotes binary entropy. At r=−0.90 it lies between 0.456293 and 0.456300. This is a block coding result.

## ER1418A · PROVED · From a word-dependent interferometer to missed successes
Fix any word. The transfer estimate FI1417A holds for its selected projection Q with the sum restricted to successful sites. Indeed condition again on the opposite-color hidden triples. Flags factor given the hidden chain and conditional null states still factor across active sites and the fixed opposite sites. On an active success the normalized local state is the mixture of the unnormalized success blocks with the old conditional triple weights divided by the conditional success probability (≤1). Thus the same ε=10^(-7) support bound holds. The commutator proof needs no support bound at a receiving site. Input signs are known. Scores now refer to the full word-conditioned experiment. Flag probabilities are signal independent, so the parity and norm arguments in FI1417B persist.

One must recheck the marginal ab,bc obstruction after conditioning. Omit the active flag temporarily. Given all other flags, the weights of hidden triples 010 and 001 (occupation notation) differ by at least

    Δ = atom² [((1+0.89)/(1−0.89))²−1]/2,    atom=0.045⁴/8.

To see this, pair paths by changing 001 to 010. The internal transition ratio is (1+t)/(1−t), t=−r. The right boundary factor cancels it for next bit zero and repeats it for next bit one. No other flag likelihood changes. The probability of 001 is at least atom by conditioning on the remaining hidden chain. Given 001 the following triple 100 has probability at least atom/2 even with its own prescribed flag, since either flag has likelihood one half there. At the last slot the single internal ratio alone suffices. The left boundary cancels. Restoring local success uses the unnormalized output matrices divided by a probability at most one. Hence the marginal mismatch γD/4 of FI1417B is now at least γ√3 Δ/16 > 10^(-13).

Use tilt cut 10^(-28). For small tilt only the bc column is needed: apply the intertwining difference to unit b, with perturbation at most 2√(2 tilt). This also corrects the previous unsupported two-column norm estimate in 1417 without changing its constant. The large-tilt commutator argument gives at least 10^(-56)/2 squared mismatch and the small-tilt estimate gives more. With λ_i the largest discarded diagonal-block eigenvalue, conditional loss is therefore at least ε·10^(-56) Σ_{success} λ_i /64. The constant is deliberately weak.

Let y_i=1−tr Q_ii/3. These numbers lie in [0,1], sum to at most 2n/3 and 1−y_i≤λ_i. Draw a binary mask Y with conditional means y_i given the message, independently of the flags given that message and any shared coins. Sublinear loss implies E|X outside Y|=o(n). Thus E|Y|≤2n/3 and E|X inside Y|=n/2−o(n). The conditional entropy of missed bits is o(n) by subadditivity and binary entropy concavity. On selected coordinates the same concavity bounds conditional entropy by E|Y| H₂(E|X inside Y|/E|Y|), increasing in the available size for fixed mass. Hence H(X|Y)≤(2n/3)H₂(3/4)+o(n). Data processing including independent coins gives log₂ M ≥ I(X;Y), proving the converse.

## ER1418B · PROVED · Exact inverse thinning
Use the [FR1416](../phase-1416-flag-routing/FINAL-MEMO.md) endpoint matrices A₁,A₀ for success and failure (coefficients of z and 1). Define candidate mask matrices B₁=4A₁/3 and B₀=A₀−A₁/3. They sum to diag(1,−t³). Starting at row (1,0), take the first coordinate after multiplying any mask word. These are consistent stationary probabilities provided they are nonnegative. This step cannot be inferred from the formal inverse alone.

Ignoring a positive factor 4/3, a row with second-to-first ratio x updates to

    (h' b−a t³ x)/(a+h' c x)

using FR1416 b,c, with (a,h')=(1/2,1) or (1/4,−1). The [check](checks/local.py) verifies positive denominator and invariance of [−4/5,7/10] at every vertex of the enclosing box in t³,b,c,x. The cleared inequalities are separately affine, so the check covers the entire interval. Thus a stationary mask exists, with density 2/3. Independently retaining each mask one with probability 3/4 gives exactly the flag process: the emitted matrices are A₁ and A₀. Consequently for every block length k the resulting coupling has no misses and mutual information H(X^k)−k(2/3)H₂(3/4).

## ER1418C · PROVED · Turning the coupling into a hard mode cap
For fixed k, mix this conditional mask law with copying the flag block with probability δ>0. Expected mask density drops to 2/3−δ/6. By revealing the independent choice, mutual information increases by at most δk. This is a test channel used to design a codebook, not a requirement for shared random masks.

Partition into N disjoint k-blocks. Their empirical distribution converges in probability to the stationary block law: covariances of fixed block indicators at gap j blocks are bounded by t^(3k(j−1)+1) by endpoint conditioning, giving variance O(1/N). For each sufficiently close type, round its conditional mask frequencies within each input row to integer counts preserving support (floor then distribute remaining units to positive entries). The joint type has no misses, strict capacity slack and mutual information arbitrarily close to the test value by finite-alphabet continuity. A uniform random mask sequence of its output type covers any given input sequence of that type with probability at least 2^(−N I_type) divided by a polynomial in N. Indeed divide the product of row multinomials by the output multinomial; a type of length m and alphabet d has size between 2^(mH)/(m+1)^d and 2^(mH), since its own counts maximize multinomial probability at its empirical law and there are at most (m+1)^d types. With exponentially small positive rate slack, independent draws miss a fixed input with probability at most exp(−2^(N slack)/poly(N)). Union bound over at most 2^(Nk) inputs and polynomially many types gives a deterministic covering list at that rate. Concatenate type lists. Reserve an exception message for atypical words. Fewer than k leftover slots may be kept in full using the slack.

For each mask retain all triples at its ones and pad unused capacity. This is a fixed plane given the index, with no flag-controlled switches beyond that index. On covered words all successes are preserved, and on exceptions the loss is ≤2n per word by FR1416C. Thus the expected loss is o(n). Let k increase after the coding limit and δ tend to zero. The block entropy per letter tends to h by the chain rule and monotonicity of stationary conditional entropies. This proves achievability for every rate strictly above R*. The same construction simulates arbitrary full-record decisions up to vanishing total variation.

## Numerical scope
[Output](experiments/local.txt). The next flag probability given any past is in [3/8,5/8] by FR1416's c coefficient. This gives uniform bounds using H₂(3/8)≤h≤1. At t=0.9 condition on twelve preceding flags for an upper bound, and additionally on the spin immediately before those twelve triples for a lower bound by the Markov property. Spin inversion complements the flags so either boundary sign gives the same entropy. The check propagates exact endpoint rows, using H₂((1+u)/2)=1−Σ_{j≥1}u^(2j)/(2j(2j−1) ln 2) from integrating the log series. It bounds the tail geometrically and rounds costs down with explicit correction. Logarithms use the positive atanh expansion with geometric remainder.

No claim of a practical codebook, instantaneous feedback rate, measured bandwidth or independent priority. Next ask how a strictly causal flag link with limited delay changes the threshold. All gates OPEN.
