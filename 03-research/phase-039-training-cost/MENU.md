# Which calibration preparations are indispensable?

## Record check

13 December 2026. Read the [design](DESIGN.md), [comparison](bibliography/), [context](../../01-context/), [routes through 038-12](../../05-meta-and-planning/ROUTES-INDEX.md), [two-plane completions](../phase-032-three-packets/CALIBRATION.md), [QN1–3](../phase-032-three-packets/NINE.md), [038 replacements](../phase-038-common-accuracy/CALIBRATION.md) and [prior tomography](../../00-references/finite-probes/). Searches covered blind directions, informational completeness for a property, incomplete tomography, contamination, state-dependent replacement and adaptive discrimination. The learned decoder changes the no-information premise of 038-9 through 038-12. The extension from the two old planes to arbitrary fixed menus, and the numerical directions and constants below, followed inspection. See [attacks.py](checks/attacks.py) and [its output](experiments/attacks.txt).

## Definitions

The signal and every trusted probe are density matrices on the same three-dimensional packet space. All effects are bounded on this space. Use the conventions of QN1, linear inner product on the right, $M$ for the nominal raw POVM including rejection, and $M(H)_i=\mathrm{tr}(M_iH)$. TV of a difference of equal-mass finite measures is half the absolute norm. Any fixed learned rule for reporting an event is a vector $d_i\in[0,1]$ conditional on each raw cell, even after randomized grouping. The desired noisy event effect is $A_0=aA+(1-a)\mathrm{tr}(A)I/3$ for $0\le A\le I$, $a=.08$. Successful learning puts the operator norm of every event error below $e=.00005$. Indeed absolute expectation over states has supremum the operator norm of a Hermitian matrix. The raw drift radius is $\delta=.0005$.

## FCP1 · NUMERICAL · A single spectral event

Take the traceless H of [JXB2](../phase-038-common-accuracy/CALIBRATION.md), real TX cross coherence with QN1 slope seven equal to one. Thus $D=\|H\|_1/2<1.01$ and $R=\|M(H)\|_1/2$ satisfies $.1489<R<.149$ including the column error. The positive band energy and momentum partitions correspond by relabeling. Divide $[.05,2.05]$ in u into 128 equal bins. Use the fixed [printed mask](experiments/attacks.txt), low energy first, union of the ones. Its ideal effect A satisfies
$$
 \mathrm{tr}(AH)>.633 .
$$

The ideal integrand is
$$
 2\cos^2(\pi(u-1.05)/2)\,[\cos(2\pi u+32\sqrt u)-\Re m_{TX}] .
$$
This follows from the packet phases and first diagonal trace correction. The event selects positive computed cosine at each bin midpoint. No exact root classification is needed. Integrate on the selected bins by 32 midpoint cells each. The inner phase has first and second derivatives bounded by 78 and 716 in magnitude. The squared cosine has first and second derivatives bounded by $\pi/2$ and $\pi^2/2$. Hence the integrand has second derivative bounded by 20000. The integrated error is below $2(20000)/(24\cdot2048^2)$ by Taylor's formula. Add $10^{-9}$ for the printed overlap and [ACS3](../phase-035-alphabet/SPECTRA.md) arithmetic, including rounding of the phase arguments of magnitude below 60. The check gives a lower value .633881948. The tolerance permits coarser events, but this one also strengthens the [count bound](LOWER.md).

## FCP2 · PROVED · A directional test for any menu

The following construction works in any finite dimension with the appropriate state-independent background. Take any Hermitian K of operator norm one, $R>0$, $q=M(H)/(2R)$ and $0<\alpha\le1$. Form two raw devices
$$
 M_i^\pm=(1-\delta)M_i+\delta(|q_i|I\pm\alpha q_iK).
$$
Since $\sum q_i=0$, $\sum|q_i|=1$ and $-I\preceq K\preceq I$, these are mixtures with valid POVMs. Their uniform distances from M are at most $\delta$. The cell list, including the rejection cell, is unchanged.

If a learned d succeeds on both, averaging its effects and evaluating on H implies
$$
 (1-\delta)2R|q\cdot d|\ \ge\ a|\mathrm{tr}(AH)|-2De.
$$
The difference on an extremal eigenstate of K also requires $\delta\alpha|q\cdot d|\le e$. Consequently the two sets of successful decoders are disjoint whenever
$$
 \boxed{\ \delta\alpha(a|\mathrm{tr}(AH)|-2De)>2(1-\delta)R e.\ } \tag{1}
