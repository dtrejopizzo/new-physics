# CLOSED · When dephasing makes an interaction passive
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1475-4. Post-design extensions include the graph criterion and two calibration implementations. Preserve 1471 mixed disk, charge collection, fresh iid baths, exact π decoder and a clean control. Only the target endpoint has an iid random phase during the gate with real mean phasor r in [0,1]. No preceding storage noise. This is a different noise family from 1474. Unknown r is constant in the calibrated comparisons.

## PB1476A · PROVED · A simulation criterion
Consider a finite layer exp(iΣ θ_ij n_i n_j) on distinct pairs with angles combined modulo 2π. Independently erase all coherence between occupation strings on a specified subset D by complete joint occupation dephasing, leaving the complement noiseless. Allow passive rotations, Slater ancillas, adaptive occupation measurements and discarded modes. Exact channel simulation including untouched spectator extensions is possible iff D meets every edge of nonzero angle.

Indeed the pinching commutes with the layer. Measure D and condition remaining one-body phases on its bits. Measured orbitals can be replenished from definite auxiliary occupations if needed. Conversely take an uncovered edge and prepare one electron per endpoint in equal superposition with its own untouched spectator rail. Set all other occupations to zero. The logical two-qubit coefficient matrix has determinant (exp(iθ)−1)/4. Its nonzero determinant means nonzero wedge square, impossible for a pure Slater output. Every refined passive branch preserves determinants by rotation, contraction and projection. Tracing unused modes amounts to forgetting their occupation outcomes, so only convex mixtures of determinants can result.

For a single edge with just one endpoint partially dephased the same obstruction persists for every nonzero residual phasor. The output support lies in the span of |0〉|+〉 and |1〉(|0〉+exp(iθ)|1〉)/√2, ordering the noisy endpoint first. Only these two lines are determinants since the two second factors are independent. A mixture of them has no off-diagonal in that basis whereas the channel retains one. This proves a channel boundary, not a universal advantage for all tasks. Joint pinching on D is essential, individual vanishing phase means alone do not imply it.

## PB1476B · PROVED · Two-target information
Put w=(1+r)/2. By 1475 C, target zero and one have control sign probabilities A±Hw t and B±H(1−w)t on a chosen coordinate t, where H=.04, A=Q+(P−Q)w, B=P−(P−Q)w. Use P=56/625 and Q=87/1250 for worst bath charge three. Other baths decrease both constants. All other outcomes are blind. At the center the Fisher trace for one axis is

    J=2H²[w²/A+(1−w)²/B].

In the fixed decoder with final occupation of target and arbitrary conditional control readout, each target gives an equatorial qubit with scalar central matrix. Refining control effects to unit vectors with weights summing to two gives squared gradient at most H² times the squared branch factor per unit weight. Thus J bounds the trace. At radius ρ the same argument divides each term by at most the loss factor 1−ρ since A≥Hw and B≥H(1−w). Applying 1471 D's shrinking-prior argument gives limiting n times minimax squared risk ≥4/J for known r within this record class, including classical adaptation.

Assign target-zero sign weight one and target-one weight t₁=(1−w)A/(wB). Choose axis uniformly. The per-shot vector is the signed weight times the axis vector divided by H. Its expectation is g z with g=w+(1−w)t₁ and second moment ≤2(A+Bt₁²)/H². Dividing by g attains the leading constant 4/J. At r=0 this is 199, exactly the passive limit. For r>0 it is strictly smaller by strict Cauchy-Schwarz since w/A differs from (1−w)/B. At r=1 it is 112. This interpolates between the two 1471 limits without a binary promise.

## PB1476C · PROVED · Unknown visibility with paid probes
Fix a lower bound r₀≥.5 and freeze t₁ at r₀. Write g(r) for the corresponding gain, V(r)=A+Bt₁² and C₀=4/J(r₀). Then 2V(r)/(Hg(r))² decreases with r: differentiating in w reduces this to (P−Q)(1+t₁)g≤2V, true since the left side is ≤.04 and the right side ≥2Q. For an estimate R clipped to [r₀,1], replace V(r) by V(R) plus at most (P−Q)(1−t₁²)|R−r|/2.

Use 4000 independent target |+〉 probes with control empty during the interaction and measure target X, with trusted preparation and matched phase law. The clipped mean has RMS e≤√((1−r₀²)/4000)≤.014. For s=96000 signal shots divide the sample mean by g(R) and project to the disk. Conditioning on calibration gives risk at most

    C₀/s + (P−Q)(1−t₁²)e/[s(Hg(r₀))²] + [(1−t₁)e/(2g(r₀))]².

At r₀=.5 the [certificate](experiments/local.txt) gives less than .00177, below the 1473 oracle passive floor. The parity RMS remains below .16. This assumes known transfer and contains no hardware loading-yield allowance.

## PB1476D · CONDITIONAL · No injected probes
Assume instead ideal 1474 nondemolition routing and matched phase law by charge. Use every odd shot as a target probe, with the control pair empty or full. Its known extra sign from the full control is undone. At r₀=.5, use the clipped mean if the count M is at least 40000, else .75. With n=100000 and odd probability p in [.477,.528], the fourth central moment of M is at most n+3n²/16 by expanding independent centered bits. Thus fallback probability is at most that bound divided by 7500⁴ and e<.0045 including fallback.

Condition on indicators and probes. The conditional mean vector before normalization is D g(r)z for D=(n−M)/(n(1−p)), with mean factor one and RMS deviation below .0034. Conditional variance trace is bounded by D times the original second moment divided by n. Thus use C₀/n as before since E D=1, multiply the linear correction in C by three since D≤1/(1−p)<3, and replace its squared bias term by

    [.0034/g(r₀)+(1−t₁)e/(2g(r₀))]².

The result is below .00171 with the full parity record. No comparison for unknown correlated endpoint noise follows. Next determine whether simultaneous partial dephasing on both endpoints separates the loss of channel resources from the loss of disk advantage.
