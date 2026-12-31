# CLOSED · Which phase memory survives counting?
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1496-4 and 1499-4. Post-design extensions include exact correlated sign simulation and a finite-budget separation. Keep a=.4, g in [.992,1], t=a√g and τ=√t. Use [1496](../phase-1496-reference-channel/FINAL-MEMO.md) finite-aperture lines, fresh unknown incident baths, four fixed-charge bonding probes per aperture (two transmitted electrons in expectation), protected bypass apart from the stated phase error, and balanced passive output mixing. This changes the projected fixed transmitted charge of 1499. The parameter is absolute survival, not disk phase.

## PM1500A · PROVED · Exact classical experiment
On m orbital uses consider exogenous phase signs Z_i=±1 with arbitrary joint law independent of the probe and bath, inaccessible except through the outputs. First impose each phase on the transmitted mode after encoding before the channel, with no access between. Allow arbitrary ancillas, inputs and causal controls across apertures. In this model the minimax experiment for loss on g (or on g and the sign law) is the classical vector

    Y_i=Z_i (U_i+V_i)/2,

where all U_i,V_i are independent signs with mean τ independent of Z. Indeed for bonding probes Y is the observed bonding minus antibonding count at each orbital. Conditional on Z the stabilizer expansion in 1496 A multiplies both sign means at site i by Z_i and all joint moments factor. This holds independently of bath correlations. Conversely on the tracial effective subfamily of 1496 B the channel conditionally simulates independent Majorana reflections whose two signs at i are both multiplied by Z_i. Given Y_i=0 the two possible orders are equiprobable independently of all Z and all other orders. Nonzero Y_i specifies both signs. Thus Y simulates the entire sign array and hence any protocol by a parameter-independent randomization. This is a minimax statement using a least-favourable bath, not an assertion for each known bath.

If the signs instead hit the bypass, the identical result holds for the **fixed bonding preparation** and arbitrary downstream measurements. Within each prepared one-electron pair moving a sign between arms changes only a global phase. The tracial-path simulator can therefore be applied to these fixed inputs. This does not give a converse for arbitrary alternative encodings of a noisy bypass.

## PM1500B · PROVED · Known sign laws and the role of correlations
Write B_i=|Y_i|. These flags are independent Bernoulli variables of mean p=(1+t)/2. Given the active set S of nonzero outcomes, the remaining signs have moments

    E[∏_{i∈D} Y_i | S]= h^|D| E[∏_{i∈D} Z_i],    D⊆S,    h=2√t/(1+t).

This follows by conditioning independent clean pairs on agreement. For a known fixed sign law, the Fisher information for t is m/(1−t²) from the flags plus the expected conditional sign information by conditional score centering. The additional term vanishes exactly for independent fair signs. Indeed the subset moments determine every probability by expanding products of sign indicators. If a nonempty moment is nonzero its derivative after multiplication by h^|D| is nonzero since h'>0. The all-active event has positive probability and conditional probabilities have full support. Conversely all nonempty moments zero means the uniform law. Thus even with every one-site mean zero, any known correlation in a fixed repeated block improves local information. No uniform gain in growing block size is inferred.

For independent fair signs flags alone remain, giving sharp limiting N-scaled minimax price 21/4 by the agreement experiment and prior bound of 1497 A,C (four orbitals per aperture). Even with nonzero mean visibility, unknown iid sign mean v in an interval with interior gives the same global minimax constant. For the lower bound vary v locally so v h(t) stays constant around an interior v and interior g. Conditional signs then supply no information along this path. Apply the same shrinking prior and approach g=1. The flag estimator supplies the upper bound. A calibrated visibility and an unknown visibility are different resources.

## PM1500C · PROVED · Arbitrary shared flips need no phase estimate
Allow one unknown common sign per block of L apertures, even a deterministic sequence of them. Let n=8L and W twice the sum of observed count differences in one block. Then W² is the square of the sum of n independent clean signs. The statistic

    T=(W²−n)/(n(n−1))

averages distinct pair products, with mean t and variance [4(n−2)t(1−t)+2(1−t²)]/[n(n−1)] by overlapping subsets. The sign cancels pathwise. In fact |W| per block is minimax sufficient for arbitrary shared flips: in the converse choose independent fair block flips, so the probability of any ordered sign pattern depends only on its absolute sum. Uniform randomization within that level reconstructs the label array. In the forward protocol absolute sums have the same law for every allowed sequence. This uses no measurement across apertures, only classical accumulation. The model assumes genuine shared binary phases, not arbitrary continuous phase diffusion.

For independent clean samples average T over blocks, project to the admissible t interval and map to g with Lipschitz constant 5. For N divisible by L the risk times N is at most

    25 L [4(n−2)·.24+2(1−.398²)]/[n(n−1)].

At L=1 this is 930399/280000 < 3.323. For L growing and dividing N the upper bound tends to 3, matching the clean protected lower bound because the zero-error sequence is allowed. In contrast each fixed L loses positive information relative to clean signs by the complementary-pattern score variance in 1499 D. For independent fair block flips and for independent fair site flips every single-site phase average is zero.

## PM1500D · PROVED · Strict separation at 100000 apertures
For L=1 use center t₀=.399198 and radius d=.000802, covering the true t interval by squaring endpoints. Let V=930399/(280000·25) bound the single-aperture variance. Weight the mean T by d²/(d²+V/N) and the center by the remainder. Clip to the allowed t interval and map to g. Relative to midpoint risk R₀=.004² the worst ratio is at most

    25 / [(N/V+1/d²) R₀] < .678.

For independent fair site flips even the optimal rule has ratio at least 56499/81499 > .69 by the two-point argument of 1497 C applied directly to the four Bernoulli flags. The same lower bound applies to the clean fresh-probe class there. These are bounds on calibration risk, not observed success rates. The [rational verification](experiments/) checks the comparison and enumerates short sign records.

## Decision
At identical zero one-site visibility the two noise architectures have strictly different optimal risks. The shared error leaves measurable even correlations; the independent error removes them. This establishes an operational distinction with a passive readout, without pricing an ideal coherent reference as free in the original disk task. Next test continuous common phases and finite drift during the readout. The unassisted non-Slater problem, hardware and priority remain open.
