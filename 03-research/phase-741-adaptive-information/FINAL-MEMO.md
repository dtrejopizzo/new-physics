# CLOSED · Adaptive information and finite-record simulation

## Record check

[740-1](../phase-740-trine-response/FINAL-MEMO.md) compares one bit. Here the ideal modes change to quadrature directions and the physical comparison covers feedback across independent preparations. [Calibration geometry](../phase-738-matched-plane-risk/FINAL-MEMO.md), [search limits](bibliography/README.md), [check](checks/info.py), [receipt](experiments/info.txt). The operating point, allocation, nuisance direction and finite alternatives are post-exploration. A gain coefficient .056 failed the sufficient comparison. A mixed float and decimal product in the finite test failed before correction. Priority OPEN.

## AIF1 · PROVED · A common nuisance direction bounds all adaptive designs

Use [740](../phase-740-trine-response/FINAL-MEMO.md) with a fresh rested detector on each trial, arbitrary phase, all permitted commands, a single binary occupation and common stationary affine readout d+ηp. Let x=Re z and y=Im z. Write a physical ideal probability as c+a x+b y. The orientation of b follows LCD2. At x=0,y=−t where t lies in [.09583,.09586], per-shot Fisher information along

    dy=1, dx=dd=0, dη=−αη, α=.044

is at most .01577 η. Define efficient information by minimizing the expected squared joint score over all unit-y directions with nuisance increments free. At box boundaries use the ambient affine model for the score projection, with structural zero rows omitted if necessary. The two finite alternatives below are strictly interior.

Proof. Write P=c−tb. Conditional information is at most η(b−αP)²/[P(1−P)] because the observed bit mixes the ideal bit with a constant bit with weights η and 1−η, so variance is at least ηP(1−P). Zero ideal probability at this interior disk point forces a constant zero row. Always P≤.105 by the positive contraction bound on occupation and maximum load of 739.

Let B,M be as in TRC2, C=BᵀB. The sea contributes nonnegatively, so c≥tr C/2. Set β=|b|=|det B|. The square of the nuclear norm of BMᵀ is tr(MᵀM C)+2β, at most 4U with U=.016874 by TRC1–2. For β>0 write the eigenvalues of C as βr,β/r with r≥1. The eigenvalues of MᵀM are H and 1/H with 2.15236<H<2.15237. In that eigenbasis the first diagonal of C lies between its eigenvalues, giving

    β≤4U/(2+r/H+H/r),     P≥βR,     R=(r+1/r)/2−sign(b)t.

At fixed b the normalized information bound is convex in P, by splitting the reciprocal into 1/P and 1/(1−P) and using quadratic perspectives. At .105 use (U+.105α)²/(.105·.895). At the lower endpoint use β(sign(b)−αR)²/[R(1−βR)], increasing in β. The check encloses this for 1≤r≤3 in 20000 intervals for each sign. For r≥3 use β²/P≤U/(5/3−t), cross term ≤2αU and last term ≤.105α² before division by .895. For β=0 only the last term remains.

Conditional scores of sequential trials have zero conditional mean, so their squared norms add in expectation, including independent control randomness. The same nuisance direction works on every history. Thus efficient information for any 100000 trials is at most 1577η, even with free switching. Parameter-independent processing cannot increase this bound since scores are conditionally averaged.

## AIF2 · PROVED · Paid ideal comparison with fitted nuisance parameters

Use the [MPR2](../phase-738-matched-plane-risk/FINAL-MEMO.md) frame and its midpoint entries aa,bb,re,im, with orbital coordinates f,g,v as there. Put s=fv/2, t=im/s, q the pulse-2 weight, p=q(aa+bb)/2, B₀=qs. At x=0,y=−t measure the two directions (e₁±i e₂)/√2 for 49810 shots each. Their probabilities before readout both equal p, their x derivatives both equal qfg/2 and their y derivatives have opposite signs with magnitude B₀. This fixed design needs no knowledge of d or η. Add 100 shots each of (e₁+e₂)/√2 and e₁ at the same load, and three changes of 60 slots each. Total 100000. The ideal comparator still grants arbitrary signal-plane mode selection.

The two added rows make the nuisance scores full rank. Subtracting the balanced mean row and dividing out q and gain factors leaves the determinant re·fg/2−(aa−bb)s/2 below −.0009. On the balanced blocks alone any nuisance adjustment adds the same derivative to both rows. Their common variance makes the opposite y derivatives orthogonal to that addition. Thus efficient information including the last blocks is at least

    99620 η² B₀²/[(d+ηp)(1−d−ηp)] > 1610 η.

Use d/η≤.001/.9 and 1−d−ηp≤1−.9p. This is over 2 percent more than the physical upper bound for the entire calibration box in the stated score convention. This comparison is local in the disk and does not claim a finite-sample efficient estimator.

## AIF3 · PROVED · Positive finite-record simulation error

Set d=.0005, η₀=.95, δ=.01. On −δ≤u≤δ take x=0, y=−t+u, η=η₀/(1+αu). The gain is stationary within each experiment. Compare the two endpoints. A simulator must work without being told which calibration and input were selected.

For any physical setting the observed probability derivative is η₀(b−αP)/(1+αu)². Since |b|≤c by disk positivity, P+bu≥P(1−δ/(1−t)). The ideal probability stays ≤.105 and |bu|≤δU, so (1−P)/(1−P−bu)≤1.003. The variance mixture bound gives per-shot path information ≤F as printed by the check (using an extra conservative factor 1/(1−αδ) in place of 1+αδ). For the vector of square roots of probabilities the speed is half the square root of information. Integrating and squaring shows one-step affinity at least 1−δ²F/2. This applies at a fixed common history. Summing square-root likelihood products backwards yields physical affinity at least (1−δ²F/2)^100000>.92668, also after any classical channel by Cauchy–Schwarz.

For an ideal balanced row the observed endpoint difference is 2δ η₀(±B₀−αp)/(1−α²δ²). Its arithmetic mean differs from d+η₀p by at most η₀αδ²(B₀+αp)/(1−α²δ²). For Bernoulli probabilities with mean m and difference D, affinity is at most 1−D²/[8m(1−m)] by bounding each square root by its tangent. In the code C bounds m/η₀ above and p_lower−.00001 bounds it below. Multiply over independent balanced shots, bound the remaining affinity by one and use 1−x≤exp(−x). The opposite signs cancel the cross term after summing squares, giving ideal affinity ≤exp(−δ²G·99620/2)<.92526.

The metric √(1−affinity) is Euclidean distance between square-root vectors divided by √2 and is bounded by √TV. By the triangle inequality any simulation of the ideal record from physical data has maximum total variation error over these two alternatives above .0000017. The check uses the unrounded bounds. This is a lower guarantee only, not a measured distance.

Arithmetic inherits the expanded Gram and sea brackets of MPR2. Intervals use decimal precision 48 and outward padding 1e−35 with magnitudes below 10⁶. Positive scalar denominators in the remaining computations exceed .0001. Even allowing 1e−32 per expression, amplification 10¹⁰ and 10⁶ operations costs less than 1e−15. The check asserts conservative margins.

## Next dependency

A calibrated local advantage and a finite simulation obstruction do not compare minimax disk risks. The physical class still has one bit per fresh trial and no coherent memory. The ideal direction pair differs from the 738 trine. Next test whether a physically priced additional counter can close this information gap without changing the number of preparations or hiding an external reference. No universal thermodynamic ceiling or hardware validation is claimed.
