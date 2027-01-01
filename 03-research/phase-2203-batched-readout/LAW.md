# Parallel interrogation with one feedback decision
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SQ2202E–H](../phase-2202-sequential-budget/LAW.md), [RS2201F–H](../phase-2201-raw-signs/LAW.md). Internal derivation, priority open.

## BR2203A · CONDITIONAL · Resource model
Retain all SQ2202E assumptions including independent pairs, mask-independent late and X reads, sign-symmetric channels, and stable nondemolition targets except for the specified jumps. Require up to four independent pointer channels per bank with the same conditional vote envelopes even when read together. Each batch can be generated on demand. Count pointers launched, not reserved. Allow four simultaneous banks early (two spectator and two X), two late. A common drive failure is outside this model.

## BR2203B · PROVED · Parallel implementation in the ideal control model
For a target projection P let the controlled generators be P tensor h_i(t) on disjoint pointer rails, with even rail operators and no residual target drift. Distinct generators commute at every pair of times by P²=P and rail commutation. The product of the individual propagators solves the summed evolution by differentiation. On either target sector it therefore gives product outputs for product inputs. Tracing a coherent target removes cross-sector terms since P(1−P)=0. Thus simultaneous writes implement the same conditional counting law as serial writes on a fixed sector. This argument does not protect against shared noise or jumps during a batch.

## BR2203C · PROVED · Decision kernel
Use j=4 for spectator banks and j=3 for orbital X. Accept a unanimous signed first batch of j votes immediately. Otherwise launch four additional pointers and accept only if the pooled signed margin has magnitude at least j. Blanks count zero. The decision ordered negative, abstain, positive is coordinatewise increasing because both early decisions are extremal and all remaining decisions threshold a sum. Hence on constant targets the true-directed worst walk has probabilities t=.99³×.95, w=.005 and 1−t−w for +1,−1,0 by sequential uniform coupling. The replay encodes early decisions as absorbing ±100. As in SQ2202 add .01 to X non-success alone for pre-read erasure.

## BR2203D · PROVED · Budget
The first j votes all succeed with probability at least t^j by conditioning. With R=.95, c=5/100000, the expected uncapped cost per pair is bounded by

    (2+2R)[4+4(1−t⁴)] + 2[3+4(1−t³)] + 48c.

The last term charges every jump pair in full by the Poisson union bound. Independent costs lie in [0,48]. With N=100000, mean bound m, Hoeffding gives overflow probability at most exp(−2N(28.1−m)²/48²) below 1/20000. Abort without rejection before launching any batch exceeding the remaining global allowance.

## BR2203E · CONDITIONAL · Clock
Each window lasts D_phys/100. Two equal slots allow pulse plus feedback delay up to D_phys/200. At fixed shape and negligible feedback, per-channel peak and slew requirements relative to ten slots scale by 1/5 and 1/25. More generally the pulse must fit D_phys/200 minus feedback and exceed the hardware minimum. Keep κF≤.01 for storage and νW≤.01 for X waiting as in SQ2202H. Slower pulses must still meet the transfer envelope. Up to sixteen early lanes and eight late lanes are required. A controller with only serial writes cannot claim this timing gain.

## BR2203F · PROVED · Risk transfer
Apply exactly the uncapped trigger, parity selection and randomization of SQ2202E,G. Only terminal bank reports enter. Their sign symmetry and the independence of late and X banks from the retention mask under the null preserve the minority allocation. For constant targets the four error bounds in C replace SQ2202F. On jump pairs only unaffected windows must be correct for a gap trigger. Edge jumps are charged in full on paths without another decisive trigger. Thus every term in SQ2202G remains valid with these replacements and D's overflow allowance. Aborting can only reduce size. The visible-only upper bound is unchanged.

## BR2203G · PROVED · Limits of marginal calibration
For example draw one common wrong-sign bit with probability .005 per bank and copy the resulting vote into every lane. Every individual vote satisfies the marginal bounds. A unanimous wrong first batch now has probability .005, exceeding the certified independent error by orders of magnitude. The conditional bounds therefore require independent checks of cross-talk.

## BR2203H · NUMERICAL · Finite comparison
[Exact calculation](checks/control.py), [output](experiments/control.txt). At size .05 the two pure endpoints have power at least .992051 versus an ideal visible-only upper .991808 for this parity experiment. These are bounds, not a ranking against sequential power. The hard cap rises by 410000 over SQ2202. Post-design trials used eight votes for both types (cap 2990000, lower .992053), then seven each (cap 2700000, lower .991752, inconclusive), then eight and seven respectively to fit four lanes. Reproduce the trials by replacing j+4 with 8 or 7 and second batch lengths in the mean with (4,5) or (3,4), setting cap accordingly and retaining k=8 for the first or k=7 for the second. The second fails the final assertion. No optimality, macroscopic gain, hardware feasibility or continuous reconstruction conclusion follows.
