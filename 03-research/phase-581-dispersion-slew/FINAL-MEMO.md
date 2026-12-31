# CLOSED · Sharp serialized ramp budget

## Record check

[580-1](../phase-580-two-pulse-confinement/FINAL-MEMO.md) reopens for finite slew. [Search](bibliography/README.md). The split of overhead below is a post-design engineering choice. No priority claim.

## DSR1 · PROVED · Exact frontier for independent slots

Use [CPQ](../phase-572-charge-parity-query/FINAL-MEMO.md) with the common free kinetic term always present. In delay slot i multiply the extra kinetic term and the offset −16 by the same absolutely continuous scalar s, zero at both endpoints, between zero and one and with essential derivative bound v>0. Other gates are off. Write A=2π·2^i/2²¹ for the desired nominal area. The global ideal adds phase exp(−iu∫s) on the switched rail. Agreement for an interval of u forces ∫s=A by differentiating the relative phase. This is an exact slot implementation criterion, stronger than agreement of final decision probabilities.

For duration L every waveform lies below min(vt,1,v(L−t)). The envelope itself is admissible. Its integral is vL²/4 through L=2/v and L−1/v thereafter. Scaling down realizes all smaller areas. Inverting gives minimum duration

    L*(A,v) = 2√(A/v) if Av≤1, otherwise A+1/v.

Equality forces the envelope everywhere by continuity and nonnegative difference. In particular retaining duration A is impossible at any finite slew. With nominal extra time H>0 the minimum slew is 4A/(A+H)² for A≤H and 1/H otherwise, by the same inversion. The first branch increases to 1/H. For arbitrary slot allowances take the largest of these thresholds. For pooled time take the sum of minimum durations since the slots are disjoint and padding at zero is free of extra phase. Neither test requires forcing the short slots to reach full amplitude.

## DSR2 · PROVED · Confined propagation survives waveform shaping

Use the TPC2 mask m and p=−i∂x. During a slot the localized rail operator is

    H_s = p(1+s m)p/64 −16s m

on H² by the LDW1 flux proof. Local Hamiltonians at different times need not commute. To justify the evolution, use piecewise constant samples along partitions of mesh tending to zero. The norms ‖(H_s+17)ψ‖ are uniformly equivalent to H² norms: the lower form bound controls ψ and its first derivative by this norm, and solving for the second derivative uses 1+s m≥1 and bounded m'. The upper bound follows by expansion. At a sample change the graph norm therefore grows by at most a factor 1+C|Δs| for a fixed C, while constant segments preserve it. Products are uniformly H² bounded by the initial norm times a constant times exp(C Var s). Duhamel between two products on H² data now bounds their L² difference by a fixed multiple of L times uniform waveform difference times the input H² norm. Density and the identical reverse argument give strong unitary limits in both directions. The weak equation follows by testing the integrated equation on H² and taking limits. This construction also works with spectators by tensor extension.

Compare each sampled product against the ideal global product at the same samples. Every exterior discrepancy in LDW1 is multiplied by a number in [0,1]. The propagation budget uses common elapsed time plus integrated extra dispersion, since the momentum-dependent part of an ideal flight is diagonal with coefficients equal to those times. The same holds backwards. Taking limits retains the TPC2 bounds whenever these budgets have strict slack. This argument only equates areas in the extended reference.

## DSR3 · CONDITIONAL · Clock and resource ledger

Take H=5·10⁸ nominal graph time units per slot, half of [SCB2](../phase-567-streaming-clock-budget/FINAL-MEMO.md)'s overhead. Then v*=2·10⁻⁹ per graph time is necessary and sufficient for the exact nominal task. Use minimum durations at v* and pad to A+H. There are 48 triangular slots and 10 trapezoids. This prices the dimensionless switch fraction. Offset slew is 16 times this rate and kinetic coefficient slew is 1/64 times it on the plateau.

Assume common temporal dilation 1+c with |c|≤10⁻⁷ over all padded delay slots, synchronized carrier and fixed peak amplitudes. Areas become (1+c)A as required by SCB1. Worst physical slew in these same units is v*/(1−10⁻⁷). Reserve at most H−50 actual units per round for everything else including both screens in aggregate, so even stretched padding fits 10⁹ per round. Require the other controls to meet TPC3 accuracy and timing. The [check](checks/slew.py) uses the alternating arctangent series in Machin's identity and rational bounds. Even charging H for other work the [duration](experiments/slew.txt) stays below 921554502345. Counting each ideal extra area again stays below 2·10¹² for either propagation direction. Hence the TPC3 statistical guarantees persist under these hypotheses.

## OPEN

The slot frontier is not a detector bandwidth in hertz. It assumes precise synchronized areas, allows corners and leaves register compilation unpriced within the residual allowance. Determine the cost of independent area errors after removing the best common clock, including whether binary timing weights amplify calibration errors.
