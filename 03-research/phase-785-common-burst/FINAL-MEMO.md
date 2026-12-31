# CLOSED · A vacant slot can certify the absence of a burst

## Record check

[784](../phase-784-false-occupancy/FINAL-MEMO.md) FOC1–4 relies on independent false flags. [782](../phase-782-survivor-frontier/FINAL-MEMO.md) SVF4 supplies the three-hit observable. [Search limits](bibliography/README.md), [check](checks/burst.py), [receipt](experiments/burst.txt). The calibration rule and matched examples were chosen during analysis. No priority or implementation claim.

## CBF1 · PROVED · Four competing orders

Use FOC1, with the following single change. Independently on each attempt, with probability c≤1/2 a burst fills every empty slot, otherwise use independent fills of probability d≤1/2. Filled bits are independent maximally mixed states. True bits are unaffected by the burst and undergo the same independent reset ε≤1/2 as before. Burst labels are hidden. Rates are stationary and unknown. Empty trials have the same electronics. There is no flag indicating which hits are real.

Define p=η+(1−η)d conditional on no burst, t=η²/p, D=max(r²,ε,1−η/p), and Y=c+(1−c)p⁴, the probability all four slots report. With the SVF1 speed r, put

    b₁=t r⁶,   b₂=t²r⁴/D,   b₃=t³r²,   b₄=η⁸/Y,   b=max_j b_j.

Take b₂=0 at zero speed. With the same LPM1 unit Hölder source fields, quotient squared chord loss and local pairs as FOC1, the optimal risk order is

    min(1, (Nb)^(−2β/(2β+1)) + 1/(Nb h²)).

The lower bound allows known stationary rates, arbitrary adaptive classical programs and downstream quantum memory. The upper procedure learns its design from charged pilots. Constants may depend on β. The four terms are information scales per attempted pair, not probabilities of successful reconstruction. At c=0 the three-hit term is bounded by the geometric mean of b₂ and b₄. This need not hold at positive c.

## CBF2 · PROVED · Hidden-pattern converse

Use FOC2 notation x for the change in the queried relative phase. If η≥1/32 the input bound O(x²) suffices since b₄≥η⁸ is bounded below. Otherwise p≤33/64. Incomplete reports certify no burst. For these reports repeat FOC2 keeping the three-hit term explicit. In detail, when η/p≤1/2 the square-root bound sums over true counts k≤3, costing O(x²) times t r⁶+t²r⁴+t³r². When η/p>1/2 use the two-slot floor for two reports and the singleton bound for one. For three reports reveal true counts. Two or three real hits cost at most O(p³r² x²), one real hit at most O(p³r⁶ x²). Here p≤4t. This yields at most O(b x²) including report probabilities.

For full reports first suppose c≤p⁴. Reveal burst status. Without a burst the FOC2 bound applies since t⁴≤2b₄. In the burst component the empty true input pattern contributes (1−η)⁴ I/16. Thus its conditional state has a constant eigenvalue floor. Summing the trace changes for hidden true counts k=1,...,4 using FOC2 gives at most C|x| sum_k η^k r^(4−k). Squaring for the purification bound and weighting by c costs at most C' x² times the sum of cη^(2k) r^(2(4−k)). For k≤3 use η²≤t. For k=4 use cη⁸≤b₄.

If c>p⁴ do not reveal burst status. Conditional on full reports the empty burst component still gives a constant floor since c/Y≥1/2. For a true count k the joint weight of that count and a full report is bounded by

    C η^k [c + p^(4−k)].

Indeed without a burst every vacant position must be filled independently and d≤p. Divide by Y, apply the trace changes above, square the finite sum and weight by Y. The c²/Y terms are bounded as before. For k≤3 the remaining coefficient obeys

    η^(2k) p^(8−2k)/Y ≤ 2 η^(2k) p^(4−2k) ≤ 2 t^k,

using Y≥p⁴/2. For k=4 the coefficient is exactly b₄. These are bounds on mixtures before a downstream measurement, so no inaccessible origin information was used to reduce the denominator. Align the purifications over flags and apply SVF2's adaptive comparison and two testing families. This proves the lower order.

## CBF3 · PROVED · Four attainable records

Use the FOC3 gain-free quadratures. On full reports the complementary off-diagonal has zero expectation with even one mixed fill. Gain remains proportional to η⁴(1−ε)⁴ but the second moment is at most Y. On exact one- and two-slot reports the no-burst calculation simply multiplies gain and second moment by 1−c. Their relative second moments are bounded by constants over the corresponding scales when η≤1/32.

