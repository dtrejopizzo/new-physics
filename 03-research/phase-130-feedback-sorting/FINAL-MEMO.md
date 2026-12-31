# CLOSED · Feedback from a thermal register

## Record check

[Control class](../phase-129-interface-spectrum/FINAL-MEMO.md), [release](../phase-128-switching-work/FINAL-MEMO.md), [sources](bibliography/). Route 129-2 reopens with outcome-dependent selection. Priority OPEN.

## FBS1 · PROVED · One bit cannot suffice on fair inputs

Take any finite number n≥2 of independent fair degenerate modes. Permit a first instrument with at most two recorded outcomes whose nonselective channel preserves the maximally mixed state, then a number conserving quadratic processor chosen by that outcome. All fair auxiliaries count among the n modes. The output is a fixed occupation difference. With normalized trace τ, the unnormalized branches are E/2^n and (I−E)/2^n for an effect E. Pulling the two readouts back gives Z₁,Z₂, each a difference of occupations of orthogonal modes. Thus

    b = τ(E(Z₁−Z₂)) ≤ τ((Z₁−Z₂)₊) ≤ 1/2.

The first inequality follows by diagonalization. For the second, maximize separately over effects on each summand. Each positive part has normalized trace 1/4 by unitary invariance and independent fair occupations. Measuring whether the first pair is reversed and swapping precisely then attains 1/2. This excludes hidden reset channels and additional adaptive decisions.

## FBS2 · PROVED · Three decisions suffice

For three fair modes in a cycle label the edges (1,2),(2,3),(3,1) by 0,1,2. Every nonconstant binary string has exactly one directed 10 edge. Measure its label, assigning constant strings label zero. This is a diagonal projective measurement with three outcomes. Cyclically route the selected edge to the output pair. The six nonconstant strings contribute one and the others zero. Thus b=3/4, maximal on three modes for charge preserving operations since empty and full sectors contribute zero. Together with FBS1 this proves minimality of three branch labels to exceed 0.656 in the specified fair-input class. The label measurement is a joint Boolean operation. Quadratic routing alone does not implement it.

## FBS3 · PROVED · Noisy finite-gap reset model

Give a controller three classical energy levels (0,G,G), G=ln 200, initially Gibbs at the same temperature. Isolate and lower the excited levels to zero, extracting or discarding the available work. Add the edge label modulo three to this memory, leaving the input intact. This reversible permutation at zero bare energy implements a noisy record without extra scratch bits in the abstract control model. Route by that record. Correct with probability 100/101 independently of the input, it gives b≥(75−1)/101=74/101 since the erroneous output is at least −1. Release on the independent zero-carrier CAL1 leads, giving contrast ≥0.999·74/101>0.731. The release rows correspond to real envelopes with zero carrier, and no incident thermal filtering is needed. For the input noise component of the output row the second moment is δπ²/L². Stored fair inputs cost zero spectral moment.

Erase blindly by equilibrating at zero and raising both excited energies to G in 100 equal isolated steps with fresh Gibbs equilibration after each step. Exact equilibration can be modeled by swapping with a fresh matching three-level bath system at each step. The mean work is the left sum for the decreasing function 2/(exp(x)+2) on [0,G]. Its excess over the integral is at most G/100 by telescoping. Hence work is below ln 3+0.06<1.16, including restoration to the original Gibbs state (ln 3<1.1 and G<6 follow by exponential series). The two release switches add below 0.00028 by SWK2–3. Blind restoration of zero-energy modes uses fresh fair swaps. No trial is rejected.

## FBS4 · NO-GO · Spectral access and bare work alone

The resulting contrast exceeds even the upper 0.656 for the specified quartic construction under the 1.70 cap. This defeats its extension to this feedback class. It does not contradict ISP3, nor establish a free implementation of a nonlinear occupation sensor. The apparatus uses an explicit gapped classical bath resource, with no bound on reset time or gate complexity. Charge, temperature, spectral access of the electronic inputs and mean work alone do not describe that resource. Neither the contrast nor its preparation proves a many-body phase witness. Next distinguish a genuine signal-information gain from a reference that can be prepared independently of the signal.
