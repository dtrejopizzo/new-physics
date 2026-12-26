# A three-message falsification test with interleaved controls

## Record check

12 December 2026. Read [the frozen design](DESIGN.md), [the spin counterexample](../../02-foundations/INTERNAL-RECORDS.md), [the charge and leakage problem](CUT.md), [orbital comparison](MOTION.md), [prior routes](../../05-meta-and-planning/ROUTES-INDEX.md) and [context](../../01-context/RESEARCH-BRIEF.md). Checked leakage, correlated memory, orbital and spin controls, dimension tests and concentration. The tail argument below proves the needed bounded-increment inequality directly. See [prior art](bibliography/). The numerical choices below, including the score price and orbital comparison, were fixed after the analytic bounds were inspected and before any observations. They are a prospective example. No experiment was run.

## YT1 · PROVED · One statistic and a finite decision

Use the exact communication cut of YD3. Limit conclusions to the specified accessible carriers. Protect the random generator, fixed time slots, signal handoff and return path. Select a fresh private uniform x from three labels. Once the sender has released the carrier and is isolated, independently select a branch. Use no later communication from the sender. All calibration operations below must be trusted to act as specified on the actual input space, even for previously unseen states. This assumption requires evidence independent of the guessed messages. In particular the packets have infinite time tails. Use independently isolated instances or account for cross-trial memory in B. Time slots alone cannot guarantee isolation.

| Probability | Receiver action | Recorded contribution Z |
|---|---|---|
| 1/2 | Obtain one guess before disclosure. Score missing or invalid reports by an independent uniform guess. | 2 if correct, 0 otherwise |
| 1/3 | Compare only the traveling orbital O with a fresh copy of the named wave packet by [exchange parity](MOTION.md). | −18 for a rejection, 0 otherwise |
| 1/6 | Test the reset projector on the remaining known external record B, including any accessible detector memory from preparation. | −18 for a rejection, 0 otherwise |

Require an absolute error at most $a=0.0005$ in each calibration **probability**, relative to $e_O/2$ and $e_B$, respectively, conditional on the previous record. A bound in operator norm on each effective binary effect suffices. A missing calibration response counts as rejection. For null validity only the lower bounds on rejection are needed. For a power prediction the upper bounds are needed too. Random selection must remain hidden until the state and any correlated records are irrevocably fixed. Each calibration acts on a different trial. The same source law conditional on history applies to each potential branch at that trial.

Write $S_i,q_{O,i},q_{B,i}$ for conditional correct and rejection probabilities in the three branches at trial i. Under the joint null, using YD2 with price three,
$$
 \mathbb E[Z_i\mid{\cal F}_{i-1}]
 =S_i-6q_{O,i}-3q_{B,i}
 \le S_i-3(e_{O,i}+e_{B,i})+9a
 \le \sqrt3-1+9a=m_0 .
$$
This does not require the reader to authenticate its loss rate. An independent erasure of the entire guess at retention $\eta$ with a uniform replacement gives $S_i=\eta S_{{\rm pre},i}+(1-\eta)/3$. For example the isolated spin ceiling at $4/5$ retention is $3/5$ and the perfect three-state ceiling is $13/15$. If calibration efficiencies differ they must enter the rejection bounds separately. A global 80 percent detector efficiency does not automatically satisfy the stated calibration errors.

**Decision.** Fix $n=1,000,000$ incidents. Reject the joint null only if
$$
 \overline Z=\frac{2\,n_{\rm correct}-18(n_{O,\rm reject}+n_{B,\rm reject})}{n}>0.770 .
$$
Here the correct count is taken only on guess trials. The threshold concerns a weighted sum over all incidents. It is not a raw success rate. Do not choose a stopping time, a price, or favorable trials from the same data. With the stipulated errors the null rejection probability is below 0.005 even with conditional drift.

