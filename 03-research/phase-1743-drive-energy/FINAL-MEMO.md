# CLOSED · Energy of a quadrature controller
## Record check
[Screen](bibliography/). Reopen [1742](../phase-1742-matched-rails/FINAL-MEMO.md) by quantizing the gain. Pulse reuse and squeezing are not claimed as original. Intermediate energy bounds and numerical budgets selected during analysis. Priority OPEN.

## DE1743A · PROVED · Fresh rotation law including wrapped errors
Use dimensionless oscillator coordinates Q (multiplication on its maximal domain in L² of the real line), P=−i∂ on H¹. Mean excitation n is the quadratic form (⟨Q²⟩+⟨P²⟩−1)/2 on the intersection of the two form domains for the squares. Use finite mean energy, also for mixed states by spectral decomposition. For a Pauli involution S with both signs present implement exp(−igQS), a bounded unitary by spectral calculus, to approximate exp(−iθS) with 0<θ≤π/2. Allow any real g and oscillator state independent of the input, then discard the drive. For a balanced superposition of the two signs, infidelity to the ideal output is
    l=E sin²(gQ−θ).
This follows by conditional overlap and is worst among pure inputs since the prefactor for sign weight p is 4p(1−p). For the infimum over mean excitation at most n,
    lim n² inf l = θ²/4    as n→∞.
No assumption of a single narrow phase peak is needed for the converse.

Put U=exp(2igQ), χ=⟨U⟩. Multiplication preserves H¹ and the weak product rule gives [P,U]=2gU there. Subtract both means in the commutator and use Cauchy on both terms (or on a purification with finite P norm). Thus
    |g| |χ| ≤ SD(P) √(1−|χ|²).
Since Re(exp(−2iθ)χ)=1−2l, for l<1/2 the right side is at most 2 SD(P)√l. Modulo π the distance to zero is bounded by π/2 times absolute sine by concavity. Triangle inequality on that circle followed by L² triangle inequality gives θ≤|g|√⟨Q²⟩+(π/2)√l. Consequently
    (θ−(π/2)√l)_+ (1−2l) ≤ (2n+1)√l
by twice the geometric mean bound. This implies the claimed liminf along any sequence with bounded n²l.

For E=2n+1 take a real positive Gaussian amplitude with position law of mean q₀=√(E/2−1/(2E)) and variance 1/(2E), n>0. Differentiation gives ⟨P²⟩=E/2. Set g=θ/q₀. Then l≤θ²/[4n(n+1)] by sin² u≤u², giving the matching limsup. At n=50000 and θ=1 the infimum lies between 9.9·10^(−11) and 10^(−10) by substituting into the monotone inequality. This is a control error, not the disk risk.

## DE1743B · CONDITIONAL · Reuse through a thermal meter block
Keep the matched-rail experiment of 1742, with its exogenous differential bath, deterministic gain caps, ideal preparation, independent flags and no leakage. Supply one fresh Gaussian from A per block. In a phase-locked interaction picture assume every elementary pulse couples to the same conserved Q/q₀, including spin pulses and signed density controls. A nominal angular drive a(t)S becomes a(t)(1+ε)S Q/q₀ with common |ε|≤16·10^(−6) within each five-pulse primitive of [1740 B](../phase-1740-meter-pulses/FINAL-MEMO.md). Distinct primitives may differ. No free quadrature rotation, mode loss or control feedback from measured spins is allowed within the block. The nominal finite slew applies to the scalar envelope. There is no bounded operator norm on the entire oscillator space. Phase locking, generation of the envelope and axis selection are external resources.

The joint propagator is the direct integral of the conditional circuits at each Q value (unitary fibers with measurable parameter dependence). This defines the evolution even for unbounded Q. All other operations act off the drive. Tracing it after deferred measurements integrates the full record law against the initial position distribution. The same random gain is used for every pulse. Replacing it by independent draws changes the experiment.

In one primitive let a=(1+ε)Q/q₀−1. The first two gain derivatives at zero vanish by the symmetric sequence proof of 1740 B. For all real a the norm of the third derivative is ≤8³ by the product rule, unitarity and total absolute area <8. Taylor with integral remainder gives 8³|a|³/6 globally. Conjugating rotations in a ZZ gate may be replaced by their ideals by telescoping before applying this to the bare sequence. With t=16·10^(−6), v=(1+t)²/[4n(n+1)], put
    m₂=t²+v,   m₄=t⁴+6t²v+3v².
