# CLOSED · The upstream phase is not identifiable from the stored record

## Record check

[708-1](../phase-708-matched-access-test/FINAL-MEMO.md) requests an equally priced adaptive comparison. [Search limits](bibliography/README.md). The prefix criterion and compactness test were added during analysis. [Exact checker](checks/relocate.py), [receipt](experiments/relocate.txt). The change of phase convention is elementary. No priority claim.

## PRL1 · PROVED · Same memory channel for every input

Use the one-field passive Markov model of [703](../phase-703-finite-strength-loader/FINAL-MEMO.md), separately in each rail. Compare the following experiments for a prescribed setting. In A an upstream phase m(t) of modulus one multiplies the incident field y before a fixed vector coupling b. In B the incident field reaches the loader unchanged and the vector coupling is c(t)=m(t)b(t). Memory initialization, clock, number of levels, output processing and choices of random seeds are otherwise identical.

In both experiments the equation for the internal amplitudes is

    x′=−bb* x/2 + b m y,

since cc*=bb*. With identical initial conditions every prefix has the same memory map. The two outgoing fields satisfy out_A=m out_B by the input-output equation. Thus the discarded field may differ. Memory annihilation operators pull back to identical CAR elements of memory plus input, and their products and norm limits do too. Every state on that algebra gives the same memory statistics, including external references, occupied seas, anomalous and non-Gaussian inputs. This does not require a unitary implementer of m in a particular infinite-sea representation. It applies to a prescribed one-body phase and linear capture, not an interacting scatterer or a memory reusing the outgoing field.

For fresh trials with the same conditional states and responses at each common history, induction gives identical joint record laws under every adaptive policy of A compiled in B. This is equality of experiments under a common specification, stronger than agreement of two risk bounds. In particular [699 MSP3](../phase-699-moving-spill/FINAL-MEMO.md) implies a nonzero mean sea excitation immediately before the loader on extreme settings of A. B has no such upstream drive, hence zero corresponding upstream excess over the bare sea. No statistic of the stored record distinguishes those mechanisms. B can still create excitations through its coupling.

## PRL2 · PROVED · Control cost under the frozen caps

Use the ten waveforms and line model of [698](../phase-698-causal-phase-line/FINAL-MEMO.md) with |m′|≤.801. A accepts commands in a fixed 24-level bank per rail during [−5,5] in units L. B uses a programmable complex vector command per bank with the same .001 lag, peak cap 18, integrated squared command cap 58 and no additional slew limit on the command. It stores ten choices of a common temporal phase multiplying the same bank vector, selected before loading. The same random label and schedule suffice. This comparison counts caps, not actual dissipated joules, waveform memory or fabrication complexity.

Write b for the nominal loader. From FSL2 the integrated action is below 24 log 10 <55.44 and the derivative norm in L² below 1415. Its proof also gives peak ||b||<14.2 and peak ||b′||≤2830 by the cubic maximum bound. The product rule now gives

    sup ||c|| <14.2,   sup ||c′|| <2842,   ||c′||₂ <1422.

The driven coupling therefore stays under the old 15 and 3000 caps. Since the endpoints vanish, the inverse pole command c+.001 c′ has squared integral below 55.44+.001²×1422² <58 and peak below 17.042. Both commands have zero end traces. No extra temporal aperture, memory levels, shots or output bits are needed. Action is unchanged exactly. Derivative costs need not be identical. A bound on simultaneous voltage quantization or on how quickly the ten vector programs can be selected is not part of these caps.

## PRL3 · CONDITIONAL · Matching nuisance without an oracle

Two comparisons must be distinguished.

1. For a specified phase line, PRL1 holds for every realized loading error if the B error is the A error multiplied by m. This maps the entire L² ball of radius 1/15000 onto itself. The command bound applies to the nominal program, with the same downstream coupling error model as FSL3. For unknown realized m this equality is pathwise and alone is not an implementable simulation rule.
2. For worst-case risk, compile only the nominal m₀ for lag .25 and transit .2. B needs no actual lag or transit estimate. For any B loading perturbation h in the allowed ball, its law is reproduced by A at nominal phase parameters and perturbation conjugate(m₀) h. Keep all other nuisance choices, including the input family, drift, imperfect routing, reset and readout, identical. This is an admissible A choice when the error ball is allowed per selected waveform, independently of unknown phase parameters. Equivalently, if a common error process across settings is required, impose the same common error before phase multiplication in B. Arbitrary independent B errors would then be a different comparison.

Consequently for the specified rectangular perturbation class and any loss, sup risk of the compiled B policy is at most sup risk of its A original, since every B law belongs to the A set. This holds for each admissible policy using the certified bank and ten settings, hence also for their minimax optima when B may choose any compiled policy. For [707](../phase-707-randomized-drift/FINAL-MEMO.md) it gives endpoint RMS below .099 ℏ/L for the energy shift with the same 100000 injections under its matching and movement promises. The same model bounds support both. A strict worst-case advantage of this A protocol over all such programmable capture receivers is excluded. Nothing here orders two devices with correlated, differently constrained command errors. The physically important resource is access to complex time-varying coupling. If only a permanently fixed loader is available, compilation may fail.

## PRL4 · PROVED · Limits of the equivalence

On the finite aperture let U be a unitary on scalar L². If both U and its inverse are causal on all prefixes, then U commutes with every prefix projection E: EU=EUE and EU*=EU*E give the two off-diagonal blocks zero. Differences and bounded monotone limits give commutation with all measurable set projections. Applying U to indicators gives U1_S=1_S U1. Norm preservation for each set forces |U1|=1 almost everywhere. Density of simple functions proves U is pointwise phase multiplication. Conversely every phase multiplier has both causality properties. This characterizes that reversible prefix class only. Matching terminal statistics of one bank may require much less.

Strictly energy-band-only linear capture cannot be substituted for finite-time coupling. Any nonzero finite-aperture row has an entire Fourier transform, so it has positive integrated weight on every open frequency interval, including the occupied half-line. There is even a uniform positive leakage floor for a scalar row with bounded H¹ norm on a fixed finite interval and L² norm bounded below by a positive constant. Indeed bounded derivatives imply a common square-root modulus of continuity by Cauchy–Schwarz, and the L² bound gives a common pointwise bound via a point no larger than the root mean square. Extract a uniformly convergent subsequence on the closed interval by compactness. After zero extension, Fourier unitarity preserves L² convergence. Vanishing occupied norm along the sequence would force a nonzero compactly supported limit with zero occupied norm, a contradiction. This provides no numerical lower bound. It does not preclude scores insensitive to occupied modes.

## OPEN

Compare an adaptive receiver with a fixed bank across settings and only post-capture rotations. Alternatively test an interaction whose conditional field transformation is not a scalar phase. The matched simulation removes an upstream mechanism as a necessary explanation but does not remove the filled background from either experiment.
