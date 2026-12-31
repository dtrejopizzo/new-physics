# CLOSED · Local recovery by passive fanout and equal inclusion

## Record check

[442-1](../phase-442-backward-reset/FINAL-MEMO.md) reopens with single-click local recovery. [Search](bibliography/). Priority OPEN. Five branches and the period grid were selected after the analytic design.

## BFO1 · PROVED · Exact compensation in the isolated comparison

Keep the [BRS](../phase-442-backward-reset/FINAL-MEMO.md) R=30 stationary network. Replace global holdoff by five branches per output, 35 binary detectors. Each registered branch goes dead for exactly the next gate. Dead arrivals cannot extend recovery. Start fully live and log all branch flags, including singles. A discarded coincidence still drives recovery. No feedforward to the field.

Specify the order of operations. Port loss acts independently of branching and the protected coin given the physical outputs, with stable distinct-pair gains in [.64,1] as in PCT. Take independent classical gate kernels on raw counts, no extra clicks. Surviving particles at each port are distributed uniformly to branches. A live branch reports presence even on multiple occupancy. After identifying two distinct surviving ports and applying the thinning below, permit the same label channel as in PCT, independent of branch choices and history, with the original error budget. Equivalently pre-sample the hypothetical label for every raw distinct pair. All reports other than exactly two distinct clicked ports are blank for estimation. For higher multiplicities in the train fix the same local rule with any history-independent pre-loss kernel. Memory is solely the branch flags. Branch-dependent unknown gains are excluded.

The routing law is exact for a stationary lossless splitter with vacuum auxiliary inputs. Its single populated column is the normalized all-ones vector, extendible by a Fourier unitary. In each fixed port and gate number sector the antisymmetric temporal wave function acquires the same branch vector on every factor, so tracing the temporal coordinates gives multinomial branch counts. Distinct gates and ports use orthogonal subspaces, giving independent routings conditional on all input counts. Counting commutes with input sector phases. Thus the splitter can equally be represented as classical marking after raw counting for this observable. Branch-independent loss can be implemented as erasure of marks before evaluating readiness.

In the isolated law at most two branches are dead in total. For distinct ports i,j with d_i,d_j dead, the probability both survive routing is

    w=(1−d_i/5)(1−d_j/5) ≥ q=3/5.

When both click retain with probability q/w using fresh randomness. For completeness discard if w<q in an overloaded train history. The decision uses actual ports before label corruption. Every distinct raw pair is then included with probability q given any isolated past. For same-port or fewer arrivals no useful pair can appear. Hence the estimated symbol (private command, useful labelled distance or blank) has exactly the iid isolated law with an extra independent q thinning of useful pairs, by successive conditioning. This statement excludes the flag log itself.

Uncorrected pooling need not preserve a conditional mean when there are edge-specific errors. For two equiprobable edges with respective signed means ε and −ε and weights .6 and 1 the pooled mean becomes −ε/4. This algebraic illustration does not imply bias for the ideal equal-contrast law.

## BFO2 · PROVED · Sensitivity including overloaded records

Use the backward comparison of BRS2 on raw gate records before branching. Current and past raw counts can be arbitrarily large. Couple all routings and thinning uniforms in the common isolated suffix. Charge one possible useful report difference at the edit and one at the first suffix gate. Thereafter each dead set has size at most two, since the last gate had at most two arrivals regardless of its previous live mask. Their symmetric difference has size at most four.

With identical suffix marks, a branch disagreement survives only if that branch receives at least one mark. Conditional on all past masks this probability is ≤2/5 by a union bound. No other disagreement can be born because a branch's next state depends solely on its own occupancy and availability. Thus at suffix lag h≥2 the expected Hamming discrepancy of masks is at most 4(2/5)^(h−2). The probability of different useful reports is at most the probability of unequal masks. Consequently a valid multiplier for LTR2 is 2+4/(1−2/5)=26/3. A tighter bound uses the fact that every disagreement already at the first suffix gate must be struck to survive, but arbitrary initial overload precludes assuming only four initial discrepancies.

In fact the union after the first suffix gate lies within the same at most two struck branches in both copies. Replace four by two at lag two and thereafter, giving 2+2/(1−2/5)=16/3. The initial numerical draft used 14/3, which incorrectly bounded the discrepancy immediately after an arbitrary edit. The corrected certificate uses 16/3.

## BFO3 · PROVED · Count and risk budget

Use [LTR2](../phase-440-local-train-risk/FINAL-MEMO.md) with quotas 310,450. The isolated distance probabilities are ≥q z_k, with unchanged conditional scores. The [check](checks/) verifies both count exponents exceed 12 for 5555 attempts per setting. The isolated squared Hilbert–Schmidt risk is at most .119661 including 18 shortages. By BFO2 and the stepwise comparison in BRS2 add

    (16/3) · 4(x/310+y/450) · 49995 · (576+16/3)c

with BRS3 geometry. The [receipt](experiments/fan.txt) gives millionth upper bounds on isolated variance, bias and risk after R, then surcharge and total after period. At 720T total risk ≤.124228 with 99990 electrons including all references and vetoes. The 630T bound is inconclusive. This trades extra detectors for local recovery, with no timing advantage established over BRS3.

## OPEN

Can stable branch-to-branch efficiency variation be tolerated without individual calibration? An active switch, dark counts, imperfect flags, asynchronous recovery and optical feedback are outside the proof.
