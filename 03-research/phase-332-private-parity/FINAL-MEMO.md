# CLOSED · A post-response challenge for the thermal parity experiment

## Record check

[331-1](../phase-331-ordered-effects/FINAL-MEMO.md) reopens with a scored challenge. [Search](bibliography/). Priority OPEN. Initial design used private signs to mask the two occupation bits and uniformly random pilot words. Once trusted local bits exist, drawing the audit after the reply avoids the need to match two kinds of inputs. This simplification and the threshold were selected before any data. Phases 295–298 concern different quantum analyzer and pilot assumptions.

## PCH1 · PROVED · Sharp conditional ceiling without setting isolation

Use BPT1's choices and separated local binary occupations a,b. Write P=(2a−1)(2b−1), H=(−1)^(xy)st and Y=HP. Allow the joint electronics to know even the current settings, both local records and the whole history. Require a definite binary reply R before the audit choice. Preserve faithful local copies until scoring. All trials count. Draw a fresh independent coin after the reply. With probability q score HR, otherwise retrieve the two local bits and score PR. Do not reveal the local audit records before commitment. No substitute particle, fresh detector read or matched pilot statistics are needed.

The local source cannot communicate between sides before a,b are fixed. Its conditional mean of Y is at most 1/2 by BPT2 with ideal parity. Under the separate trusted convex Gaussian null it is at most 1/(2√2) by the same argument. These bounds are on the **local record**, not the joint electronics. Let c denote the applicable bound. Given the settings and local records, even an adversarial R can achieve at most

    |1−q+qY| = 1−min(q,1−q)(1−Y)

in conditional mean. Thus the ceiling is 1−min(q,1−q)(1−c). Local equality follows by always encoding the two selected signs as local bits and choosing the maximizing R for each context. The [check](checks/challenge.py) enumerates all local binary assignments at four q values. Equal weighting minimizes this worst-case ceiling, giving .75. Equivalently the score is +1 only if the reply agrees with the requested sign on that branch.

The local copies are a substantive trust and transmission resource. Over 50000 trials this uses 100000 local counter readings, 50000 joint replies and an expected 50000 additional archived bits retrieved, at most 100000. Audit choices can be generated after the entire run if the records are retained and the response list is immutable. If all local records are available directly, one can instead score Y on every trial. No advantage over that trusted architecture is claimed.

## PCH2 · PROVED · Partial disclosure and a failure example

For a pre-drawn equally likely branch independent of the settings and local records, suppose conditional reply laws in the two branches differ by at most δ in total variation at each fixed history, setting and local pair. On Y=+1 the conditional mean is at most one. On Y=−1 it is half the difference of two sign means up to sign, at most δ. Hence the local ceiling is .75+.25δ. This is sharp by the same local assignments and a reply always correct on agreement contexts, biased toward each target with success probability (1+δ)/2 on disagreement contexts. With full disclosure electronics simply returns H or P as requested and passes perfectly. Private post-response selection enforces δ=0 by causal order without estimating any calibration radius.

This also clarifies what remains untestable. With no faithful audit or isolation, electronics seeing settings can sample any desired conditional reported-sign law, recursively even with memory. A raw joint transcript alone cannot certify the OET1 electronics assumption. The post-response test bypasses that assumption. It does not estimate the worst conditional leakage or protect corrupted local copies.

## PCH3 · CONDITIONAL · Power with coherent errors and a thermal line

Take OET4's 50000 thermal windows, finite-response loader, charge detuning ≤.2 radians, equal .99 transmission, independent settings and even local operations. Keep OET2's classical-history restriction and the same two conditional nulls before joint processing. For power only assume the joint reply disagrees with P with probability at most .01 conditionally on each history, setting and pair, in either branch. This assumption is unnecessary for false rejection control. A faulty device may instead cause an inconclusive experiment.

With perfect reply the challenged mean effect is (I+M_raw)/2 where M_raw is the unchallenged local parity mean operator. Replacing the reply lowers that effect by at most .02 I by the conditional error assumption, since every binary score changes by at most two. Apply OET3 with γ=1 and ε=0 to M_raw and use OET2 on the resulting binary success lower effect. The comparison is diagonal. On occupation strings with both defect fractions ≤.045, OET4's calculation gives raw mean above .610228 and challenged mean above .785. The probability of leaving this set is bounded by the same two thermal determinant tails. No independence between windows is assumed.

Reject at average challenged score ≥.768 (44200 successes). For n trials, a conditional success bound p and threshold count k, the exponential tail bound is

    (1−p+pz)^n / z^k.

For the upper tail use z>1 and an upper conditional p by iterating the conditional generating function. For the lower tail use z<1 on the independent comparison scores given a good occupation string. Their success probabilities need only average at least p by arithmetic-geometric mean. Use p=(1+mean)/2. The [receipt](experiments/challenge.txt) uses z=1.09 at null mean .75, z=1.08 at .7525 for δ=.01, and z=.92 at alternative mean .785, adding thermal tails for the latter.

False rejection is below 7 per billion for post-response choice, or below 774 per billion under the separate δ=.01 model. Miss probability under the stated alternative is below 11 per billion. These are prespecified theoretical bounds, not observational confidence or proof of microscopic origin. The altered test uses fewer assumed restrictions on the joint processor for size but a stronger honest performance condition for power than OET4. It does not validate the local analyzer physics.

## OPEN

Can a trusted randomized local interface replace the stored local copies with fewer audited bits while retaining adversarial validity? Quantify how often a local record must be recoverable when the processor receives the full settings.
