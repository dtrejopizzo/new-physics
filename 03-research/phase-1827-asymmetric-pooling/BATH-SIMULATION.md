# A common environment for an adaptive collection tree

## Record check

[Design](DESIGN.md), routes 259–260, [IY](PATH-CONTROL.md), [II–IK](CAUSAL-DRAIN.md), [IF–IG](EDGE-TRAIN.md), [HH](SWITCHED-COUNTS.md), [screen](bibliography/). Reopen IY without any bound on individual effect probabilities. The low-dimensional projection and sparse schedule were chosen after analysis. Priority OPEN.

Use the same bare sharp lines, causal emission, n=50000 pairs and P=12. Keep the independent comparison: at most five rows, local collection planes per source fixed before the pair, common η=.8 empty-port transmission, arbitrary joint even readout and classical adaptation across slots. No other inter-slot resource. The following reductions act before any detector probabilities are computed. They require neither minimum click probabilities nor added random replacement of measurements.

## AP1827IZ · PROVED · Simultaneous passive simulation

At slot i let S,L be the chosen row maps from source registers and incident field before mandatory loss. By completing all local vacuum inputs the rows obey SS*+LL*=I (extra vacuum columns may instead be kept separate). Fix positive invertible contractions D_i on the incoming one-particle windows, in advance and independently of the record. For every allowed choice at that slot require

    η L(D_i^(-2)−I)L* ≤ (1−η)I.                       (1)

Then a single attenuated environment suffices for the whole adaptive strategy. Its field covariance is D C D with D the direct sum of D_i and C the sharp window covariance. The source registers remain unchanged. In each slot use the row maps √η S and √η L D_i^(-1) on registers and this environment, respectively. Complete their Gram matrix to the identity with fresh vacuum columns. This is possible exactly by (1). Composing with the attenuation gives the original signal and field coefficients and a vacuum Gram matrix (1−η)I. All vacuum extensions with these rows have the same reduced channel by vacuum invariance under isometries. The statement holds in the presence of other correlated field slots since their rows and all extra vacuum inputs are disjoint. Applying the same local instruments on each history therefore gives identical record laws. Condition (1) is necessary for this particular coefficient-preserving vacuum completion, without claiming necessity for more general simulations.

With independent field windows in place of C the same simulator exactly reproduces the original experiment with independent windows, so IK's attenuation simulation gives HH there. Compare the two simulated fields using IF. Delete one slot at a time in any fixed order. If B_i is the cross block from that slot to all remaining slots at deletion, record total variation is bounded by

    δ = Σ_i (2||B_i||₁)².

This follows by evenness of each pulled-back event and IF's second derivative estimate. The telescoping sequence need not follow measurement time. The simulation is not a physical bath filter. In particular we have not given the independent estimator less information by first discarding rare outcomes.

## AP1827JA · CONDITIONAL · Matched rows and unrestricted readout

Take D_i=a I, a=1/1500. For any history with ||L||²≤10⁻⁷, (1) holds, including all rail combinations of the five selected matched rows of II and all independent matched planes. By IF at period 12 the scaled cut norm 2||B_i||₁≤(16/33)a². Hence

    n minimax risk ≥ 10125/2546 − 4n²(16/33)² a⁴ > 3.97.

Here the final estimate is projected to the disk and the squared loss is bounded by four. This drops IY's effect ratio restriction entirely for these rows. IJ still gives controlled scaled risk below 3.94. Both use the physical, unmodified incoming sea.

## AP1827JB · CONDITIONAL · Only four temporal directions per rail need a cap

Let Q project on each incident rail onto the polynomials of degrees 0 through 3 on its centered unit interval. Take D_i=I−Q+aQ with a=1/200. It suffices that

    ||LQ||² ≤ 1/160000.

This is an operator norm condition on the back-propagated receiver rows through the actual source contact. It leaves the infinite-dimensional orthogonal complement unrestricted subject to the original collection rules. All JA rows qualify. Even wholly bath-derived rows are possible: choose incident unit vectors orthogonal to Q and the terminal source row and use IN's dot-free output construction in [SEA-PAIR](SEA-PAIR.md).

For one line, centered coordinates x,y, future index k and polynomial count m=4, expand 1/(12k+y−x) in powers of x−y. Degree r has nuclear norm at most 2/[6·12^(r+1)] across all future windows including the Fourier factor: each binomial monomial is rank one across the cut, the two powers contribute at most 2^(−r), the future norm adds at most √Σ k^(−2r−2)≤2 and the binomial coefficients sum to 2^r. After D on both sides each monomial gets a factor a on each power of degree below m, and at most one otherwise. Thus the multiplier is at most a²+2a·1_{r≥m}+1_{r≥2m}. Summing the series and counting eight rails and both directions gives

    2||B_i||₁ ≤ (16/33)(a²+2a/12^m+1/12^(2m)).

The resulting δ is below .0000077. The IG capped-prior test below separates the risks. The sufficient test fails at a=.006 with this majorant.

## AP1827JC · CONDITIONAL · Fully unrestricted slots

Alternatively reserve 20 slots at indices 0,2500,...,47500 for any independent temporal planes, with JA elsewhere. Set D_i=I on reserved slots and a I elsewhere with a=1/1500. Delete reserved slots first. For each such cut use the triangle inequality over ordinary and reserved targets. The ordinary sum includes both earlier and later windows. In IF's one-sided estimate replace the future square sum by √(2Σ k⁻²)≤2, so the same constant applies. Reserved targets are spaced by 2500 periods. Thus

    δ ≤ n(16a²/33)² + 20(16/33)²(a+1/2500)² < .0000055.

The reserved positions are fixed independently of the field. The actual planes within them may be chosen adaptively.

### Exceptions and risk

For either JB or JC even the probability of ever choosing an inadmissible plane can be charged separately. Modify the strategy at its first such choice to take admissible default rows thereafter. Up to this stopping time both shared-field experiments coincide. If the probability of reaching it is uniformly ≤10⁻⁶ under the original shared law, the total variation to the modified independent-window law is ≤δ+10⁻⁶. This is optional and distinct from an individual outcome probability floor.

If scaled shared risk were ≤3.94, IG would require U≥B(1−U/2000)² for U=3.94+2000(δ+10⁻⁶), B=10125/2546, since this upper bound on the modified independent clipped moment is below 2000. The [rational check](checks/bath_simulation.py) contradicts this with strict slack for each schedule. See [receipt](experiments/bath_simulation.txt). Hence independent scaled minimax risk exceeds 3.94 in each class.

OPEN. The period-12 unrestricted problem remains for dense access to the low temporal directions. The period-500 unrestricted certificate is unchanged. Determine whether a receiver using those directions must sacrifice signal information relative to HH, or can leverage their memory without that loss.
