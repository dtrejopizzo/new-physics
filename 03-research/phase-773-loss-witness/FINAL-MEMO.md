# CLOSED · Four-count audit of an exchange endpoint

## Record check

[772](../phase-772-noisy-exchange/FINAL-MEMO.md) assumes a two-determinant support. This separate input audit uses the Gaussian geometry of [091](../phase-091-paired-mixture-witness/FINAL-MEMO.md) and analyzer operator of [199](../phase-199-sea-correlation-test/FINAL-MEMO.md). Unlike [330](../phase-330-blind-parity/FINAL-MEMO.md), use both outputs per side, explicit independent attenuation and two rare-event products. [Search limits](bibliography/README.md), [check](checks/witness.py), [receipt](experiments/witness.txt). Score parameters were chosen analytically before any observations. No experimental data or priority verdict.

## LAW1 · PROVED · Two different nulls

Audit incident states before the exchange hold, not the states after nonlinear evolution. Use the continuum box modes g,e on each side of [771](../phase-771-exchange-storage/FINAL-MEMO.md). Relabel and phase the right basis so that the target (A+iB)/√2 becomes Φ+=(|00⟩+|11⟩)/√2 (right basis e,i g for left g,e). On every clocked input choose fresh independent uniform x,y in {0,1}, independent of source and history. Measure the two eigenmode occupations locally for A₀=Z, A₁=X, B₀=(Z+X)/√2, B₁=(Z−X)/√2. These are bounded number differences of orthogonal modes, zero on vacuum and local double occupancy. Allow independent thinning of every occupied output with a common efficiency q in [.09,q_max] fixed before choices, possibly varying by trial. Assume no false clicks, crosstalk, preparation-dependent changes to the analyzers or external modes admitted by the filters. Record the two detected occupation differences a,b and score T=(−1)^(xy) a b. Keep every trial including zeros.

Gaussian null: conditional on past records the incident state is a convex mixture of parity-invariant fermionic Gaussian states, including pairing. Restriction to the four modes preserves Wick factorization by restricting its arguments, hence convex mixtures restrict as well. No fixed particle number, rail occupancy or orbital support is assumed for this null. Before thinning the setting-averaged operator is (ZZ+XX)/(2√2)=(F₊−F₋)/√2 where F₊ projects onto Φ+ and F₋ onto the antisymmetric Bell vector. Both vanish outside joint singles. By GW1 the first fidelity is at most 1/2. Independent thinning multiplies each product mean by q² even on double occupations. Thus E T≤b₀=q_max²/(2√2). For correlated efficiency and preparation require the Gaussian null also conditional on q.

Classical null: each hidden variable specifies local output occupations for both local settings. Each side has a fixed total occupancy 0,1 or 2 independent of its setting, and the same independent thinning law applies. Arbitrary positive mixtures and common causes are allowed. With one per side the local CHSH bound gives E T≤q²/2 and E T²=q². With a vacuum or double side the mean vanishes because a thinned double has symmetric signs. Therefore E(T−T²/2)≤0. This includes independent draws and correlated local mixtures respecting these controls. It excludes communication and arbitrary setting-dependent acceptance.

For a fixed q_max use

    G=Π (1+.135 T)/(1+.135 b₀),    L=Π [1+.20(T−T²/2)].

Reject the union only when both reach at least 20 at the end. Each product starts at one, is nonnegative and has conditional multiplier mean at most one under its own null. Markov bounds the probability of joint rejection by .05 under either complete null, even with allowed past dependence. No claim for a device switching adversarially between null types. Neither test conditions the input on coincidence.

## LAW2 · CONDITIONAL · Power without support selection

For 100000 fresh target pairs with the specified analyzers, the signed correlation is 1/√2 for every setting pair. More generally take visibility v by mixing Φ+ with the maximally mixed joint-singles state. Then T is zero with probability 1−q² and the sign conditional on nonzero is positive with probability p=(1+v/√2)/2. This is a power model only. The null validity above does not depend on the target promise.

For either product let u₊,u₋ denote its two nonzero-score numerator factors and D its denominator. Write f=p/√u₊+(1−p)/√u₋. In the checked cases f<1. The conditional mean inverse square root multiplier is at most h=√D [1+.09²(f−1)]. Markov gives failure probability at most √20 h^100000, bounded above by √20/(1+100(1−h))^1000 using the exponential inequality. The check uses outward integer square roots and sums the two failure bounds.

* v=1 and q_max=.11 give joint rejection probability above .955.
* v=.95 and q_max=.10 give joint rejection probability above .98 with that smaller ceiling specified before testing.

The second figure requires stronger detector knowledge. These are separate designs. The 100000 trials are a dedicated witness run, not an additional free diagnostic of the 772 estimation budget. Exact mode rotations, four selective counters and matching transmission still require physical validation. The two original even-contact counters alone are not this instrument.

## LAW3 · NO-GO · Untrusted low-efficiency records

For the ideal endpoint with constant q≤1/2 a local hidden-variable table can reproduce the entire observed distribution if setting-dependent nondetection is allowed. Independently on each side enable a response with probability 2q and guess its local setting uniformly. Share both guesses and an outcome pair drawn from the ideal joint distribution for those guesses. A side reports that stored label only if enabled and its actual setting matches, otherwise no click. The hidden record is drawn before the true settings. The two response flags have independent marginal probability q. When both click the joint law is exact, and with one click the correct single marginal follows from no signaling. Double occupations never appear in this target model. Thus even the full click statistics cannot validate the thinning assumption on their own. This does not simulate the phase dynamics or prove the Gaussian null.

The result is a trusted-device witness conditional on measurement structure, not a device-independent Bell violation or an observation. Next price analyzer leakage and efficiency mismatch without sacrificing the finite power guarantee.
