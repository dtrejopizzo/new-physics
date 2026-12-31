# CLOSED · Partial source information and reconstruction radius

## Record check

[662-1](../phase-662-blind-drift/FINAL-MEMO.md) reopens for partial cues. Unlike the audit in [640](../phase-640-leaky-memory-audit/FINAL-MEMO.md) the loss is state estimation from signed products. [Search limits](bibliography/README.md). The three-mode cue and numerical gain range were chosen during analysis. [Checks](checks/radius.py), [receipt](experiments/radius.txt). An initial construction fixing the shared gain at the standard mean failed the endpoint test because reaching the minimum live gain forces every shared branch to that minimum. We retain this failure below in the choice of distinct common responses.

## LRD1 · PROVED · Sharp one-axis limiting risk

Assume the sign experiment of BDR1. Conditional on history and setting the only label dependence of the gain comes through a separate cue with two normal states at operational distance ≤ε (supremum of probability difference over effects, 0≤ε≤1). The cue is independent of the fresh register conditional on label. A common instrument produces a gain in a known interval 0<g<h≤1/4. Thus the live and standard conditional gains a,s differ by at most d=(h−g)ε. Indeed integrating the gain rescaled to the unit interval against the instrument POVM gives an effect, equally on a general von Neumann cue algebra. Include any correlated controller memory in the cue bound. The scored sign means are ax and s for coordinate x and matched standard.

Write D=min(2d,h−g), w=D/(g+D). On the line of densities (I+xC)/4 the asymptotic minimax squared Hilbert–Schmidt risk is exactly w²/16, even allowing adaptive Pauli settings for the lower bound. This takes the supremum over admissible cues and response laws.

Proof of achievability. On n visits toss a fresh fair live/standard coin each time. Average twice the signed product times the respective indicator to obtain M and S. Their deviations from x times the path average of a and the path average of s respectively have second moments ≤2/n by conditional centering and martingale orthogonality. Clip S to the gain interval. Set L=max(g,S−d), U=min(h,S+d). Estimate x by the midpoint of M/L and M/U after each is clipped to the physical interval from −1 to 1.

At the path means the two clipped endpoints bracket x. Their separation is at most 1−L/U by splitting absolute numerator at L and U. Since U−L≤D and L≥g this is ≤w. Each clipped quotient changes by at most the sum of absolute numerator and denominator errors divided by g: changing denominator alone has slope at most 1/g wherever unsaturated and zero elsewhere. Both endpoints therefore give the same perturbation bound for the midpoint. By the triangle inequality in mean square the root coordinate risk is at most

    w/2 + 2 sqrt(2/n)/g.

For all fifteen settings with n visits each, project the assembled vector onto the physical body as in BDR1. Squared HS risk is at most 15/4 times the square of this expression. The one-axis factor is 1/4.

Proof of converse. Set t=min(ε,1/2). Use three orthogonal smooth unit pulses on separate rails within one bounded aperture. The common pulse occurs with probability 1−t for either assignment. Otherwise send the corresponding label-specific pulse. These diagonal one-electron mixtures have distance t by direct subtraction. Count the rail before setting gain. In world one assign common, live-only and standard-only gains (g,g,h). In world two assign

    (g+t(h−g)/(1−t), h, g).

All gains are allowed because t≤1/2. Standard means coincide at g+t(h−g). Live gains are g and g+D. Choose x=1 and x=g/(g+D) respectively. All scored sign laws coincide, including zero means on other live Pauli axes. Fresh independent cues suffice. By induction all adaptive transcripts agree when cue outcomes are inaccessible. The two states have squared distance w²/4, so averaging squared distances to any estimate gives at least w²/16 by the parallelogram identity. This proves sharpness.

## LRD2 · PROVED · Uniform rate and limits

Combining this floor with [BDR2](../phase-662-blind-drift/FINAL-MEMO.md) at constant gain g gives a lower bound max(w²/16,1/(256g²N)) for sufficiently large N. With n=floor(N/15) the preceding upper bound gives matching order ε²+1/N at fixed g,h. Uniform consistency requires and suffices that the allowed distance vanish. Inverse-shot risk requires and suffices that ε be O(1/√N). The one-axis floor saturates at ε=1/2 because two worlds can displace live gain in opposite directions. This threshold describes worst-case ambiguity, not a discontinuity in physical dynamics.

## LRD3 · CONDITIONAL · Electronic realization

Under [RCL2](../phase-661-reversal-clock/FINAL-MEMO.md) with nominal exchange and .769 pointers choose g=.21 and h=.224. Any gain G in this range is implemented by equal port slopes 2√G/sin(1.538) with zero false reports, as bounded in BDR3. The saturated floor is 1/4096. The cue can precede the collision in a separate time slot, requiring one additional electron per trial and ideal rail identification. This construction describes possible stray source information. It assumes controller access to that rail and excludes raw pointers from the estimator. Strict positive energy, cue production cost and switching latency remain unpriced.

## OPEN

Does retaining both raw pointers eliminate this floor for physically hidden electronic gains? Test the entire transcript including memory correlations before inferring a detector-wide limit. No independent priority clearance.
