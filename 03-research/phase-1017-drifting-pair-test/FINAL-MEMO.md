# CLOSED · Drifting phase and unequal losses on the same schedule

## Record check

[1016](../phase-1016-unknown-phase-loss-test/FINAL-MEMO.md) routes 1016-1 and 1016-2 reopen for physical deviations. [774](../phase-774-symmetrized-analyzers/FINAL-MEMO.md) SYA1 used physical assignment switches. Here the even-number penalty needs a separate correction, and the unknown phase requires a randomized pilot. [Design](DESIGN.md), [search](bibliography/), [arithmetic](checks/drift.py), [receipt](experiments/drift.txt). Budget and box selected during analysis. No observed data or priority clearance.

## DPT1 · PROVED · Model and exact effect of switches

Retain the UPL1 source with r=0.38, [1014](../phase-1014-continuous-pair-witness/FINAL-MEMO.md) capture κ=0.98 and fresh pairs. On every trial the source phase is within 0.02 radians on the circle of a fixed unknown φ₀. The two detector efficiencies on each arm are μ±s with μ in [0.80,0.84] and |s|≤0.15, possibly different between arms. Phase and detector values can be jointly history-dependent but are fixed before fresh assignments and settings. Assume conditional independent Bernoulli losses after ideal rotations, no dark counts, exact capture and independent fair physical swaps of the two output assignments on each arm followed by label restoration. Count all absences. This replaces the additive event errors of UPL with the specified physical deviations. No additional setting-dependent errors are granted.

With one source particle on each side, each arm sees exactly a sign-independent effective detection probability u or v in [l,h]=[0.784,0.8232] after capture and switching. The arms thin independently conditional on the prechoice variables. If those variables are randomized, pointwise bounds below average over them. Software relabeling alone cannot ensure this property: a particle always routed to detector one would still survive at its original efficiency.

## DPT2 · PROVED · Paid phase tracking

Use 17000 pilot trials choosing −XX or −XY with independent equal probability each time. Record a two-vector with twice the signed product in the selected coordinate and zero elsewhere. Its conditional mean before the choice is Cuv times the phase unit vector, C=2r/(1+r²). Each coordinate has conditional second moment at most 2h² since the squared product is the joint detection indicator. The centered increment has magnitude ≤3. These statements hold with the filtration revealing each trial's nuisance before its choice, or by averaging conditional on past records. Randomization keeps both coordinates on the same gain scale even with systematic temporal drift.

Normalize the sample average to estimate the direction of φ₀ with any unit fallback. Let V=C l². The average conditional mean differs from the central unit vector times the average gain by at most 0.02 times that gain, pathwise. The RMS norm of the averaged martingale fluctuation is at most √(4h²/17000)<0.0127. Normalization therefore gives expected chord error at most 2(0.02+0.0127/V)<0.103. This estimates a center within a drift tolerance, not each future phase.

For a centered increment of absolute value ≤3 and variance ≤B=2h², expanding its exponential at 0<λ<1 gives conditional moment ≤exp(Bλ²/[2(1−λ)]), using j!≥2·3^(j−2) for j≥2. Iteration at λ=t/(B+t) bounds either averaged tail by exp(−17000 t²/[2(B+t)]). With t=0.036 the probability that any coordinate exceeds that fluctuation in absolute value is below 4/2500. Otherwise the sample vector is at relative distance ≤0.02+√2 t/V from the central ray's reference point. Its angular error is acute and has sine at most this number by projection. Adding any future drift of 0.02 still gives an acute angle with sine at most 0.04+√2 t/V < √(1−0.985²). Thus the corrected phase cosine is at least 0.985 throughout both remaining blocks.

## DPT3 · PROVED · Gaussian null correction

Use 4500 trials of the UPL2 signed product minus half the even indicator with independent fair choice of ZZ or −XX. Retain the trusted Gaussian null conditional on the prechoice efficiencies, allowing arbitrary occupations. Compare actual detectors to equal efficiencies μ within each arm, unchanged between choices on that trial. Such equal loss commutes with local rotations and preserves the Gaussian hull. UPL2 therefore bounds the comparison mean by zero.

For each ideal occupation string, swapping preserves the expected signed difference relative to equal loss, including zero mean on a local double. The product mean is unchanged by independence of the switches. Local expected count parity agrees on local totals zero or one. On a double it changes from (1−2μ)² to (1−2μ)²−4s². Total parity is the product of the two conditional parities. Telescoping and using modulus at most one bounds its change by 4(s_A²+s_B²). Since the score subtracts (1+parity)/4, the Gaussian null mean is at most 0.045. This argument applies by averaging the ideal occupation distribution for each setting.

On the good pilot event the target mean is at least [0.985 V−(1−l)²]/2>0.165. Use threshold 0.105. The range has length two and both margins are ≥0.06, so conditional Hoeffding gives false alarm and good-pilot miss below 1/3000 each.

## DPT4 · PROVED · Local null and coupled drift

Use 78500 trials of the UPL3 score with unchanged rays a=−0.11,b=0.55, setting probabilities, and betting fraction λ=0.014. Reject for terminal product ≥40. Under arbitrary local acceptance with free choices, even without trusting the efficiency box, false alarm is ≤1/40 by the same pointwise answer-table inequality. The switches are private local randomization.

Let J(x,y,c) denote the UPL3 ideal joint expression with unit transmission and cosine c. Put A=(a²+r²)/[(1+a²)(1+r²)]. On the good pilot event the positive event probability is at least uv J(a,a,1). The cross events have probabilities at most uA−uv J(a,b,0.985) and vA−uv J(a,b,0.985). The final negative event has probability at most uv J(b,b,0.985). The *same* prechoice efficiencies govern all four alternatives. Consequently the conditional reciprocal betting factor is at most 1−λ[uv D−(u+v)L], where

    D=J(a,a,1)/(1+λ/0.36)+2J(a,b,0.985)/(1−λ/0.24)−J(b,b,0.985)/(1−λ/0.16),
    L=A/(1−λ/0.24).

Since lD>L the bracket increases in each efficiency. Its minimum is l²D−2lL. Thus the conditional miss is below 40/2400 by the reciprocal argument and exact receipt. Taking separate worst settings with incompatible gains would lose this guarantee.

## DPT5 · PROVED · Interpretation

Require both rejections. The union-null false alarm is at most 0.025 by containment, and the target miss probability is below 4/2500+1/3000+40/2400<0.019. Trials total 100000 pairs. The two nulls retain distinct causal and analyzer assumptions. The 0.02 bound is relative to a fixed center across the experiment, not a per-step drift allowance. No state purity drift, dark current, basis leakage, switching transients or mode-dependent capture were certified. Next price the error of the physical swaps and analyzer isolation before claiming a device-level advantage.
