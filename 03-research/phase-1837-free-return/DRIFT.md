# Uniform recovery with unrestricted reference drift
## Record check
[Design](DESIGN.md), [search](bibliography/), [1835B,C](../phase-1835-recovery-rigidity/RIGIDITY.md), [1836A–D](../phase-1836-rms-gap/GAP.md). The test below changes the lazy weight and uses an inverse only in the proof.

## FR1837A · PROVED · A hierarchy of error criteria
Fix precisely the reference, finite tuple of centralizer symmetries, generated algebra A, τ and stored symmetric Fisher loss of 1835B. For each normal unital CP storage adjoint L from B to M define

    b_L = sup over contractions a in A of inf over contractions y in B of ||a−L(y)||_s.

This is pointwise approximation of operators. A general contraction need not be a physical measurement. Define b(t) by taking the supremum for loss ≤t. Write f(t) for the analogous 1835B modulus with one normal unital CP return per channel but no stationarity requirement. Then

    g(2t)²/8 ≤ b(t) ≤ f(t) ≤ e(t) ≤ 2g(2t).

Indeed the middle comparisons are set inclusions by contractivity. The lower test of 1835B bounds the error at each unitary u by testing against u, using only ||y||₂≤1 in the tracial storage A. The hard unitary can therefore be selected before y. The upper bound uses the same stationary return as before. Thus even the pointwise criterion has the same qualitative threshold, self-inclusion rigidity. This holds with fixed scoring reference, regardless of decoder drift.

## FR1837B · PROVED · A corner test without trace cancellation
Assume b(t)≤C√t, extending a local constant globally since b≤1. Take ζ, h, p and completed vector ξ exactly as in 1836B, with h≤1/2, (1−p)ζ(1−p)=0 and E(ξ)≤2E(ζ). Write Φ for the bitracial coefficient map of ξ from 1835B. Use storage with B=A and adjoint given by inclusion after

    P=(6I+Φ+Φ†)/8.

As a tracial L² operator it is self-adjoint between I/2 and I. It is normal, unital, CP and trace preserving. Expanding both marginal norms gives, for every a in A,

    ⟨a,(I−P)a⟩₂=||aξ−ξa||²/8.

Indeed the mixed term is Re τ(a*Φ(a)). The stored scores are P(H_j), hence the total loss t_P is at most E(ξ)/4 ≤ E(ζ)/2 by I−P²≤2(I−P).

For any unitary v of pA extended by zero, ||v||₂=√τ(p). Every contraction y in A satisfies Re τ(v*y)≤τ(p) by compression to p. The inverse of P exists on L² with norm at most two. No CP inverse is asserted. Spectral calculus gives

    ||vζ−ζv||²/8
      ≤ ⟨v,(I−P)v⟩₂
      ≤ ⟨v,(P⁻¹−I)v⟩₂
      ≤ Re ⟨v,P⁻¹(v−Py)⟩₂
      ≤ 2√τ(p) ||v−Py||₂.

Use the infimum over y. For u=1−p+v, on the p,p block the two commutators agree, on either mixed block the u commutator has norm at most twice the corresponding v commutator norm by unitarity on p, and the remaining block vanishes. The restricted group projection argument of 1836B now gives

    d(ζ)² ≤ 64 √τ(p) b(t_P) ≤ 64 C √(τ(p) E(ζ)).

This argument never estimates the decoder's reference density.

## FR1837C · PROVED · Rate threshold
The pinching proof of 1836A uses only that every possible decoded observable after storage is block diagonal. Thus its inner gap follows from b(t)≤C√t. Repeat 1836C's positive square-root density truncation, which depends only on this inner gap. For clarity, a hypothetical unit sequence orthogonal to central vectors with vanishing energy gives truncated vectors η at distance tending to one and with E(η) tending to zero. Their orthogonal dyadic pieces η_k have densities ≤4·4^k by 1836C, allowing the original divisor √(8·4^k). Using this latter divisor and B gives

    d(η)² ≤ 128 C √8 ||z||₂ √E(η),

which tends to zero as ||z||₂≤1. Contradiction. Hence b(t)=O(√t) forces the unrestricted generator gap. Conversely a gap gives the stationary bound of 1834E. By A this proves equivalence for b, f and e. The bitracial and dilation equivalents in 1836D still refer to their original definitions.

## FR1837D · PROVED · Post-design consequence for binary measurements
 Define a pointwise variant by restricting a and y to effects. This variant is bounded above by e via the stationary return. If it has a square-root upper bound, approximate (1+Re a)/2 and (1+Im a)/2 separately. Recombination of two centered effects may exceed norm one, so this alone cannot establish the bound on b. Instead restrict the proof to symmetries as detailed below.

In fact it suffices to test all target projections q with arbitrary stored effects y_q, separately chosen. Denote the corresponding modulus by j(t). If j(t)≤C√t, in the pinching argument every projection has off-diagonal norm ≤C√E(p). A self-adjoint contraction is a difference of two integrals of spectral projections over [0,1] by positive and negative parts. Thus a unitary has off-diagonal norm ≤4C√E(p) by splitting real and imaginary parts. This restores the inner estimate. In B replace v by any projection q≤p. The inverse estimate still holds since Re τ(q y_q)≤τ(q), giving

    ||qζ−ζq||² ≤ 16 √τ(p) j(t_P).

Writing v in pA as the same four signed spectral integrals bounds its commutator norm by four times the uniform projection bound in norm. The spectral integrals can be taken as operator-norm limits of step sums. The factor sixteen in squared norm does not affect C's contradiction. Thus even j has exactly the same square-root threshold. The same proof with p=1 and arbitrary bitracial ξ (no completion needed) bounds g(2t)² by 256 j(t), since t_P≤E(ξ)/4 and all unitaries are covered. Hence the qualitative threshold agrees too. These binary tests range over the entire projection lattice and concern effect approximation, not a two-state discrimination promise. They do not require compatibility of different stored effects.

## FR1837E · NO-GO · Equal thresholds do not imply equal optimal errors
Take A=M the two-point algebra with uniform reference and sign generator. Input one produces either stored symbol with equal probability. Input two always produces symbol two. The stored reference is (1/4,3/4), the score is (1,−1/3) and loss is 2/3. Every unital positive return is a stochastic decoder with probabilities x,y in [0,1] of reporting input one given the respective symbols. On the contraction ball the squared worst RMS equals

    2[(1−(x+y)/2)²+y²],

since the maximum difference of the two target values is two. Without stationarity choose x=1 by monotonicity and y=1/5 by differentiation, giving 2/5. Stationarity imposes x+3y=2 so the two error probabilities coincide at y and y≥1/3. The optimum is 4/9 at x=1. This is a strict channel-specific advantage for drift. It does not separate the worst-channel moduli.
