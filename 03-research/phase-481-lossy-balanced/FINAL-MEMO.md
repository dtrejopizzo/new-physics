# CLOSED · Missed tags and lossy balanced counts

## Record check

[480-1](../phase-480-bounded-clock-drift/FINAL-MEMO.md) reopens with two distinct loss mechanisms. [Search](bibliography/). Priority OPEN. The ramp, allocation and tested efficiencies are post-design. A trial overlap floor .663 exceeded the available bound and was discarded. The earlier two-harmonic gate is replaced by a trapezoid with a higher finite slew.

## LBC1 · PROVED · Conditional resource budget

Use BCD1–3 including the reference peak and slew promises, 15-tick total calibration displacement, 600-tick predictable readout shift, fresh thermal fields, unclipped real pulses and b=.0001. Allow 20400 attempts with an independent .8 probability of producing a direct tag per attempt, independent of its latent location. Use the first 16000 successes, abstaining on shortage. Conditioned on the success pattern the retained latent sample is iid from g². Bounded timing errors may still vary as in BCD1. Thus all selection and timing estimates there apply. The shortage probability is below 14 parts per billion by LBC2.

On each selected block of length L=.03 use a unit real trapezoid with ramps r=.0013 and height H=(L−4r/3)^(-1/2) between 5.947 and 6. The peak slope is below 4616 in unit-window coordinates. This is a gated finite-slew shape with spectral tails. For safe alignment the BCD2 integrated deficit D is at most 2L·4.111−.9984/4.111 using 4.109<A<4.111. The flat overlap is AH(L−r). The transmitted oriented overlap is at least

    AH(L−r) − 6D − A(6/r)(.00094)² − 1/9999 > .661.

Here the endpoint cone argument of BCD2 uses t+j=.00094 with j>t. The last term controls the replacement of g by h. The nominal thermal estimates and deterministic error bound .038165 are unchanged because the new tests only read signs.

Take 39800 attempts per block. Given the correct sign orientation, the lossless two occupations are independent Bernoulli variables with parameters (1±z)/2, z≥.00661. Indeed [BCT1](../phase-471-complete-balanced-counts/FINAL-MEMO.md) gives equal double and empty probabilities (1−z²)/4 by reality and thermal reflection, and AML2 gives the two single probabilities (1±z)²/4. Independently miss each occupied output with probability 1−η, without dark counts. No heralding is assumed here. Both parameters are multiplied by η, including on double occupations. Use the sign of the difference of total registered counts, bounding ties as errors.

Conditionally on each history the correctly oriented first count dominates a Bernoulli of parameter η(1+.00661)/2 and the second is dominated by one of parameter η(1−.00661)/2. Separate fresh uniform variates therefore bound the wrong-sign probability by P(X≤Y) for independent binomials of these respective parameters and size 39800. This remains valid under predictable relative shifts. A known pair of unequal efficiencies each ≥.90 can be reduced to .90 by independent software thinning with keep probabilities .90/η_i before scoring. Unknown imbalance is outside the model.

## LBC2 · PROVED · Integer enclosure

For a binomial of size n and probability a/(a+b), set the mass at floor((n+1)a/(a+b)) to one in relative units. Moving from i to i+1 multiplies mass by (n−i)a/((i+1)b), reversing uses its reciprocal. The [check](checks/loss.py) propagates integer lower and upper masses on scale 10^40 by floor and ceiling. Positivity preserves the enclosure at all indices. Divide upper event mass by lower total mass, using cumulative X upper masses at each Y for the two-variable event. No tail is truncated.

The [receipt](experiments/loss.txt) gives overlap floor in millionths, shortage ceiling in billionths and, per η, two-sign union and combined ceilings in millionths. At .90 the sign risk is below .092311. Adding shortage and the BCD ceilings .004839, .001089 and .000917 for unsafe selection, true-start miss and timing miss gives combined failure below .099156 on the translated availability family. This includes abstention, reference start error above .000230 and J error above .04. On the larger safety class the probability of returning an erroneous J is below .097150 by unsafe selection plus sign risk. The total attempt count is 20400+2·39800=100000. At .80 readout efficiency the combined upper bound .135585 is inconclusive for a .1 target.

## LBC3 · NO-GO · A detector efficiency is not a direct tag supply

In a calibration run with a single occupied writer and empty incident field, the [HTC1](../phase-466-hidden-thermal-cost/FINAL-MEMO.md) early emitted column is −√b h. Even perfect direct counting of that emission gives a tag with probability b and conditional density h². This follows by projecting the one-particle output onto the early field. Even granting an oracle converting each such success to a g² draw, 100000 attempts yield only ten expected tags. Markov bounds the probability of 16000 successes by 1/1600. Thermal background clicks cannot simply be counted as labeled writer emissions. This rules out that particular passive calibration supply, without excluding alternative couplings or joint measurements.

Independent missingness matters even with a nominal .8 success rate. For the nominal symmetric density erase the entire first .1 mass quantile and retain eight ninths of its complement. The rate is .8 but the first scan at the true start has zero chance of hits because its right end is at .000455 and its cumulative mass is ≤A²·.000455<.1. Thus rate alone does not imply BCD availability.

## OPEN

Can a tunable calibration coupling on an empty auxiliary channel generate enough usable samples with the same unknown waveform, including distortion, extra action, reset cost and losses? The conditional statistical budget is not a hardware demonstration.
