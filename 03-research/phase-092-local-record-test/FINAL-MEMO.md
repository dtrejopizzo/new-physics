# CLOSED · Joint rejection protocol for two distinct nulls

## Record check

[Design](DESIGN.md), [precedents](bibliography/), [GW1–4](../phase-091-paired-mixture-witness/FINAL-MEMO.md). This is a test design. No counts were observed. A Bell violation and failure of convex Gaussianity are logically separate tests.

## LR1 · PROVED · Local answer-table bound

Run clocked trials with two separated dual-rail analyzers. Each independently chooses setting 1 with probability 3/5, else 2. Choices are fresh and independent of any hidden variables and previous trials. Each local response is binary. In the quantum model, event 1 means exactly one electron on that side in the selected ray, with the orthogonal output empty. Every other local word gives zero, including all losses and double counts. No selection by timing or coincidences. Source failures must remain in the trial list.

For a local model condition on all history and shared randomness. Local random seeds can be included to preassign bits A1,A2,B1,B2 with the same conditional pair laws. Pointwise,

    A1 B1 <= A1 (1-B2) + (1-A2) B1 + A2 B2.

Indeed if both left bits are one and neither first negative term occurs then both second bits are one. Denote the four corresponding event probabilities conditioned on their setting pairs by p,q_1,q_2,w. Then p-q_1-q_2-w<=0. This covers independent Bernoulli models, arbitrary mixtures of local response distributions with positive shared weights and tables with memory. No positivity of correlations themselves is needed.

For the four setting pairs in order 11,12,21,22 let pi=(9,6,6,4)/25. Set S equal to the event indicator divided by its setting probability with sign +,-,-,- respectively. Its conditional expectation is nonpositive under the null. Thus the running product of 1+L S with L=1/100 is a positive supermartingale starting at one. Reject if the terminal product after 90000 trials is at least 25. Markov's inequality gives type I error at most 1/25 under the entire local null, regardless of previous trial memory. This bound does not require trusted detector calibration, but it requires the stated randomization and local causal conditions.

## LR2 · CONDITIONAL · Alternative and power

Use the charge pair (|00>-r|11>)/sqrt(1+r²), r=1/2, and the four independent finite apertures of GW3. Use the projection on (x|0>+|1>)/sqrt(1+x²) with x=a=-1/10 for setting 1 and x=b=2/3 for setting 2 on each side. All settings use passive local rotations and number counters. With ideal independent loss of transmission e=4/5 the joint and marginal event probabilities are

    j(x,y) = e²(x y-r)² / [(1+x²)(1+y²)(1+r²)],
    m(x)   = e(x²+r²) / [(1+x²)(1+r²)].

These follow by projection before loss and survival of the relevant local electron. Consequently p=j(a,a), q_1=q_2=m(a)-j(a,b) and w=j(b,b). In GW3 each of these four event probabilities differs from ideal by at most delta=16/312495, since each is a single joint effect. Write p_low=p-delta, q_high=q_1+delta and w_high=w+delta. The [check](checks/) gives a Bell score above 0.015 even after these adverse changes.

Assume the same conditional event bounds at each trial of the alternative, including after the previous trusted test. For the reciprocal of each product factor, its conditional expectation is at most 1-h where

    h=L [p_low/(1+L/pi_11)
         -q_high/(1-L/pi_12)-q_high/(1-L/pi_21)
         -w_high/(1-L/pi_22)].

This is obtained by subtracting one from the reciprocal on each event and averaging over the four setting probabilities. Iterating and applying Markov to the reciprocal product bounds the probability of failing to reject by

    25 (1-h)^90000 <= 25 exp(-90000 h) < 0.028.

The estimate uses exact rational inputs and an outward exponential bound, not a normal approximation. It is a power prediction conditional on the state, local operations and capture accuracy. A phase error or uncontrolled extra failure probability can invalidate this prediction.

## LR3 · CONDITIONAL · Combined interpretation

Use exactly 10000 GW4 trials and 90000 LR1 trials and require both to reject. If at least one of the two nulls holds in its block under that test's assumptions, false joint rejection is at most 0.04 by containment in the rejection of the true null. Under the specified alternative joint success exceeds 1-0.028-0.00001=0.97199 by a union bound. No independence between the two rejection statistics is needed. Claiming both properties of one source also requires the two blocks to probe the same preparation law. A source that changes between protocols needs separate qualification.

The test excludes a single joint assignment of answers to the four local settings, equivalently the local noncontextual model of this Bell scenario. It cannot exclude arbitrary positive classical samplers allowed to know both settings. Such a sampler partitions a uniform random number into intervals of the four joint probabilities for the actual pair. Nor does the result certify spacelike separation in a device. The analyzers must be causally isolated under the null, with setting randomness independent of the source and a preassigned trial clock. A single mesoscopic circuit with communication is not automatically a Bell experiment. No source rate, microscopic interaction, dark-count model or spacetime layout has been certified here.

## Next dependency

Derive the effective interaction and the reduction of coherence when the conditional phase varies across continuous wave packets. Test whether repulsion and the finite spread of interaction times preserve both inequalities or merely preserve the Gaussian witness.
