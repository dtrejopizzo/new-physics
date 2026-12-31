# CLOSED · One occupied port for passive interactive readout

## Record check

[1104 OAB3](../phase-1104-occupied-aperture-bound/FINAL-MEMO.md) excludes a fixed final basis with a bounded Slater supply. [1087 CFC1](../phase-1087-classical-feedback-cost/FINAL-MEMO.md) grants a four-level instrument before feedback. A single-particle unitary alone cannot simply announce a path index while preserving a superposition of its rails. We price the occupied input needed to perform this step. [Literature screen](bibliography/) incomplete. [Checks](checks/) test exact minors and normalization.

## AEI1 · PROVED · Resource statement

Keep the two-bank [1103 encoding](../phase-1103-passive-exchange-bound/FINAL-MEMO.md), [1084 FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) and CFC1 scaling. Alice holds one electron on rails times environment, Bob one on the register. Permit local number-preserving one-body unitaries, empty ports, individual ideal occupation counts, storage and conditional settings. No coherent transfer between banks, external nondemolition instrument for an unresolved group, shared resource beyond the input or extra outcome channel. Alice sends classical data once, Bob replies once, Alice reports. Count occupied auxiliary orbitals before the exchange. The minimum for gain Ω(δ) is one. The construction uses one independent filled mode at Alice, M forward choices and one reply bit. The converse even grants Bob arbitrary local operations. This is a change of schedule from OAB3. Arbitrarily many auxiliaries with a fixed final basis remain OPEN.

## AEI2 · PROVED · Paired ports

Let e_i be the three head modes, z_j rail one of selected tail j, and d the auxiliary. First analyze all unselected sectors by their ordinary tetrahedral frame (a one-electron isometry followed by counts), reporting baseline there. Resolve selected tail rails two and three separately with zero reports. Keep the branch with none of those clicks. This projection leaves the head and selected first rails undisturbed. Selected diagonal changes in the entire scheme cost O(M/n)=O(δ²) by bounded payoff. As in [1086 RQM1](../phase-1086-reverse-quantum-message/FINAL-MEMO.md) the cross payoff only uses the retained first rail for the tetrahedral protocol.

Leave e_i unchanged. Introduce 2M monitored modes p_{j,s}, s=±1, and a retained mode w. Choose 0<q<1 and implement

    d ↦ √(1−q) w + √(q/(2M)) Σ_{j,s} p_{j,s},
    z_j ↦ (p_{j,+} − p_{j,−})/√2.

These columns are orthonormal by sign cancellation and extend to a unitary with empty ports. Order the input signal before d. On a single monitored click (j,s) order the retained orbital before the clicked one. The exterior minors then give

    e_i ↦ √(q/(2M)) e_i,       z_l ↦ −s 1_{l=j} √((1−q)/2) w.

Correct −s locally. At q=1/2 each corrected map is exactly one half of the RQM1 branch operator. Summing the two signs therefore gives half its probability map, including its off-diagonal response. Send j and execute CFC1. Bob's spectral basis measurement of U_j uses only a one-body unitary and counts on his one electron. He returns the sign bit of CFC1. Alice's conditional phase and four-mode tetrahedral basis measurement likewise act on one electron.

Zero clicks leave the head with the known spectator w. Ignore w and measure the head by the ordinary tetrahedral frame. Two clicks come only from selected tails and get zero reports. Early exits use a dummy existing message and ignore the reply. Thus the whole head retains baseline and no trials are discarded. With c=1/8, t=δ/128 the gain is at least

    (1/2)(2/π) 8c²t/9 − O(δ²).

For general q the two signs sum to cross multiplier √(q(1−q)), maximized at one half since q(1−q)=1/4−(q−1/2)². This is optimal only within this splitter family.

## AEI3 · NO-GO · Vacuum null path

Condition on all independent classical seeds. Without an occupied auxiliary, any first positive individual occupation result at Alice collapses the one-electron space to a line. Even if the counted particle is reused, all remaining local data after that click can be generated from classical history. Refine discarded ports by counting them, leaving their results private and ignored. In a finite adaptive first stage there is just one path of all negative results. Along that path the forward message is fixed. Allow arbitrary retained dimension on it.

Replace Bob's reply on this null path by a local sample of his reply distribution on I/D. Keep the click branches unchanged. This modified strategy is implementable with classical Alice-to-Bob communication alone: on the null path Alice samples the reply, measures locally and sends the report, and on other paths Bob can simulate the continuation given the complete classical history and his register. Hence its gain is at most o(δ) by RQM3, uniformly including private seeds.

To bound the change, apply Bob's null-message POVM to his register first as a mathematical comparison on the entire input. The null-path report with path indicator is a subnormalized local processing of the resulting record and Alice's input. Compare with the same POVM on an independent tracial register. Head and unselected diagonal blocks coincide, and selected diagonals cost O(δ²). For a register effect B the actual coupling after partial trace has tail coefficient vector

    (Tr(B U_j)/D)_j / √M,

of norm ≤ √(D/M) Tr(B)/D by Weyl Parseval and ||B||_HS≤Tr B. The independent version has norm at most Tr(B)/(D√M). Integrating sums the normalized traces to one. The rail factors and all report moments have bounded norm, so the payoff difference is O(δ²+t√(D/M))=o(δ), including the path probability. This proves necessity without conditioning on a possibly rare success. Unbounded finite depths are covered uniformly. No assumption about a fixed number of classical outcomes is needed.

## Continuum scope and next decision

The [positive-band embedding](../phase-1103-passive-exchange-bound/FINAL-MEMO.md) admits one more orthogonal compact-band bump for d. The finite one-body maps extend by identity outside the chosen input/output span after unitary completion. This abstract extension does not supply a causal finite-window scattering device. OAB2 still applies to direct local access. Test whether a finite time aperture with explicit missed events preserves this linear advantage at the necessary bandwidth order. Separately, the unrestricted fixed Slater case of 1104 remains open. No claim of novelty, finite-shot feasibility or a universal ceiling.