For the third record require exactly slots 1,3,4 reported. Decode slot 2 alone by the first controlled flip of SVF4, with slot 1 as control. Read the compensated Hermitian real or imaginary quadrature between 011 and 100 on the three reported bits, assigning zero off that span. Any mixed fill kills this matrix element, since each bit differs. All three true bits surviving and the second slot lost without a fill has probability (1−c)η³(1−p). In that case tracing slot 2 supplies the expected stopped flip sine as in SVF4, of order r under the pulse rule below. Reset contributes (1−ε)³. Hence the complex quadrature gain is comparable to η³ while multiplied by the sine factor of order r, giving total order η³r. The second moment is at most (1−c)p³(1−p). This gives relative second moment O(1/b₃). All estimates are invariant under the common offset and have endpoint-independent positive gain.

## CBF4 · PROVED · Learning the hidden-noise design

Reserve n=floor(N/4) empty trials and n idle source trials, using a fixed output for bounded small N or an undefined calculation. On both samples use slot 4 as a guard. Its absence certifies no burst. The empty and source guard absence probabilities are q₀=(1−c)(1−d)≥1/4 and q=q₀(1−η). Estimate by frequencies. If the source frequency is below 1/16 choose four hits with design scale one. Except with probability O(1/N) both frequencies are within 1/64 by Chebyshev. On that event the first choice implies η≥1−(5/64)/(1/4)=11/16, so b₄ is bounded below. Otherwise there are at least n/16 source guard absences and at least n/8 empty guard absences.

In these guarded subsamples estimate p and d by the slot-one report fractions. Conditional on the guard vector the samples have the independent-fill law on the other slots. Hence as in FOC4 both errors are ≤η/16 except with probability O(1/(Nt)). Compute η̂ and t̂ as there. If η̂>1/64 use four hits with design scale one, valid up to constants. Otherwise η≤1/32. Use FOC4's triangular duration and amplitude with γ̂=−log(η̂)/T. These give r̂ comparable to r and preserve the stopped-angle bounds.

Use the same guarded source trials to estimate U=p²[1−(η/p)²(1−ε)²]/2 by disagreement with both first-packet slots reported. Compute the plug-in b₂ with D estimated by max(r̂²,Û/p̂²). Also estimate Y by the full-report fraction on all idle source trials. Use denominator max(Ŷ,η̂⁴) in the plug-in b₄. The other two scales use direct substitution. All estimates below compare within absolute constant factors.

To check selection without assuming precise estimates of rare probabilities, put C₂=t²r² and C₄=η⁴. Each is a ceiling for the corresponding true scale. Its estimate also bounds the plug-in scale. If C₂≥b/2 and r>0 then the FOC4 deviation bound for Û at threshold p²D/constant (choose 1/8) fails with probability O(1/(N p²D))=O(1/(Nb)). On success the estimated D is comparable to D by the r² floor or the lower bound U≥p² max(ε,1−η/p)/2. If C₄≥b/2 then Y≥C₄ and relative error greater than one half in Ŷ costs O(1/(NY))=O(1/(Nb)). No conditioning on the actual selection is required. Any scale with ceiling below b/2 cannot be the true winner and its estimate is at most a constant times b. To prevent an overestimated loser from being selected, apply the same deviation argument with cutoff κ b instead of b/2 for a sufficiently small fixed κ>0. Specifically, if the true winner estimate is ≥a b and all estimated ceilings ≤A times their true ceilings on the basic good event, choose κ<min(1/2,a/A). The multiplicative constants a,A are independent of κ since the deviation thresholds do not change. Thus the largest estimate and its true scale are both comparable to b. Since b≤t, total failure probability is O(1/(Nb)).

Use the remaining trials with the selected scale and the NSF4 chain allocation. Positive gains cancel under path projection. Bounded diameter absorbs the pilot failures as in FOC4. The numerical receipt checks scale identities and examples, not the statistical proof.

## CBF5 · NO-GO · Individual rates cannot rank the architectures

Compare pure bursts (c=f,d=0) with independent fills (c=0,d=f). Every individual vacant slot has false-hit probability f and every individual reported occupancy has the same marginal in both models. Use η→0 and independently vary budgets to set r as specified.

* At f=ε=1/4 and r=η the independent scales all have order η⁸. Under bursts t=η and the four terms in order are η⁷,4η⁶,η⁵ and order η⁸. Three hits alone yield the winning exponent.
* At f=η and r=0 the independent scale is of order η⁴ while the burst scale is of order η⁷. Coincidences now harm the only informative branch.

These comparisons concern optimized rates for the same measurement class. They give neither an intrinsic advantage to detector correlations nor a device-independent witness of electronic interactions.

Next ask whether an arbitrary exchangeable fill pattern can be characterized by observable subset frequencies and conditional spectral floors, without a privileged all-slot burst.
