# How many detector symbols preserve both an electron signal and a fault record?

## Record check

13 December 2026. Read the [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [design and amendments](DESIGN.md), [routes through 039-152](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [prior searches](bibliography/), [XME1–2](../phase-037-marginal-error/EIGHT.md), [JXA1–5](../phase-038-common-accuracy/CERTIFICATE.md), [FCI1](IDENTIFICATION.md), [FEP1–6](FRONTIER.md), [comparison catalog](../../00-references/measurement-equivalence/) and [message counts](../../00-references/alphabet/). This changes the experiment in 039-135. The drift is a pair of marked replacement faults allowed by the stationary raw ball. The seven coherent devices of FCN1 give different paths. See [the separate edge-0 result](ALTERNATIVE.md). The tests retain the LF4 incident signal, reference, alphabet convention, all states, rejection and both late choices. Numerical constants and the two marked cells were selected after inspection. No microscopic origin or priority is assigned to this replacement model.

## FFA1 · PROVED · A signal forces many ordinary outputs

**Definition.** In dimension d let the desired marginal events have effects $A_m^0$. The contrast needed to resolve arbitrary input differences is
$$
 \gamma=\min_{H=H^\dagger,\ \mathrm{tr}H=0,\ \|H\|_1=1}
          \max_m|\mathrm{tr}(H A_m^0)|.
$$
The minimum exists for a finite test list and $d\ge2$. Input basis changes by a unitary leave it invariant. The completely mixed part of an event has zero contrast. A decoder within probability error e on all states has an achieved contrast at least $\gamma-e$ by trace duality. Such a decoder must exist for the measurement at a specified device if it succeeds with any positive probability there.

**Lemma.** Suppose the word effects are
$$
 E_j=\xi C_j + b_j I,\qquad \sum C_j=I,\quad C_j\succeq0,\quad
 b_j\ge0,\quad\sum b_j=1-\xi,\quad 0<\xi\le1 .
$$
A successful positive decoder on K symbols, with $\gamma>e$, requires $K\ge d^2$. For $K\ge d^2$, the sum of the operator norms of any $K-d^2+1$ ordinary effects $C_j$ is at least $2(\gamma-e)/\xi$.

**Proof.** In the real space of traceless Hermitians choose an H of trace norm one annihilating any $d^2-2$ specified effects. If there are fewer than $d^2$ symbols, annihilate all but one. Normalization then kills the last response, which is impossible. Otherwise put aside any $K-d^2+1$ symbols, leave one more symbol free and annihilate the rest. For an achieved event write its conditional probabilities as $r_j\in[0,1]$. Subtract the free symbol's probability from all of them. The surviving absolute response is at most $\xi\sum_{\rm aside}|\mathrm{tr}(HC_j)|$. Each term is at most $\|C_j\|/2$ since the two signs of H have trace $1/2$ and C is positive. This proves the inequality. It holds for arbitrary stochastic encoding, after drawing a decoder, even if different devices use different decoders. A signed inverse would evade the unit bound on differences.

## FFA2 · NUMERICAL · Two independent tests of the contrast

Use d = 3, $e=.00005$, visibility .08 and the six [spectral masks](../phase-037-marginal-error/EIGHT.md) in both tests. For energy and incident Fourier time add the two time windows of XME1. For positive momentum and position relabel the energy masks by monotonicity on the band and take two position intervals. In [ACS1 coordinates](../phase-035-alphabet/SPECTRA.md) use all even blocks 2 through 14 for one and −14 through −2 for the other. Include the complement in each binary test. No time observable conjugate to a semibounded Hamiltonian is assumed.

The [flags calculation](checks/flags.py) repeats the XME1 trace-norm test. It takes the eight time-pair rows from the authenticated receipt, integrates the two position rows by the [FCD4](SHARING.md) prescription with reversed block signs for the second one, and checks the inverse at all 256 corners for each pair. See [output](experiments/flags.txt). The squared trace norm bounds per unit response are below 331 and 302 respectively. The row errors are below $10^{-8}$ per entry by XME2 and ACS3, including the rounded overlap corrections. The QN1 coordinates of a normalized traceless H have absolute values below one. Hence **each pair separately** has
$$
 \gamma\ge .08(1/\sqrt{332}-8\cdot10^{-8})>.00439 .
$$
The larger common denominator bound is intentional. Thus every ordinary effect for nine messages has norm greater than .0086. With ten messages at most one can have norm at most .0043. These are sufficient numerical margins, without a sharp conditioning claim.

## FFA3 · PROVED · A lossless calibration criterion

Consider an ordinary raw POVM C after an input depolarization of weight $\alpha>0$. With probability $\eta\in(0,1)$ replace the entire observation by a mark, type A with probability x and type B otherwise. Ordinary outcomes cannot be marks. Only x varies. This is a measurement channel with an inaccessible independent switch. The response after encoding is
$$
 E_j(x)=(1-\eta)\{(1-\alpha)C_j+\alpha\,\mathrm{tr}(C_j)I/d\}
     +\eta[x a_j+(1-x)b_j]I.                                      \tag{1}
$$
Here $C_j$ denotes the grouped effect **before** depolarization, and a and b are stochastic rows for the two marks. Every term is positive and summing gives I. FFA1 applies with $\xi=(1-\eta)(1-\alpha)$. It is important that depolarization occurs before grouping, and its draw is private. For any probe the central three alternatives ordinary, A, B have raw scores $0,1/x,-1/(1-x)$ at an interior x. All other data are generated conditionally without knowing x. Thus raw Fisher information per launch is $\eta/[x(1-x)]$. A calibration-only nine-symbol assignment attains it by recording each mark separately and using the remaining symbols for ordinary outcomes including the dedicated rejection.

Preserving this information at even one interior point requires the three alternatives to have disjoint word supports. Indeed, the squared-information loss is the expectation of the conditional variance of these scores given the reported symbol. More explicitly it is the difference of the mean squared raw and reported scores, since the latter score is the conditional mean. Every nonzero $C_j$ has positive probability on **every** input because of the trace term. Consequently the condition is independent of the chosen state. Conversely disjoint supports give the raw experiment by a deterministic relabeling. A signal-capable assignment therefore needs at least $d^2+2$ words for full calibration information. The $d^2$ count follows by applying the kernel proof of FFA1 to the nonzero ordinary effects alone. The same reasoning gives $d^2+k$ for k positive marks of distinct, nonzero scores. A different signal family, absence of full support or shared access to the private switch can change the conclusion.

## FFA4 · PROVED · Uniform bounds over adaptive probes

At $x=1/2$ the information ratio to raw for one trial is
$$
 \frac12\sum_j \frac{(a_j-b_j)^2}{a_j+b_j+2p_j/\eta},
 \quad
 p_j=(1-\eta)\mathrm{tr}\{\rho[(1-\alpha)C_j+
                         \alpha\mathrm{tr}(C_j)I/d]\}.
$$
Set $c=(1-\eta) .000000243$ for $\alpha=.00017$. For nine symbols FFA2 gives $p_j\ge2c$ since $\mathrm{tr}(C_j)\ge\|C_j\|$. For ten, all but at most one have $p_j\ge c$. For $s=a_j+b_j\in[0,2]$, $|a_j-b_j|\le\min(s,2-s)$ and for $h\ge0$ the fraction with denominator $s+h$ is at most $s/(1+h)$. Use zero for a null term. If an exceptional symbol exists its fraction is also at most $\min(s,1)$. Maximizing over its s gives
$$
 R_9\le\frac{\eta}{\eta+4c},\qquad
 R_{10}\le\tfrac12\left(1+\frac{\eta}{\eta+2c}\right).              \tag{2}
$$
In the ten-symbol expression the maximum occurs at $s=1$. The calculation prints looser ceilings from replacing c by $c/2$ in (2). Both gaps are uniform and strict. For classical feedback condition at each history. The score increments have zero conditional means, hence the Fisher information sums in expectation. The bounds apply also after a known random choice of probe. No assumption that one probe maximizes both tasks enters this proof.

A stronger comparison of experiments for nine symbols works for all x including endpoints. Generate one ternary letter per call with probabilities
$$
 (c+\eta x,\ c+\eta(1-x),\ 1-\eta-2c).                              \tag{3}
$$
On letter A or B, output according to a or b. On a blank, measure the ordinary subnormalized part of (1) minus $c(a_j+b_j)I$, divided by $1-\eta-2c$. This is a POVM by the same spectral floor, which is uniform over all states. The simulation is independent of x. Repeat conditionally to reproduce an entire adaptive experiment from independent ternary draws. Even if a reference is kept, equality of the channel effects gives the same subnormalized reference state after discarding the incident particle, by partial trace. The simulation still applies with conditional operations on that reference and no access to discarded detector outputs. This extension does not put an extra register into the original training budget.

The ternary law in turn comes from the raw three-way observation by randomly marking some ordinary trials. For $0<x<1$ the Fisher ratio of (3) is
$$
 \frac{(\eta+2c)\eta x(1-x)}{(c+\eta x)(c+\eta(1-x))}
 \le\frac{\eta}{\eta+2c}<1 ,
$$
by maximizing at $x=1/2$. For a nonconstant prior on x and any finite positive horizon the raw record also gives strictly smaller posterior squared risk and strictly larger mutual information. Condition on all artificial blanks. This event has positive probability and consists only of ordinary trials. In contrast, on a string with one artificial A and all other letters blank there is ambiguity between an all-ordinary raw record and a true A. Both possibilities have positive prior probability. The posterior mean after a true A exceeds the prior mean by $\mathrm{Var}(x)/\mathbb E x$. Thus the conditional variance decomposition and strict positivity of conditional mutual information give the two strict comparisons. No statement about all binary decisions follows from Fisher order alone.

## FFA5 · CONDITIONAL · Eleven symbols are necessary and sufficient on an LF4 path

Use the [nominal LF4 raw measurement](../phase-035-alphabet/ASSIGNMENT.md) with its 8625 bright addresses numbered from zero, and its separate rejection. Move all ordinary mass of cells 3449 and 7412 to bright cell 0. The resulting ordinary raw POVM has two empty addresses. Use (1) with $\alpha=.00017$, $\eta=.00032$, writing A to 3449 and B to 7412. Ordinary rejection can occur only on the ordinary branch. Each launch still returns exactly one raw value. A classical implementation can replace the input depolarization by drawing from the known ordinary distribution of the mixed state with probability $\alpha$, after accounting for the two moved cells. The controller may never pass the branch indicator or its seed to the learner.

By [the certificate](experiments/flags.txt), the sum of the two moved raw traces is below $10^{-7}$. In packet coordinates the diagonal sum on either cell is $3p+b_T+b_X$ in the row notation of QN1. Divide the sum by .995 using the inverse Gram bound. The allowance $5(2.3\cdot10^{-9})$ covers the three columns of the two cells by the absolute column errors of ALT2. Total variation drift is at most $10^{-7}+\alpha+\eta<.0005$ on every input. These are stationary devices within the original ball. The two marks are classical faults with no claimed natural prevalence.

The untampered [038 assignment](../phase-038-common-accuracy/checks/common.py) maps the two cells to 1 and 5. For an eleven-symbol encoder keep the ordinary nine-symbol assignment and use two additional distinct symbols solely for A and B. For calibration, the factorization in FFA3 gives exactly the full experiment. For the electron signal, send both extra symbols to label 5 internally and use the calibrated 038 decoder for $x=0$. The resulting nine-label law is identical to that at $x=0$ for **every** x and signal. [JXA5](../phase-038-common-accuracy/CERTIFICATE.md) therefore bounds the worst marginal error by .000024014 for both requests. The device at $x=0$ is known in this restricted model. The same encoder, interpreted as the original 038 grouping with its two addresses flagged, can always recover the original nine words on any device by sending A to 1 and B to 5.

Together FFA2–4 and this construction give an exact minimum of **11 symbols including rejection** for the joint requirement of full interior calibration information and successful signal laws. This holds for either observable pair or both together. Calibration-only can use nine, and the signals alone require exactly nine here. The latter upper bound follows by doing the merge into 5 in the encoder itself. Thus for signal sampling alone this entire known path can be handled with zero calibration calls. A universal nine-symbol learner must handle additional devices. This distinction prevents transferring a fault-identification lower bound to a universal launch count without a success-set argument.

## FFA6 · CONDITIONAL · A different threshold for guessing the fault

Let the device be either endpoint $x=0,1$, fixed throughout N uses, with equal prior. Count every launch, including rejection. A raw mark identifies the endpoint and the probability of no mark is $(1-\eta)^N$ on both devices. The raw minimum mean error is half that probability. A ten-symbol code can realize this same error while supporting the signal laws. Use only one extra letter for A and leave B at 5. For the signal send the extra letter to 5. For testing, guess 1 if A was observed and 0 otherwise. This achieves the raw **mean** error even though its two conditional errors are different. It loses information for the interior parameter by (2). With both flags separate, an independent fair guess on no marks gives the same error on both endpoints.

For nine symbols, apply (3). The overlap of its two N-draw laws includes the entire component in which all raw trials were ordinary. In addition consider every sequence of one A, one B and $N-2$ blanks. On each, after subtracting the all-ordinary component, both laws still have mass $c\eta(1-\eta-2c)^{N-2}$. Thus for every admissible nine-symbol procedure and $N\ge2$ the mean error is at least
$$
 \tfrac12[(1-\eta)^N+N(N-1)c\eta(1-\eta-2c)^{N-2}].
$$
This is strictly above the raw optimum for every such N. At one call the original distinct assignments achieve the raw TV distance $\eta$ with nine symbols. Seven or eight symbols cannot provide the required signals by FFA1. Thus for each $N\ge2$ **ten** is the exact minimum to preserve optimal equal-prior endpoint guessing and the signals. It is not the threshold for Fisher preservation. With the stated parameters 7195 trials first suffice at mean error .05 for ten or eleven. Even 7200 trials leave more than .05011 error for any nine-symbol code. Padding handles smaller positive budgets.

## FFA7 · CONDITIONAL · The two faults matter to the committed 038 reader

Force the unmodified nine-symbol assignment now. Assume a decoder succeeds at both endpoints. Take its probabilities $d_j$ for the fifth XME1 mask, present on both requests by the spectral relabeling. Subtracting endpoint probabilities gives $\eta|d_1-d_5|<.0001$ on each input. At nominal calibration the event error of this same decoder is at most .00055 by the drift bound.

Let A be the printed QN1 response matrix of [038](../phase-038-common-accuracy/experiments/common.txt) and $(0,z)=A^{-1}(e_1-e_5)$ with zero-based indices. The leading zero follows from normalization. The [computation](checks/flags.py) checks $\|z\|_1<34$ and $\|H(z)\|_1^2<677<27^2$ with the XME1 quadratic bound. Pairing the nominal event with $H(z)$, the absolute contrast before errors exceeds .354 on the fifth spectral mask and .457 on the first time window. The response column errors below $2.3\cdot10^{-9}$, slope errors below $10^{-8}$ and unit probability bounds cost less than $10^{-6}$ combined. By trace duality
$$
 |d_1-d_5|>.354-27(.00055)-10^{-6}>.0001/\eta .
$$
This is a contradiction. It also works for the time window alone. Every successful trained decoder identifies which endpoint holds, for this committed assignment. The zero-training encoder of FFA5 changes the assignment.

For either of the original 038 labels 1 and 5 the ordinary part of (1), including its factor $1-\eta$, exceeds $.01I$. To check this, convert the printed QN1 row to $U^\dagger M_j U$ by the FCN2 convention and subtract $.0101G$. Real symmetric pivots remain positive after an additional $10^{-6}I$ subtraction. The overlap uncertainty below $10^{-11}$ and column errors just cited give entry errors below $10^{-8}$, covered by the subtraction. Removing the two rare cells and multiplying by $(1-\alpha)(1-\eta)$ leaves the stated margin. As the two marks go to distinct words, (3) therefore holds with $c=.01$. The midpoint Fisher fraction is below .015749. Its endpoint affinity per launch is
$$
 H=1-2c-\eta+2\sqrt{c(c+\eta)} .
$$
For two classical laws TV is at most $\sqrt{1-H^2}$ by Cauchy–Schwarz on square roots. Affinities multiply on the independent ternary draws. For $N=329500$, $H^{2N}>.190029$, so even the best average success is below .95. This proves a **restricted two-device** calibration lower bound of 329501 for the 038 assignment. It is weaker than the full uncertainty-set bound for that table. No observed throughput or physical precision is inferred.

## Computation and scope

Run `python3 -I -S -B -W error checks/flags.py` from this phase. The program checks both positions and the two original table digits, runs the pinned raw and Fourier generators, and authenticates the two printed receipts. For the affinity use a square root rounded down in $10^{-18}$ units, then round down after each exponentiation step. All other comparisons use rational arithmetic. The printed ratio ceilings are rounded upward in billionths. No Monte Carlo sampling. The deterministic screening used Python 3.9.6, NumPy 2.0.2, selected rare cells by approximate trace within each label and compared signed contrasts across masks. A trial using labels 6 and 2 had a smaller time contrast. The final proof uses 1 and 5, with no optimality asserted for that selection. See [the proposed electronics control](TRIAL.md).

The relevant invariant here is the rank needed by the signal together with the partition into distinguishable classes of equal calibration score. The additive rule requires disjoint nonzero score classes from the entire ordinary carrier, independent fault probabilities and a faithful ordinary background. It is a lower bound in general. Its attainment uses the particular 038 merge. With marks that also carry the signal, zero background, added side information or finite-resolution targets of lower contrast, the proof does not supply this minimum. Even on this path different loss functions require different numbers of labels.

## FFA9 · PROVED · Regret when one kind of error matters more

**Record check.** 13 December 2026. See [late-loss amendment](DESIGN.md), [routes through 039-170](../../05-meta-and-planning/ROUTES-INDEX.md), [ID6](../phase-009-information-disturbance/EQUIVALENCE.md), [prior comparison](bibliography/), [Reid and Williamson, §5.2](../../00-references/training-cost/reid11a.pdf) and FFA1–7 above. The signal and the two equally likely endpoint devices remain the same. Only the error costs and the time they are announced change.

Let $L_B$ charge one for a wrong decision when B is true and half for a wrong decision when A is true, and $L_A$ the reverse. Correct decisions cost zero. On no raw marks the optimal decision under $L_B$ is B. Put $r=1-\eta$ and retain $c=r(.000000243)$. The raw optimum is $r^N/4$ for either loss. We bound the excess mean cost above this optimum.

Call a word large when its ordinary effect $C_j$ has norm greater than .0043. Under (1) its ordinary subeffect dominates $cI$, including the factor r. Denote by s the total probability with which mark A goes to large words. A lower bound on the excess for $L_B$, valid for all adaptive bare probes, is
$$
 \Delta_N(s)=\tfrac14[r^N-(r-cs)^N].                              \tag{4}
$$
To prove this, split a private subeffect $c a_j I$ from each large ordinary word and call it a false A. The residual ordinary subeffects are positive and sum to $(r-cs)I$. Grant the observer a flag distinguishing this combined group of false A and true A sent to large words from **everything else**, revealing the other actual marks perfectly. Inside the combined group send word j with probability $a_j/s$ in both cases. The original observations can be recovered by dropping the extra labels. For $s=0$ the bound is trivial.

Let R be the unnormalized distribution of a transcript generated entirely by ordinary trials, including the false A indicators in this enlarged experiment. It has mass $r^N$ under either hypothesis. On any such record with at least one false A, replacing its first false A by a genuine A gives the same observed history and multiplies its probability by $\eta/c>1$ under A. This follows pointwise conditional on each common past and any policy seed. Distinct records contribute disjointly. Therefore on this part of R the two available decisions cost at least $(1+\eta/c)R/4$ for deciding B and $R/2$ for deciding A, including the prior. Their minimum exceeds the raw contribution $R/4$ by at least $R/4$. The mass of that part is $r^N-(r-cs)^N$ by independent reset. Elsewhere the ordinary component alone already costs $R/4$. This proves (4). Exchanging A and B gives the corresponding bound for $L_A$.

## FFA10 · CONDITIONAL · Ten if the penalty is chosen early, eleven if it is chosen late

For the FFA5 devices and signal targets, a **fixed** loss $L_B$ needs exactly ten symbols at every positive finite N to attain the raw risk. Nine makes every word large by FFA2, so (4) with $s=1$ is positive. Ten suffices by isolating A, guessing B if no A arrives, and merging into 5 for the signal. For $L_A$ isolate B, guess A by default, merge both into 1 for the signal and use the known $x=1$ decoder. Both arms can use their own preparations.

Now keep one assignment for both losses. With ten symbols at most one ordinary effect is small. If either A or B has at least half its mass on large words, one of the two losses incurs excess at least $\Delta_N(1/2)$. Otherwise both marks go to the same small word with probabilities greater than half. Under each hypothesis the records with precisely one mark, sent there, contain a common submeasure of mass at least $N\eta r^{N-1}/2$. Indeed condition on its time and use the same ordinary policy on every other trial. Add over these exclusive hidden paths, even if their reported records overlap. This submeasure is **additional** to R, so either loss costs at least $N\eta r^{N-1}/8$ above the raw risk, by superadditivity of the minimum. This exceeds (4) at $s=1/2$ by the difference of Nth powers and $\eta>c$.

Thus the worst excess over the two losses is uniformly positive for every common ten-symbol assignment. This lower bound even allows separate probe policies once the assignment is fixed. At 7200 launches the excess exceeds .0000218 in the cost units of the test. With eleven symbols the exact raw mark record suffices for both decisions at any disclosure time. The change from ten to eleven therefore occurs with the same prior, devices, number of launches, signal requirement and two possible terminal decisions. The requested error penalty alone changes. The distinction depends on the order of choosing the assignment and the loss. Both decisions may be computed after the last launch.