These bound the second and fourth gain moments, so E|a|³≤√(m₂m₄). No gain independence is used.

Apply 1742 B conditional on Q before averaging. Its private frames require the physical differential bath to be independent of the commands, and the gain law to transform covariantly with them. For L=96913 primitives, h=.0005 differential action per pair and residual r=.000001, the conditional-on-history report distance after discarding the fresh drive is bounded by
    δ=L·8³√(m₂m₄)/6 + 12h² + r.
This keeps the persistent bath, while the reused oscillator is replaced between blocks. At n=50000, δ<.000004079. In the notation of 1742 C use U=U₀+(R+1)²δ/75, R=2.2. The same conditional martingale argument bounds projected risk by
    (√U+2Rδ)²+2^(−32)+2^(−64) < .000025722 < 1/38875.
The comparison remains restricted to adaptive single-release passive encoding. The margin is very small. At most 75 preparations cost 3750000 initial mean quanta in total. This is not work dissipated or total apparatus energy.

## DE1743C · CONDITIONAL · Intermediate oscillator energy
The controller can acquire momentum from the drive. Here is a uniform bound on its unconditional mean excitation during a block, not on a selected measurement branch. Assume all residual terms act off the oscillator, are independent of its quadrature, and satisfy the action budgets of B. Condition on fixed external schedules, flags, classical faults and frames. Purify the incoming environment and defer recordings. Write F(q) for the circuit isometry through any chosen time at drive coordinate q. The momentum norm on the output is ≤√(E/2)+D where D bounds the L² norm of ∂_q F applied to the input, weighted by the initial Gaussian probability. This is the weak product rule on the drive wavefunction. The derivatives below are uniformly bounded for fixed finite circuits, justifying the domain statement. Position energy is unchanged.

First ignore the differential and residual terms, factoring out bath-only evolution. Group each completed logical gate as either one primitive or a ZZ with its six conjugators. Let W be its total absolute nominal area bound, 8 or 56 respectively. With separate relative gain variables per primitive the gate differs from ideal by O(Σ |a_i|³) by B, so all first and second partial derivatives vanish at the origin by smoothness. Index elementary pulses by j, absolute areas w_j, and write a_j for the gain of the containing primitive. Taylor-expand the derivative in the q direction along the segment from zero errors to actual errors. The product rule bounds the remainder pointwise by
    (1+t) W (Σ w_j |a_j|)²/(2q₀).
Indeed one differentiated insertion has total norm ≤(1+t)W/q₀, the other two each cost Σ w_j |a_j|, including repeated insertions on one exponential. The L² bound is therefore (1+t)W³√m₄/(2q₀) by L⁴ triangle. For one unfinished gate use (1+t)56/q₀ directly.

For a gate with additional action d, differentiating its propagator inserts the q derivative of the drive at each time between its two propagator segments. Comparing with the clean derivative by Duhamel on both segments costs at most 2d(1+t)56/q₀. This local comparison only concerns the differentiated gate; all other gates multiplying its derivative are norm contractions. Summing these costs uses Σ d≤12h+r including switch intervals. No derivative of a bath command depending on q is allowed. With J=132+12·1100 ZZ gates and L−7J local ones, this gives
    D ≤ (1+t)[56+112(12h+r)+(J·56³+(L−7J)·8³)√m₄/2]/q₀ < .27.
Thus the increase in mean excitation is ≤√(E/2)D+D²/2<61 quanta even during the sequence. The estimate permits entanglement and does not certify reuse in the next block.

## DE1743D · NO-GO · A fresh error law is not additive
Two opposite pulses along the same axis with a common Q cancel identically for every controller state and every coupling. With independent copies of the Gaussian A and nonzero g the balanced-state loss for the same identity target is E sin²(g(Q₁−Q₂))>0 since the difference has a density. Therefore summing fresh-pulse energy requirements as a universal lower bound for shared control fails. The identity example tests additivity only. B addresses a nontrivial simultaneous record.

## DE1743E · NUMERICAL · Decision
[Exact replay](experiments/local.txt) checks the one-radian brackets, Gaussian moments, disk risk and intermediate energy bounds. OPEN — determine the stability of the conserved-quadrature requirement under free rotation, line attenuation and phase-reference costs. This model does not demonstrate that the quantum drive or the matched-rail platform is experimentally available. Priority and all four gates remain open.
