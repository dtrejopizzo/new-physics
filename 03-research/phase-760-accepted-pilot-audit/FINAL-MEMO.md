# CLOSED · Operational audit versus identification of the loss cap

## Record check

[759](../phase-759-fading-access/FINAL-MEMO.md) assumes control tolerances and bounded latent transmission. Replace the active tolerances by an in-run error test and challenge identifiability of the passive cap separately. [Search limits](bibliography/README.md), [exact check](checks/audit.py), [receipt](experiments/audit.txt). Allocations, failure threshold and counterexample nodes are post-design. No data were collected.

## APA1 · CONDITIONAL · Hidden pilots under exogenous drift

Assume fresh six-electron trials, a fixed nominal binary receiver, trusted input rotations and a known positive eigenstate pilot. Allow any trial-dependent qubit POVM yielding a sign or failure. Its success effect must be scalar on the input qubit, as with the nonempty subset in FAB1. The schedule may be correlated across trials but must be exogenous, independent of the role permutation and private randomness. Conditional on it trials reset and the apparatus cannot distinguish pilot and data except through the input state. No assumption of independent errors after conditioning on the number of observed errors is needed.

For coordinate x or y rotate that axis onto Z. For pilots supply +Z. Randomize by an independent uniform Pauli after preparation and undo the sign with which that Pauli conjugates Z. Conditional on success write the pre-randomization signed effect as cI+v·σ. Averaging the corrected effect removes the identity and both transverse components and retains v_z Z by the four conjugation signs. Thus for any desired coordinate t the accepted bit has mean v_z t. Equivalently generate a latent sign of mean v_z times an independent ideal sign of mean t. For a pilot the ideal sign is +1. This is a classical representation of these particular outcome laws. The randomization needs trusted operations outside the receiver under audit.

Draw a secret uniform permutation of 4000 pilot, 17500 x and 17500 y roles. Attempt the next role until any click, using fresh inputs and fresh randomization on each retry. Stop at K=39000 successes or 100000 total attempts. If short, abstain. All failed attempts cost full shots. In particular 4000 accepted pilots may consume more than 4000 preparations. Under the scalar-success condition the success path and latent sign population can be drawn before the permutation. This includes conditioning on reaching K. Under the FAB1 two-block exposure promise the expected total count conditional on the schedule exceeds 40168 by the chord bound. The probability of shortage is below .000001: the exponential lower-tail bound exp(−(40168−39000)²/(2·40168)) follows by multiplying Bernoulli generating functions and applying Markov with exponent −(40168−39000)/40168 using exp(−u)≤1−u+u²/2. The exponent magnitude exceeds 16 and exp(1)>5/2. This exposure promise is not needed for validity on a completed run.

## APA2 · PROVED · A selective risk certificate

Pass if at most six accepted pilot signs are negative. Given a population of M negative signs among K, their pilot count is hypergeometric. More than 140 negative data signs requires M≥141. The probability of passing in that event is bounded by the lower tail at M=141 since adding a negative mark can only increase the sampled count. Explicitly the joint probability of pass and more than 140 hidden negatives is at most

    Σ_{j=0}^6 choose(141,j) choose(39000−141,4000−j) / choose(39000,4000) < .007901.

Conversely with at most 20 total negative signs, conditional on completion, passage has probability above .997247 by the same coupling and the exact tail at 20. No such power is asserted for an arbitrary device.

Condition on the latent population and the chosen pilot subset, leaving the data partition random. If at most 140 negatives remain, their fraction among 35000 data roles is at most ε=.004. The residual mean gain g lies in [1−2ε,1]. Estimate both coordinates by the respective mean signs divided by 1−ε and project onto the disk. Each unscaled sample mean has expectation g t and variance at most 1/17500. Indeed, conditional on selected latent signs the independent ideal signs contribute (1−t²)/17500. Sampling latent signs without replacement contributes at most t²/17500 since two different sampled values have covariance minus the population variance divided by 34999. Squared coordinate biases sum to at most ε²/(1−ε)² by the disk constraint. Projection cannot increase distance. The resulting bound on conditional total squared risk is

    (2/17500+ε²)/(1−ε)² = 19/144669 < .000132.

The probability of issuing this certificate when its latent sufficient condition fails is below .008 over the sampling design. This is not an error probability conditional on passing, a bound on every realized reconstruction, or an unconditional minimax guarantee. Abstentions are not assigned zero risk. The number is smaller than the passive floor in FAB2, but the two risk statements have different conditioning. Do not infer a certified minimax separation from this audit.

## APA3 · NO-GO · Six-particle records cannot certify the cap

Even with perfect controls consider iid common per-shot transmissions Q_j=.09+.005 j, j=0,...,7. Model A draws only even indices with probabilities choose(7,j)/64 and model B only odd with the same formula. The binomial sums over either parity are 64. Every shot meets the lower exposure bound. A never exceeds .12, while B reaches .125 with probability 1/64.

For any polynomial of degree at most six its seventh forward difference vanishes, since one difference reduces the degree. Hence the two mixture laws have identical moments through order six. Conditional on any ideal six-electron occupation string, every particular survivor pattern of size k has probability Q^k(1−Q)^(6−k). Thus the entire thinned occupation law agrees, including all empty and failed attempts, all labels, arbitrary classical postprocessing and any adaptive choice of next preparation or pre-loss processing preserving six particles. This follows inductively by equality of the conditional next-record laws for each history. Even retaining quantum survivors cannot distinguish the models with fixed six-particle input and uniform loss: the vacuum dilation expansion indexed by lost modes multiplies each term losing l particles by Q^((6−l)/2)(1−Q)^(l/2), and tracing the lost modes squares these factors. No measurement of the loss environment is granted.

An audit claiming Q≤.12 with false certification probability at most α under B must certify with probability at most α under A. The obstruction is exact for iid unobserved fading. It does not assert that FAB2 fails under B. A seventh synchronized probe would separate this pair in principle by the all-survival probability, but a nonzero moment difference alone does not guarantee a feasible test. Independent telemetry or a bound expressed directly in observable moments is needed.

Next replace the peak-transmission premise with a passive comparison based on identifiable loss statistics, checking whether collective mixing across independently fading shots invalidates such a replacement.
