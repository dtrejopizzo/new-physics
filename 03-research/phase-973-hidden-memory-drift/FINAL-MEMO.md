# CLOSED · Cost of invisible memory drift

## Record check

[972](../phase-972-longitudinal-anchor/) fixes the full marginal. [784](../phase-784-false-occupancy/) changes reported occupancy. Here calibration on the accessible algebra is exact and even the entire accessible joint state can remain unchanged. [Design](DESIGN.md) and [search limits](bibliography/). Priority open.

## HMD1 · PROVED · Sharp penalty

Use the centered cone, trusted tracial qubit, delayed bias threshold t and root frontier B(t) of [LAR1](../phase-972-longitudinal-anchor/FINAL-MEMO.md), with c,s positive. For arbitrary unital von Neumann memory inclusion N in M fix a nominal faithful normal memory state μ. Allow each actual normal memory marginal ν to satisfy

    ν restricted to N = μ restricted to N,    ν ≤ D μ,    1 ≤ D < infinity.

The order is on all positive operators. Take the infimum over inclusions, nominal states and nonempty qualifying families of the supremum over one normal memory recovery channel N to M in state direction of the worst joint root fidelity in the family. The answer is B(t)/√D, also if every ν must be faithful. Squared fidelity therefore costs exactly a factor 1/D in this minimax sense.

Indeed Pauli twirling the joint state ρ on the trusted factor gives τ tensor ν with τ the normalized trace. The identity term alone gives ρ ≤ 4D τ tensor μ. Apply [GMR1–2](../phase-953-general-modular-recovery/FINAL-MEMO.md) with this nominal reference. The channel remains common and acts only on memory. The accessible moment and reference in every measurement test are unchanged because the actual restricted marginal still equals the nominal restriction. Thus the LAR1 proof on both branches applies to √D times the root fidelity throughout, since the only full domination cost is the denominator √(4D) in GMR1. In particular above the join the axial rigidity surcharge also scales this way.

For sharpness take the Bell probabilities p of [PCF4](../phase-961-paired-cone-frontier/FINAL-MEMO.md), approximating from admissible scores with rational probabilities as there. Their sum of powers 3/2 tends to B(t). Use m hidden slots with uniform nominal mass and tracial visible qubit. Only k slots are occupied with equal mass, with Bell counts k p_i integral. Include all permutations of this assignment including vacancies. Then D' = m/k ≤ D suffices and the accessible joint input is constant. Take k through multiples of the denominator and m=floor(D k).

Any common output has slot blocks R_j. Write b_ji for their Bell diagonals and q_i for their sum over j. Measuring slots and Bell labels bounds the worst root fidelity by the permutation average of classical affinities,

    (√k/m) Σ_i p_i Σ_j √b_ji ≤ √(k/m) Σ_i p_i √q_i
      ≤ √(k/m) Σ_i p_i^(3/2).

The last inequality is [CRF3](../phase-945-centralizer-fidelity/FINAL-MEMO.md) since forgetting slots gives a trace preserving visible qubit channel acting on the same Bell mixture. For faithful marginals mix each target with weight ε of the accessible Bell mixture times uniform slots. This preserves input and domination. By square root subadditivity the measured upper bound increases by at most √ε. Send ε to zero, then k to infinity, then refine p. A common type III spectator works as in CRF3.

## HMD2 · NO-GO · Accessible calibration alone

For integer D=m take k=1 at t=1. Compare nominal uniform slots times a fixed Bell state with that same Bell state concentrated on any one slot. All accessible copies are identical even including the trusted spin. Any adaptive calibration confined to those copies therefore has identical transcript law by composition. No upper confidence bound on the least domination constant with uniform coverage 1−α can report less than m with probability above α even at the nominal state. For faithful alternatives the least constant is (1−ε)m+ε and the same conclusion follows by monotone limits. With unrestricted hidden size there is no positive uniform recovery floor even at perfect delayed prediction.

This concerns full joint recovery including hidden labels. The accessible spin score has not deteriorated. A physically relevant target may quotient out silent labels. Next impose a specified observable target and test which calibration obstructions survive without spectator labels. No claim of electronic implementation or priority.
