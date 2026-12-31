# Inter-copy transfers at unrestricted first-mode imbalance

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BY](FRAME.md) with intersite constraints and [AC](TRACE-REPAIR.md) with arbitrary imbalance but a preserved flag. Use only the partial trace table of [IMBALANCE](IMBALANCE.md), not its retracted directional bound. The common test coefficients and scalar tangent were chosen after inspection. An initial scalar test used inconsistent scaling of donor costs and was discarded. The proof below uses the same scaled reference throughout. The final [regression](checks/partner_odds.py) checks the [arithmetic](experiments/partner_odds.txt), while the continuum comparison is analytic.

## AP1827BZ · PROVED · Reciprocal transfer estimate
Keep the disk origin, η=4/5 and independent equal-aperture inputs. On each active copy discard one unit orbital with branch weights (1±x)/2, independently for each site. Retain the orthogonal flag in the plane of its two branch components, completing an absent component arbitrarily. The remaining two branch orbitals are partners. After tracing the discarded orbital the flag is classical. Its conditional multiplier λ equals 2/3 with probability 3/5 and −1 with probability 2/5. Given the flag the probabilities of empty and the two partner singles are

    1/5,    (2/5)(1+λx),    (2/5)(1−λx).

There is no double. The conditional tangent is (2/5)λ√(1−x²) H on singles for the phased swap H. The SLD on singles is λ√(1−x²) H. These statements follow by dividing the partial trace table by the flag probabilities. Write g=4/15. The full triple information is 2g(1−x²) in either direction.

Use the balanced partner commutator tests of [Z](CONCENTRATION.md) multiplied at their donor by √(1−x²), with balanced donor weights and actual spectator densities. Consider one pair of sites and the two reverse transfers between specified singles and an empty partner pair. Write x,y for the two imbalances signed according to the participating singles. Let U,V be the ordered transfer coefficients after contracting the donor matrices, before imbalance scaling. In units g the total squared dual cost including unsupported creations is at most

    C(x,y)|U|² + C(y,x)|V|²,
    C(x,y)=13/10 + (17/60)|x| − (9/100)x² + (3/50)y².

### Proof
First assume absolute imbalances below one. Let λ,μ be independent flag multipliers, a=λx, b=μy, D=(a+b)/2, L=λ√(1−x²)U and M=μ√(1−y²)V, absorbing any reverse sign and conjugation into V. The supported contribution is

    (3/20) E |(3+2b)L+(3+2a)M|²/(1+D).

Indeed the donor single contributes 2/5 at balance and the two recipient probabilities add to (3+2b)/5 by the signed commutator. The Hermitian denominator is the sum of the two actual endpoint word probabilities, (4/25)(1+D). The flag probabilities factor out. Different transferred singles label different matrix entries. Unsupported creation on the other recipient single has no reverse. Its cost for U is (2/5)R(x)|U|², since the recipient probability averages to 2/5 and

    R(x)=(1−x²) E[λ²/(1+λx)]/(2/3)=(1+x)/(1+2x/3).

For the supported term write S=L+M, T=2bL+2aM. Expand exactly as

    |3S+T|²/(1+D) = 9(1−D)|S|² + 6 Re(S* T) + |T−3DS|²/(1+D).

All cross terms in the first two summands vanish in expectation by independent zero means. The diagonal T terms vanish too. Since Eλ³=−2/9, the coefficient for U including 3/20 is (1−x²)(9/10+3x/20). For the remainder use weighted Cauchy

    |A+B|²/(1+D) ≤ 2|A|²/(1+a) + 2|B|²/(1+b)

with A=(b/2−3a/2)L and B=(a/2−3b/2)M. The additional coefficient for U is at most

    (3/10)(2/3)R(x)[y²/6 + 9x²/4] ≤ (3/50)y² + (81/100)x²,

using R≤6/5. Combining with the supported diagonal term and R(x)≤1+|x|/3 proves C. This calculation keeps the reverse interference until after conditioning.

## AP1827CA · PROVED · Arbitrary partner pooling
Under BZ allow an arbitrary fixed rank-r additional missed projection P on the 2n partner modes of n active copies. Allow other copies wholly omitted and arbitrary collective decoding. Then the arithmetic mean I of the directional quantum informations satisfies

    I/η² ≤ (5/18)(3n−r).

