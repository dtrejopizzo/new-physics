# Which-path information and unheralded escape
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CT](../phase-2357-charge-transport/LAW.md), [CO](../phase-2356-collective-drive/LAW.md), [SL](../phase-2352-shared-lead/LAW.md), [CC](../phase-2351-causal-combiner/LAW.md). Local project, context and routes searched for unflagged loss, sixfold loss and attenuation channels. CT assumed a closed unitary. Here normalize a successful open instrument and separately treat charge inflow into the success sector. Quota and shrinkage are post-design analytic choices.

## OT2358A · CONDITIONAL · Readout
Use CT's H=|L〉〈U|, Q=1_{N=6} and C the local coincidence projector. Take a trace-preserving quantum channel Φ on the twelve modes after capture, before private settings. Use star for the observable adjoint. In the finite application retain CT's protected transport (relative phase corrected), then mix each output with its own fresh vacuum mode at identical particle transmission η≥.99, tracing the unused ports. No individual escape flag. The separate whole-report survival and leakage assumptions of CT remain. Loss devices are independent of the marker, current settings, source and lead. Require the same conditional local or trusted Gaussian nulls at analyzer input.

## OT2358B · PROVED · Exact channel criterion
For an isometry V representing Φ (stack its Kraus operators), let W=(Q⊗I)V. Fix 0<s≤1 and |ζ|=1. Then
    Φ*(Q)=sQ,   Φ*(H)=sζH
hold if and only if W vanishes off Q, J=W/√s on Q is an isometry and the following conditions hold:
1. JL=L⊗e and JU=ζ U⊗e for one unit vector e.
2. On the orthogonal remainder of Q the two environment maps A=(〈L|⊗I)J and B=(〈U|⊗I)J have mutually orthogonal ranges.

Indeed the first equality gives W*W=sQ. The second becomes A*B=ζH on Q when A,B are defined there. Its L,U entry saturates Cauchy–Schwarz for the two contractions and forces condition 1. Orthogonality to JL and JU then removes all cross entries between the remainder and the extremes. Only the remainder block remains, giving exactly condition 2. Reversing proves sufficiency. This characterizes the two observable identities, not channel reversibility. For example on Q take JL and JU with identical environment, ζ=1, and map every remaining basis vector to a single fixed mixed occupation string orthogonal to L,U with mutually orthogonal environmental labels. Keep all other sectors unchanged with a fixed label. This erases the input distinction among remaining strings while preserving both scores. Conversely orthogonal environmental flags for L and U destroy H despite unchanged Q.

## OT2358C · PROVED · The charge correction
Let Q_n be the n-particle projector. For the actual uniform attenuator after CT transport,
    Φ*(H)=sH,   Φ*(Q)=s M,   s=η^6,
    M=Q+Σ_{n=7}^{12} binom(n,6)(1−η)^(n−6) Q_n.
Expand H in the output fields. All twelve orbitals are distinct, so reordering to normal order has no contractions. Only the term without vacuum fields remains, contributing (√η)^12. On an occupation string each electron independently reaches its detector with probability η by the two-port expansion. Off-diagonal contributions vanish since a detected string and lost string together fix the input. CT transport preserves every Q_n. Hence exact joint scaling fails already at n=7 for η<1. Nevertheless Q≤M≤I exactly for η≥6/7: the seventh weight requires 7(1−η)≤1, and successive ratios from n=6 onward are (n+1)(1−η)/(n−5)≤1. The threshold concerns this normalization, not optimal detector efficiency.

## OT2358D · PROVED · Conditional transfer
Use the success event of six measured particles, with external erasure treated as failure. Locally defective six-count records have zero parity but remain eligible. On the good vacuum second-port reference before transport at most six particles are collected, so M and Q agree there. CC's port rotation estimate applies directly with M: its signal-only version is a positive contraction commuting with total signal number, and the first commutator compresses to zero. Thus its mean stays within .0005 of the reference. This avoids ignoring spurious six-count events.

For each setting divide the subprobabilities of surviving six-count records by s. Their sum is at most one because M≤I, even for faulty resets. Fill the remainder with failure. This auxiliary law is only for bounding current conditional moments, not an inversion of a sampled histogram. Its score numerator is restored exactly by C, as the parity is zero outside Q. Its complete denominator obeys the previous perturbation bound. Consequently CO's selected scalar bounds apply in this law, including the bounded fault contamination and survival leakage by the same coupling (external erasure acts on a subprobability of mass at most one). Returning to actual data reduces selection probability by s while leaving the conditional selected mean unchanged. This comparison is at each actual past, without assuming identical latent histories or independent lead samples.

## OT2358E · PROVED · Finite risk
The actual selection floor is .124·.99^6>.1167. Use K=1210 odd successes per 11800 trials with SL's fallback. The shortage exponent (11800·.1167−K)²/(2·11800·.1167) exceeds 10, giving shortage below 1/20000 per block. Sharpen SL's .016 coefficient allowance to .0131 since .012·.95/.875<.0131. Thus with λ=1.75/1.36 the CO vector allowance is
    b=.06(.0131+.05/1.75)+2.5(.000918+.0001/(.124λ)) < .00637.
The .124 here is the auxiliary selection floor, not the actual one. Set shrinkage t=.42 and V=(1/2.88+4/1.28)/(Kλ²). The stopped martingale estimate in SL with EM's midpoint gives risk bounded by
    [(√(((1−t·1.8/1.75)·.04)²+t²V)+t b)²+(8/20000)·.04²]/(1−.12²)<.001.
CT's hidden lower bound above .001576 survives the parameter-independent loss.

## OT2358F · PROVED · Witness
Use all 94400 live rows with the original local penalty. Since C≤Q, the raw mean is bounded below by
    .99^6 (3/8)[.85·.999^11·.59−.000015−(5/24)((1+.61²)/2+.0005)]−4·10^(−5)−4/20000 > .12.
Here the tighter .85 visibility floor comes from CO; the last terms allow faulty resets and leakage. Conditional null mean remains ≤7/96. Threshold .096 gives both errors below .002 by the previous range-four bound. The budget includes 5600 probe transition slots. No claim extends to unequal transmissions, thermal loss ports, missing number resolution or unflagged whole-record erasures.

## OT2358G · NUMERICAL · Scope
[Checks](checks/control.py) verify charge coefficients and margins. This is a sufficient efficiency calculation in a restricted model. No independent audit of proof, hardware or priority is implied.
