# CLOSED · A common-decoder penalty on the reference triad

## Record check

[227-1](../phase-227-entangled-exclusion/FINAL-MEMO.md) reopens with the same late-pass unitary on early success and failure. The [earlier decoder argument](../../02-foundations/COMMON-DECODER.md) concerns different branch statistics. Here the key is the three-dimensional Pauli response of a [general quantum channel](../phase-226-channel-polar/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## CDP1 · PROVED · Receiver-aligned weak axis

Keep the EZE1 definitions of F, U, U₀, U_n, s, δ and c(n), with scores in units of S0. Rotate the message basis and common phase so that the traceless part of U₀ is a X+i d Y with a≥d≥0. This uses a real singular decomposition of its real and imaginary Pauli columns. Scalar parts do not pair with traceless F. Write

    h=1−a−d,    δ=1−a v₁(0)−d w₂(0).

In message blocks U=[D B; C E], tr B/2=a+d is real. Therefore 0≤h≤1. For any unassisted fallback moment with two-column operator norm ≤1 as in EZE1, its pairing with this same U₀ is at most a+d. Thus h is a compulsory deficit on early failure with late pass, and δ≥h. We claim there exists a unit n with

    c(n) ≤ min(δ, h+√(8hδ)).

**Proof.** The first bound holds on every axis by EZE1. For the second, extend the polar factor of C to a unitary J. Choose n orthogonal to its traceless Pauli direction (transposed basis) and to the real linear functional w₃(n)−w₃(0). Such a direction exists by the qubit unitary phase representation used in EZE1. Write v'=v(n)−v(0), w'=w(n)−w(0). The following joint estimate is useful:

    |v'|²+|w'₁|² ≤ 4δ.

Indeed let l=1−v₁(0), j=1−w₂(0). Averaging squared norms at ±n gives |v'|²≤2l by the first column and |w'₁|²≤2 min(l,j) by the first row and second column. If h<1, the weighted average (a l+d j)/(a+d) is at least (l+min(l,j))/2 since a≥d. Thus the sum is ≤4(δ−h)/(1−h), which suffices for δ≤1. For δ≥1 use the trivial bound two, covering h=1 too.

The singular values of B and C agree by block unitarity. Hence ‖C−J‖₁=2−‖B‖₁≤2h, using nuclear norm. The squared Frobenius distance of U to [0 I; J 0] is 4h+4−2‖C‖₁≤8h. Since the latter comparison unitary has vanishing n component, orthogonal projection gives ‖U_n‖₂²/2≤2h. This bounds the pairing with the v' and w'₁ components by √(8hδ). The w'₃ term vanishes. For the remaining w'₂, denote the n coefficients of B,C by B_n,C_n. We have |C_n|≤h by the polar estimate and |Re B_n|≤h since I−Re B is positive of trace 2h. Thus the imaginary Y coefficient of U_n, Re(B_n−C_n)/2, costs at most h since |w'₂|≤1. This proves the claim.

## CDP2 · PROVED · Larger entangled interval

Return to the ideal uniform two-copy signal and two-copy pilot trial, with k=2b², p=1/4+k² and m=1/2−p. In the [ACP1](../phase-226-channel-polar/FINAL-MEMO.md) reduction each late-pass block uses a single unitary U after factoring the pilot harmonic. When the early side fails, the passing late reference is maximally mixed even conditional on the particular failed charge. Each failed sender channel therefore loses at least h on this branch. Taking the two failure numbers together costs m h. We allow the other mismatched branch and the double failure their full unassisted score of one per occurrence. On double pass use p s + k Σ c(n) as in EZE2. The normalized excess is bounded above by

    (3k−p)δ − m h − k max(0,δ−h−√(8hδ)).

No classical success flags are exchanged. All local sender channels and joint pilot decisions allowed in ACP1 are covered. If δ=0 the bound suffices immediately. Otherwise put r=h/δ in [0,1]. The cost per unit δ is at least

    m r + k max(0,1−r−√(8r)).

Let r₀=5−2√6, the smaller root of (1−r)²=8r. In the entangled range 3k≥p we have m≤3k. On (0,r₀) the cost derivative is m−k(1+√(2/r))<0 since r₀<1/9. Above r₀ the cost is nondecreasing. Thus throughout this range the penalty is at least m r₀. For 3k≤p use ACP3 directly.

Consequently the optimum equals one in normalized units through the root of

    3k−p = (5−2√6)m.

The left side minus the right side increases strictly with k on [0,1/2], by differentiation. The [exact check](checks/price.py) brackets the endpoint in (0.217282547382,0.217282547383) using rational signs of the quadratic for r₀. See the [receipt](experiments/price.txt). Bypass attains equality in score everywhere below this sufficient endpoint. As in EZE2 the reference has negative partial transpose on its double-pass restriction above (√2−1)/2. This is a nonzero interval of entanglement without calibrated advantage.

## Scope and next dependency

The root is the endpoint of this converse, not a proved onset of gain. The receiver-only price drops sender mismatch losses. The two weak directions selected by CDP1 and EZE1 need not be orthogonal, so their directional losses cannot simply be added. Next target a common bound on the two smallest eigenvalues of the symmetric quadratic form c, or prove that a near-saturating decoder forces a corresponding loss at the sender.
