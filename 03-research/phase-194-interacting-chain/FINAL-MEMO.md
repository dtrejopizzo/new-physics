# CLOSED · A four-site chain with diagonal interactions

## Record check

[Smooth control and risk](../phase-193-smooth-rail-echo/FINAL-MEMO.md), [general channel gain](../phase-179-flat-slater/FINAL-MEMO.md), [literature](bibliography/), [sequence](experiments/chain.txt). Route 193-1 reopens with nearest-neighbor controls and interaction drift. Priority OPEN.

## ISC1 · PROVED · Cancellation through a finite swap

On the two-electron sector of four sites use an arbitrary diagonal drift in angular frequency units, e.g.

    D_raw(t)=Σ_i ξ_i(t)n_i + Σ_{i<j} U_ij(t)n_i n_j.

Subtract its normalized sector trace to get D. Assume ||D||≤A and operator Lipschitz constant B. This permits interactions between any two occupied sites. The controls have only neighboring hopping and local potentials. In one-body space write S_j for exchanging neighboring sites j,j+1. Use generator

    G_j=π(I−S_j)/2 − π I/2.

Its norm is π/2, with off-diagonal hopping only on the active bond. The uniform subtraction is a harmless charge phase. For width w multiply G_j by 2 sin²(πt/w)/w. A completed pulse gives i S_j, and a partial one is, up to phase, exp(−iθ(I−S_j)/2) for accumulated angle θ from 0 to π. On the two-electron sector use the exterior square for ideal pulses and the actual interacting Schrödinger propagator for the perturbed evolution. No exterior-power assumption is made about that perturbed evolution.

Traverse the 72 directed edges (g,j) from g to S_j g on the 24 permutations, starting and ending at identity. Each vertex has three entering and three leaving edges. Adjacent swaps generate the permutations by sorting. The [program](checks/chain.py) constructs and checks an explicit tour. Follow it by the negative time reverse, for 144 pulses per cycle.

Freeze D. At fixed local time in a j pulse the partial swap preserves diagonal entries as a subspace of populations only at endpoints. In the interior its conjugation of D consists of a diagonal plus purely imaginary antisymmetric terms between strings exchanged by S_j. Indeed strings with neither or both active sites occupied acquire only phases. In each singly occupied bond block the unitary is a common phase times cos(θ/2) I + i sin(θ/2) X, with X exchanging the two strings. The adjacent-site exchange has no intervening fermionic sign there. Thus conjugation of a real diagonal has the stated form.

Sum over starting vertices g for this j. The ideal propagator is the partial pulse times the starting permutation up to phase. The diagonal averages to zero by transitivity on the six strings and trace centering. Each imaginary term cancels between g and S_j g since conjugation by the completed swap reverses the two strings with equal ordering signs. The [check](checks/chain.py) enumerates those signs. Therefore the frozen interaction-picture integral vanishes even during the switches. The reverse path removes the second-order term by SRE1 symmetry.

## ISC2 · CONDITIONAL · Finite drift and thermal comparison

For R cycles of total duration Δ, the same ordered integral and midpoint argument as SRE1 now bounds the two-electron propagator itself, up to a scalar, by distance

    e=(AΔ)^3/(6R²)+BΔ²/(4R)

from identity. In SRE2 replace 2e by e in the vector distance. For e≤1 this gives real contrast at least 1−2e² by bounding the real diagonal amplitudes below by 1−e²/2 and imaginary parts in modulus by e. Arbitrarily complete the controls by their number-preserving physical action on lower charge sectors. The vacuum analysis only uses no-loss successes, and thermal transfer compares the entire instrument.

Take Δ=8192/Ω, R=1, AΔ≤0.7 and BΔ²≤0.1. The peak one-body drive norm is at most π/w and its derivative at most π²/w², below 0.056 Ω and 0.0031 Ω² respectively. These are smooth amplitude and slew bounds, not hard spectral cutoffs. The [receipt](experiments/chain.txt) yields e≤493/6000 and applies SRE3 with u=e² to give disk risk at most 561 millionths against the classical worst risk above 869 millionths. The same 100000 packet budget and 47500 required successful pairs apply. The different drift condition precludes ranking the two controllers by these ceilings alone.

This is a conditional chain design with signed hopping, controlled site energies and trusted readout. It covers diagonal density interactions during storage only. It does not establish that an interacting chiral input sea is quasifree or that the hardware can deliver these pulses. Off-diagonal uncontrolled hopping can survive the permutation average, for example a uniform all-to-all one-body hopping matrix commutes with every S_j. Next test controls that also average coherent hopping errors.
