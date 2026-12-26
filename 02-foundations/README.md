# Shared foundations

Read [Forms and measurements](FORMS-AND-MEASUREMENTS.md) before comparing state bounds with inference. It reconstructs the pure-state Gram argument and fixes measurement vocabulary across A, B, D and E from [T01 and J08](../00-references/observables/). See [phase 001](../03-research/phase-001-fermi-leakage/) for the separate time convention. Add an entry only when a definition, proof or resource is reusable across phases. Preserve original sources in [references](../00-references/).

Then read [composite motion](COMPOSITE-MOTION.md) for programs A, C and D. It reconstructs the external and relative canonical pairs with [source locations](../00-references/composite-motion/), and separates preparation uncertainty from the effect of an accessible record in [phase 024](../03-research/phase-024-delayed-axis/INTERNAL.md).

For phases 025–026 and later D and F studies read [internal records](INTERNAL-RECORDS.md) next. It distinguishes accessible spin, tests of effective dimension and evidence for a microscopic constituent, with [sources](../00-references/electron-structure/).

The [single-operation test](INTERNAL-RECORDS.md#one-spin-operation-with-unrestricted-prior-correlations) extends that comparison to a spin initially entangled with arbitrary motion. Use it alongside the [calibrated memory experiment](../03-research/phase-027-memory-witness/) and [limits on identification](../03-research/phase-039-training-cost/IDENTIFICATION.md). The [interactive illustration](../05-meta-and-planning/17-SPIN.html) separates information in correlations from a separate channel for the message.

For a separate operational check on what carries a correlated record, continue to [the two-operation test](INTERNAL-RECORDS.md#can-two-interventions-reveal-what-carries-a-record). It includes a prediction for a reserved setting and a classical control with the same mean calibrations.

For phases 005, 011, 022, 032 and the separate control in 039, read [one coherent response and four displacements](CROSS-TANGENTS.md). The [exact calculation](cross.py) and [receipt](cross.txt) use the polynomial profile in GDT4. GDT8 relates the observed local tradeoff to conventional line and rotor inequalities.

The [six-path test](INTERNAL-RECORDS.md#can-a-spin-test-survive-classical-changes-between-shots) tolerates changing gates between launches. Read the minimal length and sharp bright alternative before the external-memory construction and the matched reference in ZE20.

Next read [recoverability from two optimized tests](RECOVERY.md) for GMR1–5. [GMR6–8](RECOVERY.md) use additional signed inputs to test intermediary quantum dimension. The [certificate](recovery.py) loads the pinned cross.py and gives the [support intervals](recovery.txt). For a causal implementation read [one pole and five capture levels](POLE.md) and [the thermal comparison](THERMAL.md). Their [pole calculation](pole.py), [output](pole.txt), [thermal checks](thermal.py) and [output](thermal.txt) use only the standard library. These controls connect 003, 005, 013, 022, 032 and the interpretation of 039. Distinguish charging the blank response, the fixed rejection convention and the separate delayed choice made on loaded storage.

For a sharp answer to the memory question in GMR6–8 read [exact scores with bounded storage](DIMENSION.md). The [rational checks](dimension.py) and [output](dimension.txt) cover the optimal branch construction and the revised 18-group test. The classical side record counts separately from the quantum register.

Read [passive storage](PASSIVE.md) after [dimension](DIMENSION.md) for the vacuum decoder, filled background bound and restricted test.

Read [delayed binary signs](SIGN-STORAGE.md) after passive storage for the sign-subspace criterion, Gaussian shifts and the timing control on C.

Read [visibility](VISIBILITY.md) after sign storage for the sharp early benchmark, coherence model and the step-dependent Gaussian compatibility test.

Read [mixed binary decisions](MIXED-SIGNS.md) after visibility for the phase test on sign spaces, the temporal reduction and a noisy Gaussian control.

Read [three passive modes](THREE-MODES.md) after mixed binary decisions for the bounded spatial memory comparison, the grid reduction and the independent loss test.

Read [minimum passive memory](MODE-LAW.md) after three modes for the general spectral test, the complete auxiliary-state curve and the path-population control.

Read [path-dependent contrasts](PATH-CONTRASTS.md) after the mode law for the two-path strict threshold, the single-vacuum counterexample and the matched-marginal electron control.

Read [mixing across paths](PATH-MIXING.md) after path contrasts for the three-path optimum and the four-path counterexample to separate storage.

Read [five-mode margins](MARGIN.md) after path mixing for the original rank bound, optimized changed source, control preparations, extra survival and calibration budget.

Read [the exact five-mode optimum](FIVE-OPTIMUM.md) after the GNB and GNC comparisons for the two branch certificates, necessary subspaces and sharp original threshold.

Read [the sign-dependent optimum](OFFSET-OPTIMUM.md) after GNC and GND for the tensor certificate, exact alignment interval and conditional post-capture delay.

Read [protected pair](PROTECTED-PAIR.md) after the offset optimum for the five-output correction criterion, channel ambiguity and rerouting test.

After GNF read [Distributed encoding](DISTRIBUTED.md) for the exact dedicated-pair benchmark and a strict three-slot improvement under uniform partial dephasing.

After GNG see [Necessary visibility](VISIBILITY-CONVERSE.md) for a five-slot bound covering arbitrary rotations and partial capture.

After GNH read [Common decoder](COMMON-DECODER.md) for the coupling between the two branches and the stronger visibility and hold tests.

After GNI read [Rotating both rays](TWO-RAYS.md) for the joint plane width budget, fractional diagonal price and revised exclusion.

After GNJ read [Plane and line prices](PLANE-PRICE.md) for the width cost, angular exclusions and necessary decoder geometry at visibility .908.

After GNK read [Companion slots](SLOT-BALANCE.md) for the exclusion at .908 and the improved hold bracket.

After GNL read [Shared capture](SHARED-CAPTURE.md) for the joint input price and the exclusion at .93.

After GNM read [Asymmetric capture](ASYMMETRIC-CAPTURE.md) for a certified optimized family threshold and a better achievable setting.

After GNN see [Balanced bound](BALANCED-BOUND.md) for all six-input contractions with one balanced fourth-path splitter.

After GNO read [Unequal splitter](UNEQUAL-SPLITTER.md) for the off-block spectral price and all mixing ratios.

After GNP read [Filtering and two disjoint mixers](TWO-MIXERS.md) for GNQ1–4, phase 039 bounds for separate capture.

After [GMR](RECOVERY.md) read [Three sensitivity tests](THIRD-ANALYZER.md) for the arbitrary finite label criterion, changed base and a specific filter control. [Exact arithmetic](third.py) imports the GMR and GDT calculations and generates this [receipt](third.txt).

After GNR see [Two physical analyzers and the lost direction](WEAK-DIRECTION.md), [rational checks](weak.py) and [receipt](weak.txt). The GDT, GMR and GNR scripts supply the physical Gram matrix and spectral enclosures.

After [GNS](WEAK-DIRECTION.md), [Phase cycling and sharp recovery](PHASE-CYCLE.md) removes pure reference preservation and includes a ten-pair calibration. [Rational checks](cycle.py) use the weak-direction dependencies and generate this [receipt](cycle.txt).

Follow [GNT](PHASE-CYCLE.md) with [Late choice of an output sign](LATE-SIGN.md) for a phase-dependent simulation, a near-tight fidelity-null bound and a physical displacement control. The [exact check](late.py) imports GNS and writes this [receipt](late.txt).

After GNU read [Cost of the original pulses](PROBE-COST.md) for adaptive lower bounds, a reoriented reader and the full-table comparison. [Rational checks](probe-cost.py) import the GNU dependencies and produce this [receipt](probe-cost.txt).

After GNV read [Full-table verification](FULL-TABLE.md) for the fixed five-port test, then its [witness](table-witness.json), [checks](table-bounds.py) and [receipt](table-bounds.txt).

For the bridge from GDT local sensitivities to finite sign decisions read [the conversion theorem and its obstruction](SIGN-LAW.md), then the [rational checker](sign-law.py) and [receipt](sign-law.txt).

Follow GNX with [raw guessing and inaccessible coherence](RAW-SIGN.md), its [rational verifier](raw-sign.py), [rounded data](raw-sign.json) and [receipt](raw-sign.txt).

Then read [literal pulse translations](SHIFT-GAMES.md), the [integration and price checks](shift-games.py), [rounded witnesses](shift-games.json) and [receipt](shift-games.txt).

After GNZ read [path storage and visibility](PATH-NOISE.md), the [checker](path-noise.py), [prices and readers](path-noise.json) and [receipt](path-noise.txt).

For the all-basis obstruction and a better eight-mode realization read [eight paths](EIGHT-PATHS.md), the [verifier](eight-paths.py), the [isometry data](eight-paths.json) and the [receipt](eight-paths.txt).

Continue from GOB to [the two-output bound](TWO-OUTPUTS.md), [exact calculation](two-outputs.py) and [receipt](two-outputs.txt) for a uniform quadratic limit and a two-mode equality test at leading order.

After the quadratic limit read [storage dimension and onset](ONSET.md), the [checker](onset.py), [integer witnesses](onset.json) and [receipt](onset.txt).

For the exact resolution of the GOE rank question use [ten paths and the first extra path](CRITICAL.md), the [integer verifier](critical.py), [root center](critical.json) and [receipt](critical.txt).

Then read [finite visibility and path replication](SPLIT.md), its [checker](split.py), [prices and readers](split.json) and [receipt](split.txt).

For the role of the inaccessible environment continue to [spatially correlated paths](SPATIAL-NOISE.md), the [comparison checker](spatial-noise.py) and [receipt](spatial-noise.txt).

[Fixed path probes and cycle phases](CYCLES.md) gives the three-path counterexample and the general binary test.

[Reversed phase masks](PHASE-MASK.md) tests fixed and free encoders on the crossed pulse.

[Three classical reports](THREE-REPORTS.md) characterizes pure path experiments and the connected free-encoding case.

[Independent sector orientations](SECTORS.md) separates the free weak-coherence optima and gives a qubit diagnostic.

[Finite triangular storage](FINITE-SECTORS.md) compares the fallback optimum with a calibrated phase-sensitive mixer.

[Joint sign recovery and orientation sensing](JOINT-SENSING.md) gives support bounds, a one-bit test and an adaptive policy.

[Exact refinement tests](EXACT-REFINEMENT.md) distinguish coarse answers, classical processing of a raw parent, and quantum subdivision of a fixed effect.

[Orbital tunnel action](ORBITAL-ACTION.md) gives the minimum mixing time, coherence limits and full-state classical simulation distance for the three-setting analyzer.

[Joint response and dephasing](DAMPED-POLE.md) gives the prefix bound, resonant witness, finite-time coherence threshold and a count prediction.
