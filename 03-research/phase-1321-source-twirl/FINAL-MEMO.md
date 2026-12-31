# CLOSED · A private encoder for correlated sources

## Record check

[Coverage](bibliography/). CT1320C assumed independent small preparation errors. Instead isolate an upstream coherence by local randomization before the key enters. The source may be correlated across all six-mode registers. The trust boundary moves to the encoder and audit. DERIVED, priority OPEN.

## ST1321A · PROVED · Reduction to classical strings

Let A=111000, B=000111 in each ordered six-orbital Fock register. Allow an arbitrary joint density of all registers independent of the private coins, keys and receiver. No purifying system, other side information or returned signals pass from the source to the apparatus. The source commits before audit selection, or generates the same joint state without feedback. Register operations preserve parity and number. The fixed orbital ordering identifies the occupation words.

Set d=B−A. Draw the first five phase angles independently from fifth roots in angular notation and fix the sixth so d·θ=0 modulo 2π. Apply the one-body diagonal phases. Averaging preserves matrix unit |x〉〈y| exactly if e=x−y obeys e_i=e₆ d_i modulo five for i≤5. These are exact integer equalities since the differences are at most two in modulus. Only diagonal terms and the AB pair survive. Next randomly exchange A and B with probability one half by swapping the two triples in order. On their span the induced wedge swap has both coefficients +1. This dephases that block in the basis |±〉=(|A〉±|B〉)/√2 and elsewhere mixes only diagonal words.

Consequently averaging the hidden coins implements a measurement followed by preparation in an orthogonal basis: ± and all other occupation words, with classical permutation of some labels. Tensoring these local channels turns even an entangled source into a mixture of product strings. The coefficients are diagonal probabilities after local averaging, with no independence required among positions. Define x_i=±1 for the two coherent labels and zero otherwise. This is an analysis variable. No physical measurement of the source label is required.

## ST1321B · PROVED · Private challenge and collective null

For each science slot draw an independent PP1319 key and independent uniform permutation of the six orbitals. It sends the unordered AB pair to a uniform complementary pair j. Apply a diagonal one-orbital phase to realize the intended relative phase z_j in its prescribed orientation, correcting the wedge sign and possible reversal. Multiply this relative phase by an independent sign of mean .3 (positive probability 13/20). These phase shifts leave every other diagonal word invariant as a density. Hide all controls from the receiver.

For each fixed nonzero x_i the averaged state has uniform three-particle diagonal 1/20 and entry B_j,A_j equal to .3 x_i z_j/20 for every j. Indeed the pair probability is 1/10 and the conditional coherence is half the signed phase. For x_i=0 the uniform charge-sector mixture is independent of the key. Conditional on the entire classical string and the selected positions, the science messages are products. CT1320A–B apply separately to each factor: the sign can be absorbed in the report and a zero slot has weighted factor equal to the uniform sector mixture. Different fixed local charges merely change the number of contractions in the Slater argument. Even giving the passive apparatus the classical string as independent-of-key information does not increase the bound.

For 88000 science slots, ℓ¹ report budget one per slot and threshold .075, the collective passive upper tail is at most exp(−88000(.075−.0375)²/2)<10⁻²⁶. This remains true conditional on audit acceptance of positive probability because the bound holds for each string and subset and the audit uses no science keys. No audit quantum system is delivered to the receiver. No reset or memory cap for the passive arm is needed. The changed threshold supersedes .112 only for this design.

## ST1321C · PROVED · Hidden audit without replacement

Select 8000 of 96000 positions uniformly without replacement independently of the string. After A but before B, measure on these slots the exterior lift of the triple swap. Diagonalize it by three balanced pair mixers and output (−1) to the power of the total number of antisymmetric orbitals occupied. For the ± states the output equals their sign. Other words fixed by the swap can have nonzero expectation. To exclude these, first report zero whenever the total measured number is not three, using the same counts. No weight-three word is fixed since each pair would contribute zero or two. Thus the conditional mean equals x_i. Use ideal trusted local counts and fresh audit apparatus.

For a fixed string, equivalently pre-sample independent bounded audit outcomes on every site. More directly the moment generating function of the sampled sum is the average product of n=8000 distinct terms g_i=E exp(t outcome_i). This is at most the nth power of the population mean of g_i: replacing any two positive terms by their average preserves their sum and increases their product, hence cannot decrease the elementary symmetric polynomial. Repeated extreme-pair averaging converges to equal values since the sum of squared deviations drops by half the squared range. The population mixture is bounded in [−1,1] with mean the full string mean. This alone compares the audit to the full mean but requires care when the remaining mean is low.

For the exact event use the difference between audit mean and remaining x mean. Let f=n/96000. It equals the sample mean of outcome_i + f x_i/(1−f) minus the population mean of x_i divided by (1−f). The rescaled variable (1−f) outcome_i + f x_i is in [−1,1] and has expectation x_i. Applying the preceding inequality and the centered log moment bound of PP1319D gives

Pr{audit mean ≥ .85 and remaining x mean < .75} ≤ exp(−n[(1−f)·.10]²/2) < 10⁻¹⁴.

This is a joint bound. It does not guarantee frequent acceptance. The ideal all-plus source passes deterministically.

## ST1321D · CONDITIONAL · Transfer to the active receiver

Assume the SE1311 matched controls, CP1304A scores with no commanded masks, initially independent device environment and resets, cold band and noise conditions. In the fresh comparison the target complex coefficients obey |g−1|<.01 from the absolute norm errors plus 1−s⁶. For each nonzero label the mean is .15 x_i times the label-averaged real coefficient by PP1319D. Zero labels score zero in expectation by key independence. Thus for a remaining mean at least .75 the fresh expected average exceeds .15(.75−.01)=.111 even with negative labels. Conditional independence in the fresh comparison gives a miss probability below exp(−88000(.111−.075)²/2)<10⁻²⁴. Schedule only science through the ports, leaving audit slots idle there. Larger gaps and fewer windows obey the same SE1311C bound. Add its 49·10⁻⁹ TV allowance and C's audit error. The joint probability of acceptance and an active miss is below 5·10⁻⁸. Dividing by the acceptance probability is necessary for a conditional miss bound.

The [check](checks/local.py) verifies the arithmetic and matrix-unit selection. The inherited clock fits if trusted encoding and audit routing fit the source slots. That extra control budget is not established. The three-electron injection accounting requires actual weight-three inputs. The more general charge claim in B is a null guarantee, not an electron budget guarantee. Neither the audit nor the test establishes an experimental result.

## ST1321E · NO-GO · Key leakage

If the receiver learns the phase key before reporting, it can return w₁=z₁ and all other entries zero with score one without measuring anything. Even the ideal all-plus audit would accept. The test therefore cannot certify encoder secrecy from its own two scores.

## OPEN

Price implementation of the trusted controls and bound imperfect randomization and leakage. These predictions here concern independent keys applied after source commitment. They do not resolve repeated estimation of a common unknown parameter.
