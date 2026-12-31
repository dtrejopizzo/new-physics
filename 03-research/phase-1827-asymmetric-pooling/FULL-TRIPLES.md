# No extra trace restriction after one local omission

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CC](FLAG-ODDS.md) with sharper transfer estimates and variable weights. Weights and breakpoints chosen after exploratory scans. An initial draft of the polynomial used w/16 for a diagonal term at every weight. This only follows at a=1/2. The corrected [certificate](checks/full_triples.py) uses a²w/4 and gives [66 boxes](experiments/full_triples.txt).

## AP1827CD · PROVED · Arbitrary triples

At the disk origin and η=4/5, use the independent equal-aperture inputs of [CA](PARTNER-ODDS.md). Discard one arbitrary local unit orbital on each of n active sites, then any rank r projection P across their remaining triples. Other copies may be discarded entirely. For the arithmetic mean I of the two retained SLD informations,

    I/η² ≤ (5/18)(3n−r).

Equality holds exactly for direct sums of wholly discarded triples and untouched balanced triples. No trace, branch imbalance or routing restriction within the triples remains. This proves the 5/9 simultaneous upper comparison at 3n−r=2N in this class only.

### Transfer improvements

Use CB's notation with x now absolute imbalance, g=4/15. In BZ's Cauchy remainder the coefficient of donor x² is at most (3/10)(2/3)(6/5)(9/4)=27/50. Thus in the excess over scaled balanced partner cost, before incoming charges, the quadratic coefficient is 13/10−9/10+27/50=47/50. The linear coefficient stays 17/60 and incoming coefficient 3/50. CB's external partner-to-flag cost 6/5 also fits since 13/10+17x/60−9x²/25≥6/5 by concavity and endpoints.

For local flag-to-partner transfers the occupied-flag vacuum to unflagged single denominator is at least (8−4x)/25 by the CA table. Including the unsupported double entry gives at most

    (3/20)(1+x+(1−x²)/(2−x)) ≤ 2/5

since 6x²−8x+7>0. External flag donors cost only 3/10. All these bounds precede multiplier squares.

### Local proof

Use [AB](TRACE-REPAIR.md) frozen as in CA and CB. For local partner eigenvalues p,q set t=p+q, w=(p−q)², h=(t²+w)/2, e=t−h. Write f for the flag diagonal. Choose flag multiplier 2/3, partner multipliers sa,s on diagonal and off-diagonal with s=1−f/3. Take a=1/2 through t=1.3, then 4/5 through 1.7, then 1. All are contractions. Set

    A=1.3t−0.3h+2w,   B=1.3t−0.3h−w/2,
    L₀=2t−B,    L₁=(2at−a²A+L₀)/2.

By AB, including its vacuum term, the partner pairing doubled minus flag cross cost has factor 2s−(2/3)fs=2s². The balanced partner cost including assigned exterior charge has factor s². Hence the mean net partner saving at balance is bounded below by s² min(L₀,L₁), since mean diagonal weight ranges from zero to half.

For the physical diagonal cost use CA's involution Z and d=Tr(ZH)/2. Before s the modified donor is H−(1−a)dZ. Its symmetrized product with the partner compression has physical diagonal

    d [a(p−q)I−(1−a)t diag Z]/2

by ZH+HZ=2dI. The terms are orthogonal since Z is traceless. Averaging their squared norm and applying CA's R bound therefore gives excess at most s²D where

    D=(a²w+(1−a)²t²)(x/3+13x²/15)/4.

The outgoing partner mass before s² is at most e by idempotence. Incoming mass is at most e without s² because remote donors contract. Flag mass excluding the diagonal is f(1−f). By CB orthogonality and the improved costs, the excess saving over 2(t+f)/3 in units g is bounded below by the smaller of the following expressions for L=L₀,L₁,

    2x²+(1−x²)(s²L+4f/3−2f²/9)−8f(1−f)/45
      −s²[e(17x/60+47x²/50)+D]−3ex²/50−2(t+f)/3.

### Continuum verification

The expression is affine in w on [0,min(t,2−t)²]. At both endpoints it has separate degrees at most two in t,f,x after splitting at t=1 and the multiplier switches. The replay covers both choices of L and w on all four strips times the unit square. On each box it converts endpoint and midpoint evaluations in each variable to quadratic Bernstein coefficients by replacing the middle value by twice itself minus half the sum of the endpoints. This follows by evaluating the quadratic Bernstein basis at 1/2. Negative coefficients trigger exact bisection, never acceptance. Every terminal coefficient is nonnegative.

At each box vertex strict positivity is checked except at (t,f,x)=(0,0,0) or (t,f)=(2,1). At any point the weights of the vertices of its minimal box face are positive. A face with only exceptional vertices lies entirely in the exceptional set since no axis edge joins the two components. Thus the same strictness holds throughout, including by CA's lower semicontinuity argument at x=1. Sum over sites using Σ(t+f)=r and g/η²=5/12. The exceptional local compressions are zero or identity, so idempotence precludes cross-site mixing there. Direct computation on surviving balanced triples gives equality.

## Remaining obstruction

A strict improvement now requires at least one input copy whose local missed compression has largest eigenvalue strictly below one. Indeed an eigenvalue one supplies a fully missed orbital by projection idempotence. The bound does not decide those receivers, simultaneous classical attainability or physical implementation.

## Verification correction · 2026-12-30
The original script used integer zero at one w endpoint, introducing floating zero through division by two. The corrected script uses rational zero and checks every grid value type. All 66 boxes replay unchanged.
