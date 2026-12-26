# Robustness, clock budget and testable contrasts

## Record check

13 December 2026. Read the [design](DESIGN.md), [original brief](../../01-context/RESEARCH-BRIEF.md), [routes through 030-27](../../05-meta-and-planning/ROUTES-INDEX.md), [prior-art comparison](bibliography/PRIORITY.md), [two-code geometry](GEOMETRY.md), [calibration budget](../phase-030-local-readout/FILTER.md), [phase controls](../phase-030-local-readout/REPORTS.md), [shot assumptions](../phase-027-memory-witness/TEST.md) and [common response matrix](SEVEN.md). The project, context and literature checks covered stability of restricted tomography, perturbation of a detector, common rejection, linear embedding and loss of injectivity. Here the perturbation acts on the entire measurement, so this argument also applies when no access to the raw counts is specified.

## UR1 · PROVED · A coherent way to erase a signal in the common rejection

Let $S$ be the three-dimensional incident span, $R$ the compression of Q to S, $F=|f\rangle\langle f|$, $P=I_S-F$. Suppose $PRP\ge\lambda P$ with $q_f<\lambda$, and write $\gamma=\|PRf\|$. The lowest eigenvalue $\mu$ of R is at most $q_f$. All other eigenvalues are at least $\lambda$, since any two-dimensional subspace meets the range of P. Choose a lowest unit eigenvector h phased to have nonnegative overlap with f. On the range of P,
$$
              (PRP-\mu I)Ph=-PRf\langle f,h\rangle .
$$
Thus $\tan\theta\le\gamma/(\lambda-q_f)$ for the angle between h and f. Rotate f to h by angle $\theta$ on their plane, taking the identity on its orthogonal complement including outside S. If h equals f, take identity throughout.

Replace each effect by $U^\dagger M_j U$. Every incident law moves in total variation by at most $\|U-I\|=2\sin(\theta/2)\le\theta$, since the trace distance between a unit vector and its rotation is at most their Euclidean distance. Convexity and tensoring by identity give the same bound on mixed and correlated inputs. On S the rotated rejection now has no coherence with f and positive contrast on both alternatives. This holds as well if rejection is a known marking of the reports. A rotated reader with at most six reports is unstable by [UG3](GEOMETRY.md). No assertion about whether this rotation can be synthesized by the existing gate sequence is needed for an aggregate error model.

## UR2 · CONDITIONAL · Three minimum counts for the same physical reader

For LF4, [UG6](GEOMETRY.md) has $\gamma<.000092$ and both coherence forms active. Use $\lambda=1/4$ and $q_f<.000029$. The rotation costs less than .000369, below the .0005 full-law allowance. It weakens the monitoring inequalities by at most that cost. The raw reader has full rank on the six-space by [US3](SEVEN.md). Consequently the following counts include a single rejection and work with the input family fixed in [the design](DESIGN.md).

| Requirement on the orbital inverse | Smallest number of reports | Reason |
|---|---:|---|
| Unique state from exact probabilities | 4 | UG2–UG4 allow stochastic regrouping of accepted cells at exact precision. Its inverse has sharp exponent 1/2. This is a different table from LR5. |
| Finite uniform K for the exact nominal detector | 6 | UG1 gives necessity. [UW1–UW3](SIX.md) give a deterministic table. |
| Uniform finite K throughout the .0005 calibration neighborhood | 7 | UR1 excludes six. US3 constructs seven with K below 6.65. |
| K at most 14 at nominal operation | 7 | The lower bounds in UG6 and UW3 exclude six. US3 suffices even under the full allowance. |

[UW4](SIX.md) gives a second mechanism for the loss with six. It preserves Q even away from the promise by changing the classical table on rare trials. The rotation above instead applies to any six-report realization with that initial Q. [UG7](GEOMETRY.md) also gives an actual collision within TV 1/14001 when arbitrary measurement mixtures are allowed. Calibration means that each fixed map is known to its own decoder. Knowing a perturbed map cannot invert a collision. This characterization does not give a lower bound of seven for every restricted componentwise manufacturing error model, nor for a redesigned rejection effect with large coherences. The sharp count is for the fixed experiment and declared ball. The first three counts hold after known independent retention $\eta>0$ with a common replacement, since the law differences scale by $\eta$. The fourth holds at 4/5 retention, but fails for retention below 1/14 since all measurements contract trace distance. A zero retention gives identical laws.