$$
This holds here with $\alpha=.6$, even for an uncompressed downstream reader. The signal contrast H and the probed direction K are **independent choices**. In particular the failure can lie in a calibration direction that is invisible to the target effect considered in isolation.

Suppose a fixed menu of trusted probes, finite or infinite, fails to span the real Hermitian space. Choose K orthogonal to that span. Every allowed probe has identical law under the two devices. Induction on histories gives identical training distributions under any adaptive choice from the menu, including independent random seeds. Because of (1), the two success probabilities sum to at most one. This excludes confidence above one half at every finite count. Arbitrarily accurate knowledge of all menu probabilities has the same limitation.

## FCP3 · NO-GO · Independent tests on the two old planes

Use the union of arbitrary states supported on either $(f,g_T)$ or $(f,g_X)$, even allowing arbitrary mixtures of these preparations. In packet coordinates prescribe $S^\dagger K S$ with only the two conjugate TX entries nonzero, then divide by the resulting operator norm on the packet space. Invertibility of S makes this possible. Neither family sees K. This defeats a guarantee based on those two families even if each plane is probed completely, regardless of training count. The same argument applies if only a single real phase of the missing TX coherence is restored. This is a consequence of the full specified disturbance ball. An enforced dynamical drift model excluding these replacements could change it.

## FCP4 · PROVED · A quantitative cost for weak excitation

For general probes write $k(\rho)=\mathrm{tr}(\rho K)$. The affinity of two discrete laws is the sum of square roots of the products of corresponding probabilities. Cauchy–Schwarz on a grouped cell shows merging outcomes can only increase affinity. First flag the replacement event and then discard the flag. The single-launch affinity under the two alternatives is at least
$$
 1-\delta+\delta\sqrt{1-\alpha^2 k(\rho)^2}
 \ \ge\ 1-\delta(1-\sqrt{1-\alpha^2})k(\rho)^2 .
$$
The last step is the chord inequality for the concave square root on the squared argument.

Include all independent strategy coins in a common seed. At depth j of its deterministic probe tree the drop in affinity is the sum over parent histories of the square root of their two reach probabilities multiplied by the conditional drop. This follows by factoring the two path probabilities. Upper-bound the geometric mean by the arithmetic mean and integrate over seeds. A test deciding plus on the plus-success set has error at most .05 on each device. Merging histories by that test gives affinity at most $2\sqrt{.95(.05)}=\sqrt{.19}$, by maximizing the two-outcome expression under those errors. Thus for every K with (1),
$$
 \tfrac12\sum_{s=\pm}\mathbb E_s\sum_{j=1}^N k(\rho_j)^2
 \ \ge\ \frac{1-\sqrt{.19}}{\delta(1-\sqrt{1-\alpha^2})}>5641
$$
at the chosen parameters. This is an average over the two particular devices associated with K. Padding stopped experiments with extra probes is permitted. For a fixed schedule the left side is its ordinary quadratic design form on K. This gives a necessary lower bound on its least excited direction. The [stronger unrestricted count](LOWER.md) uses another family.

## FCP5 · CONDITIONAL · Sharp fixed-menu criterion

For the stated ball, score and trusted inputs, **a predetermined menu permits finite calibration if and only if its real span is all Hermitian matrices**. Necessity is FCP2. For sufficiency select nine linearly independent members. Every Hermitian input is a real linear combination of them. Let L be the maximum coefficient one-norm over all density matrices and the nine fixed inverse columns in [the learner](LEARNING.md). This is finite by continuity and compactness. With m independent launches on each member, estimate the nine label probabilities by frequencies and extend linearly. On every nontrivial label subset up to complement the nine errors are simultaneously below $.0000416/L$ except with probability at most
$$
 2(9)(255)\exp[-2m(.0000416/L)^2]
$$
by the bounded Bernoulli estimate in FCL2. Choose m making this smaller than .05. The resulting error is at most .0000416 on all states and on every inverse column, stronger than both accuracy requirements of the simple construction in FCL3. That construction then works unchanged.

The exact minimum cardinality of a fixed menu is therefore **nine**, with an explicit nine-state design below. A fixed catalog used adaptively is covered. This statement does not limit the number of different states encountered along one realized branch of a random tree with a larger union of available probes. The independent nine-message minimum of 038 counts output symbols. The two counts arise from different obstructions.
