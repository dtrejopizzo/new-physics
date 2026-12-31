# Arbitrary branch imbalance with mixed flag routing

## Record check
[Design](DESIGN.md) and [screen](bibliography/). Reopen [CA](PARTNER-ODDS.md) because the projection can now change flag occupation. Use [AB](TRACE-REPAIR.md) for the balanced local rows. The choice of unit flag multiplier and coarse constants is post-inspection. [Rational checks](checks/flag_odds.py) reproduce [arithmetic](experiments/flag_odds.txt).

## AP1827CB · PROVED · Transfer charges

Use CA's active triples, physical single basis and frozen donors with y=√(1−x²) at each site, first taking |x|<1. Use AB's flag donor with c=1, also frozen and scaled by y. In units g=4/15 per squared routed coefficient the following upper bounds hold.

* External partner to flag costs at most 6/5. For each spectator partner configuration of the recipient let u,v be its joint probabilities with flag absent and present. For the donor single sign absorbed in x, Hermitian projection gives

      (2/5)y² E[λ²] · (u+v)/g

  at zero imbalance with y=1. At general imbalance replace E[λ²] by E[λ²/(1+λhx)] with h=u/(u+v), skipping zero mass. Indeed the frozen amplitude is (2/5)yλ(u+v) conditional on the donor flag and the denominator is (2/5)((1+λx)u+v). The ratio to balance is y² R(hx)/(1−h²x²) ≤ 6/5 by BZ. Sum u+v to one.
* External flag to either type costs at most 3/10. For a recipient creation write u,v for the endpoint weights including spectators, allowing unsupported v=0. The donor removes an occupied flag and swaps the single. Its absolute frozen amplitude before recipient factors is (g/k)(5/3)(4/25)y=2y/25. The two donor signs have denominators D±Ex with D=(4u+6v)/25 and E=4(u−v)/25 by the conditional table. Since |E|≤D, the sum of reciprocals times y² is at most 2/D. Thus the cost is at most 2(2/25)²(u+v)²/(gD) ≤ 3(u+v)/10. Each fixed physical recipient orbital partitions words into pairs.
* Locally partner to flag still cancels because the entire local functional is frozen. Flag to partner costs at most 3/5. The two entries per physical partner creation have absolute amplitude 2y/25 by composing the preceding donor swap with creation on either side. The occupied-flag vacuum to unflagged single denominator is at least 2/25. The occupied-flag single to unsupported double denominator is 4(1±x)/25. Each costs at most 3/10 using y²≤1 and y²/(1±x)≤2 respectively.

These transfers have no reverse interference. Undoing flag removal plus a single swap requires more than one creation. A partner donor cannot undo pure flag creation. Distinct recipient orbitals change different occupation bits, with the two local mixed rows distinguished by the swapped single or its complement. As in BZ contract partner coefficients with H' before charging them. The flag diagonal row stays on the swap entries with unchanged reciprocal denominator. Thus its cost and cross term scale by y².

## AP1827CC · PROVED · Low local trace

At the disk origin with η=4/5 and CA's independent inputs, allow any additional missed projection of rank r on the n active triples with every local trace T=t+f≤2/3 (partner trace t and flag diagonal f). For the mean directional information after restriction,

    I/η² ≤ (5/18)(3n−r).

Equality holds exactly for r=0 and balanced active sites.

Indeed use CA's multipliers 1/2 and 1. The partner exterior budget t(1−m) includes transfers to flags by projection idempotence. CB fits the BZ outgoing coefficient even without recipient surcharge since 1.3+17|x|/60−.09x²≥1.3. Incoming partner-only surcharge remains bounded as in CA. The entire mixed and exterior flag budget is f(1−f). The diagonal flag cross cost is at most y²ft by AB. Hence the saving from 2 per active site in units g is at least

    2x² + y²[tL(m)+2f−f²/2−ft]
      −t[(17/60)|x|+K(m)x²]−(3/5)f(1−f),
    K(m)=127(1−m)/100+13m/120.

Use m=0 for t=0. Since L+K≤2 by both affine endpoints and L≥11/16, the excess over 2T/3 is at least

    t/48 + f(7/5−t+f/10−2/3) + (2−2T)x² − (17/60)t|x|
    ≥ t[1/48+x²−(17/60)|x|] + f/15.

Here 2−2T≥t. The bracket has minimum 11/14400. At T=0 the original excess is 2x². Sum using ΣT=r and g/η²=5/12. CA's lower semicontinuity argument preserves these margins at endpoints. Untouched balanced triples attain the comparison.

This includes extra trace 3/10 even under coherent mixing of flags and partners. Larger local traces and receivers lacking a fully missed local orbital remain outside this certificate. The result concerns two directions on a fixed input family, without an assertion about attainable joint classical information or a universal physical ceiling.