**Tail proof.** For a variable in an interval of length L the second derivative of the log conditional moment generating function is the variance under exponential tilting. That variance is at most $L^2/4$ by evaluating mean squared deviation around the interval midpoint. Subtract the conditional mean and integrate twice to bound the log moment by $t^2L^2/8$. Condition successively over histories, apply Markov's inequality and minimize at $t=4u/L^2$ for a deviation u of the average. Either one-sided tail is bounded by $\exp(-2nu^2/L^2)$ around the average conditional mean. Here $L=20$. The 0.005 radius is below 0.03256 and $m_0+0.03256<0.770$. All conditionals are classical probabilities of recorded outcomes. Any quantum memory influencing a later trial must still obey the same cut assumptions there. Confidence in the calibration assumptions themselves is outside this bound.

## YT2 · CONDITIONAL · A separating prediction and its failure controls

Assume three orthogonal degenerate internal states at the same tested orbital and external reset. The sender prepares the indicated basis vector, the analyzer measures in that basis, and the retained reports pass through a symmetric classical error channel with diagonal 0.95 and off-diagonals 0.025. These are normalized effects on the three-dimensional space. The preparation and readout can be charge invariant on the degenerate space. Supply private preparation controls, discard their record outside the receiver, and repeat the same fixed temporal handoff as in the null. Assume retention 4/5 independent of label and setting on guess trials only. Each control is blind to which internal state was used and has false rejection at most a. Require these rates or the corresponding favorable bounds conditional on every previous history. Then
$$
 S=0.8(0.95)+0.2/3=62/75,\qquad
 \mathbb E[Z_i\mid{\cal F}_{i-1}]\ge 62/75-9a>0.8221.
$$
The probability of missing this alternative is below 0.005 by the same bound. With ideal reports and no loss the isolated two-state maximum is $2/3$ and a three-state basis permits one. The noisy example is deliberately below perfect performance. It demonstrates statistical separation with a finite budget. The assumed extra level is hypothetical. A lab positive control can place the same three labels in an explicitly declared neutral register exempted from B, thereby changing the null in a known way.

**Resource accounting.** The [continuous control](MOTION.md) uses one extra calibrated orbital reference per orbital trial and a joint energy-conserving measurement that acts trivially on internal labels. Its physical implementation is unresolved. A trusted B reset test could be a ground-subspace measurement on a finite set of gapped ancillary modes with a unique joint ground state. The gap, temperature, timing, other detector records and error budget must be measured or physically isolated. Treat additional unmonitored channels as a failure of the premises. No resource-free coherence or operation on an unidentified internal degree is required for a control. Preparing and reading the hypothetical messages would require addressable states. This is neither a bandwidth estimate nor a prediction that such states exist.

**Controls to run before interpretation.**

1. With a calibrated pair of pure spin levels, send a binary encoding of three labels. Two labels decode perfectly and one always fails. Verify the expected $2/3$ or $3/5$ with the stated erasure and the independent flags. Randomize the spin alone after the cut. With exact reset and complete depolarization all three then have identical inputs and success $1/3$.
2. Deliberately route the third label onto an orthogonal orbital. Perfect discrimination is now possible in the unrestricted model but $e_O=1/3$ implies orbital rejection $1/6$ ideally. At unit retention the expected Z is at most zero. For three perfect Bell messages with both marginals fixed and B a maximally mixed external bit, $e_B=1/2$ gives $Z=-1/2$ in expectation with unit success and ideal flags.
3. Vary clock delay and the external reset while preserving the message prior. Use [the timing example](MOTION.md) to check coherence sensitivity. Repeat with an independent receiver and separately fixed error budget. Those extra diagnostics do not add statistical claims to the primary decision without a new error allocation.

A pass cannot distinguish the possible microscopic descriptions. A rejection only contradicts the conjunction of the state space, the specified external controls, source isolation and ordinary quantum probabilities. [The exact relabeling countermodel](CUT.md) survives when an accessible register escapes the checks. A change in elementary-particle physics would require independent dynamical predictions and tests.

## YT3 · NUMERICAL · Independent controls

The [matrix calculation](checks/witness.py) reproduces the [charge and decision numbers](experiments/witness.txt), including the exact rational margin checks. The [orbital calculation](checks/clock.py) verifies moments, projections, delays and finite digit counts in the [clock receipt](experiments/clock.txt). See the [protocol](checks/) for precision and input definitions.