Equality requires and suffices that r=0 and all active first omissions are balanced. This covers BY with arbitrary first weights and arbitrary partner geometry, including copies with no component in one branch, provided the flags are kept.

### Local and external accounting
On each site let p,q be the eigenvalues of its partner compression, t=p+q, m=(p²+q²)/t, z=(p−q)²/t for t>0. Use Z's balanced tests with diagonal multiplier 1/2 and off-diagonal multiplier 1 in this eigenbasis. Thus the modified traceless Hermitian swap H' has norm ≤1. At balance the saving in units g averaged over the two axes is at least tL(m), where

    L(m)=11/16+3m/16.

Indeed the two component savings per t are 1−A/4 and 2−B with A=1.3−0.3m+2z and B=1.3−0.3m−z/2. The second is larger and the mean diagonal weight is at most half. Their arithmetic mean is L. In this accounting the external cost is exactly the assigned 1.3 times squared ordered coefficients.

Freeze the tests as in BZ. The pairing with the score scales by 1−x², since the local SLD and donor functional each scale by the square root and external transfers change site charges. Local representatives remain centered because commutators kill identity. The local vacuum cost scales by 1−x². The Hermitian swap cost has the same factor since the sum of single probabilities is unchanged. Diagonal single costs instead scale by R(±x). To bound their balanced cost, write the partner compression as (tI+(p−q)Z)/2 with Z a traceless Hermitian involution. The original swap H has zero diagonal in the physical basis. With d=Tr(ZH)/2 the modified swap is H'=H−dZ/2. The single functional after Hermitian projection at balance has matrix proportional to the symmetrized product of the compression and H'. Its physical diagonal is therefore

    d [(p−q)I−t diag Z]/4

after factoring out the flag multiplier. Indeed ZH+HZ=2dI. The squared Frobenius norm on that diagonal is at most d²[(p−q)²+t²]/8. Averaging the two axes costs at most mt/8 since mean d²≤1/2 and (p−q)²+t²=2mt. This is in units g by the balanced single weights. Since R(±x)≤1+|x|/3−2x²/15, the local excess over the **scaled** balanced cost is bounded by

    (mt/8)(|x|/3 + 13x²/15).

The ordered exterior mass leaving a site is at most t(1−m) by idempotence and ||H'||≤1. The same bound holds for incoming mass by Hermiticity of P and contraction at every remote donor. Subtracting (13/10)(1−x²) from the ordered coefficient in BZ, then collecting both outgoing and incoming terms, bounds the excess over the scaled exterior cost by

    t(1−m)[(17/60)|x|+(127/100)x²].

All charges are counted once. Local and external terms are orthogonal by site charge, as are different unordered edges. Only reversed entries of the same edge need the two-way estimate.

### Scalar closure
Relative to the required loss 2t/3 from the original balanced triple, the excess saving in units g for t>0 is thus at least

    2x² + t[(1−x²)L(m)−2/3 − b|x| − ((127/100)(1−m)+13m/120)x²],
    b=(17/60)(1−m)+m/24.

The first term is the decrease of the original full triple information. Since t≤2m, use 2/t≥1/m≥max(4−4m,8/3−16m/9,2−m), the three tangent lines at 1/2, 3/4 and 1. The initial two-tangent estimate failed at 2/3. After dividing by t the resulting quadratic in |x| is piecewise affine in m. At m=0,3/5,6/7,1 its constant and leading coefficients are positive and four times their product exceeds b² by the exact margins in the replay. Hence the saving is strict for every positive t. At t=0 only 2x² remains. Sum using Σt=r and g/η²=5/12. At |x|=1 the same strict margin persists by lower semicontinuity of SLD information as a supremum of continuous variational objectives, approaching the endpoint with the omitted plane and partner basis parametrized continuously. Balanced untouched triples attain equality.

### Scope
This proves the allocation comparison with no bound on imbalance and no restriction on the global partner projection, including arbitrary complex routing. At the BY spectrum this covers second orbitals with branch components orthogonal to those of the fully missed first mode. It does not handle routing through the flags themselves at general imbalance, or the lack of a fully missed orbital. The next test must include flag-changing transfers in the same reciprocal calculation.
