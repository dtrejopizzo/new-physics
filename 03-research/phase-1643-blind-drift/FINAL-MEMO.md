# CLOSED · Survival as an internal loss control
## Record check
[Screen](bibliography/). Reopen [1642 C](../phase-1642-matched-risk/FINAL-MEMO.md) using the survival idea of [1623 B](../phase-1623-survival-calibration/FINAL-MEMO.md). Pair-balanced comparison added during analysis. Grid post-design. Priority OPEN.

## BD1643A · PROVED · Blind drift experiment
Use the 1642 prior at c=.16 and s=.008. Write D=cI, X=M−D, V=E||X||², v≤V≤V₀=15s² as there. Keep n=25000 quartet trains, eight electrons per train and 100000 occupied windows. After raw capture at power h=.95 apply independent vacuum attenuators to give arbitrary unknown deterministic powers in [l,h] on the sixteen rails of each train. Paths are exogenous, independent of source and prior. No unknown phase beyond the original affine masks. The receiver needs no temperature value within the previous box. By [1638 A](../phase-1638-global-risk/FINAL-MEMO.md) the entire raw stream has a vacuum noise component of weight at least 1−ε, ε=16nr evaluated before thinning. Project final estimates onto the radius-four ball. Charge 64ε to joint upper risk and retain only vacuum for passive lower risk.

In vacuum let (a_i,b_i) be the powers in each of the eight L or R pairs of one train. Define
    p=Π √(a_i b_i),  u=Π (a_i+b_i)/2.
Measure total survival R (eight electrons) and the [1627 A](../phase-1627-stored-quartets/FINAL-MEMO.md) joint report T normalized at unit power, zero on failure. The source diagonals are uniform on the pair code. Each complementary off-diagonal entry acquires the same factor p. Therefore E R=u and E[T|M]=pM. The squared report norm depends only on the cell, not its sign or axis. Each complementary pair has its mass multiplied by p cosh d where d is a signed sum of half log power ratios. Since |d|≤min(log(p/l⁸),4 log(h/l)),
    E||T||² ≤ 1920[p+A(p−l⁸)],   A=((h/l)⁴−1)/2.
Indeed for z=exp |d|, p(cosh d−1)=(z−1)p(1−1/z)/2. The same comparison averaging over all words gives u−p≤A(p−l⁸). Also u−p≤Bp with B=((h+l)²/(4hl))⁴−1 by the pairwise arithmetic/geometric ratio. Only boxes with B≤1 are used.

## BD1643B · PROVED · Worst drift with unequal rails
Put P=n l⁸, Q=n h⁸, S=Σp, F=Σ(u−p). Use the same estimate for every path in the box:
    D + k Σ(T−R D),    k=V₀/(1920+V₀ P).
This uses no pilot shots. Since RT=T, the prior-averaged second moment of T−R D is E||T||²+(u−2p)||D||²≤E||T||². Conditional independence in vacuum and E X=0 bound the risk before projection by
    V₀(1−kS)²+k²[3c² F²+1920(S+A(S−P))].
Here F²≤A(S−P)BQ. Subtract the value at S=P. The result is at most −k²(S−P) times
    slack=2(1920+V₀P)−V₀(P+Q)−1920(1+A)−3c²ABQ.
For nonnegative slack the raw joint risk is therefore at most 1920V₀/(1920+V₀P)+64ε uniformly. At the all-low path alone the passive Bayes risk is at least
    (1−ε)v²/(v+s⁴ P C/128)
by 1642 B–C with its unchanged prior cap C. This grants passive settings even the true path, since uniform vacuum thinning gives the original survival experiment there. Thus the comparison is of suprema over loss paths, with Bayes averaging over M. It does not order every unequal path.

## BD1643C · PROVED · Pointwise comparison for balanced pairs
Allow arbitrary variations across pairs and trains but a_i=b_i within each pair. Then u=p and the entire code is unchanged on survival. The survival indicators are independent in vacuum and parameter-free. Given their record with m successes, the successful reports have the unit-power law independently. Set A₀=1920/V₀ and use
    D + Σ(T−R D)/(A₀+m).
Given m the risk is at most V A₀/(A₀+m)+(V₀−V) A₀m/(A₀+m)² by expanding the squared error. The first term has second derivative ≤2V₀/A₀². Since E m=S and Var m≤n, averaging gives at most
    V A₀/(A₀+S)+V₀ n/A₀²+(V₀−v)S/A₀.
For passive receivers reveal the path. The likelihood score energies add with weights p, so 1642 B gives vacuum risk at least V B₀/(B₀+S), where B₀=128v/(s⁴ C) uses monotonicity in the denominator scale. With B₀>A₀ the raw passive minus joint risk is at least
    P[v(B₀−A₀)/((A₀+n)(B₀+n))−(V₀−v)/A₀]−V₀n/A₀²−65ε
when the bracket is positive. Here the extra ε covers loss of the passive lower bound since it is less than one. The rule does not use l. The conditioning proof uses the vacuum component only, never a measured bath flag.

## BD1643D · NUMERICAL · Scope
[Exact sweep](experiments/local.txt). On [.80,.95] with unequal rails the worst-path gap is at least 3399 times 10⁻¹². At .74 the bounds overlap. On [.40,.95] with balanced pairs the pointwise gap is at least 22 times 10⁻¹². These are different rules. Neither certifies macroscopic gain. The joint receiver still needs ideal coherent charge-sector readout. Passive networks are fixed within each train with feedback across trains. Next price finite readout quality by propagating actual sign and cell errors through the same survival control, rather than assuming perfect joint projections. All gates OPEN.
