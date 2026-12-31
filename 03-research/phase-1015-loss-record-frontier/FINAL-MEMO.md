# CLOSED · What the missed detections permit

## Record check

[1014](../phase-1014-continuous-pair-witness/FINAL-MEMO.md) route 1014-2 tested one assignment. [773](../phase-773-loss-witness/FINAL-MEMO.md) route 773-2 guessed both settings at lower efficiency. [092](../phase-092-local-record-test/FINAL-MEMO.md) treated distinct nulls. [Design](DESIGN.md), [search](bibliography/), [arithmetic](checks/frontier.py), [receipt](experiments/frontier.txt). Treat the threshold as established Bell-test territory pending source review. The finite cutoffs were chosen after the population analysis. No data or priority claim.

## LRF1 · PROVED · Complete two-setting simulation

Keep the four-mode CPW1 capture, one particle per side before independent equal loss q=κη, and the CPW2 state. For each of two settings per side the ideal local sign has mean zero. Denote the pre-loss correlation table by E. Conditional on both detections, the signs have probability (1+ab E_xy)/4. Each single-only pattern has total probability q(1−q) with uniform sign, and joint absence has probability (1−q)². Double occupation on one side is impossible. Thus these numbers specify the complete local output words.

Let S be the maximum dot product of E with a four-sign vector of product −1. For q>0 this observed distribution is local exactly when

    S ≤ 4/q − 2.

Necessity: replace every absence by +1. For a maximizing sign vector choose local constant miss assignments whose products have dot product 2 with that vector (all +1 works for three positive coefficients, flip one entire side for one positive coefficient). The transformed score sum is q² S + 2(1−q)², bounded by 2 for every local table since an odd number of the four products must disagree. Here the singleton contributions vanish by unbiasedness.

Sufficiency: sign tables of product +1 factor as local sign products. An independent shared sign flip gives unbiased marginals. The cube [−1,1]⁴ cut by all odd-sign halfspaces s·E≤2 is their convex hull. To see this, each cut removes only the corresponding odd corner and passes through all four adjacent corners. Its cross-section in the cube is the simplex spanned by those neighbors (the four coordinate deficits from the corner sum to two). All these neighbors satisfy every cut. Thus a vertex on a cut must be an even corner, and vertices on no cut already belong to the original cube.

When S>2 choose a maximizing s. The same deficit argument expresses E as weight w=(S−2)/2 on s and the rest on its four even neighbors, whose weights are (1−s_i E_i)/2. Otherwise set w=0. Any table in the cube is also a mixture of arbitrary sign tables if locality is not demanded.

For q≥2/3 allocate probability q²−2q(1−q) to always detecting locally on both sides, 4q(1−q) to the guessing branch below, and (1−q)² to joint absence. The inequality says exactly that w q²≤2q(1−q) when w>0. Thus among the q² double detections place all odd-table weight in the guessing branch and fill the remaining slots there with even tables, leaving only local tables in the always-detect branch. These mixture choices occur before current settings.

In the guessing branch pick a uniform side and a uniform guess for that side's setting. Give that side a uniform sign r on a hit and absence otherwise. The other side always reports r times the desired table entry at the guessed setting and its own actual setting. This uses no communication. Half the trials give both detections with the intended products and one quarter each give either single-only pattern with unbiased sign. For smaller q thin independently from q=2/3. The zero-efficiency case is trivial. This proves sufficiency including the loss flags.

## LRF2 · NO-GO · Consequence at 80 percent

For every CPW2 angle and real projective axes, S≤2√2. Indeed M is orthogonal, so grouping by one party gives at most the sum of the norms of the sum and difference of two unit vectors, bounded by 2√2 by Cauchy–Schwarz. Aligned axes attain equality. The population threshold for some violating pair of settings is therefore q>2/(1+√2). Even with perfect capture, η=0.8 is below it.

In particular at κ=0.98, η=0.8 the entire ideal transcript is reproducible by a classical model with arbitrary local acceptance. Condition the construction on the past and current publicly specified menu before fresh independent choices, including menus selected by the pilot. This also covers the fixed pilot settings. It does not cover a larger simultaneous menu with the menu index itself kept private. No statistic of that ideal record can separate the unrestricted local null. The simulation does not require the hidden losses to be independent, even though observed losses have the independent pattern.

## LRF3 · PROVED · Separate finite tests from one record

Keep the 20000 pilot and 80000 held-out pair schedule of CPW3. Record both the signed difference (zero for vacuum or double) and a second local output assigning +1 whenever the difference is zero. Denote the CHSH scores with the respective assignments by T₀,T₊. The target assumes common constant q, pilot product bias ≤0.002 and conditional per-setting expectation errors ≤0.002 for each held-out product relative to the ideal loss law. The latter is an extra specification for the second assignment. The nulls retain CPW2 assumptions including trusted analyzers for Gaussian rejection. For unrestricted locality only independent settings and local bounded outputs are required.

Let V=q². As in CPW3 the pilot direction gives expected absolute error below 2√2·0.012/V and alignment at least c=1−2(0.062/V)² except with probability 4 exp(−18). The zero score then has conditional mean at least Vc/√2−0.002. The second score gains (1−q)²/2 in its ideal mean since only joint absence contributes an extra expectation and the signed average of the four setting weights is 1/2.

* For η≥0.80 the zero score mean lower bound exceeds 0.42 and the pilot error is below 0.056. Reject the convex Gaussian null for average T₀ above 0.39. The null mean is ≤1/(2√2)<0.354 by CPW2. The false alarm is below exp(−36), and the miss bound is exp(−36)+4 exp(−18). This conclusion requires the stated trusted measurements.
* For η≥0.88 also reject the local null for average T₊ above 0.5125. Its null mean is at most 0.5 and the alternative mean bound exceeds 0.525. The latter is smallest at the stated floor: the derivative in q of [q²−2(0.062)²/q²]/√2+(1−q)²/2 is positive there and above. Conditional Hoeffding gives false alarm ≤exp(−6.25)<0.002. Require both tests to pass for a joint claim. Under the union null the probability is below 0.002 since one of the two tests is valid. The joint miss probability is at most exp(−6.25)+exp(−36)+4 exp(−18)<0.002001.

These are model bounds at 100000 pairs including every loss, not observed frequencies. The 88 percent point uses weaker confidence guarantees than CPW3 at 90 percent. The exact population threshold does not itself guarantee finite power. No setting-dependent filtering is used.

## OPEN · Next dependency

The remaining 80 percent obstruction is specific to two settings per side with maximally entangled unbiased signs. Test whether changing the source Schmidt weights while retaining continuous estimation can beat the local bound at that efficiency, and recheck Gaussian rejection separately. Four-memory realization, analyzer leakage and priority remain open.
