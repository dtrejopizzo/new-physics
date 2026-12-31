# CLOSED · Branch-resolved causal port audit

## Record check

[637-1](../phase-637-audited-issuance/FINAL-MEMO.md) reopens by specifying the detector input algebra. [149](../phase-149-complement-witness/FINAL-MEMO.md) uses a different channel test. [Search limits](bibliography/README.md). Counts, proxy and thresholds selected during analysis. A first zero-defect audit gave poor service. Allowing one detected defect per class initially gave an inconclusive sum bound. One offending class suffices for the false-pass bound. [Rational checks](checks/ports.py), [receipt](experiments/ports.txt).

## CPA1 · PROVED · Local reduction and its limits

Keep [BRC1](../phase-636-burst-resistant-calibration/FINAL-MEMO.md)'s four continuum modes, fresh signal and bath, fair supplied tag and two sequential binary ports per attempt. A trusted router delivers only the first bath mode and then, after the first bit, either the second bath mode on click or the selected signal mode on silence. Each delivered mode occupies the same physical rail and envelope as its corresponding test input. The instrument sees no setting, timing label, other modes or preparation side channel. Allow arbitrary within-attempt quantum memory. Require no click on a vacuum input at either stage for every reachable history. Reset between attempts, allowing arbitrary exogenous time dependence and shared classical randomness fixed independently of private choices. The instrument cannot act on stored modes.

For a fixed first number n and reported bit, the second click effect on the incoming one-mode space is positive and vanishes on vacuum, hence is a scalar times the occupied projector by the two-by-two determinant. The first bath mode is diagonal jointly with the second in occupation, so sampling its number first gives identical statistics. The signal is independent. Thus conditional on exogenous randomness we can pre-draw a table per trial:

* a is the first output on occupation one.
* c is the double-click indicator on input 11, jointly drawn with a, hence c≤a.
* b is the second output on input 01.
* On a missed occupied first input the second signal response is arbitrary thinning, drawn conditionally on a=0.

These counterfactual draws need only reproduce one branch per trial. The conditional probabilities exist by causality and the effect argument. Shared memory within a trial may distinguish empty from missed. No bound on differences between these branches is imposed.

The tests are distinguishable as ensembles: first occupancy alone separates 11 from live with probability difference 1−m. The protection is that on a given local occupation history the response cannot depend on the source. If only 11 is tested, an instrument passing the first occupation perfectly and passing the second only after a first click passes every audit while all live signal reads vanish. The record is phase independent. This is a NO-GO for that single test with this switch.

## CPA2 · PROVED · Finite selective advantage

Privately partition N=100000 slots uniformly into 5000 tests of 11, 2000 tests of 01 and L=93000 live. Issue if at most one test of each class differs from its ideal two bits. Define K and J as full-string counts of c=0 and b=0 respectively. For fixed tables call K≤425 and J≤900 good. Otherwise acceptance probability is at most

    max(H(426,5000), H(901,2000)),
    H(k,S)=(1−S/N)^k (1+kS/(N−S−k+1)).

Indeed zero hits has probability at most (1−S/N)^k by sampling marked positions without replacement, and one hit has the displayed ratio to zero hits. Monotonicity follows by nesting marked sets. Use just one offending class. No independence between tests is needed. Service is certain for K,J≤1, and more generally exact acceptance is a random partition probability, not presumed high for all devices.

On good tables condition on the partition. Write A,C for live averages of a,c. With h=m²+κ, m in [.08,.15], |κ|≤.0051, estimate κ by mean double click minus the distinct-pair average of first clicks, clipped to the parameter range. Before clipping its bias is

    −(1−C)h + (1−A²)m² + m² A(1−A)/(L−1).

Since 0≤1−A≤1−C≤425/L, the first two terms together have absolute value ≤(.15²+.0051)425/L. The BRC1 centered expansion with denominators one and leave-one-out availability ≥p=.995 bounds variance by

    [hmax(1−2pM)²+4M²(M−p(M²−.0051))]/L + 2M²/(L(L−1)),

M=.15, hmax=M²+.0051. The same monotonicity check applies. Scaled bath risk <1.787.

Condition further on first bath occupations, first outputs and tags. Among signal reads at most K+J≤1325 can have absent response: empty first uses b, missed occupied first costs one K defect. Apply BRC1's randomized Cartesian pilot and perpendicular refinement with 14000 and 79000 live attempts, first 5500 and 32000 eligible signs per tag respectively. Eligibility probability per tag remains ≥.425 independently before this further conditioning. Pilot attenuation ≥1−1325/5500 and refinement attenuation differs from .979 by ≤.021. Keep angle cutoff .25, refinement deviation .06 and ratio clip .33. The BRC1 Taylor and direction argument applies with denominator .979 and 1−(.25/.979)²>.934. The receipt recomputes all tails, pilot moment, linear and remainder costs. Scaled phase risk <1.828.

Use AIS2's loss N times squared circular phase error divided by four plus N times squared cumulant error divided by .1275². On bad tables charge 250000 times the false-pass bound. Averaging and dividing by service ≥.999 gives conditional risk <3.679 using unrounded bounds. On the common class where this audit has ≥.999 service, require competitors to meet that same minimum. The ideal table remains included, so AIS2's issuance-weighted prechosen-plane lower bound >3.684 still applies. This is a strict model separation, not a macroscopic gain or an observed service rate.

## OPEN

Quantify cross-attempt memory and side-channel leakage. Reset and trusted routing replace the numerical transfer promise. Neither is verified by these counts. The two probe ensembles are not globally hidden.
