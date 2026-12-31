# CLOSED · A finite passive Bayes advantage

## Record check

[279-1](../phase-279-exchange-metric/FINAL-MEMO.md) reopens with a fixed design. Use [UPR2](../phase-272-unequal-risk/FINAL-MEMO.md), [SPR1](../phase-276-separable-readout/FINAL-MEMO.md) and [SXG1](../phase-278-strong-exchange/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## Experiment

Use UEX2 ordering. The two nominal arm phases X₊,X₋ are independent zero-mean plane Gaussians with covariance vI, v=.0003 rad², each conditioned on norm ≤r=.1 rad. Target θ=X₊−X₋. A predetermined common offset o_j of norm ≤.005 rad can change every attempt, so actual phases stay within UPR2. Assume independent stationary heralds of unknown probability m≥.51. Use physical contrasts within .00001 of (a,b,c)=(.798254,.731652,.939889), including CAT2, common across switch positions. This tight envelope is assumed, not estimated from shots. Compare integrated squared Euclidean error with worst allowed nuisance. This differs from uniform phase minimax risk. The label switch and probe choice are classical. No auxiliary entanglement across attempts.

## EBR1 · PROVED · Separable converse

First use the untruncated pair of Gaussians, zero offset, actual CAT2 and m=.51. Work with the joint log density score along (∂₊−∂₋)/2. Integration by parts as in FPR1 gives identity pairing with estimation error since θ differentiates to identity. Estimates can be projected to radius 2r. For L the fixed CAT2 metric of UEX2 let W=√(LᵀL), S=tr W². Pair with W times this score. Its second moment is at most 12750+S/(2v): every launch contributes at most m/4 by UEX1, valid at every phase by absorbing phases into preparation, including conditional adaptive designs. Prior and conditional scores are orthogonal.

Thus risk is at least (tr W)²/(12750+S/(2v)), where (tr W)²=S+2Dy/√3 by UEX3. To restrict the prior subtract at most 2 exp(−r²/(2v))[8r²+4(r²+4v)]. Indeed squared loss is bounded by 8r²+4(||X₊||²+||X₋||²) and each squared radius is exponential with mean 2v by polar integration. The retained integral only increases on normalization. This applies whenever each launch has separable preparation or separable readout. The [receipt](experiments/mixture.txt) gives a floor above .000195172 rad².

## EBR2 · PROVED · Fixed passive estimator

In orthonormal coordinates along SXG1's d,f write the three edge vectors as

    d_a=(1/√2,√(3/2)), d_b=(−1/√2,√(3/2)), d_c=(√2,0).

Use a fair independent switch σ=±1. Assign a vector Y on pass as follows. Decimal entries are fixed, chosen by exploratory local inverse-information shrinkage and then checked directly.

* With probabilities .24 and .20 probe respectively a and b at quadrature, choosing signs so the mean binary outcome is contrast times sin(d_i·X) for actual phase X. Multiply outcome by u=(.522,1.337) or w=(−.602,1.297).
* With probability .56 use the UEX2 four ports with α=π/6 and t=.6. Assign first pair zero, second pair D₀=(2.268,−.150), negative cross M=(−.658,−.967), positive cross P=(−.699,1.028). Independently conjugate the preparation in the relabeled real channel frame half the time and negate the assigned vector then.

Average 2σY over passes if at least 49000 pass, otherwise return zero. No phase-dependent adjustment. In 100000 attempts shortage costs probability at most exp(−80) by CAT2's range-one bound.

Under the full Gaussian law, condition on the herald indices. By SXG1's amplitude expansion the odd score has mean Σ U_i sin(d_i·X) with actual contrasts a′,b′,c′ and

    Z=.56√.45 (P−M)/(2·2.6),
    U_a=a′(.24u+Z), U_b=b′(.20w+Z),
    U_c=.56 c′ √.75 [D₀−(P+M)/2]/2.6.

Switch averaging differences the two arms. In each sine difference at common offset, replace sin(z+δ) by sin δ+z cos δ. The constant cancels. For z of variance 2v the difference of the two independent remainders has RMS ≤√[30(2v)³/36+6δ²(2v)²/4] by odd-even orthogonality and the cubic sine and quadratic cosine bounds. Here δ=d_i·o_j. The initial cubic-only calculation omitted the offset-dependent even term. The final certificate includes both and bounds the RMS by .000015.

The [check](checks/mixture.py) evaluates nominal U with root errors below 10⁻⁶. Actual coefficients differ in each component by less than .00002: each bracket multiplying a contrast has magnitude below one and root error contributes below .000002. Thus Σ||U_i||<1.23. Each entry of Σ U_i d_iᵀ cos δ differs from the computed nominal linear map by below .0003 using |1−cos δ|≤.000025, edge component errors ≤10⁻⁶ and magnitudes below 1.5. The registered Frobenius bound times √(2v) gives linear RMS error below .00566. Triangle inequality over edges and launches yields squared conditional-mean error integrated over phases at most (.00566+1.23·.000015)².

For the noise term the check evaluates E||Y||² at zero. After conjugation averaging, the probabilities in UEX2 replace every contrast by itself times its edge cosine. Gaussian averaging changes each nominal contrast by at most .00001+v+.000025 since E(1−cos(z+δ))≤v+δ²/2. The second-pair numerator changes by at most .000335/2 and either cross numerator before division by two by at most .000335(.5+2·.388)+.000002 including rounding. With squared vector norms below 5.2 and 1.6 respectively and exchange weight .56/2.6 this adds less than .002 to the nominal second moment. Independence given phases and flags therefore costs at most 4·2.051/49000. Add 4v times shortage probability and divide by the retained prior mass lower bound. The result is below .000193111 rad². This separates integrated risks without proving a uniform minimax gap.

## OPEN

Test sensitivity to wider contrast uncertainty and physical preparation cost. No hardware tolerance beyond the stated nuisance class follows.
