# CLOSED · An independent side-port monitor

## Record check

[297-1](../phase-297-soft-pilots/FINAL-MEMO.md) reopens with an extra measured port. Use SPP1–3 for the reference factors and charge moments. [Search](bibliography/). Priority OPEN.

## ISO1 · NO-GO · Invisible extensions

Take any isolated experiment and append a perfectly distinguishable signal versus pilot label to the analyzer input. An analyzer discarding the label before every operation reproduces every joint transcript, even for adaptive external challenges, by induction on the rounds. Yet the trace distance from signal to the corresponding pilot mixture including that register is one. Hence transcript-only upper confidence limits below one cannot have nontrivial uniform coverage on this extension class. This does not imply a biased report. It rules out inferring physical isolation from agreement alone.

## ISO2 · PROVED · Forward domination with monitored leakage

Use the SPP2 settings, randomization, factors and fixed 100000 slots. Condition on past history. Call all analyzer inputs except an additional side port the core, including prior analyzer memory. Assume the reduced core signal equals the setting-dependent mixture of reduced pilot states with the ideal sign-averaged word probabilities. The side port may be entangled with the core and encode the label. There must be no other unaccounted input. This retains trusted preparation on the core. It relocates the isolation assumption to a specified physical boundary.

Model the monitored port by a Fock space over a separable packet space with unique vacuum. Randomize exp(iθN) with uniform private θ, where N is particle number on its natural domain of square-summable sector vectors weighted in squared norm by n². The unitary is defined everywhere. Averaging removes all unequal-number blocks by Fourier orthogonality, first on finite truncations and then by trace-norm approximation. It suffices to dephase just vacuum versus its complement. The key and the monitor's internal readout are inaccessible before commitment. Use a trusted independent tap whose vacuum never alarms and reaches the analyzer unchanged. On any nonvacuum input the probability of an alarm is at least q=.8. For example split each incident mode into its transmitted and counted copies with probabilities .2 and .8, vacuum in unused inputs. On n particles the no-count amplitude into the undiverted sector is .2^(n/2) times an isometry by tensor multiplication, also on antisymmetric sectors. Hence the bound holds for arbitrary wave packets and mixtures. The counted branch requires a trusted detector. No assumption about the residual signal on a missed event is needed.

On no alarm use the SPP2 factor. On alarm replace it by .96 on signal, 3/8 on pilot, one on dummy. The test rejects at final product above one. Compare each step to feeding the actual reduced core with a fresh side vacuum, using the same conditional analyzer instrument. This reference only serves to bound the present step and does not require simulating an entire alternative memory history.

On the vacuum block both agree. On the nonvacuum block the pilot reference factor is at least 1/2 and the actual expectation is at most q(3/8)+(1−q)=1/2. On signals within any setting let the factor range be [l,u]. Then l≥1−2t=.976 and u−l≤tLR for t=.012, L=1.03 and R=√89/4. Since q(l−.96)≥(1−q)(u−l), the alarm-adjusted expectation is at most l. These bounds compare even different core states conditioned on alarm. Recombining the two blocks gives domination because their reduced core contributions sum to the reference input. Thus arbitrary monitored leakage cannot raise the conditional forward factor above its vacuum reference. For this worst-case pilot range argument a positive alarm replacement requires q>1/2, since a missed event can score one against a reference of one half.

## ISO3 · CONDITIONAL · Joint finite risk

The reference obeys SPP3 with zero leakage. With p=.7 and c=.142, the forward contraction is at least

    b0 = p[t(c−.4/3) − Lt²(.51)/2].

For power assume the SHC2 target box and the SPP3 reference pilot disagreement sum ≤.001 at each actual history. Let h_j be conditional nonvacuum probability in slot j averaged over the private draw. A pilot reciprocal can increase by at most 8/3−1=5/3 on that block. A signal reciprocal increases by at most 1/.96−.976, which is smaller. Hence the conditional reciprocal expectation is at most exp(−b1+5h_j/3), with

    b1 = p[t(.464/3−c) − Lt²(.85)/2 − tLR(.001)].

Assume the predictable sum of h_j is at most .7 almost surely under the alternative. Multiplying the reciprocal process by exp(j b1−(5/3)Σ_{i≤j} h_i) gives a nonnegative supermartingale by conditional expectation. Therefore Markov bounds miss by exp(−100000 b1+7/6), and size by exp(−100000 b0) without any bound on h. Both are below .05 by [exact arithmetic](checks/tap.py) and the [receipt](experiments/tap.txt). Monitoring is simultaneous, with an additional physical channel in every slot. This does not estimate h from observed alarms.

## ISO4 · NO-GO · Limits of the monitoring model

A blind mode invalidates the uniform tap bound. An orthogonal signal flag in that mode restores SPP4 with zero alarms. Also, absent dephasing, the block comparison is not generally valid. For a bosonic side port with input √(1−h)|0>+√h|1>, the no-click vector is √(1−h)|0>+√(.2h)|1>. An analyzer choosing the higher rather than lower signal factor on projection onto (|0>+|1>)/√2 gains (u−l)√(.2h(1−h)) relative to the incoherent input. The diagonal change from the vacuum reference including alarms is only linear in h. Thus sufficiently small positive h breaks one-step domination. This example assumes access to a phase reference, not forbidden fermionic parity coherence.

## OPEN

A real tap may have frequency-dependent blind bands or incomplete phase averaging. Next bound the unmonitored component with a physically specified spectral or energy constraint. No device implementation, general isolation certificate or reconstruction advantage follows here.
