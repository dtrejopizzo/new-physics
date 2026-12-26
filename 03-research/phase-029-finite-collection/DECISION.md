# What the finite record can decide

## Record check

12 December 2026. Checked [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 028-35, [brief](../../01-context/RESEARCH-BRIEF.md), [GX1–GX5](../phase-028-orbital-readout/RECOVERY.md), [GT1–GT2](../phase-028-orbital-readout/TRIAL.md), [cut](../phase-027-memory-witness/CUT.md), [internal records](../../02-foundations/INTERNAL-RECORDS.md), [prior art](bibliography/), [finite propagation](ERROR.md), [phase readout](INTERFACE.md) and [clocked comparison](PASSIVE.md). The held-out input is shared with NI4 and NP2. The rounded bounds, allocation of errors and additional 300 ps readout allowance were selected after evaluating the finite model. These are prospective tests with no experimental data.

## ND1 · CONDITIONAL · A stable measurement on each specified span

Use the same **known** code on all shots. Randomize fairly between NC1 and NI2. Retain four reports as in GX2,
$$
              (q/2,\ r_1/2,\ r_2/2,\ (1-q+r_0)/2).
$$
Here q is the rejection probability and r is the conditional phase branch law. All orbital failures reject on the first branch, and all phase-branch failures go to label zero. Calibration occurs in separate trials. No postselection or adjusted priors. The definition is a single positive operator valued measure, including when its first two binary coarse grainings serve as compatible observables. Use many identical preparations to reconstruct the reduced orbital state. For the continuum interface assume the flux conversion and phase convention of GX1. This allows calculation of position, momentum, energy and the specified temporal mode distributions using their original spectral laws. In neither case does the reconstruction return a sharp pair on an individual electron.

First use the exact collision at finite t and ideal spectral weights $w_j=(1+\cos(\theta-2\pi j/3))/3$. With the right-linear inner product use NE4 and write the density in the nonorthogonal basis as in GX2 with coefficient b of $|g\rangle\langle g|$ and c of $|g\rangle\langle f|$. Then
$$
 2\sum r_j e^{2\pi i j/3}-m=(h-m^2)c+(1-|m|^2)\bar c,\qquad
 q=q_f+(q_g-q_f)b+2\Re[(z-mq_f)c].
$$
For total variation $\delta$ between two report laws the change of the first left side is at most $4\sqrt3\delta$ by the diameter of its four possible scores. The change in q is at most $2\delta$. Use the reverse triangle inequality on the first equation, then the second.
$$
 \begin{aligned}
 |\Delta c|&\le C\delta,\quad C=4\sqrt3/(1-.0005-2(.004)^2),\\
 |\Delta b|&\le D\delta,\quad D=[2+2(.00014+.004(.000043))C]/.499,\\
 d_{\rm tr}(\rho,\rho')&\le |\Delta b|+(1+|m|)|\Delta c|<11.1\delta
 \end{aligned}
$$
for distinct inputs. The last bound follows by eliminating the target coefficient using trace. It uses the conditional arithmetic ceilings of [NE4](ERROR.md).

Now charge the phase compression .000147 in full-report variation, phase implementation .0001 conditionally, and orbital implementation .0005 conditionally, for a full bound $\eta=.000447$. Each compressed report effect thus differs from its nominal effect by at most $\eta$ in operator norm on the span, as does any subset effect. In particular the orbital branch alone has operator error at most .0005. On the difference of two states the law perturbation is at most $2\eta d_{\rm tr}$ by decomposing the traceless difference into its positive and negative parts. Hence for the **actual, calibrated, linear, spectator-independent** measurement the inverse coefficient is below $1/(1/11.1-2\eta)<12$. Known independent whole-report retention $4/5$ with a common replacement increases that bound to 15. This optional channel is separate from launch costs and the occupation erasures of the manuscripts.

For each code calibrate the four effects by measuring f, g and the normalized $f+g,f+ig$, keeping their computed normalizations. The resulting diagonal and two off-diagonal quadratures give all matrix entries. The nominal gap is open, so finite perturbations within the declared budgets preserve the rank. The reconstruction uses the measured map or a declared approximation. Under the independent, stationary sampling assumptions of GX5, four million fresh trials with calibrated retention and known map give trace error at most .030 with failure probability at most $14e^{-8}<.005$ for the closest-law estimate. If the fitted map has certified uniform TV error $\lambda$ from the true retained map, replace .030 by $30(.001+\lambda)$, by adding the two fitting errors to the triangle inequality. Finite control data need their own confidence allocation.

## ND2 · NUMERICAL · Distinct predictions for different resources

Here the first decision assigns g on report one of the mixed detector, f otherwise. The success on equal priors is $1/2+(q_g-q_f)/4$. For the nominal spectral weights the other rows have equal energy laws except for the merged acceptance. The variation therefore gives that same optimal classical decision. The second decision uses the likelihood rule on NP2's four site reports.

| Test before optional loss | 100 ps delay | Translation by 32 natural lengths |
|---|---:|---:|
| Active parity and phase, first-event rule | .6249932 | .6259860 |
| Free clocked site groups | .6109282 | .7246152 |

Both assume the same launch clock, guide lengths, occupation, reference supply, preparation and nominal time budget. They have **different** analysis networks. The active receiver also needs the phase template and programmable plates. The free site rule needs no template change between codes. The numerical separation for translation persists under the ND1 error budget even for optimal processing of the active four reports since optimal success changes by at most the average TV perturbation. For the free apparatus allow .0005 additional TV on each input. This comparison does not optimize either full hardware class. A site-resolved record can carry information omitted by a parity decision. The application of a clock to the readout invalidates the stationary chance comparison for uncovered labels.

The nominal report laws for the withheld normalized state $f+(1-i)g/2$ are approximately $(.083359,.187001,.090776,.638864)$ and $(.084152,.187531,.090724,.637593)$ respectively. See [direct superposition](experiments/evolve.txt), [finite trine](experiments/interface.txt) and [free control](experiments/passive.txt). With coherent branch calibration and the stated errors a conservative prediction is agreement in each active probability to .001 before sampling error. Indeed the accepted-amplitude error for this superposition is at most $1.71\gamma/\sqrt{1.49}$, giving below .00003 probability error, and all trine moments are bounded by NE2. Compare only after accounting for optional erasure. Use the [NI4 signed test](INTERFACE.md) on separate phase trials as an independent check. A known packet with the same energy distribution and a different phase must be included in the calibration set.

## ND3 · CONDITIONAL · Which physical errors would invalidate the test?

For the orbital test allow .0005 in the probability of each incident rejection, **uniformly** including possible correlations. For example take .000228 for reference timing at 10 fs as in GT2, .000072 for transfer, .0001 for propagation, .00005 for mirror mixers and storage and .00005 for additional counting or deadline errors. The first two use trace distance of the prepared joint state with all failure flags. For the trine use the stricter [NI4](INTERFACE.md) allowance, with its own transfer and loss allocation. A common interface must meet both conditions. The reference is ignored on phase trials. A sufficient coherent-error budget on a fixed sector is
$$
             \sum_l \|\widetilde V_l-V_l\|
             +\int\|\widetilde H(s)-H(s)\|\,ds ,
$$
in dimensionless units after removing known common phases. Telescope the gates and integrate the derivative of the product of one exact and one inverse actual evolution. Contract the purified trace distance under the measurement. Environment coupling, loss, detector response and sector violations require separate bounds or an enlarged model.

For scale, an uncompensated full contact error of 2000 for time $\Delta s$ consumes $2000\Delta s$ in this sufficient budget. The .0001 allowance would restrict it to $5\cdot10^{-8}$ units, about $8\cdot10^{-19}$ s. This worst-case bound is extremely demanding. It is neither a necessary switch time nor a detector bandwidth inferred from the pulse. Designing for an already-on contact, pulse shaping or using the free sorter changes this cost and requires fresh calibration. No realism of the single-band model at 82.7 meV contact, nanosecond coherence, subpicosecond gates, screened interaction or calibrated modal conversion is established.

Under the independently monitored conditions of GT1–GT2, including a pure reset test on **all** other accessible memory, NC2 gives $q_O\ge e_O/4-.0005$ and NE4 gives $q_O<.000043+.0005$ on the reference orbital. The original score puts +2 on a correct guess in the half branch, −30 on rejection in either calibration branch with probabilities .4 and .1, and zero elsewhere. For the two-level null its conditional mean is at most $\sqrt3-1+.0075$. The hypothetical three-label control of GT2 has mean at least $62/75-.0075-12(.000043)>.81865$. The same four million trials and threshold .780 yield each one-sided failure probability below .00337 by the .027 deviation argument. Guess erasure at 20 percent is included in the alternative. It is not allowed on the monitoring branches. This is a **different** experiment from four-report reconstruction. The count excludes equipment calibration.

## ND4 · NO-GO · Equal transmitted energy spectra do not certify transfer

Insert the unitary multiplier $e^{i\theta(u)}$ ahead of L on the signal only. It leaves every energy histogram and total transmitted norm unchanged for every input. Yet the aligned f becomes g. Its orbital rejection changes by more than .499 in the model. Thus a throughput test alone cannot validate even the two-dimensional compression. Nor can perfect knowledge of these two spans certify the full continuum promise. An operation on the orthogonal complement may route an orthogonal incident packet to the target while transferring its label to an unexamined environmental register. A channel that projects on the code versus its complement, preserves the former and replaces the latter by f is an explicit example. It violates the uniform bound and is invisible to every in-code input. The null test must independently justify its orbital guarantee.

An extra accessible level, if established, would identify a failure of a two-level model with a particular boundary around the apparatus. An omitted path, spin correlation, other external register or detector memory can give the same record. [ZE2–ZE5](../../02-foundations/INTERNAL-RECORDS.md) give the indistinguishable realizations. The current detector cannot identify microscopic constituents. A compositeness interpretation requires an independent interaction prediction and controls that distinguish it from ordinary internal and environmental degrees of freedom.
