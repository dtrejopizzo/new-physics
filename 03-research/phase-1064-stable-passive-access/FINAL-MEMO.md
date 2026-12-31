# CLOSED · An expected-depth modulus for passive loss

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/modulus.py), [receipt](experiments/modulus.txt). Reopen [1063](../phase-1063-passive-access-rigidity/FINAL-MEMO.md) route 2 with an approximate prefix test. Priority OPEN. The constants are deliberately loose.

## SPA1064A · PROVED · Statement

Use PAR1063A at the projected common-phase origin with N triples and 0<d<1. Let Δ be full Fisher information 3Nd/4 minus achieved information. Let s be a lower bound on the probability that terminal partner rank is below N. In particular s=1−E[rank]/N is valid. Let H bound the expected number of binary single-mode projections, including unreported ones. For any integer D≥0 with s>H/(D+1), put

    p = (s−H/(D+1))/2^D,     m=min(d,1−d),
    r=(1−d)/3,    A=(1/b+4(1+r))/r,
    0<b≤(3/8) q/(1+√(q/2))²,    q=d/(1−d),
    R(p)=200000 N²/p².

Then

    Δ ≥ m (p/(2A))⁴ R(p)^(−2D).

The bound is uniform in finite ancillary dimension, classical randomization and tree size. As in 1063 use finite trees, without a common maximum depth. Thus at fixed N,d and a fixed positive saving, approaching zero absolute deficit requires diverging mean projection count. This does not price elapsed time or give a bound uniform in unbounded expected depth.

## SPA1064B · PROVED · Prefix perturbation

First fix the independent classical seed and retain all elementary records. Write δ for this refined experiment's deficit. For each prefix effect F on the input and each state σ obtained by fixing one occupied-bank orbital a to either occupation while leaving the rest distributed as before,

    |Tr σ [F,L]| ≤ 2t,    t=√(δ/m).

Indeed σ≤ρ/m by independent equal occupation. Write F as a sum of descendant leaf effects E and subtract each real leaf score l from L inside its commutator. Cauchy–Schwarz bounds the sum of the one-sided terms by the square root of the sum of Tr σ (L−l)E(L−l), at most t by the deficit identity in 1054. This also works on the joint input with fixed ancillary state.

Fix a deficient-rank leaf of probability y>0 and depth at most D. Choose any unit hidden direction and use a,b_empty,u,j′ and the pulled-back projections of PAR1063A on this path (b_empty denotes the orbital, distinct from the scalar b above). Let S be the sum of absolute u overlaps of the preceding counted orbitals. Their ordered product C is a contraction. Replace each orbital v by w=v−⟨u,v⟩u in its count n(v) or vacancy I−n(v), without renormalization. Write C₀ for the resulting contraction. These replacements need not be measurements.

For a count of overlap magnitude α, the removed terms are a mixed term of norm ≤α and α² n(u), with signs reversed for vacancy. The mixed norm follows by diagonalizing the two-mode exchange with eigenvalues ±α‖w‖. Thus ‖C−C₀‖≤2S. For a product with overlap sum T the remainder after retaining the all-replaced term and every single mixed insertion has norm ≤3T². Telescope once, paying Σ α_i² for quadratic terms, then replace the untouched factors on the other side of each mixed insertion at cost at most 2 Σ_{i<j} α_i α_j. Both original and replaced factors are contractions.

Let V(F) be the vacuum-block expectation of [F,L] at local a,b_empty vacuum and W(F) its expectation at a filled minus vacuum, with b_empty vacant. Their norms as linear functionals are at most 2N and 4N since ‖L‖≤N. W vanishes on products having no local factors or exactly one mixed insertion among rest-only factors. For the latter, as in PAR1063A, the only potentially contributing term of L exchanges b_empty with s. After its vacuum contraction with the mixed term the two parity signs cancel and the result is independent of a occupation. This argument does not commute the rest factors through s.

At the next occupied child F=C* n(v) C and parent G=C*C, write G₀=C₀*C₀. Using the same block identity with C₀ gives

    | W(F) − α² V(G)/2 − i α² Tr ρ G₀/2 |
       ≤ 48N S² + 40N Sα.

Indeed for the n(w) part apply the 3T² remainder with T=2S and the vanishing just proved. For the mixed and quadratic parts replacing C on both sides costs at most 4S(α+α²) before applying W. Replacing V(G₀) by V(G) costs at most 4NSα² after the prefactor. The parent has probability at least y and |Tr ρ(G−G₀)|≤4S. Both children satisfy the prefix bound regardless of which outcome was followed. Hence

    y α²/2 ≤ 5t + 120N(S²+Sα).

Use 120NSα≤yα²/4+120²N²S²/y and (S+α)²≤2S²+2α². The resulting bound is

    (S+α)²+t ≤ R(y)(S²+t).

Iteration from S=0 gives S²≤R(y)^D t at the leaf. Keeping the linear mixed terms out of W prevents repeated square-root losses in this iteration.

## SPA1064C · PROVED · Hidden hole and averaging

At the leaf let E=C*C and E₀=C₀*C₀. Then ‖E−E₀‖≤4S. The leaf inequality in [1055](../phase-1055-collective-hole-bound/FINAL-MEMO.md) gives

    δ ≥ b Tr E ρ (I−n(c)),     c=(√2 s_mode+a)/√3.

Here s_mode is the local source orbital. E₀ ignores a and b_empty. Tracing over a removes the cross terms and leaves hole operator I−(2 n(s_mode)+d I)/3 ≥ rI, commuting with the remaining input state. Consequently δ/b ≥ r(y−4S)−4S and y≤A(δ+S). If δ≤1 both δ and S are bounded above by R(y)^(D/2)(δ/m)^(1/4). Rearrangement gives the asserted floor with y replacing p. For δ>1 it holds trivially.

For each seed there are at most 2^D leaves through depth D. The largest deficient-rank leaf probability is at least their total deficient mass through that depth divided by 2^D (use zero for an empty set). The floor is an increasing constant multiple of y^(4+4D). Average the per-seed bound by Jensen, using Markov's inequality for the unconditional depth tail H/(D+1). Discarding seed or record information cannot increase Fisher information, proving SPA1064A. The same averaging covers random finite tree sizes.

## Scale and limitation

At N=2, d=4/5 and mean rank ≤1.64, take s=0.18 and b=1/4. For H≤0.09(D+1) the receipt lists D, the conservative p and a power k giving Δ≥10^(−k). For example H≤1.53 gives k=598 at D=16. This certifies a strict mathematical separation from exact interacting saturation at bounded expected depth, but the floor is far too small for an experimental claim. It cannot be transferred to thermal Fisher information by the existing bounded-loss estimates. The next dependency is a depth-independent obstruction or a weak passive protocol approaching saturation with growing depth.