The electronics can already distinguish 8625 bright cells internally. This is a result on **reported values**, with existing internal resolution held fixed. Both deterministic tables cost three bits per bright cell. The [LF4 schedule](../phase-030-local-readout/FILTER.md) uses up to 26 local layers at .5 ps per layer with scale 8.27 meV. The 13 ps active control and .5 ps path recombination leave 286.5 ps of the 300 ps allocation for routing, storage, clock and counting, after the separate 1.783 ns flight. None of these is an inferred universal detector bandwidth. Meeting the phase, transfer, timing and paired collection budgets in an electronic device is unverified.

## UR3 · NUMERICAL · Direct discrimination of the previous ambiguity

Use the two incident mixtures of [LR5](../phase-030-local-readout/REPORTS.md) with $(b,\Re c,\Im c)$ respectively $(.0161610435,.0002930820,-.0000439897)$ and $(.0177429455,-.0008158364,-.0006141865)$. Set the remaining population by the exact overlap. Both are interior states. Their unrounded parents under the computed four-report map were chosen to have the same law. Fixed rounded states need not collide exactly under any other map.

Under the seven-report table, the [computed variation](experiments/seven.txt) is .00463620. Preselect reports 1–3 as one event. Its probability decreases by .00463620 to displayed precision between the delay mixture and translation mixture. The computed change in rejection is below $10^{-9}$. For the phase probes $(f+(1\pm i)g_i/2)$ normalized separately, the variations between signs are .144024 for delay and .125044 for translation. The event separating the signs for the first code can be taken as report 3 and for the second as report 4, with absolute gaps above .132 and .120 respectively before rounding. Under substitution in the US3 formula the error for each listed **single-state event** is below .00001. For instance the sum of the three base errors is below $6\cdot10^{-7}$ and the two small mixed coordinate norms are below .02. A single phase-state triple has one-norm below 1.02. The additional .0005 TV per preparation yields a pre-retention separation above .00361 for the mixture event. These are predictions conditional on the stated preparations. No experimental data were used.

## UR4 · CONDITIONAL · A finite run

Prespecify the two mixture settings, randomize trial order and keep all launches. Report the difference in frequencies of event 1–3. For two million independent shots per mixture, Hoeffding's inequality for the two-sample contrast gives a one-sided tail at most $\exp(-2000000\,t^2)$ at margin t, by the sum of squared ranges. Threshold .0018 separates a nonpositive gap from a gap at least .00361 with either error below .0016. This protocol precedes optional erasure. It tests one response prediction. Swap spectator spin labels, scramble the relative phases in separate coherent controls and compare the full seven-bin frequencies. Detectable spectator dependence at fixed orbital marginal refutes the identity action on spectators. Passing finitely many probes cannot certify all continuum inputs.

For tomography, assume independent repeats from one fixed orbital density operator. Choose the state in the union with smallest TV to the empirical law, breaking ties by a fixed rule. A minimizer exists by compactness. Since variation is the largest one-sided subset discrepancy, with n launches
$$
       \Pr(\mathrm{TV}(\widehat p,p)>t)\le126\exp(-2nt^2)
$$
by the Bernoulli bound for each nonempty proper subset, including both members of every complement pair. See the [sampling precedent](../phase-028-orbital-readout/RECOVERY.md). The estimate is within $2Kt$ in trace distance by the minimizing property. At four million launches and $t=.00113$, the tail is below .0047 and the trace error is below .0151, or .0189 with the specified independent 4/5 retention. With a separate uniform decoder calibration error $\xi$ replace $t$ by $t+\xi$ and use the inverse bound of the fitted forward map. If only the nominal detector is used for decoding, charging .0005 as this extra discrepancy gives below .0217 without erasure. These are conservative sufficient counts. They assume the fitted laws are exact up to the stated discrepancy and no unmodeled preparation drift.
