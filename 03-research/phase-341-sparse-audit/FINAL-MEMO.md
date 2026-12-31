# CLOSED · Deterministic designation on sparse occupation tests

## Record check

[340-1](../phase-340-sparse-ceiling/FINAL-MEMO.md) reopens with [BIC5–6](../phase-336-binary-claim/FINAL-MEMO.md) timing. [Search](bibliography/). Priority OPEN. The demand correction arose during review of the transfer.

## SATG1 · PROVED · Eight admissible designs

Use SCL2 probabilities p=(1+Hz_xy)/16 with H=(−1)^(xy)st, z a permutation of (+1,−1,0,0). Draw independently of the current state and hidden responses conditional on history. Reveal only i=(x,s) and j=(y,t) to the respective sites. The processor sees both settings, with no feedback before the local records are fixed. For a winning target (d,Hd) on each edge, four times the hit probability minus twice the win probability is

    Σ p_ij d_ij E[U_i] + Σ p_ij H_ij d_ij E[V_j].

Hence the weighted row sums of d and column sums of Hd must vanish. Necessity follows by flipping any single local table entry. Sufficiency holds for all nonsignaling behaviors, including as an identity of averaged effects on arbitrary quantum inputs since all state expectations agree.

The [integer enumeration](checks/targets.py) places +1 and −1 in every ordered pair of distinct blocks, visits all 2¹² possible first target signs in each design and checks these eight sums in sixteenths. It also tests all 256 local tables per solution. The [counts](experiments/targets.txt) give exactly two complementary solutions when the two nonzero blocks share a row or column and none otherwise. This excludes only deterministic half-win targets for those four designs.

For example choose z=(1,−1,0,0) in row order. When x=0 take d=(−1)^y, giving Hd=1 on support. When x=1 take d=−H, giving Hd=−1. Each row balances by fair y or t respectively and each column receives the same mass from both x. For any of the four excluded designs one can instead take d=t in full blocks and a fresh fair sign in sparse blocks after records are fixed. Each full block cancels both sums internally and sparse blocks cancel in expectation. This costs half an extra target bit per trial on average if transmitted only when needed. No optimality for randomized designation is asserted.

Generate x,y,s by three independent fair bits and t by a fourth only in full blocks, otherwise t=(−1)^(xy)s z_xy. This uses 3.5 fair bits on average, exactly the entropy since four edges weigh 1/8 and eight weigh 1/16. For the deterministic example the expected setting cost is 175000 bits over 50000 trials versus 200000 previously. Audit randomness and secure distribution are separate. Each site has a uniform marginal but the settings are correlated across sites. The generator must keep the remote part private beyond what the local setting implies.

## SATG2 · PROVED · Size and demand correction

By SCL1 a local table wins at most 3/4 on average. For trusted occupation measurements the averaged signed product operator equals the original by SCL2, so the same convex Gaussian bound used in BIC1 transfers. Both nulls therefore have hit rate at most 3/8 under the stated isolation and conditional assumptions. Use BIC1 factors at q=.14 and x=.026 (here x denotes the tilt). A dishonest yes on a nonhit is caught with probability at least q/2. Thus conditional factor mean is at most (3a+5b)/8=1. Product threshold 10⁹ gives size at most 10⁻⁹ even with the conservative stop for missing audits or more than 3350 requests.

Correction to BIC6, 2026-12-27. The previous demand expression omitted possible false yes on the opposite win in its explanation. With raw win probability P and BIC6 error limits the yes bound is

    (1+δ)P/2 + r(1−P),    δ=.0001, r=.01.

For the trusted analyzers F on joint singles is (Z⊗Z+X⊗X)/(2√2) and zero elsewhere. Its norm is at most 1/√2 by triangle inequality, also after setting-independent physical state preparation and loss. Thus P≤(1+1/√2)/2<.8536. Substitution into the increasing expression gives .42830668 < .854/2+.146r. The [exact check](experiments/targets.txt) proves the previous numerical envelope remains conservative, also for the uniform reference in phases 337 and 338 before their respective variation or importance corrections. A bare assumption P≤.854 would not suffice for this derivation.

## SATG3 · CONDITIONAL · Thermal performance

Assume BIC6 honest conditional errors, BIC2 loaded thermal sea and coherent charge model, setting-independent analyzer losses, classical history control, fresh audits and unchanged local storage. The two winning effects each equal half the old averaged win effect by SATG1 and SCL2. Therefore even conditioning on arbitrary previous history the reciprocal effect is bounded by the same w times the win effect plus l times its complement as in BIC6. This preserves the operator inequality used in the backward induction for correlated trials. SATG2 bounds conditional audit demand by .14 times the previous yes envelope. BIC3 and the [fixed certificate](../phase-336-binary-claim/experiments/fixed.txt) therefore give expected requests below 3000 and miss below 2464 × 10⁻⁹ including overflow at 50000 trials. These are design predictions. No additional target message is required in the eight deterministic designs when settings are centrally available.

## OPEN

Does reducing the setting entropy sacrifice resistance to hidden setting dependence? Compare exact attainable hit rates at fixed marginal law and information budget.
