# Routes attempted

Read before each proposal. Search the entire project including [context](../01-context/). Check primary literature. Append one entry per attempt under a three-digit phase number and a running integer. Use exactly Target, Idea, Outcome, Why it stops, Reopens if and Where. Give the idea in two or three sentences, one evidence label per outcome and links to the actual record. Revisit only on the recorded trigger and document the change. Link any materially different successor.

## Entries

### 001-1 — Uniform suppression by a high carrier

- **Target** Does a large minimum rotor index force vanishing filled-sea weight uniformly over positive bands with zero endpoint values?
- **Idea** Integrate the continuous Fourier transform below the Fermi edge. Compare coherent sign patterns with identical populations and exact endpoint cancellation.
- **Outcome** NO-GO. For even W = N a half-positive, half-negative amplitude vector has leakage at least 1/(2592π²), even at fixed N/T and bounded second energy moment.
- **Why it stops** The diagonal single-mode estimate cannot control growing coherent bands. One zero trace does not eliminate their sum on the occupied half-line.
- **Reopens if** never
- **Where** [Derivation](../03-research/phase-001-fermi-leakage/COHERENT-BANDS.md), [screen](../03-research/phase-001-fermi-leakage/bibliography/SEARCH-2026-12-12.md).

### 001-2 — Simultaneous limits of width and endpoint order

- **Target** Classify uniform suppression for all integer sequences N → ∞, W ≥ 1 and 0 ≤ p < W.
- **Idea** Replace the one-trace signs of [001-1](../03-research/phase-001-fermi-leakage/COHERENT-BANDS.md) with moment annihilation and a Chebyshev residual. For necessity combine normalized discrete orthogonal polynomials whose Cauchy transforms have a common sign.
- **Outcome** PROVED. D tends to zero exactly when W/[N(p+1)²] tends to zero for the specified ideal sea and zero-extended band.
- **Why it stops** This classifies convergence of a worst-case quadratic form. It gives neither a calibrated detector law nor the sharp finite-band optimum.
- **Reopens if** A counterexample to the polynomial estimates or a domain or normalization discrepancy is produced.
- **Where** [Uniform proof](../03-research/phase-001-fermi-leakage/UNIFORM-THRESHOLD.md), [equivalent angle formulation](../03-research/phase-001-fermi-leakage/FINAL-MEMO.md#what-is-invariant-here), [design](../03-research/phase-001-fermi-leakage/DESIGN.md).

### 001-3 — Independent finite checks

- **Target** Do the grid identities, Fourier signs, duration factors and sign-pattern separation survive finite cross-checks?
- **Idea** Compare the finite-difference formula with exact sums. Integrate complex amplitudes directly in time and compare two spectral quadratures with endpoint estimates.
- **Outcome** NUMERICAL. All 459 rational comparisons, 24 time-domain amplitudes and six two-resolution cases passed the specified tests.
- **Why it stops** A finite grid does not test uniformity in p. The floating-point endpoints have no directed rounding.
- **Reopens if** A discrepancy, different arithmetic, revised gate family or changed Fourier convention requires an additional test.
- **Where** [Program](../03-research/phase-001-fermi-leakage/checks/), [design](../03-research/phase-001-fermi-leakage/DESIGN.md), [saved output](../03-research/phase-001-fermi-leakage/experiments/leakage.txt).

### 002-1 — Common finite-band excess electron

- **Target** Can the absolute source increment gap stay positive for a common band-limited preparation after separate background subtraction?
- **Idea** Change the equilibrium input in [001-1](../03-research/phase-001-fermi-leakage/COHERENT-BANDS.md) by one unoccupied orbital. Compare a band-limited packet centered at the aperture midpoint and a fixed packet straddling the starting edge. Erase coherence between frequency cells as a control.
- **Outcome** PROVED. The ideal supremum tends to one, a fixed packet gives a limiting gap of one quarter, and the cell mixture has gap at most 1/N.
- **Why it stops** The modes select different times. The occupation model is ideal.
- **Reopens if** A preparation restriction invalidates the witness or the background covariance changes.
- **Where** [Proof](../03-research/phase-002-excess-contrast/EXCESS-CONTRAST.md), [sources](../03-research/phase-002-excess-contrast/bibliography/).

### 002-2 — Time selectivity as a rival

- **Target** Can the unit limiting contrast of 002-1 alone rule out a response using only temporal intensity?
- **Idea** Bound both modes inside and outside a growing central interval. Compare the squared overlap of the unsigned envelopes on the same input.
- **Outcome** NO-GO. The intensity-only statistic has the same limiting gap of one for the midpoint packet.
- **Why it stops** The test has unmatched temporal profiles. The rival is a statistic and supplies no detector model.
- **Reopens if** never
- **Where** [Timing control](../03-research/phase-002-excess-contrast/EXCESS-CONTRAST.md).

### 002-3 — Finite amplitude checks

- **Target** Are the two asymptotic examples consistent with independent direct sums and geometric sums at finite N?
- **Idea** Evaluate complex amplitudes on two grids with distinct formulas. Check normalization and probability bounds before comparing.
- **Outcome** NUMERICAL. Sixteen amplitude comparisons met the 0.00002 absolute threshold for N = 16, 32, 64 and 128.
- **Why it stops** Two resolutions do not certify a limit or physical counts.
- **Reopens if** A new precision requirement, source family or discrepancy warrants another finite control.
- **Where** [Protocol](../03-research/phase-002-excess-contrast/DESIGN.md), [code](../03-research/phase-002-excess-contrast/checks/), [output](../03-research/phase-002-excess-contrast/experiments/contrast.txt).

### 003-1 — Is the one-body difference subspace sufficient?

- **Target** At a traceless rank-two one-body difference, decide exactly when the signal subspace preserves equal-prior binary distinguishability of gauge-invariant quasifree states.
- **Idea** Replace the single-counter contrast of [002-1](../03-research/phase-002-excess-contrast/EXCESS-CONTRAST.md) by the four simultaneous count probabilities. Compare their optimum on the two signal modes against a rotation of one counter, including the common covariance in the coincidences.
- **Outcome** PROVED. At each positive uniform efficiency, sufficiency is equivalent to commutation of the midpoint covariance with the signal projector. Otherwise one individually optimal counter plus one rotated orthogonal counter beats every signal-space POVM.
- **Why it stops** The exact optimum in M3 retains one individually optimal mode. The fully unrestricted two-mode optimum can differ.
- **Reopens if** The benchmark, rank, gauge symmetry, loss channel or decision criterion changes.
- **Where** [M1–M3](../03-research/phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [design](../03-research/phase-003-fermionic-readout/DESIGN.md).

### 003-2 — Finite-window obstruction to sufficiency

- **Target** Test whether the reducing-subspace exception of 003-1 occurs for finite positive-band matched-density electron pairs.
- **Idea** Use analyticity to rule out dependence after restriction. Test the compressed sea on the signal space by endpoint regularity, then independently by spectral support for a finite filled interval.
- **Outcome** PROVED. For every positive-length bounded interval the two-mode signal benchmark is strictly improvable in the declared channel, with half-line filling or a disjoint bounded filled band of nonzero width.
- **Why it stops** Strictness supplies no instrument-specific resolution threshold and depends on quasifree occupation statistics.
- **Reopens if** The channel itself is band truncated, the aperture changes to a soft noncompact filter or the incident filling changes.
- **Where** [M4–M6](../03-research/phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [aperture kernel](../03-research/phase-001-fermi-leakage/COHERENT-BANDS.md).

### 003-3 — A phase bit hidden from both marginal laws

- **Target** Quantify the comparison for a finite-energy input with opposite signed time–energy covariance and identical marginal laws.
- **Idea** Superpose two real even band profiles with opposite imaginary phases and tilt one counter toward an odd mode. Compare two independent integration rules and direct finite Slater enumeration.
- **Outcome** NUMERICAL. At efficiency 0.80 the predicted success rises from 0.65119819 to 0.65261843 with all outcomes included. The exact finite control changes distance from 2/5 to 58/125.
- **Why it stops** This is one explicit plane and a model prediction. Finite arithmetic gives no global optimality certificate.
- **Reopens if** A measured control error, thermal channel, revised pulse family or need for interval certification changes the example.
- **Where** [Input and covariance](../03-research/phase-003-fermionic-readout/ELECTRON-TEST.md), [program](../03-research/phase-003-fermionic-readout/checks/), [output](../03-research/phase-003-fermionic-readout/experiments/readout.txt).

### 003-4 — Can success alone certify exchange?

- **Target** Identify whether the signed word differences exclude independent draws from the two count marginals.
- **Idea** Replace the determinant coincidence by the product of occupations. Track the common offset in each word and test individual connected coincidences.
- **Outcome** NO-GO. The independent rival reproduces every difference for M2, including the success gain, while failing the predicted individual covariance test in M12.
- **Why it stops** Other correlated noise models can also create a deficit.
- **Reopens if** An additional calibrated restriction on competing count laws allows stronger identification.
- **Where** [M11 and M12](../03-research/phase-003-fermionic-readout/ELECTRON-TEST.md).

### 003-5 — Can the two-mode effects be captured at finite coupling?

- **Target** Implement the two orthogonal lossy occupation effects in one finite aperture.
- **Idea** Invert the terminal transfer matrix for two passively coupled storage levels. Check unitarity using outgoing flux and propagate a state error through the count decision.
- **Outcome** PROVED. The passive linear model realizes any bounded orthonormal pair at equal efficiency strictly between zero and one with bounded rates and a normalized four-word measurement.
- **Why it stops** Real interdot interactions, non-Markov effects and control limits require calibration. Unit efficiency is only a limit here.
- **Reopens if** A specified coupling constraint or nonideal charge process requires a different receiver model.
- **Where** [M13 and M15–M17](../03-research/phase-003-fermionic-readout/CAPTURE.md).

### 003-6 — Preparing the promised input without dropping trials

- **Target** Approach the required input covariances on the measured modes with finite-duration emission.
- **Idea** Emit on a biased auxiliary rail with exact passive evolution. Route the signal band by two unitary delay networks while bounding the occupied background and alias tails.
- **Outcome** CONDITIONAL. With coherent finite delay networks and tunable bias, every finite list of two-mode covariances is approximable to arbitrary accuracy without a herald.
- **Why it stops** The approximation supplies no guarantee at fixed laboratory bias, path count or phase coherence length.
- **Reopens if** A concrete bandwidth, bias or propagation budget permits a finite-device feasibility test.
- **Where** [Source construction M14](../03-research/phase-003-fermionic-readout/CAPTURE.md).

### 003-7 — Resolve rounding in the experimental comparison

- **Target** Bound the primary ideal success gap with absolute width below 1e-10.
- **Idea** The sampling rule of 003-5 triggered the precision exception of 003-3. Replace floating quadrature by rational polynomial enclosures and eliminate the gate rotation by a projected Gram inverse.
- **Outcome** NUMERICAL. The true ideal success increment at 4/5 lies in [0.00142023207508, 0.00142023207509] under the stated arithmetic bounds.
- **Why it stops** The enclosure addresses the ideal plane and exact inputs only.
- **Reopens if** The experimental parameters, gate, kernel or benchmark changes, or a bound is challenged.
- **Where** [Enclosure](../03-research/phase-003-fermionic-readout/ENCLOSURE.md), [code](../03-research/phase-003-fermionic-readout/checks/enclose.py), [endpoints](../03-research/phase-003-fermionic-readout/experiments/enclosure.txt).

### 003-8 — Distinguish a prior commutation diagnostic

- **Target** Can the norm of the mutual covariance commutator alone decide exact retention at fixed difference and efficiency?
- **Idea** Compare the diagnostic in Z23 with the support commutator in 003-1. Move a coupling from inside the signal space to a spectator and rescale it to preserve both singular values of the mutual commutator.
- **Outcome** NO-GO. Two three-mode examples have identical nonzero mutual commutator singular values 1/16 and 1/16 and opposite answers to the retention test.
- **Why it stops** This refutes a stronger proposed diagnostic, without challenging the earlier approximation method or its stated special cases.
- **Reopens if** never
- **Where** [M19](../03-research/phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [priority comparison](../03-research/phase-003-fermionic-readout/bibliography/PRIORITY.md).

### 004-1 — All four decisions on a freely chosen plane

- **Target** Eliminate the in-plane basis and competing decoders when both orthogonal gates can move.
- **Idea** The admissible-set change in [003-1](../03-research/phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md) permits a plane without either best single mode. Diagonalize its compressed difference, sum the positive word differences and use the conjugation exchanging the labels.
- **Outcome** PROVED. Equation (1) accounts for every word decision. Above the unit normalized score one signed branch suffices for the supremum.
- **Why it stops** A plane still has to be selected in infinite dimension.
- **Reopens if** The label symmetry, number of gates, quasifree statistics or decision prior changes.
- **Where** [G1](../03-research/phase-004-global-modes/GLOBAL-THEOREM.md).

### 004-2 — Can a best single mode survive free optimization?

- **Target** Compare the optimum against both signs and both branches of Corollary 3 in the frozen manuscript.
- **Idea** Parametrize planes as graphs over the signal space and multiply the decision threshold by the Gram determinant. Add a missing column parallel to the relevant residual and compare the linear gain with the quadratic penalty.
- **Outcome** PROVED. The free score strictly exceeds the exact retained-mode score for this pair. The vacuum control gives equality.
- **Why it stops** A strict witness alone leaves the global value and existence unresolved.
- **Reopens if** Unequal signal diagonal elements or an altered residual condition changes the threshold.
- **Where** [G2](../03-research/phase-004-global-modes/GLOBAL-THEOREM.md).

### 004-3 — Does escape from finite truncations prevent attainment?

- **Target** Decide existence of an optimal two-plane in the aperture Hilbert space.
- **Idea** Prove the Gram penalty has a positive semidefinite derivative. Use weak upper semicontinuity and coercivity of the threshold objective to test loss of norm, then differentiate at an optimizer.
- **Outcome** PROVED. The unique threshold root is attained and maximizing graphs satisfy the coupled bounded resolvent system (6) with zero threshold objective.
- **Why it stops** A generic stationary solution need not be certified global by its stationarity alone.
- **Reopens if** The graph domain, background contraction or allowed operations change.
- **Where** [G3](../03-research/phase-004-global-modes/GLOBAL-THEOREM.md).

### 004-4 — Global value without an aperture truncation

- **Target** Make the maximizing root in G3 computable to any requested tolerance.
- **Idea** Cover the four real entries of a Hermitian square root on a bounded box. Control trial error by the inverse resolvent identity, a gradient estimate and the threshold slope.
- **Outcome** PROVED. Finite lower and upper bounds converge, including the entire orthogonal complement.
- **Why it stops** The grid can be very large when the target threshold approaches one.
- **Reopens if** Numerical evaluation is required where the G5 matrix test fails.
- **Where** [G4](../03-research/phase-004-global-modes/GLOBAL-BOUNDS.md), [moments](../03-research/phase-004-global-modes/SPECTRAL-CHECK.md).

### 004-5 — A residual with a global guarantee

- **Target** Certify the score and localization of an approximate graph without searching the grid.
- **Idea** Use a tangent to the convex square-root correction and a lower remainder bound for the squared exterior product. Absorb both in a two-dimensional coercivity test against arbitrary increments.
- **Outcome** PROVED. A positive test matrix gives the upper error bound in (8) and strict uniqueness at a stationary solution.
- **Why it stops** The criterion is sufficient and can be inconclusive on other data.
- **Reopens if** A changed objective needs a different remainder bound or loses positivity.
- **Where** [G5](../03-research/phase-004-global-modes/GLOBAL-BOUNDS.md).

### 004-6 — Spectral evaluation of both graph columns

- **Target** Evaluate the infinite-dimensional resolvent and mode Gram integrals with rigorous tails.
- **Idea** Diagonalize the compressed sea in the interval logarithmic coordinate and express the constrained inverse by two resolvent poles. Integrate the transformed polynomial products using beta moments with norm control on the residual.
- **Outcome** PROVED. A positive four-variable complex linear system and weighted moments suffice for the graph coefficients, norms and count laws.
- **Why it stops** This representation uses one interval, a sharp edge and the stipulated analytic profiles.
- **Reopens if** The multiplier, physical spectrum or aperture changes.
- **Where** [G6](../03-research/phase-004-global-modes/SPECTRAL-CHECK.md).

### 004-7 — Rejected retained-branch calculations

- **Target** Select the correct constrained branch and compare its value with the free trial.
- **Idea** Compare a trial lower score directly against the other branch's cap at its own threshold. When that failed to separate the branches, test an intermediate value and the nesting of the two feasible sets.
- **Outcome** NO-GO. The first strict test was too strong and the second run violated nesting because a first-moment factor of one half was missing.
- **Why it stops** Neither output is admissible as evidence.
- **Reopens if** A corrected beta factor, a separate intermediate test and independent quadrature are available.
- **Where** [Rejected results and cause](../03-research/phase-004-global-modes/experiments/).

### 004-8 — Corrected global intervals and independent counts

- **Target** Bound both scores, certify uniqueness per orientation and challenge the computed gates.
- **Idea** The 004-7 trigger was met by correcting the moment, testing at 1.07 and using separate direct Fourier quadrature. Apply the G5 bound at the trial and over the enclosure of all maximizing graphs. Check covariance contractions, label reversal, a flat sea and finite complex rotations.
- **Outcome** NUMERICAL. Free success lies in [0.6687342123686308999, 0.6687342123686309000] and retained success in [0.6648688616805381734, 0.6648688616805381735], with both curvature bounds above 0.07992.
- **Why it stops** The quadrature and finite trials are diagnostics and the intervals concern the fixed ideal model.
- **Reopens if** A different resource constraint, failed independent replay or discovered arithmetic defect changes the test.
- **Where** [G7–G9](../03-research/phase-004-global-modes/SPECTRAL-CHECK.md), [output](../03-research/phase-004-global-modes/experiments/), [code](../03-research/phase-004-global-modes/checks/).

### 004-9 — Invariant data and admissible amplitudes

- **Target** Determine which background information controls the optimum and whether the gates can enter the passive channel model.
- **Idea** Restrict to the reducing cyclic space generated by the ordered signal lines. Invert each resolvent by spectral translation and bound the resulting physical polynomials up to the endpoints.
- **Outcome** PROVED. The compressed spectral measure together with signal strength and efficiency suffices in this symmetric task, and optimal modes have bounded representatives.
- **Why it stops** Bounded amplitudes permit arbitrarily fast phase winding at the edges.
- **Reopens if** A finite switching rate, bandwidth or physical power budget is specified.
- **Where** [G10–G11](../03-research/phase-004-global-modes/ELECTRONIC-TEST.md).

### 004-10 — Matched electronic test and count rival

- **Target** Predict a falsifiable advantage and test the product-count explanation on both optimized settings.
- **Idea** Replace the settings from 003-4 by the certified trial modes and use all occupation words. Compare connected rates as well as differences and budget systematic and independent sampling errors.
- **Outcome** CONDITIONAL. Under the stipulated channel and calibration the predicted gain is about 0.00386535 in success, reproducible by independent counts with the same marginals but distinct connected rates.
- **Why it stops** Neither a laboratory run nor a measured noise or source model is available.
- **Reopens if** Calibrated hardware data, evidence of nonquasifree statistics or a new physical constraint is supplied.
- **Where** [G12–G14](../03-research/phase-004-global-modes/ELECTRONIC-TEST.md), [probabilities](../03-research/phase-004-global-modes/experiments/certificate.txt).

### 004-11 — Manuscript waveform reconstruction and phase convention

- **Target** Produce inspectable time profiles for the certified free trial in Paper 02 and check them independently of the pole integration.
- **Idea** Extend the count-only quadrature of 004-8 to invert the spectral profiles at fixed interior points. Choose phases by positive signal-line overlaps and compare the two meshes before display rounding.
- **Outcome** NUMERICAL. The two calculations agree to within 1e-8 at all 199 sampled times for both complex amplitudes, with the free trial score reproduced to 1e-9.
- **Why it stops** This post-closure figure check does not resolve endpoint winding, prove a uniform error in time or convert a plotted waveform into a control bandwidth.
- **Reopens if** The certified trial, time grid, phase convention or physical receiver constraint changes.
- **Where** [Figure code](../04-papers/02-optimal-capture-modes/profiles.py), [coordinates](../04-papers/02-optimal-capture-modes/profiles.txt), [Paper 02](../04-papers/02-optimal-capture-modes/main.pdf), [scope and provenance](../04-papers/02-optimal-capture-modes/).

### 005-1 — Passive capture with no free internal rotation

- **Target** Price the response under the switching trigger of 004-9.
- **Idea** Fix the internal Hamiltonian to zero. Solve the terminal matrix equation and invert the causal control line.
- **Outcome** PROVED. The coupling is unique, its energy is twice log five and the command square is that energy plus the squared scaled pole time times C.
- **Why it stops** An actual dot may have additional dynamics.
- **Reopens if** A calibrated second transfer or nonzero Hamiltonian is specified.
- **Where** [CAPTURE](../03-research/phase-005-detector-response/CAPTURE.md).

### 005-2 — Can a gate width identify the response?

- **Target** Infer a hardware pole from B alone.
- **Idea** Change the calibrated gain. Compare early and late phase changes on disjoint gates under identical gain.
- **Outcome** NO-GO. Identical B and success can require different pulse costs even on one line.
- **Why it stops** A different resource, the complete calibrated drive, restores a conditional pole.
- **Reopens if** A narrower class enforces a fixed conversion.
- **Where** [CAPTURE](../03-research/phase-005-detector-response/CAPTURE.md).

### 005-3 — Endpoint obstruction and reality

- **Target** Test exact retention and stationary modes under Dirichlet traces.
- **Idea** Enclose the entire translated endpoint interval. Bound real-plane scores with the ordinary conjugate-space overlap.
- **Outcome** PROVED. Neither ideal line is admissible, the right resolvent has a nonzero edge factor and real planes cannot exceed the signal benchmark.
- **Why it stops** Uses the fixed input pair.
- **Reopens if** A different band or boundary condition changes the edge test.
- **Where** [ENDPOINT](../03-research/phase-005-detector-response/ENDPOINT.md), [experiments/endpoint](../03-research/phase-005-detector-response/experiments/endpoint.txt).

### 005-4 — Strict and weak thresholds

- **Target** Distinguish infimum from attainment in the continuous control class.
- **Idea** Exclude high stationary graphs via the positive pencil pole. Reduce price extrema to real planes, then use compactness and a rounded linear interpolation net.
- **Outcome** PROVED. Both prices have computable threshold brackets shrinking to the weak minimum, with strict crossing precisely above it.
- **Why it stops** Exhaustive grids are expensive.
- **Reopens if** A reduced representation gives an effective rate or a new receiver changes the compactness hypotheses.
- **Where** [THRESHOLDS](../03-research/phase-005-detector-response/THRESHOLDS.md).

### 005-5 — Initial sine search

- **Target** Find finite pulses crossing both prices.
- **Idea** Integrate the sea exactly on 64 sines. Penalize derivatives and enclose qualifying orthonormalized words.
- **Outcome** NUMERICAL. A strict witness succeeds at 0.6655640, while the first sweep misses half gain.
- **Why it stops** One sampled sweep cannot exclude a better trial.
- **Reopens if** A separate fixed-64 optimality certificate is available.
- **Where** [PULSES](../03-research/phase-005-detector-response/PULSES.md), [experiments/pulses](../03-research/phase-005-detector-response/experiments/pulses.txt).

### 005-6 — Larger basis and independent quadrature

- **Target** Cross both targets with reproducible gates after the shortfall in 005-5.
- **Idea** Expand to 160 harmonics and narrow the penalty sweep. Verify decimal gates by intervals and independently integrate the principal value in time.
- **Outcome** NUMERICAL. Three witnesses passed, including success 0.66762300186, and reversing only the sea gives a negative formal weight.
- **Why it stops** The search alone gives no converse.
- **Reopens if** A tighter response bracket needs a cheaper upper witness.
- **Where** [PULSES](../03-research/phase-005-detector-response/PULSES.md), [INDEPENDENT](../03-research/phase-005-detector-response/INDEPENDENT.md).

### 005-7 — Causal orientation and pulse peaks

- **Target** Bound the control cost of the actual gates.
- **Idea** Integrate the Gram and derivative matrices on 1024 cells. Bound both time orientations by monotonicity and local derivative estimates.
- **Outcome** NUMERICAL. For a 100 ps aperture, 60.678 and 84.234 GHz suffice in the specified line, with finite command peaks.
- **Why it stops** The chosen voltage conversion and extra poles have no measurement.
- **Reopens if** A calibrated device adds hard peak or spectral limits.
- **Where** [PRICE](../03-research/phase-005-detector-response/PRICE.md).

### 005-8 — Unmodified curvature and one-step tail

- **Target** Turn G5 directly into a practical B floor.
- **Idea** Apply the derivative tangent at the first two finite trials. Test the curvature and a single integration-by-parts estimate beyond harmonic 160.
- **Outcome** NO-GO. First curvature failed and the second lower expression was negative.
- **Why it stops** A loose remainder and a nonpositive quadratic invalidate a useful floor by this test.
- **Reopens if** Different test fields or certified curvature change the estimated loss.
- **Where** [DESIGN](../03-research/phase-005-detector-response/DESIGN.md).

### 005-9 — Dual extension and residual correction

- **Target** Control all omitted derivatives after the failure of 005-8.
- **Idea** Scale the exterior-product tangent and cancel the high residual with a second test field. Reject the extra low projection after checking its omitted signal and keep the complete finite increment.
- **Outcome** PROVED. The resulting inequality tests every graph, including the full tail, in both orientations for B.
- **Why it stops** The physical conversion from B is conservative.
- **Reopens if** A sharper weighted derivative dual or direct estimate improves the response price.
- **Where** [CONVERSE](../03-research/phase-005-detector-response/CONVERSE.md), [DESIGN](../03-research/phase-005-detector-response/DESIGN.md).

### 005-10 — Numerical continuum floors

- **Target** Evaluate the corrected test of 005-9.
- **Idea** Enclose the high derivative field through harmonic 1280 and bound the remainder analytically. Scan a finite set of independently valid multipliers.
- **Outcome** NUMERICAL. B must exceed 345.246 and 854.070 respectively, implying pole floors of 20.903 and 32.877 GHz.
- **Why it stops** The floors and sufficient pole values differ.
- **Reopens if** New admissible certificates or witnesses tighten an endpoint.
- **Where** [CONVERSE](../03-research/phase-005-detector-response/CONVERSE.md), [experiments/converse](../03-research/phase-005-detector-response/experiments/converse.txt).

### 005-11 — Matched electronic test

- **Target** Translate conditional success into a falsifiable experiment.
- **Idea** Price all controls on one pole and blind the word decoder. Derive error allowances and test independence with connected counts.
- **Outcome** CONDITIONAL. At 112 GHz the higher-margin setting beats half gain under the stated source, line and covariance tolerances.
- **Why it stops** There is no actual calibration or validation.
- **Reopens if** Measured response or a realistic microscopic transfer is available.
- **Where** [ELECTRONIC-TEST](../03-research/phase-005-detector-response/ELECTRONIC-TEST.md).

### 005-12 — Unpriced invariant at a fixed clock

- **Target** Does the ideal spectral measure suffice with a priced time generator?
- **Idea** Shift the source and sea together while holding the detector reference fixed. Integrate the overlaps by parts uniformly on a budget ball.
- **Outcome** NO-GO. Identical ideal data can yield success below 0.503 versus above 0.6676 at the same price ceiling.
- **Why it stops** Only sufficiency of the unpriced object fails.
- **Reopens if** An enlarged invariant incorporates the generator and allowable reference changes.
- **Where** [ELECTRONIC-TEST](../03-research/phase-005-detector-response/ELECTRONIC-TEST.md).

### 006-1 — One compatible measurement

- **Target** Find an exact stability criterion for an adjacent-cell electron code.
- **Idea** Compress the joint modular spectral measure and include no-click outcomes. Express changes of law in the central inverse-probability norm.
- **Outcome** PROVED. A positive least Fisher eigenvalue is equivalent to injectivity with a sharp inverse constant on the code.
- **Why it stops** The promise is a known two-orbital space.
- **Reopens if** A changed code, nuisance parameter or readout class changes the contrast map.
- **Where** [RECONSTRUCTION](../03-research/phase-006-modular-reconstruction/RECONSTRUCTION.md).

### 006-2 — Finite phase alphabet

- **Target** Optimize the weakest direction with two position pixels and three phase labels per pixel.
- **Idea** Bound angular centroids even under randomization. Balance the two transverse directions with the population contrast and realize equality with finite-energy lobes.
- **Outcome** PROVED. The sharp value per incident electron is efficiency times 27 divided by the sum of 27 and eight times pi squared.
- **Why it stops** The optimization fixes a sequential classical quantizer after the parent and allows code design.
- **Reopens if** A mixed partition or other resource is admitted.
- **Where** [RECONSTRUCTION](../03-research/phase-006-modular-reconstruction/RECONSTRUCTION.md).

### 006-3 — Separate histograms and shifted boundaries

- **Target** Test whether compatible labels alone guarantee reconstruction.
- **Idea** Erase the joint pairing. Independently shift the physical position boundary relative to the packet.
- **Outcome** NO-GO. Separate modular marginals lose both coherences, while a quarter-period offset erases every direction for the optimized code.
- **Why it stops** The detector is held fixed after displacement.
- **Reopens if** Realignment or a disclosed phase and position reference is allowed.
- **Where** [RECONSTRUCTION](../03-research/phase-006-modular-reconstruction/RECONSTRUCTION.md).

### 006-4 — Transfer of a Fisher law

- **Target** Can a single Fisher metric predict the binary and reconstruction tasks?
- **Idea** Derive the common linear contrast reduction. Rotate only the phase bins to preserve the matrix while varying the one-norm of the contrast.
- **Outcome** NO-GO. Identical Fisher matrices and resources yield different binary accuracies for the same x antipodes.
- **Why it stops** The full calibrated law contains more data.
- **Reopens if** A smaller sufficient object retaining the relevant likelihood contrasts is specified.
- **Where** [TRANSFER-TEST](../03-research/phase-006-modular-reconstruction/TRANSFER-TEST.md).

### 006-5 — Electronic validation design

- **Target** Test the finite record without a nonnormalizable lattice eigenstate.
- **Idea** Sort two paths and average a calibrated phase before three-port recombination. Test six states with losses and displaced pixels.
- **Outcome** CONDITIONAL. A coherent two-path model realizes the six binned effects on the promise and predicts a null at 50 nm for a 200 nm period.
- **Why it stops** There is no independently calibrated experiment.
- **Reopens if** A measured transfer and noise record becomes available.
- **Where** [TRANSFER-TEST](../03-research/phase-006-modular-reconstruction/TRANSFER-TEST.md).

### 006-6 — Numerical antisymmetry check

- **Target** Verify the finite laws and inversion independently of the frame formula.
- **Idea** Integrate lobe and angular effects directly. Correct a delayed-generator error exposed by the first failed frame assertion and rerun with distinct inputs.
- **Outcome** NUMERICAL. The six distinct axis probes and two additional states pass at nine offsets including the blind case.
- **Why it stops** These tests are finite arithmetic controls.
- **Reopens if** The record or error model changes.
- **Where** [TRANSFER-TEST](../03-research/phase-006-modular-reconstruction/TRANSFER-TEST.md), [experiments/modular](../03-research/phase-006-modular-reconstruction/experiments/modular.txt).

### 007-1 — Common phase and charge transfer

- **Target** How can a bounded quantum reference support both downstream experiments?
- **Idea** Twirl the two sender rails jointly with a finite ladder. Transfer each total-charge sector coherently and record its label before loss.
- **Outcome** PROVED. FQ1 gives a normalized instrument with an explicit particle and register account.
- **Why it stops** This is an isometry under declared symmetries, with no microscopic rate.
- **Reopens if** A physical implementation or additional symmetry constrains the conversion.
- **Where** [INSTRUMENT](../03-research/phase-007-finite-reference/INSTRUMENT.md), [DESIGN](../03-research/phase-007-finite-reference/DESIGN.md), [bibliography/ELECTRON-REVIEW](../03-research/phase-007-finite-reference/bibliography/ELECTRON-REVIEW.md).

### 007-2 — Wick rule for a mixed extra electron

- **Target** Can the averaged excess covariance be substituted in a coincidence determinant?
- **Idea** Compare the determinant with the affine mixture of full word laws. Test the empty background with two perfectly observed input rails.
- **Outcome** NO-GO. FQ2a gives a spurious extra determinant term, even when the binary contrast is correct.
- **Why it stops** General mixtures need their actual two-body law.
- **Reopens if** A different preparation is certified quasifree.
- **Where** [INSTRUMENT](../03-research/phase-007-finite-reference/INSTRUMENT.md), [INDEPENDENT](../03-research/phase-007-finite-reference/INDEPENDENT.md).

### 007-3 — Joint visibility and response price

- **Target** What ladder and pole permit the original absolute targets?
- **Idea** Factor the signed count laws before optimizing. Use the path spectrum and test neighboring dimensions with outward arithmetic.
- **Outcome** PROVED. FQ2–FQ3 give the exact score and adjusted causal boundary for the declared decoder.
- **Why it stops** No universal conversion between dimension and frequency follows.
- **Reopens if** The upstream map or detector family changes.
- **Where** [INSTRUMENT](../03-research/phase-007-finite-reference/INSTRUMENT.md), [ELECTRONIC-TEST](../03-research/phase-007-finite-reference/ELECTRONIC-TEST.md), [experiments/bounds](../03-research/phase-007-finite-reference/experiments/bounds.txt).

### 007-4 — Reconstruction with label access

- **Target** Which reference data are sufficient for the restricted spatial optimum?
- **Idea** Separate population imbalance and conditional coherence. Bound the angular second moment and realize the two-pixel envelope with Dirichlet lobes.
- **Outcome** PROVED. FQ4–FQ5 give a sharp two-coordinate optimization from two finite measures and a convergent error test.
- **Why it stops** The design requires fixed common pixels and the two-cell promise.
- **Reopens if** Tag-dependent envelopes or a broader code become admissible.
- **Where** [REFERENCE-PROFILE](../03-research/phase-007-finite-reference/REFERENCE-PROFILE.md).

### 007-5 — Classical calibration and variance

- **Target** Does one ordinary phase variance fix the two scores?
- **Idea** Compare matching second moments on the principal interval. Compare tags at identical unconditional phase laws.
- **Outcome** NO-GO. FQ6a gives different untagged visibilities and different tagged second moments at fixed average visibility.
- **Why it stops** The latter obstruction needs access to side information.
- **Reopens if** A different statistic or access channel is specified.
- **Where** [REFERENCE-PROFILE](../03-research/phase-007-finite-reference/REFERENCE-PROFILE.md).

### 007-6 — One optimizer for both tasks

- **Target** Does a reference maximizing visibility maximize the other task too?
- **Idea** Dominate mixed references by pure states at fixed populations. Optimize the neighboring harmonic overlap and compare with the sine vector.
- **Outcome** PROVED. FQ7–FQ8 separate the optima for every dimension at least three at four-fifths efficiency with all labels, with a common optimizer upon full deletion.
- **Why it stops** This compares freely designed references under a support cap.
- **Reopens if** A purity, entropy or preparation-energy constraint is added.
- **Where** [FRONTIER](../03-research/phase-007-finite-reference/FRONTIER.md).

### 007-7 — Full-label frontier

- **Target** What is the best spatial score at prescribed binary visibility?
- **Idea** Use the squared affinity bound with the harmonic overlap. Approach its equality case with symmetric finite geometric ladders and check compact fixed-size nets.
- **Outcome** PROVED. FQ9 establishes the exact supremum, the attainment transition and finite-dimension bounds.
- **Why it stops** High visibility may require growing ladders to approach the envelope.
- **Reopens if** Additional preparation constraints or costs restrict the tails.
- **Where** [FRONTIER](../03-research/phase-007-finite-reference/FRONTIER.md), [bibliography/PRIORITY](../03-research/phase-007-finite-reference/bibliography/PRIORITY.md).

### 007-8 — Isospectral calibration rival

- **Target** Do both complete reference marginals suffice?
- **Idea** Move coherence among five levels without changing charge or canonical phase statistics. Optimize the same pixel family for both.
- **Outcome** NO-GO. FQ10 yields a factor of two between the tagged Fisher optima despite identical temporal success at all budgets.
- **Why it stops** The sector measurement is an extra channel.
- **Reopens if** A new invariant retains the edge distribution.
- **Where** [COUNTEREXAMPLES](../03-research/phase-007-finite-reference/COUNTEREXAMPLES.md), [INDEPENDENT](../03-research/phase-007-finite-reference/INDEPENDENT.md).

### 007-9 — Unpaired conditional histograms

- **Target** Do separate imbalance and visibility histograms suffice?
- **Idea** Orient disjoint coherent pairs on a ladder with alternating weights. Reoptimize asymmetric pixels and bound the intersection by rational intervals.
- **Outcome** NO-GO. FQ11 separates even matched histograms at dimension 25 with or without labels on misses.
- **Why it stops** The correlation between coherence and imbalance remains relevant.
- **Reopens if** A candidate uses their joint record or changes the pixel constraint.
- **Where** [COUNTEREXAMPLES](../03-research/phase-007-finite-reference/COUNTEREXAMPLES.md), [checks/bounds](../03-research/phase-007-finite-reference/checks/bounds.py), [experiments/bounds](../03-research/phase-007-finite-reference/experiments/bounds.txt).

### 007-10 — Independent partial deletion

- **Target** How much of the record must survive to beat the aligned spatial design?
- **Idea** Represent a deficit by the conditional variance of a fair sign and majorize by linear prediction. Restore the longitudinal component by varying pixel contrast and approach equality by truncation.
- **Outcome** PROVED. FQ12 gives the sharp envelope and the critical retained fraction with independent flagged loss.
- **Why it stops** Correlated or unflagged loss and dephasing are outside the calculation.
- **Reopens if** Calibration shows a different loss kernel or storage constraint.
- **Where** [PARTIAL-RECORD](../03-research/phase-007-finite-reference/PARTIAL-RECORD.md), [FRONTIER](../03-research/phase-007-finite-reference/FRONTIER.md).

### 007-11 — Finite calculations and negative controls

- **Target** Do the reduction, crossings and partially retained joint witness survive direct checks?
- **Idea** Integrate word and angular laws and invert antipodal probability differences. Test both visibility thresholds, the geometric ladder and failed controls with rational bounds.
- **Outcome** NUMERICAL. FQ13–FQ14 and FQ16 pass, including dimensions 14 and 20 in the limit, 17 and 31 for pulse C and a joint witness at 161.
- **Why it stops** The checks are finite and the ladder size of the joint witness is not minimized.
- **Reopens if** Calibration inputs change or a smaller resource cap is specified.
- **Where** [INDEPENDENT](../03-research/phase-007-finite-reference/INDEPENDENT.md), [ELECTRONIC-TEST](../03-research/phase-007-finite-reference/ELECTRONIC-TEST.md), [experiments/reference](../03-research/phase-007-finite-reference/experiments/reference.txt), [experiments/bounds](../03-research/phase-007-finite-reference/experiments/bounds.txt), [experiments/retention](../03-research/phase-007-finite-reference/experiments/retention.txt).

### 007-12 — Matched electronic falsifiers

- **Target** How could the finite-reference explanation fail?
- **Idea** At fixed clocks compare two controls with the same sine ladder. Test a sector-resolved transverse contrast on two isospectral mixtures and erase the labels as a control.
- **Outcome** CONDITIONAL. FQ15 predicts distinct sector contrasts with equal untagged outcomes, given the declared coherent converter and calibrations.
- **Why it stops** No device data or demonstrated converter support those tolerances yet.
- **Reopens if** A calibrated implementation or a microscopic alternative becomes available.
- **Where** [ELECTRONIC-TEST](../03-research/phase-007-finite-reference/ELECTRONIC-TEST.md), [bibliography/ELECTRON-REVIEW](../03-research/phase-007-finite-reference/bibliography/ELECTRON-REVIEW.md).

### 008-1 — Calibrated canonical parent

- **Target** When does a covariance ellipse certify feasibility?
- **Idea** Change the promise of 006-1 to continuous displacements with a physical auxiliary. Derive the characteristic law of the commuting dilation and construct every feasible Gaussian covariance explicitly.
- **Outcome** PROVED. CN1–CN2 give the normalized law and the one-mode physical capacity threshold of pi times hbar for the declared radius.
- **Why it stops** An error covariance and a fixed pair of marginal laws are different specifications.
- **Reopens if** The gain, erasure model, number of canonical modes or ancillary correlations change.
- **Where** [CANONICAL](../03-research/phase-008-canonical-noise/CANONICAL.md), [bibliography/MEASUREMENT-REVIEW](../03-research/phase-008-canonical-noise/bibliography/MEASUREMENT-REVIEW.md).

### 008-2 — Compact support rival

- **Target** Does a variance test decide compatibility for arbitrary marginal noise laws?
- **Idea** Give centred uniform and Gaussian noise pairs identical feasible variances. Apply the covariant reduction and Fourier analyticity.
- **Outcome** NO-GO. CN2a rules out a parent before erasure for the compact pair despite arbitrarily large variance products.
- **Why it stops** Only the covariance criterion for arbitrary prescribed laws is refuted.
- **Reopens if** A stronger candidate includes the shape of the prescribed laws.
- **Where** [CANONICAL](../03-research/phase-008-canonical-noise/CANONICAL.md).

### 008-3 — Gaussian shift risk

- **Target** Which object in the joint statistics determines optimal squared error?
- **Idea** Replace the local metric of 006-4 with the score after averaging over the independent shift distribution. Project the posterior mean through each retained record.
- **Outcome** PROVED. CN3 gives the exact risk and the loss from a record reduction.
- **Why it stops** The prior and the quadratic loss enter the formula.
- **Reopens if** A different prior, decision loss or observable changes the reduction.
- **Where** [RISK](../03-research/phase-008-canonical-noise/RISK.md), [bibliography/INFERENCE-REVIEW](../03-research/phase-008-canonical-noise/bibliography/INFERENCE-REVIEW.md).

### 008-4 — Gaussian extrema and fixed cost

- **Target** Does a Gaussian seed minimize risk at fixed added covariance?
- **Idea** Compare with the best affine decision and complete the score square. Use the coherent prior average and a clipped rule with rare high levels for the opposite endpoint.
- **Outcome** PROVED. CN4–CN5 give the Gaussian maximum and the vacuum infimum at fixed isotropic covariance, unattained at positive excitation.
- **Why it stops** Rare tails require a growing hard cutoff and do not optimize under a common fixed cutoff.
- **Reopens if** A hard tail, purity or maximum excitation constraint is imposed on the optimization.
- **Where** [RISK](../03-research/phase-008-canonical-noise/RISK.md).

### 008-5 — Full reflection ambiguity

- **Target** Can ordinary reflected Pauli partners separate optimized isotropic risks?
- **Idea** Reflect one full calibrated density. Transform the estimator and the prior by the same orthogonal map.
- **Outcome** NO-GO. CN6 gives equal risks under full parity or conjugation.
- **Why it stops** Nonuniqueness alone is insufficient for a difference of invariant losses.
- **Reopens if** A change beyond full reflection or an anisotropic cost breaks the symmetry.
- **Where** [FINITE-CALIBRATION](../03-research/phase-008-canonical-noise/FINITE-CALIBRATION.md), [bibliography/CALIBRATION-REVIEW](../03-research/phase-008-canonical-noise/bibliography/CALIBRATION-REVIEW.md).

### 008-6 — Any finite angular list

- **Target** Do finitely many complete laws, moments, spectrum and energy statistics determine risk under a mean cost?
- **Idea** Alter 008-5 by reversing parity on just the high block. Make two invisible Weyl polynomials live on disjoint subspaces and compare their smoothed scores by Hermite orthogonality.
- **Outcome** PROVED. CN7 gives a matched finite pair for any such finite list and moment order below any positive mean cap, strictly separated for all positive isotropic Gaussian widths.
- **Why it stops** The required highest level depends on the list, and strictness need not be experimentally large.
- **Reopens if** A uniform cutoff or a quantitative calibration tolerance is imposed.
- **Where** [FINITE-CALIBRATION](../03-research/phase-008-canonical-noise/FINITE-CALIBRATION.md).

### 008-7 — Hard-cutoff exception

- **Target** Can a known support cutoff restore calibration after 008-6?
- **Idea** Restrict the state to the first D plus one Hermite levels. Interpolate each homogeneous degree and construct an invisible polynomial below the angle threshold.
- **Outcome** PROVED. CN8 recovers the known D plus one direction criterion for full tomography.
- **Why it stops** Full tomography may need more than scalar risk calibration.
- **Reopens if** A sharp direction count for the scalar risk at fixed cutoff is requested or derived.
- **Where** [FINITE-CALIBRATION](../03-research/phase-008-canonical-noise/FINITE-CALIBRATION.md), [bibliography/CALIBRATION-REVIEW](../03-research/phase-008-canonical-noise/bibliography/CALIBRATION-REVIEW.md).

### 008-8 — Four populated levels

- **Target** Can a matched low-energy pair have a uniform risk ordering?
- **Idea** Reverse one imaginary coherence on the edges of gap four. After seeing the finite diagnostic compare the angular score gain and radial penalty at each radius and extend the gap parameter.
- **Outcome** PROVED. CN9–CN10 order the continuous risks strictly for all positive prior widths and efficiencies at equal full position and momentum calibration for even gaps at least four.
- **Why it stops** The two constrained designs do not improve on the vacuum optimum.
- **Reopens if** Preparation restrictions or a change to the signal ensemble changes the comparison.
- **Where** [PAIRED-SEEDS](../03-research/phase-008-canonical-noise/PAIRED-SEEDS.md).

### 008-9 — Independent comparison and tails

- **Target** Do independent posterior quadrature and outward score integration agree?
- **Idea** Integrate the displaced coherent amplitudes on two meshes with conjugate and vacuum controls. Enclose the radial score by interval Taylor integration and a conditional tail estimate.
- **Outcome** NUMERICAL. CN11 and CN13 agree, giving a continuous risk difference in [0.0176684136221, 0.0176684136223] at unit prior variance and four-fifths efficiency.
- **Why it stops** The numerical certificate concerns the specified ideal parent and primary pair.
- **Reopens if** A discrepancy, new prior width or a different calibrated law requires another calculation.
- **Where** [PAIRED-SEEDS](../03-research/phase-008-canonical-noise/PAIRED-SEEDS.md), [INDEPENDENT](../03-research/phase-008-canonical-noise/INDEPENDENT.md), [experiments/enclose8](../03-research/phase-008-canonical-noise/experiments/enclose8.txt), [experiments/direct](../03-research/phase-008-canonical-noise/experiments/direct.txt).

### 008-10 — Collapsing to two signs

- **Target** Can the alternating sign alone estimate the displacement vector?
- **Idea** Record the fourth harmonic sign and combine sectors having that sign. Pair opposite outcomes under inversion symmetry.
- **Outcome** NO-GO. The centred contrast distinguishes devices but each grouped sign has zero posterior vector mean.
- **Why it stops** Direction is lost in the grouped labels.
- **Reopens if** A record retaining orientation is supplied.
- **Where** [INDEPENDENT](../03-research/phase-008-canonical-noise/INDEPENDENT.md), [ELECTRONIC-TEST](../03-research/phase-008-canonical-noise/ELECTRONIC-TEST.md).

### 008-11 — Eight angular labels

- **Target** Does the separation survive finite record storage?
- **Idea** Use the orientation information missing from 008-10 and a grouped overflow. Integrate each posterior moment by the flux through the wedge and its outer arc.
- **Outcome** PROVED. CN12 gives strict separation for every positive disk radius, also on the full plane, for all positive prior widths.
- **Why it stops** This optimizes the decision for each partition and leaves partition design open.
- **Reopens if** The number or shapes of cells, reference or resolution model changes.
- **Where** [INDEPENDENT](../03-research/phase-008-canonical-noise/INDEPENDENT.md), [experiments/direct](../03-research/phase-008-canonical-noise/experiments/direct.txt).

### 008-12 — Approximate calibration

- **Target** How does a finite resolution requirement change 008-6?
- **Idea** Use separate calibration samples on equispaced directions and the ground-packet Fourier envelope. Normalize the positive part and transfer error to clipped decision rules.
- **Outcome** PROVED. CN14 gives uniform finite-sample approximation over a mean-energy class for the specified loss.
- **Why it stops** Ideal sharp calibration is assumed and the sample bound is conservative.
- **Reopens if** Noisy calibration or tighter rates are required.
- **Where** [APPROXIMATION](../03-research/phase-008-canonical-noise/APPROXIMATION.md).

### 008-13 — Electron readout and matched trial

- **Target** What electron count could reject the model?
- **Idea** Map an independent transverse auxiliary and a signal to a two-axis image using different lens powers. Separate the primary bounded contrast from the much tighter fixed-rule loss test.
- **Outcome** CONDITIONAL. CN15–CN16 predict a centred sign contrast near 0.26713 and a radius-four risk gap near 0.002693 under different stated tolerances.
- **Why it stops** No independently calibrated auxiliary or measured error budget is available.
- **Reopens if** A measured transfer, seed fidelity and loss model or a different physical architecture is available.
- **Where** [ELECTRONIC-TEST](../03-research/phase-008-canonical-noise/ELECTRONIC-TEST.md), [bibliography/MEASUREMENT-REVIEW](../03-research/phase-008-canonical-noise/bibliography/MEASUREMENT-REVIEW.md).

### 008-14 — Explicit auxiliary control budget

- **Target** Can the two mathematical preparations also be matched in pulse duration and strength?
- **Idea** Supplement the assumed auxiliary of 008-13 with an independent source model of two addressed Hermite transitions. Change one control sign while keeping the same envelope and inspect populations throughout the pulse.
- **Outcome** CONDITIONAL. CN15a gives the required conjugate auxiliary states with equal time-dependent occupation weights, peak coupling and integrated square under the selective Hamiltonian.
- **Why it stops** Selective fourth-order transitions with suppressed leakage have no independent device calibration.
- **Reopens if** A microscopic beam-control model supplies the selective operations or an independent cost constraint.
- **Where** [ELECTRONIC-TEST](../03-research/phase-008-canonical-noise/ELECTRONIC-TEST.md), [DESIGN](../03-research/phase-008-canonical-noise/DESIGN.md).

### 009-1 — Equivalent classical records

- **Target** Which data are sufficient for all fixed-receiver losses?
- **Idea** Sandwich the POVM by one faithful reference and retain the law of its normalized density. Compare mutual simulation, biased binary contrasts and the full family of local path metrics.
- **Outcome** PROVED. ID6 gives equivalence on the full separable code with standard Borel outputs.
- **Why it stops** The construction retains an entire probability law and omits quantum outputs.
- **Reopens if** The preparation promise or state access changes.
- **Where** [EQUIVALENCE](../03-research/phase-009-information-disturbance/EQUIVALENCE.md), [bibliography/EQUIVALENCE-REVIEW](../03-research/phase-009-information-disturbance/bibliography/EQUIVALENCE-REVIEW.md).

### 009-2 — Finite Fisher calibration

- **Target** How much local information determines a bounded record?
- **Idea** Extract moments from directional derivatives. Match lower moments by alternating binomial weights and interpolate on the union of supports.
- **Outcome** PROVED. ID7 needs order 2m−3 in the worst case for m distinct normalized effects.
- **Why it stops** The exact-derivative assumption does not price sampling noise.
- **Reopens if** A finite-precision calibration budget or smaller effect class is imposed.
- **Where** [EQUIVALENCE](../03-research/phase-009-information-disturbance/EQUIVALENCE.md), [experiments/moments](../03-research/phase-009-information-disturbance/experiments/moments.txt), [bibliography/MOMENTS-REVIEW](../03-research/phase-009-information-disturbance/bibliography/MOMENTS-REVIEW.md).

### 009-3 — Fisher ordering and receiver choice

- **Target** Does a metric inequality or equality of optimized binary scores suffice?
- **Idea** Compare erasure and bit-flip channels after the same projective readout. Separately compare all projective protocols and general measurements on the trine.
- **Outcome** NO-GO. ID8 exhibits one-sided Fisher dominance without simulation and equal optimized binary scores with unequal trine optima.
- **Why it stops** Both reductions discard information required for other losses.
- **Reopens if** A stronger order or a restricted family of decisions is specified.
- **Where** [EQUIVALENCE](../03-research/phase-009-information-disturbance/EQUIVALENCE.md).

### 009-4 — Transfer of the full calibration

- **Target** Do the earlier constants follow from the same data?
- **Idea** Pull every effect back to the appropriate input and insert its likelihood into each decision criterion. Preserve the erasure or vacuum-loss convention and price tags.
- **Outcome** PROVED. ID9 reduces to the binary word score, modular optimum, tagged profile and prior-smoothed translation score.
- **Why it stops** No canonical algebra or rotor boundary condition follows from the likelihoods.
- **Reopens if** A law on preparations or time translations requires a further reduction.
- **Where** [EQUIVALENCE](../03-research/phase-009-information-disturbance/EQUIVALENCE.md).

### 009-5 — Electronic rank obstruction

- **Target** Can one fixed pair of counters determine the full rail state?
- **Idea** Compute the four effects by rank-one updates and affinity. Test their real span by congruence and identify the determinant normal.
- **Outcome** PROVED. ID1 requires full signal rank and a nonzero scalar triple product on the capture plane.
- **Why it stops** A commuting compressed sea and signal or an empty sea loses at least one coordinate.
- **Reopens if** A different occupation model or signal dimension is supplied.
- **Where** [COINCIDENCES](../03-research/phase-009-information-disturbance/COINCIDENCES.md), [INDEPENDENT](../03-research/phase-009-information-disturbance/INDEPENDENT.md).

### 009-6 — The archived aperture as a tomograph

- **Target** Does trial C meet the rank and sign criteria simultaneously?
- **Idea** Fix the archived integers before considering rotations. Compare sine intervals with two independent quadrature orders, full antipodes and an empty sea.
- **Outcome** NUMERICAL. ID4 gives sign success 0.667623001862 and weakest central Fisher eigenvalue above 0.0001657137467.
- **Why it stops** The inverse norm is about 77.68 in central weighting.
- **Reopens if** Different gates or an observed calibration replace the fixed data.
- **Where** [INDEPENDENT](../03-research/phase-009-information-disturbance/INDEPENDENT.md), [COINCIDENCES](../03-research/phase-009-information-disturbance/COINCIDENCES.md), [experiments/temporal](../03-research/phase-009-information-disturbance/experiments/temporal.txt), [experiments/plane](../03-research/phase-009-information-disturbance/experiments/plane.txt).

### 009-7 — Sweep the basis at the same price

- **Target** Which fixed basis on C maximizes stability under the half-gain constraint?
- **Idea** Merge the single-only words then restore their rank-one information increment. Use inertia, an exact rank reduction, a feasible vector and a dual separating matrix.
- **Outcome** NUMERICAL. ID2–ID4 enclose the optimum between 0.000819342659 and 0.000819342661 without changing the joint pole budget.
- **Why it stops** The aperture plane is fixed and the near-boundary witness has negligible sign margin.
- **Reopens if** A different plane, price, randomized policy or sign margin is admitted.
- **Where** [COINCIDENCES](../03-research/phase-009-information-disturbance/COINCIDENCES.md), [experiments/plane](../03-research/phase-009-information-disturbance/experiments/plane.txt).

### 009-8 — Reserve and coincidence control

- **Target** Can a looser basis preserve measurable slack and expose a third signal?
- **Idea** Select an interior axis and blind the marginal gradients on independent antipodes. Compare full-word, covariance and whitened singular-value intervals.
- **Outcome** CONDITIONAL. ID5 predicts a Reserve margin above 0.0003959 and an absolute coincidence contrast near 0.009453 at 112 GHz.
- **Why it stops** The calibrated systematic budget and independent repeats are assumptions.
- **Reopens if** A calibrated prototype or validated error model is available.
- **Where** [COINCIDENCES](../03-research/phase-009-information-disturbance/COINCIDENCES.md), [INDEPENDENT](../03-research/phase-009-information-disturbance/INDEPENDENT.md).

### 009-9 — Classical outcomes versus survival

- **Target** Do all classical decision data determine actual qubit preservation?
- **Idea** Fix the Kraus column norms to bound entanglement fidelity. Add equal-duration perpendicular and parallel conditional rotations to the same effects.
- **Outcome** NO-GO. ID10b gives different channel fidelities at identical statistics and pulse norms.
- **Why it stops** The output channel is missing from any such effect law.
- **Reopens if** An output instrument or measured state-update constraint is provided.
- **Where** [FRONTIER](../03-research/phase-009-information-disturbance/FRONTIER.md), [bibliography/DISTURBANCE-REVIEW](../03-research/phase-009-information-disturbance/bibliography/DISTURBANCE-REVIEW.md).

### 009-10 — Oblique matrix and decision floors

- **Target** Which Fisher targets and binary decisions can coexist with a returned qubit?
- **Idea** Minimize the required trace and bound average survival by concavity. Use two transverse chords to attain both inequalities with four effects.
- **Outcome** PROVED. ID11 gives the exact fidelity ceiling for every positive matrix floor and every chosen axis on a qubit.
- **Why it stops** The instrument family is unrestricted and includes coherent ancillary operations.
- **Reopens if** The allowed output channels, hardware or dimension change.
- **Where** [FRONTIER](../03-research/phase-009-information-disturbance/FRONTIER.md), [experiments/moments](../03-research/phase-009-information-disturbance/experiments/moments.txt).

### 009-11 — Erasure and finite example

- **Target** What changes with independent failure and a concrete oblique test?
- **Idea** Scale the decision and metric floors in the success branch. Check all four rational effects and specify a six-input survival comparison.
- **Outcome** PROVED. ID12–ID13 give the flagged reduction and a full-rank example with success 3/4 and squared survival parameter 1/2.
- **Why it stops** Vacuum capture loss is a different channel.
- **Reopens if** The failure record or recovery model changes.
- **Where** [FRONTIER](../03-research/phase-009-information-disturbance/FRONTIER.md), [experiments/moments](../03-research/phase-009-information-disturbance/experiments/moments.txt).

### 009-12 — Calibration by number sectors

- **Target** Can unpolarized probes predict the logical fidelity ceiling?
- **Idea** Use the exact occupation determinant for a passive network. Apply a two-column update and compare the overlap of zero and two added electrons.
- **Outcome** PROVED. ID14 gives the overlap formula and the Fisher trace after including a mixed single-electron law.
- **Why it stops** Complete occupation words and an independent quasifree background are required.
- **Reopens if** The background or record model changes.
- **Where** [SECTORS](../03-research/phase-009-information-disturbance/SECTORS.md), [bibliography/SECTOR-PRIORITY](../03-research/phase-009-information-disturbance/bibliography/SECTOR-PRIORITY.md).

### 009-13 — Two-counter reconstruction without an axis

- **Target** Are the three sector distributions sufficient for the full central spectrum?
- **Idea** Apply the determinant identity to marginal events and polarize the gradient norms. Recover the last angle by completeness and optimize over all antipodes separately.
- **Outcome** PROVED. ID15 and ID20 recover the Gram and the best free-axis decision for two counters.
- **Why it stops** The physical covariance axis remains unidentified.
- **Reopens if** A polarized input, additional counter or a restricted phase reference is supplied.
- **Where** [SECTORS](../03-research/phase-009-information-disturbance/SECTORS.md).

### 009-14 — Destroy the sector claim

- **Target** Do grouping, number conservation alone or unpolarized tests identify every score?
- **Idea** Merge single-only words, rotate the input rails and mix the empty and filled background. Compare determinant identities and a fixed-axis decision.
- **Outcome** NO-GO. ID16 and ID19 disprove the grouped, oriented and correlated-background extensions.
- **Why it stops** Each changes a specific calibration hypothesis.
- **Reopens if** A stronger accessible label or independently certified background replaces the failed assumption.
- **Where** [SECTORS](../03-research/phase-009-information-disturbance/SECTORS.md).

### 009-15 — Sector certificate for C

- **Target** Can the proposed sector test be evaluated without inferring the angle from an unknown state?
- **Idea** Compute the full four-pattern laws for each pure occupied subset. Average the two one-particle laws and compare the inferred Gram to the direct effects.
- **Outcome** NUMERICAL. ID17 gives a leading Gram determinant above 7.97720e−9 and a logical ceiling near 0.889802068.
- **Why it stops** ID18 still needs a second independent injection for calibration and controlled errors.
- **Reopens if** Measured calibration data or a second physical transfer is available.
- **Where** [SECTORS](../03-research/phase-009-information-disturbance/SECTORS.md), [experiments/plane](../03-research/phase-009-information-disturbance/experiments/plane.txt).

### 009-16 — Three-counter failure

- **Target** Does the two-counter spectrum reduction survive one extra port?
- **Idea** Keep the signal transfer fixed and reverse one background coherence. Compare the entire scalar calibration pencil and use rational Sylvester signs for the oriented response.
- **Outcome** NO-GO. ID21–ID22 give identical three calibration laws and least Fisher eigenvalues on opposite sides of 0.00084518.
- **Why it stops** The record loses an angle even though its trace and fidelity ceiling are fixed.
- **Reopens if** Additional calibrated probe or mixing operations supply angular information.
- **Where** [THIRD-COUNTER](../03-research/phase-009-information-disturbance/THIRD-COUNTER.md), [experiments/third](../03-research/phase-009-information-disturbance/experiments/third.txt).

### 009-17 — Priority boundary

- **Target** Which parts have direct antecedents?
- **Idea** Compare normalized experiments and decision families with the primary literature. Trace the fidelity, mixed-assistant, counting, parity-block and principal-minor results separately.
- **Outcome** CITED. Six-state fidelity, correlations as a third readout and the parity determinant have explicit antecedents.
- **Why it stops** The specific constrained frontiers and the calibration separation have no independent priority clearance.
- **Reopens if** Further priority evidence or independently checked equivalent formulations are available.
- **Where** [bibliography/EQUIVALENCE-REVIEW](../03-research/phase-009-information-disturbance/bibliography/EQUIVALENCE-REVIEW.md), [bibliography/DISTURBANCE-REVIEW](../03-research/phase-009-information-disturbance/bibliography/DISTURBANCE-REVIEW.md), [bibliography/TOMOGRAPHY-REVIEW](../03-research/phase-009-information-disturbance/bibliography/TOMOGRAPHY-REVIEW.md), [bibliography/MOMENTS-REVIEW](../03-research/phase-009-information-disturbance/bibliography/MOMENTS-REVIEW.md), [bibliography/SECTOR-PRIORITY](../03-research/phase-009-information-disturbance/bibliography/SECTOR-PRIORITY.md).

### 010-1 — Product weights

- **Target** Which weighted occupation patterns preserve the sector relation?
- **Idea** Thin the counted outputs independently and inspect the resulting no-count probability. Extend the relation on the probability box as a polynomial identity.
- **Outcome** PROVED. OC1 recovers the squared vector polynomial as W squared minus AC.
- **Why it stops** Arbitrary grouping of words does not preserve it.
- **Reopens if** The readout or probe sectors change.
- **Where** [PROBE-COUNT](../03-research/phase-010-oriented-calibration/PROBE-COUNT.md), [bibliography/COUNTING-REVIEW](../03-research/phase-010-oriented-calibration/bibliography/COUNTING-REVIEW.md).

### 010-2 — Two independent probes

- **Target** Do disconnected patterns of zero words defeat a two-axis calibration?
- **Idea** Subtract the known mixed law from the two known probes. Reverse a nonzero exponent pivot and take the remaining polynomial square root.
- **Outcome** PROVED. OC2 gives the exact Gram up to one common reflection of the response and hence the entire central spectrum.
- **Why it stops** The source orientation perpendicular to the two probes is undetermined.
- **Reopens if** A calibrated orientation or a different readout class is supplied.
- **Where** [PROBE-COUNT](../03-research/phase-010-oriented-calibration/PROBE-COUNT.md), [experiments/recover](../03-research/phase-010-oriented-calibration/experiments/recover.txt).

### 010-3 — One deterministic probe

- **Target** Can one direction chosen after the base laws always fix the minimum?
- **Idea** Use the common x responses of ID21 and rotate both networks together after the common data select the query. Append independent registered bits when necessary.
- **Outcome** NO-GO. OC3 shows that one deterministic preparation can fail for every register size of at least three.
- **Why it stops** This does not exhibit a failure on a random axis for a receiver chosen beforehand.
- **Reopens if** Probe randomness or a restriction on the receiver is declared.
- **Where** [PROBE-COUNT](../03-research/phase-010-oriented-calibration/PROBE-COUNT.md), [SEPARATION](../03-research/phase-010-oriented-calibration/SEPARATION.md).

### 010-4 — Oriented weakest eigenspace

- **Target** Is the actual source-frame weakest space obtainable with two adaptively chosen input laws?
- **Idea** Choose the orientation after the first response so that the weak line lies obliquely to the query plane. Conjugate the entire network across that plane.
- **Outcome** PROVED. OC4 gives three necessary and sufficient directions in the worst case for the physical eigenspace.
- **Why it stops** A gap is needed for stable orientation of a single eigenline.
- **Reopens if** An independent frame marker restricts the reflected receiver or a spectral gap is priced.
- **Where** [PROBE-COUNT](../03-research/phase-010-oriented-calibration/PROBE-COUNT.md), [STABILITY](../03-research/phase-010-oriented-calibration/STABILITY.md).

### 010-5 — Enlarge the discrimination gap

- **Target** Is the one-probe ambiguity significant beyond the small ID21 numerical example?
- **Idea** Generalize the transfer and background while preserving a conjugate phase on two edges. Search equal-resource passive networks and verify the selected pair with integer laws.
- **Outcome** NUMERICAL. PA1 and PA3 enclose a least-eigenvalue gap above 0.015688859426777 with identical base and x laws.
- **Why it stops** The search supplies no optimal gap or costed integrated circuit.
- **Reopens if** A global extremum, new tolerance or additional engineering constraints are imposed.
- **Where** [SEPARATION](../03-research/phase-010-oriented-calibration/SEPARATION.md), [checks/separate](../03-research/phase-010-oriented-calibration/checks/separate.py), [experiments/separate](../03-research/phase-010-oriented-calibration/experiments/separate.txt).

### 010-6 — One probe with a certificate

- **Target** Can data reveal when a single probe misses the bad directions?
- **Idea** Factor the transverse polynomial in centered count variables. Test whether any signal-bearing marginal aligns with the probe.
- **Outcome** PROVED. PA2 certifies the full Gram off the active marginal axes, including backgrounds coupled to otherwise inactive rows.
- **Why it stops** At alignment the full-rank spectrum can remain ambiguous.
- **Reopens if** A second direction or extra structural channel promise is available.
- **Where** [SEPARATION](../03-research/phase-010-oriented-calibration/SEPARATION.md).

### 010-7 — Random orientation beyond passive networks

- **Target** Does dependent random coding by a single direction suffice for a fixed real three-component multiaffine response?
- **Idea** Remove real common divisors and restrict flattening minors to the complex null conic. Count lost variable pairs at factor splits.
- **Outcome** PROVED. OC5 confines failure to at most m unoriented axes for a fixed array on m variables with known squared norm.
- **Why it stops** This guarantee assumes a receiver independent of the random direction.
- **Reopens if** The coefficient class changes or sharper exceptional counts are sought.
- **Where** [RANDOM-AXIS](../03-research/phase-010-oriented-calibration/RANDOM-AXIS.md), [bibliography/POLYNOMIAL-REVIEW](../03-research/phase-010-oriented-calibration/bibliography/POLYNOMIAL-REVIEW.md).

### 010-8 — Random stability and its limit

- **Target** Can exact recovery along nearly all axes guarantee uniform one-axis accuracy?
- **Idea** Rotate the ID21 pair close to its exact ambiguity while avoiding the exceptional sets. Compare with a finite random list via compactness.
- **Outcome** NO-GO. OC6 excludes uniform stability at a prescribed single direction and gives an implicit radius outside at most m choices on a fixed finite list.
- **Why it stops** The positive radius need not be practically large.
- **Reopens if** An explicit conditioning or risk criterion for randomized selection is supplied.
- **Where** [RANDOM-AXIS](../03-research/phase-010-oriented-calibration/RANDOM-AXIS.md).

### 010-9 — Rank from no calibrated axis

- **Target** Can one compatible receiver lose a direction that another retains at the same base data?
- **Idea** Compare a planar factorization to the physical response by homogeneous degree. Remove inactive transfer rows by a Schur complement and treat aligned source rails separately.
- **Outcome** PROVED. PA4–PA5 show that the three base laws always determine rank by real square length for the given passive class.
- **Why it stops** This rules out the planned stronger separation at rank loss but leaves unequal strictly positive minima.
- **Reopens if** The background, signal dimension or outcome grouping changes.
- **Where** [BASE-RANK](../03-research/phase-010-oriented-calibration/BASE-RANK.md).

### 010-10 — Gram rigidity and its quantitative remnant

- **Target** Does the physical Gram attain the abstract minimum rank?
- **Idea** Compare arbitrary real sums of squares with the actual planar response and retain an arbitrary number of normal coordinates. Bound the distance to two squares using the least direction.
- **Outcome** PROVED. PA6–PA7 give a singleton positive Gram set at deficient rank and a stable lower bound by distance from two squares.
- **Why it stops** Finding certified global distances may be expensive.
- **Reopens if** A computational bound, a new representation or more rails are required.
- **Where** [BASE-RANK](../03-research/phase-010-oriented-calibration/BASE-RANK.md), [bibliography/COUNTING-REVIEW](../03-research/phase-010-oriented-calibration/bibliography/COUNTING-REVIEW.md).

### 010-11 — Error propagation through polynomial squares

- **Target** What error can two orthogonal probes guarantee without excluding rare words?
- **Idea** Apply paired-bit symmetric projections to the sum and difference of candidate residuals. Integrate the derivative of the weighted row contribution and allow a reflection.
- **Outcome** PROVED. OC7 bounds the Gram linearly and the spectral error by a square-root modulus for fixed m.
- **Why it stops** The constants grow with counter count.
- **Reopens if** A stronger noise model, marginal conditioning or a compact physical subclass is imposed.
- **Where** [STABILITY](../03-research/phase-010-oriented-calibration/STABILITY.md).

### 010-12 — Rare counts and the price of calibration

- **Target** Can the absolute spectral error be uniformly smaller than square-root order?
- **Idea** Compare a weak diagonal background with a coherent one using the same two real probes. Keep the adaptive transcript at the midpoints and bound the Fisher determinant.
- **Outcome** NO-GO. OC8 has probability discrepancies 4t² and a weakest-eigenvalue difference at least t divided by 1536 for every m at least two.
- **Why it stops** Absolute error need not describe statistical sampling near empty words.
- **Reopens if** The comparison uses a statistical distance or a positive mass floor.
- **Where** [STABILITY](../03-research/phase-010-oriented-calibration/STABILITY.md), [experiments/precision](../03-research/phase-010-oriented-calibration/experiments/precision.txt).

### 010-13 — Third input and eigenvector error

- **Target** Can direct calibration stabilize the physical eigenline?
- **Idea** Estimate every gradient by inversion with three independent inputs. Bound the line error by the spectral gap and attenuate a two-axis receiver to test necessity.
- **Outcome** PROVED. OC9 gives a linear matrix bound for a fixed invertible design and no uniform eigenline modulus without a gap.
- **Why it stops** Input conditioning and the spectral gap are independent resources.
- **Reopens if** One of those resources is fixed by a concrete operational constraint.
- **Where** [STABILITY](../03-research/phase-010-oriented-calibration/STABILITY.md).

### 010-14 — Phase cost and electronic discriminator

- **Target** Does a two-level phase token break the ambiguity on an observable count?
- **Idea** Use the untagged finite converter to prepare the positive y probe at half visibility. Sum the two words with the first two counters occupied and compare source reversal.
- **Outcome** CONDITIONAL. OC10–OC12 predict 739/4096 versus 559/4096, with an illustrative 10000 y trials per network at the prescribed systematic tolerance.
- **Why it stops** Distinguishing two proposed devices does not give a full general calibration.
- **Reopens if** An actual phase converter and two calibrated receivers become available.
- **Where** [ELECTRON-TEST](../03-research/phase-010-oriented-calibration/ELECTRON-TEST.md), [experiments/recover](../03-research/phase-010-oriented-calibration/experiments/recover.txt).

### 010-15 — Error boxes and an alternate rank control

- **Target** Can the two modeled receivers be certified on opposite sides of 0.06 even with finite errors?
- **Idea** Orient along x and z and propagate the signs of the missing component along neighboring words. Compare this calculation with a three-port marginal rank witness.
- **Outcome** NUMERICAL. OC13 passes both nominal boxes at radius 0.00001 but only one at 0.00003, with a separate OC14 bound from marginal clicks.
- **Why it stops** The demonstrated conservative box design has large shot costs and is sufficient only.
- **Reopens if** Better intervals, shot allocations or hardware error specifications are known.
- **Where** [ELECTRON-TEST](../03-research/phase-010-oriented-calibration/ELECTRON-TEST.md), [experiments/precision](../03-research/phase-010-oriented-calibration/experiments/precision.txt).

### 010-16 — The same law on spatial bins

- **Target** Can the calibration shortcut be inferred from compatibility of modular position and momentum?
- **Idea** Transport the calibrated Gram to the earlier six-bin measurement. Hide an independently controlled bit swap on the third antipodal pair after recording particle number.
- **Outcome** NO-GO. OC15–OC17 allow equal three base and two calibrated laws with a change from the Z2 optimum to zero under the larger classical readout class.
- **Why it stops** Unresolved subspaces and the extra label channel change the effect algebra.
- **Reopens if** Resolved occupations or an independent calibration of the label channel is added.
- **Where** [TRANSFER](../03-research/phase-010-oriented-calibration/TRANSFER.md).

### 010-17 — Precedents and novelty boundary

- **Target** Which similarities already have an exact precedent?
- **Idea** Compare reduced tomography, phase retrieval, determinantal generating functions and Gram spectrahedra. Check the role of the specific passive response in the rank result.
- **Outcome** CITED. Prior results cover the counting determinant, general Gram length and phaseless factor ambiguities.
- **Why it stops** Independent priority clearance for the passive rigidity and deterministic probe counts is missing.
- **Reopens if** Additional original sources, equivalent results or an independent priority review arrive.
- **Where** [bibliography/DETECTOR-REVIEW](../03-research/phase-010-oriented-calibration/bibliography/DETECTOR-REVIEW.md), [bibliography/POLYNOMIAL-REVIEW](../03-research/phase-010-oriented-calibration/bibliography/POLYNOMIAL-REVIEW.md), [bibliography/COUNTING-REVIEW](../03-research/phase-010-oriented-calibration/bibliography/COUNTING-REVIEW.md).

### 011-1 — One aperture, several records

- **Target** Does the finite crossing interval force a sharp energy grid?
- **Idea** Classify endpoint phases and compress the line spectral measurement. Pull the effects back to the incoming sector with a common failure effect.
- **Outcome** NO-GO. Different effects survive the dense compression, including a continuous Haar mixture and inequivalent sharp grids.
- **Why it stops** A support interval does not specify the analyzer.
- **Reopens if** Physical dynamics prescribe a boundary identification or covariance group.
- **Where** [BOUNDARIES](../03-research/phase-011-temporal-aperture/BOUNDARIES.md), [bibliography/BOUNDARY-REVIEW](../03-research/phase-011-temporal-aperture/bibliography/BOUNDARY-REVIEW.md).

### 011-2 — Calibrating all polynomial moments

- **Target** Do matching moments force agreement of outputs?
- **Idea** Test the common derivative domain and then smooth interior probes. Retain the real energy residue as a calibrated label.
- **Outcome** NO-GO. All polynomial moments can agree on smooth probes while a sharp grid and the line have TV distance one.
- **Why it stops** Moment agreement on this test domain omits translation around the boundary.
- **Reopens if** A stronger calibration fixes the full spectral law.
- **Where** [BOUNDARIES](../03-research/phase-011-temporal-aperture/BOUNDARIES.md).

### 011-3 — Generalized spectral calibration

- **Target** What is implied by the first two derivative calibrations?
- **Idea** Construct a dilation and force its derivative action by a norm identity. Restrict the dilation to bounded energy bands and remove its exponential by a convergent series.
- **Outcome** PROVED. The measurements are isometric Fourier sampling measures, with integer covariance selecting twist mixtures and full covariance selecting the line.
- **Why it stops** The symmetry assumption concerns envelope analysis, not the filled incident sector.
- **Reopens if** An extra channel or a different calibration changes the derivative multiplicity.
- **Where** [BOUNDARIES](../03-research/phase-011-temporal-aperture/BOUNDARIES.md), [bibliography/BOUNDARY-REVIEW](../03-research/phase-011-temporal-aperture/bibliography/BOUNDARY-REVIEW.md).

### 011-4 — Sine equality versus fixed dispersion

- **Target** Does one family minimize both loss functions?
- **Idea** Derive the sine equality differential equation. Remove the derivative mean and compare the periodic and Dirichlet ground amplitudes at fixed resultant.
- **Outcome** PROVED. Von Mises saturates the positive-resultant sine product on the rotor, while Mathieu ground amplitudes optimize fixed dispersion with a strict domain gap.
- **Why it stops** These are preparation bounds with a fixed physical center in the Dirichlet comparison.
- **Reopens if** The loss changes to a joint measurement cost or the physical center is optimized.
- **Where** [CIRCULAR-LOSS](../03-research/phase-011-temporal-aperture/CIRCULAR-LOSS.md), [bibliography/ROTOR-REVIEW](../03-research/phase-011-temporal-aperture/bibliography/ROTOR-REVIEW.md).

### 011-5 — Small-angle and Weyl limits

- **Target** When does a canonical preparation product reappear?
- **Idea** Use local translations, embedded multipliers and a compactly cut Gaussian. Bracket exact target resultants as the angle spread vanishes.
- **Outcome** PROVED. Fixed Weyl products converge strongly on the line and the scaled minimum product approaches the canonical constant.
- **Why it stops** Sharp and continuous outputs can still be statistically singular.
- **Reopens if** A different topology of convergence or a constrained incoming sector is required.
- **Where** [CONTRACTION](../03-research/phase-011-temporal-aperture/CONTRACTION.md), [CIRCULAR-LOSS](../03-research/phase-011-temporal-aperture/CIRCULAR-LOSS.md).

### 011-6 — Universal exact erasure

- **Target** Which additive errors remove every calibrated difference on an interval of width w?
- **Idea** Split a translation between the two available margins. Use a nonperiodic cosine weight to detect any surviving lag outside the common interval.
- **Outcome** PROVED. The error characteristic function must vanish for absolute lags at least T minus w, with sharp centered RMS h divided by twice that margin.
- **Why it stops** The price requires independent additive noise of the right shape.
- **Reopens if** The signal support or admissible perturbations change.
- **Where** [EXACT-RESOLUTION](../03-research/phase-011-temporal-aperture/EXACT-RESOLUTION.md).

### 011-7 — Covariant subclass

- **Target** Does integer covariance give the same required zero set?
- **Idea** Expand the quasiperiodic translation into copies. Test each winding coefficient with an interior positive packet.
- **Outcome** PROVED. Only neighborhoods of the nonzero lattice times must vanish. They leave open gaps for w below half the aperture.
- **Why it stops** Admissible gap perturbations need not lower the optimum.
- **Reopens if** The apparatus selects fewer twists or retains their labels.
- **Where** [EXACT-RESOLUTION](../03-research/phase-011-temporal-aperture/EXACT-RESOLUTION.md).

### 011-8 — Arithmetical lower bound

- **Target** When can the universal erasure price be attained as a lower bound?
- **Idea** Choose a second lattice inside the forbidden intervals. Condition the centered error on its residue and use two displaced harmonics to strengthen the midpoint bound.
- **Outcome** PROVED. For r below one half, r=p/(2p+1) forces equality and the next intervening interval has a strict explicit lower floor.
- **Why it stops** These floors alone do not exclude equality at other ratios.
- **Reopens if** A stronger dual test gives the intervening value.
- **Where** [TWIST-PRICE](../03-research/phase-011-temporal-aperture/TWIST-PRICE.md).

### 011-9 — Perturb the extremal density

- **Target** Do the remaining ratios permit a smaller erasure price?
- **Idea** Locate a multiple of the margin in an allowed gap. Subtract a dominated high-variance density vanishing at the original spectral zeros and normalize.
- **Outcome** PROVED. Every remaining ratio has a strictly cheaper law. At one quarter the refined construction attains at most 1503/1511 of the universal variance.
- **Why it stops** Constructive upper bounds need not be optimal.
- **Reopens if** A matching dual certificate or smaller feasible variance is available.
- **Where** [TWIST-PRICE](../03-research/phase-011-temporal-aperture/TWIST-PRICE.md).

### 011-10 — Optimizer identity

- **Target** Does equal price force the same centered optimizer?
- **Idea** Place signed characteristic bumps at odd half cells. Use the odd multiple at the exceptional ratios to preserve positivity under both signs.
- **Outcome** NO-GO. Every exceptional ratio below one half admits distinct centered minimizing laws in the twist class.
- **Why it stops** The universal class still has a unique centered optimizer.
- **Reopens if** A further physical constraint on the response is specified.
- **Where** [TWIST-PRICE](../03-research/phase-011-temporal-aperture/TWIST-PRICE.md).

### 011-11 — Intermediate price

- **Target** Is there an exact characterization away from the exceptional ratios?
- **Idea** Impose dense cosine constraints successively. Separate finite moment epigraphs and extract tight minimizing subsequences.
- **Outcome** PROVED. Increasing dual lower values converge to the optimum at each fixed ratio.
- **Why it stops** No convergence rate or closed formula on the intervening intervals.
- **Reopens if** A rate, analytic formula or matching finite witness becomes available.
- **Where** [TWIST-PRICE](../03-research/phase-011-temporal-aperture/TWIST-PRICE.md).

### 011-12 — Readout at matched resolution

- **Target** How informative is the folded real energy about the analyzer?
- **Idea** Retain an arbitrary entangled memory. Couple the Gaussian conditional on a residue with the original Gaussian by ordered quantiles.
- **Outcome** PROVED. The folded TV is a lower bound and the full trace distance exceeds it by at most four pi times the packet duration divided by T.
- **Why it stops** The uniform contraction requires localized packets relative to T.
- **Reopens if** A new response family lacks the conditional coupling or the memory is measured differently.
- **Where** [CONTRACTION](../03-research/phase-011-temporal-aperture/CONTRACTION.md).

### 011-13 — Break the large-window assertion

- **Target** Does increasing T or matching RMS suffice?
- **Idea** Interfere two endpoint packets at a fixed lag and control a positive carrier projection. Compare a Gaussian with a one-cell uniform response at the same RMS.
- **Outcome** NO-GO. Endpoint packets can retain a fixed difference and equal noise variances can yield distinct limiting distances.
- **Why it stops** The counterexamples do not contradict strong convergence on fixed vectors.
- **Reopens if** A physical restriction excludes the endpoint pair or determines the response kernel.
- **Where** [CONTRACTION](../03-research/phase-011-temporal-aperture/CONTRACTION.md).

### 011-14 — Rational and folded checks

- **Target** Are the arithmetic examples, circular trials and wrapped factors consistent?
- **Idea** Check reduced fractions through denominator 120 and exact quarter witnesses. Compare direct Gaussian images with Fourier coefficients and sample two analytic trials.
- **Outcome** NUMERICAL. All 2192 fractions pass and the folded distance at matched uniform variance is about 0.122887.
- **Why it stops** Finite screens with floating quadrature do not prove the classification.
- **Reopens if** An inconsistent residue, precision or normalization is detected.
- **Where** [TWIST-PRICE](../03-research/phase-011-temporal-aperture/TWIST-PRICE.md), [checks/resolution](../03-research/phase-011-temporal-aperture/checks/resolution.py), [experiments/resolution](../03-research/phase-011-temporal-aperture/experiments/resolution.txt).

### 011-15 — Causal single cell

- **Target** Can the changed energy cell be tested with one passive level?
- **Idea** Specialize 005-1 to scalar capture and pay for the carrier. Select a fixed mode or randomize within its cell at the same resource ceiling.
- **Outcome** PROVED. The model implements both effects at 100 ps and a common 60 GHz pole with command RMS below 1.038.
- **Why it stops** This realizes a bit and includes an occupied background.
- **Reopens if** A measured response changes the model or a full joint register is specified.
- **Where** [ELECTRON-TEST](../03-research/phase-011-temporal-aperture/ELECTRON-TEST.md).

### 011-16 — Sea and smooth gate

- **Target** Does the projected positive-energy electron distinguish the two settings?
- **Idea** Bound the occupied tails uniformly and compute two temporal moments of the taper. Compare to the rival independent of command phase.
- **Outcome** PROVED. The fixed-minus-uniform source contrast exceeds 0.0389 despite the sea.
- **Why it stops** This is excess capture at one chosen carrier, not an optimality statement.
- **Reopens if** A different incident covariance or uncertainty budget is specified.
- **Where** [ELECTRON-TEST](../03-research/phase-011-temporal-aperture/ELECTRON-TEST.md).

### 011-17 — Cell enclosure

- **Target** What is the predicted contrast including both backgrounds?
- **Idea** Retain an initial midpoint screen and enclose the full temporal kernel with outward arithmetic. Check two independent frequency grids.
- **Outcome** NUMERICAL. The gap lies between 0.0394541834974452 and 0.0394541834974453.
- **Why it stops** Only ideal parameter arithmetic is enclosed.
- **Reopens if** A kernel discrepancy, parameter change or new physical input appears.
- **Where** [ELECTRON-TEST](../03-research/phase-011-temporal-aperture/ELECTRON-TEST.md), [checks/cell](../03-research/phase-011-temporal-aperture/checks/cell.py), [experiments/cell](../03-research/phase-011-temporal-aperture/experiments/cell.txt).

### 011-18 — Falsifiable charge comparison

- **Target** Can a finite trial distinguish the predicted contrast from zero?
- **Idea** Use 128 offsets with four source and setting cells. Include charge confusion, covariance error and null trials.
- **Outcome** CONDITIONAL. With the stated independent sampling and calibrations the contrast tolerance is 0.014 with failure probability below 0.026.
- **Why it stops** The source, subfemtosecond tolerance example and response are unverified.
- **Reopens if** Calibrated trial or instrument data become available.
- **Where** [ELECTRON-TEST](../03-research/phase-011-temporal-aperture/ELECTRON-TEST.md).

### 011-19 — Priority boundaries

- **Target** Which parts have direct precedents?
- **Idea** Compare original definitions, signed transforms and spectral dilation. Check optical, probabilistic and extremal alternatives.
- **Outcome** CITED. The derivative extensions, optical rotor, special circular losses, local contraction and compact-support optimum have direct precedents.
- **Why it stops** Forward citation and disconnected-support extremal coverage are incomplete.
- **Reopens if** Targeted primary comparisons support a revised attribution.
- **Where** [bibliography/ROTOR-REVIEW](../03-research/phase-011-temporal-aperture/bibliography/ROTOR-REVIEW.md), [bibliography/BOUNDARY-REVIEW](../03-research/phase-011-temporal-aperture/bibliography/BOUNDARY-REVIEW.md), [bibliography/RESOLUTION-REVIEW](../03-research/phase-011-temporal-aperture/bibliography/RESOLUTION-REVIEW.md).

### 012-1 — Adjacent rotor reference

- **Target** Does an ideal joint rotor law test all logical directions at fixed carrier?
- **Idea** Mix neighboring lines with a retained amplitude weight. Compress to the incident orbitals and include failure.
- **Outcome** PROVED. The central block covers the sphere in essential support and the full law is normalized.
- **Why it stops** The full aperture outside that promise can hide long-range coherences.
- **Reopens if** A different code, seed or reference outcome space is specified.
- **Where** [DESIGN](../03-research/phase-012-joint-register/DESIGN.md), [JOINT-TARGET](../03-research/phase-012-joint-register/JOINT-TARGET.md).

### 012-2 — Von Mises rival

- **Target** Does informational completeness of the displaced seed suffice for the same support argument?
- **Idea** Analyze the angular Fourier coefficients and growth of the high-index rays. Compare support to the central two-line block.
- **Outcome** NO-GO. Completeness holds while the normalized rays have proper closed support on the code.
- **Why it stops** A specific smaller support may tolerate a larger visibility.
- **Reopens if** Optimize the support function for that particular seed and clock.
- **Where** [JOINT-TARGET](../03-research/phase-012-joint-register/JOINT-TARGET.md), [bibliography/SIMULATION-REVIEW](../03-research/phase-012-joint-register/bibliography/SIMULATION-REVIEW.md).

### 012-3 — Two sign events

- **Target** Is there usable sign contrast in a joint reference event?
- **Idea** Integrate selected semicircles and bound the remaining series. Check orientation by separate quadrature and enclose the restricted sea.
- **Outcome** NUMERICAL. The primary event difference exceeds 0.105726 and the secondary exceeds 0.076199 before decoding.
- **Why it stops** Only the primary reference has a certified near-total event here.
- **Reopens if** A competing event, seed or finite resolution is fixed.
- **Where** [JOINT-TARGET](../03-research/phase-012-joint-register/JOINT-TARGET.md), [experiments/target](../03-research/phase-012-joint-register/experiments/target.txt).

### 012-4 — Separate records

- **Target** Can separated temporal and spectral records supply the same law?
- **Idea** Compare the matched input pair on the full marginals and on the two reference marginals. Allow the setting record and all classical processing.
- **Outcome** NO-GO. These separated records have zero sign contrast and cannot attain positive uniform visibility.
- **Why it stops** The proof uses the specified pair and separated settings.
- **Reopens if** The available measurement includes a phase-sensitive second operation or a different promise.
- **Where** [JOINT-TARGET](../03-research/phase-012-joint-register/JOINT-TARGET.md), [DECODER](../03-research/phase-012-joint-register/DECODER.md).

### 012-5 — Abstract ceiling and apparatus comparison

- **Target** Is generic four-word simulation the priority claim?
- **Idea** Compare noisy spin and all-effect simulation theorems. Separate fixed counters from scanned and parallel pulse gates.
- **Outcome** CITED. The one-third unrestricted threshold is already published in Zhang, Zhang and Chitambar, Corollary 5.
- **Why it stops** Its arbitrary parent need not occur in the electron model.
- **Reopens if** A closer physical equivalence or alternate counting restriction is located.
- **Where** [bibliography/SIMULATION-REVIEW](../03-research/phase-012-joint-register/bibliography/SIMULATION-REVIEW.md), [bibliography/DEVICE-REVIEW](../03-research/phase-012-joint-register/bibliography/DEVICE-REVIEW.md).

### 012-6 — Decoder radius

- **Target** Which calibration predicts the maximum visibility?
- **Idea** Invert the affine word laws as measures. Test positivity on the sphere and express the radius via the calibrated row Gram matrix.
- **Outcome** PROVED. The centered inradius is exact and is determined by three number-sector laws for these two counters.
- **Why it stops** The orientation needed to label outputs requires further calibration.
- **Reopens if** The parent has additional words or the support is restricted.
- **Where** [DECODER](../03-research/phase-012-joint-register/DECODER.md).

### 012-7 — Insufficient summaries

- **Target** Does the central Fisher matrix alone give the radius?
- **Idea** Choose a one-parameter tight family of qubit measurements. Vary the word masses with fixed Fisher matrix.
- **Outcome** NO-GO. Isotropic examples have distinct radii of 1/(4√3) and 1/12.
- **Why it stops** The examples allow arbitrary qubit effects.
- **Reopens if** A smaller realization class is required or more invariants are retained.
- **Where** [DECODER](../03-research/phase-012-joint-register/DECODER.md), [BASIS](../03-research/phase-012-joint-register/BASIS.md).

### 012-8 — Preserving the empty flag

- **Target** Can every raw empty word be kept as failure?
- **Idea** Use uniqueness of the stochastic rows on all sets. Test the required zero density on the nonfailure sphere.
- **Outcome** NO-GO. With two counters the three remaining words cannot supply the spanning nonfailure law at positive visibility.
- **Why it stops** The working receiver uses reported labels after classical processing.
- **Reopens if** Add resolved charged outcomes or change the target support.
- **Where** [DECODER](../03-research/phase-012-joint-register/DECODER.md).

### 012-9 — Error control

- **Target** How much calibration error can the decoder tolerate?
- **Idea** Control the displacement of the extrapolated vertices by an affine total variation bound. Test finite partitions separately.
- **Outcome** PROVED. A uniform error epsilon gives the stated reduced radius bound with positive margin when twice epsilon is below the nominal radius.
- **Why it stops** Orientation or a recalibrated inverse is required to produce a specified law.
- **Reopens if** A different norm or calibrated noise model is given.
- **Where** [DECODER](../03-research/phase-012-joint-register/DECODER.md), [ELECTRON-TEST](../03-research/phase-012-joint-register/ELECTRON-TEST.md).

### 012-10 — Physical basis

- **Target** What is the sharp basis choice on an arbitrary passive plane?
- **Idea** Keep the two invariant word rows and reduce the inverse equations to a line. Diagonalize the signal and make the occupied coherence real.
- **Outcome** PROVED. At full rank the commutator normal attains the minimum possible maximum inverse length.
- **Why it stops** A raw sign constraint can exclude this axis.
- **Reopens if** A specified additional loss or more rail dimensions change the optimization.
- **Where** [BASIS](../03-research/phase-012-joint-register/BASIS.md).

### 012-11 — Sign-preserving basis

- **Target** What visibility can C retain at the previous half-gain floor?
- **Idea** Reduce each cap to a convex feasibility test. Certify one support bound and an inward normalized integer direction after a wide interval failed.
- **Outcome** NUMERICAL. The C optimum is between 0.00952837245926367 and 0.00952837245927093, below its free value 0.042938 to six decimals.
- **Why it stops** The numerical margin of the feasible sign constraint is tiny.
- **Reopens if** An uncertainty set, a new floor or additional pulse planes are specified.
- **Where** [BASIS](../03-research/phase-012-joint-register/BASIS.md), [experiments/visibility](../03-research/phase-012-joint-register/experiments/visibility.txt).

### 012-12 — Relaxed all-plane exclusion

- **Target** Can omitted modes approach the abstract ceiling?
- **Idea** Eliminate the occupied coherence using the joint contraction. Split integer boxes covering both aperture singular values and the two diagonal occupations.
- **Outcome** NUMERICAL. Two limiting words exclude visibility at least 0.13325 even without the price bound.
- **Why it stops** Unresolved lower boxes represent relaxation slack or finite depth.
- **Reopens if** Additional occupied-space or control information is available as in the next route.
- **Where** [ALL-PLANES](../03-research/phase-012-joint-register/ALL-PLANES.md), [experiments/outer](../03-research/phase-012-joint-register/experiments/outer.txt).

### 012-13 — Occupied-space refinement

- **Target** Does the restricted sea improve the preceding upper bound?
- **Idea** Use the angle between weak gate and restricted input from JT4. Repeat the covering and also test real planes for the stationarity argument.
- **Outcome** NUMERICAL. The cutoff 0.1325 is excluded and conjugation-invariant planes lie below 0.09.
- **Why it stops** The 0.132 cutoff remains undecided by this test.
- **Reopens if** A strengthened relaxation or deeper certified partition removes the remaining boxes.
- **Where** [JOINT-TARGET](../03-research/phase-012-joint-register/JOINT-TARGET.md), [ALL-PLANES](../03-research/phase-012-joint-register/ALL-PLANES.md), [experiments/outer](../03-research/phase-012-joint-register/experiments/outer.txt).

### 012-14 — Pulse witness

- **Target** Can a physically priced pair do substantially better than the C plane?
- **Idea** Screen finite sine pairs and smooth the limiting inverse norm. Round and recertify the selected 32-sine pair independently.
- **Outcome** NUMERICAL. J exceeds 0.11555427 at joint RMS below 1.963 and raw sign score above 0.6086388.
- **Why it stops** Its raw sign score misses the earlier half-gain requirement.
- **Reopens if** A different objective or a tighter lower witness is available.
- **Where** [ALL-PLANES](../03-research/phase-012-joint-register/ALL-PLANES.md), [experiments/search](../03-research/phase-012-joint-register/experiments/search.txt), [experiments/witness](../03-research/phase-012-joint-register/experiments/witness.txt).

### 012-15 — Infinite optimum

- **Target** Is a sharp physical maximum well defined and computable?
- **Idea** Apply compact price sublevels and relaxed finite covers. Exclude stationary boundary maxima using the preceding real-plane bound and strict witness.
- **Outcome** PROVED. The unrestricted-sign maximum is attained with converging enclosures.
- **Why it stops** No rate was obtained and a second active inequality can prevent the strict approximation argument.
- **Reopens if** Additional active constraints or a quantitative rate are required.
- **Where** [ALL-PLANES](../03-research/phase-012-joint-register/ALL-PLANES.md).

### 012-16 — Independent reconstruction

- **Target** Do the time-domain checks reproduce four readouts?
- **Idea** Integrate the occupied kernel in time on two grids. Reconstruct the physical probabilities and invert without the interval formulas.
- **Outcome** NUMERICAL. J, C, Normal and Rim agree at diagnostic precision on both grids.
- **Why it stops** The tiny Rim sign slack cannot be resolved in binary64.
- **Reopens if** An independent higher precision test is needed or a gate changes.
- **Where** [INDEPENDENT](../03-research/phase-012-joint-register/INDEPENDENT.md), [experiments/direct](../03-research/phase-012-joint-register/experiments/direct.txt).

### 012-17 — Finite electronic contrast

- **Target** Is there a realizable finite decision at visibility 0.11 in the stated model?
- **Idea** Round the event kernel to integer cutoffs. Price every trial, bound sampling and specify independent bias and calibration requirements.
- **Outcome** CONDITIONAL. At 100 ps with the stated response and errors, the predicted event contrast is 0.01162990 with rejection radius 0.00451.
- **Why it stops** One event cannot validate the whole joint law and the receiver is unbuilt.
- **Reopens if** A calibrated device or a changed response, timing or noise model is available.
- **Where** [ELECTRON-TEST](../03-research/phase-012-joint-register/ELECTRON-TEST.md), [experiments/event](../03-research/phase-012-joint-register/experiments/event.txt).

### 012-18 — Spatial phase and budget rivals

- **Target** Can a two-lobe code or a simple sign change give the required support within the energy ceiling?
- **Idea** Inspect the two latitudes and randomize the relative phase. Try continuous weights with a sign jump at a central node.
- **Outcome** NO-GO. Dephasing loses transverse information and the nodal continuous trial exceeds the derivative budget.
- **Why it stops** This obstruction is specific to the envelopes and the phase rule.
- **Reopens if** A slower envelope and distributed relative phase are allowed as in the following route.
- **Where** [TRANSFER](../03-research/phase-012-joint-register/TRANSFER.md).

### 012-19 — A second full-support law

- **Target** Can the radius predict a different compatible position and momentum experiment?
- **Idea** Choose a smooth azimuth depending on integrated position weight and distribute its gradient over the cells. Bound kinetic energy and check the modular marginals.
- **Outcome** PROVED. A continuous Zak record within the energy ceiling has the same simulation radius and recovers all three characteristic coordinates.
- **Why it stops** The logical comparison presumes the same qubit input and does not price a physical converter.
- **Reopens if** A different spatial quantizer, preparation or physical conversion budget is imposed.
- **Where** [TRANSFER](../03-research/phase-012-joint-register/TRANSFER.md).

### 012-20 — Independent risk

- **Target** What minimax loss follows from the reported spatial law?
- **Idea** Use the uniform pure prior to lower-bound the risk. Check the posterior mean at every radius and compare the separated modular laws.
- **Outcome** PROVED. The one-copy squared Bloch risk is 1 minus eta times visibility squared divided by nine, versus one for separate modular histograms.
- **Why it stops** The estimator sees the reported record alone and the risk calculation has direct antecedents.
- **Reopens if** The data available to the estimator, prior restrictions, sample count or loss changes.
- **Where** [TRANSFER](../03-research/phase-012-joint-register/TRANSFER.md), [bibliography/TRANSFER-REVIEW](../03-research/phase-012-joint-register/bibliography/TRANSFER-REVIEW.md).

### 013-1 — Finite receiver comparison

- **Target** What is the exact yield test with mandatory failures?
- **Idea** Keep the nonfailure operator measure unnormalized. Separate the attainable integrated row masses and source-off cost from the budgets.
- **Outcome** PROVED. CO1 gives a sharp convex-envelope formula for arbitrary finite calibrated parents.
- **Why it stops** This uses established convex domination and does not optimize the physical gates.
- **Reopens if** The admissible readout process, cost constraints or target space changes.
- **Where** [ORDER](../03-research/phase-013-charged-record/ORDER.md), [bibliography/ORDER-REVIEW](../03-research/phase-013-charged-record/bibliography/ORDER-REVIEW.md).

### 013-2 — Zero false charge

- **Target** Can a permitted charge prove arrival of the excess electron?
- **Idea** Use spectral tails on a compact aperture. Test faithfulness of the source-off quasifree state also when a transmission vanishes.
- **Outcome** NO-GO. Every positive report rate entails a positive source-off rate on the stated model.
- **Why it stops** The conclusion assumes the same finite gate capture and no herald port.
- **Reopens if** Change the state support or permit independent information about emission.
- **Where** [ORDER](../03-research/phase-013-charged-record/ORDER.md), [bibliography/PHYSICAL-REVIEW](../03-research/phase-013-charged-record/bibliography/PHYSICAL-REVIEW.md).

### 013-3 — Price of the extra level

- **Target** Can a third transmission of four fifths fit the existing ceiling?
- **Idea** Extend the terminal inverse to unequal transmissions. Use the derivative Gram floor and the reflection estimate on the first sines.
- **Outcome** PROVED. Three full transmissions require RMS between 2.207 and 2.212 before information constraints, while the highest third transmission at RMS two lies in [0.520,0.529).
- **Why it stops** An arbitrary cheap gate can be uninformative.
- **Reopens if** An information threshold or different control model is specified.
- **Where** [DRIVE](../03-research/phase-013-charged-record/DRIVE.md).

### 013-4 — Boundary and vanishing transmission

- **Target** Does an active price constraint obstruct the infinite comparison?
- **Idea** Use weighted capture columns for compactness. Differentiate the exact total price with respect to the third transmission.
- **Outcome** PROVED. At RMS at most two any positive third transmission can be reduced to give strict drive slack.
- **Why it stops** End constraints on yield and visibility may still be active.
- **Reopens if** All transmissions are fixed or a different drive law is used.
- **Where** [DRIVE](../03-research/phase-013-charged-record/DRIVE.md), [ORDER](../03-research/phase-013-charged-record/ORDER.md).

### 013-5 — Optimizing all gates

- **Target** Is the physical maximum attained and approximable without deleting the continuum?
- **Idea** Pass to weak limits of word measures and uniform limits of capture columns. Relax dual or measure tests and use strict positive allocations for inner approximations.
- **Outcome** PROVED. Fixed-visibility maxima exist with convergent outer tests and the maximum of qv has two-sided approximations.
- **Why it stops** Exhaustive bounds have no evaluated convergence rate and prescribed endpoint lower density is unproved.
- **Reopens if** A quantitative full global bound or additional constraints are required.
- **Where** [ORDER](../03-research/phase-013-charged-record/ORDER.md).

### 013-6 — Third level independent of signal

- **Target** Can a pure background word supply the missing charged effect?
- **Idea** Project onto the complement of six vectors in finite sine or band spaces. Reprice the whole three-mode drive.
- **Outcome** PROVED. Conditional word splitting gives an independent Bernoulli flag that preserves the original cone when the occupation is positive.
- **Why it stops** The bit alone carries no information about the signal.
- **Reopens if** The third gate couples to the signal or background coherences.
- **Where** [DRIVE](../03-research/phase-013-charged-record/DRIVE.md), [INDEPENDENT-FLAG](../03-research/phase-013-charged-record/INDEPENDENT-FLAG.md).

### 013-7 — Independent flag capacity

- **Target** Does the same pointwise hull imply the same yield?
- **Idea** Apply the unique four-row inverse before splitting 00. Compare the empty row load between the rotor and Zak laws.
- **Outcome** PROVED. The yield factor is capped by flag probability divided by the original empty row load in addition to the unit ceiling.
- **Why it stops** Changing the support weights can force a minimum visibility at fixed yield.
- **Reopens if** The four-row inverse is replaced by an overcomplete set of charged effects.
- **Where** [INDEPENDENT-FLAG](../03-research/phase-013-charged-record/INDEPENDENT-FLAG.md).

### 013-8 — Independent flag control

- **Target** Does this strategy fit the physical budget and survive a finite test?
- **Idea** Compare the real sine and filled-band constructions with and without reflection. Reuse the original binary event and keep the source-off control.
- **Outcome** NUMERICAL. At third transmission 0.215 a filled-band flag permits q equal to 0.77 at visibility 0.11 for the temporal law within RMS two.
- **Why it stops** Even a full-yield equal-transmission variant has large off rates and needs extra drive.
- **Reopens if** A different occupied band or measured off distribution becomes available.
- **Where** [INDEPENDENT-FLAG](../03-research/phase-013-charged-record/INDEPENDENT-FLAG.md).

### 013-9 — Mixed group search

- **Target** Can a genuinely correlated third gate beat independent thinning?
- **Idea** Explore nine grouping rules with deterministic sine perturbations. Smooth the active inverse and load constraints after the initial screen.
- **Outcome** NUMERICAL. The nine-sine (3,2) trial suggested visibility 0.13112 at complete temporal yield.
- **Why it stops** A finite floating search cannot establish separation.
- **Reopens if** Increase basis size and reprice with a rigorous enclosure.
- **Where** [MIXED](../03-research/phase-013-charged-record/MIXED.md), [experiments/screen](../03-research/phase-013-charged-record/experiments/screen.txt).

### 013-10 — Tightening the old ceiling

- **Target** Would changing two aperture constants alone resolve the separation?
- **Idea** Retain the angular exclusion from JR11. Try slightly tighter singular-value screens at lower target visibility.
- **Outcome** NUMERICAL. Six ceilings through 0.1322 remained undecided by that test.
- **Why it stops** Unresolved boxes give no feasible witness.
- **Reopens if** Additional structural inequalities or a different lower witness are available.
- **Where** [experiments/README](../03-research/phase-013-charged-record/experiments/README.md), [MIXED](../03-research/phase-013-charged-record/MIXED.md).

### 013-11 — Reflected trial

- **Target** Can the third level exceed every two-counter visibility even with the veto?
- **Idea** Extend the nine-sine trial to fifteen and twenty-one terms. Check the rounded REFLECTED array under the global reflection price.
- **Outcome** NUMERICAL. At 0.1328 all four loads fit and the RMS upper bound is below 1.999898.
- **Why it stops** The quarter-percent-scale advantage in visibility has little calibration slack.
- **Reopens if** A better priced array, uncertainty set or more precise apparatus is specified.
- **Where** [MIXED](../03-research/phase-013-charged-record/MIXED.md), [experiments/extend](../03-research/phase-013-charged-record/experiments/extend.txt), [experiments/mixed](../03-research/phase-013-charged-record/experiments/mixed.txt).

### 013-12 — Over-budget array

- **Target** Can the 0.504819 array reach visibility 0.134 without additional drive?
- **Idea** Allow a looser derivative proxy during optimization. Check cellwise bounds and reconstruct the actual drive on two time grids.
- **Outcome** NUMERICAL. The bound failed and both time grids gave RMS 2.0016407666, so the array was rejected.
- **Why it stops** A high upper bound alone could not certify a violation and lowering transmission spoiled the load constraint.
- **Reopens if** A tighter power certificate contradicts the diagnostics or the pulses are changed.
- **Where** [INDEPENDENT](../03-research/phase-013-charged-record/INDEPENDENT.md), [experiments/temporal](../03-research/phase-013-charged-record/experiments/temporal.txt), [MIXED](../03-research/phase-013-charged-record/MIXED.md).

### 013-13 — Reoptimized mixed gates

- **Target** What survives reoptimization at an intermediate price?
- **Idea** Use a new derivative proxy and reoptimize all 63 coefficients. Verify Gram, charge determinants, inverse and price using exact cellwise sine integrals.
- **Outcome** NUMERICAL. At t equal to 0.497556, q equal to one and v equal to 0.133 the RMS upper bound is below 1.998744.
- **Why it stops** The price includes a third channel and the raw binary criterion differs.
- **Reopens if** The raw sign criterion, transfer law or control ceiling changes.
- **Where** [DRIVE](../03-research/phase-013-charged-record/DRIVE.md), [MIXED](../03-research/phase-013-charged-record/MIXED.md), [experiments/mixed](../03-research/phase-013-charged-record/experiments/mixed.txt).

### 013-14 — Independent time test

- **Target** Do the signed capture data and nonlinear cost agree in real time?
- **Idea** Integrate a principal-value kernel directly and recover the grouped inverse with distinct code. Integrate the command using the cumulative interpolant.
- **Outcome** NUMERICAL. Two orders agree for all three arrays including the rejected power and the feasible MIXED estimate 1.9976301387.
- **Why it stops** Quadrature cannot certify endpoint equalities.
- **Reopens if** Pulse coefficients, conventions or price assumptions change.
- **Where** [INDEPENDENT](../03-research/phase-013-charged-record/INDEPENDENT.md), [experiments/temporal](../03-research/phase-013-charged-record/experiments/temporal.txt).

### 013-15 — Seven-word supporting face

- **Target** Is the grouped visibility optimal among all charged assignments?
- **Idea** Use the 11 group functional as a simultaneous support witness. Split its two words selectively to repair negative coefficients in disjoint angular patches.
- **Outcome** PROVED. MIXED attains the seven-word ceiling 0.133901042139385 to displayed precision at full temporal yield, just above the grouped ceiling.
- **Why it stops** This exact optimum fixes the physical parent.
- **Reopens if** A different measured parent or restrictively quantized decoder is specified.
- **Where** [FRONTIERS](../03-research/phase-013-charged-record/FRONTIERS.md).

### 013-16 — The 001 budget

- **Target** Does a single charged outcome determine both yield frontiers?
- **Idea** Project away the odd coordinate to obtain two bases with a common face. Restore the odd component by splitting the paired rows.
- **Outcome** PROVED. A positive-part bound on the 001 allocation has an explicit pointwise attaining decomposition.
- **Why it stops** Other integrated loads must be checked for each target.
- **Reopens if** The target or its reflection symmetry changes.
- **Where** [FRONTIERS](../03-research/phase-013-charged-record/FRONTIERS.md).

### 013-17 — Temporal yield

- **Target** Is yield monotone under shrinking all contrasts?
- **Idea** Integrate the first pyramid while all directions stay on one side. Interpolate its full-yield endpoint with the repaired decoder.
- **Outcome** NO-GO. At zero contrast q is at most 0.967715, then it rises and reaches one near 0.010631 through the maximum.
- **Why it stops** The effect depends on nonzero integrated target gradient and mandatory failure.
- **Reopens if** A different aperture, target or flag rule is specified.
- **Where** [FRONTIERS](../03-research/phase-013-charged-record/FRONTIERS.md).

### 013-18 — Spatial yield

- **Target** Does the same radius imply the same full frontier?
- **Idea** Integrate the clipped linear form on the uniform sphere. Check the pair loads and the resulting squared reconstruction loss.
- **Outcome** PROVED. The spatial yield plateau is 0.541696 and the endpoint factor is 0.537627 to six decimals, despite the same radius.
- **Why it stops** The common logical calibration does not price a physical converter.
- **Reopens if** Actual spatial hardware or a different target class is given.
- **Where** [FRONTIERS](../03-research/phase-013-charged-record/FRONTIERS.md).

### 013-19 — Off-source floor across receivers

- **Target** Can any number of passive levels remove the observed background burden?
- **Idea** Use the exact rank-one change of the captured quasifree state. Compare reporting on the weakest aperture direction to the source off.
- **Outcome** PROVED. At full temporal yield the false probability is at least the aperture gradient norm times one minus visibility.
- **Why it stops** No saturation proof for the whole law follows from the trace-distance bound.
- **Reopens if** Optimize with the full label constraints or change the transmission or aperture class.
- **Where** [SOURCE-OFF](../03-research/phase-013-charged-record/SOURCE-OFF.md).

### 013-20 — Fixed-register false probability

- **Target** Could another decoder of the same raw words remove most false reports?
- **Idea** Test the integrated effect on all seven rows. Select a rational supporting direction and apply its penalty without assuming a preferred grouping.
- **Outcome** NUMERICAL. The minimum lies between 0.3781432 and 0.3813865 at v equal to 0.133 and full temporal yield.
- **Why it stops** The lower bound relaxes the directional allocation conditions.
- **Reopens if** A sharper allocation or different receiver is specified.
- **Where** [SOURCE-OFF](../03-research/phase-013-charged-record/SOURCE-OFF.md), [experiments/mixed](../03-research/phase-013-charged-record/experiments/mixed.txt).

### 013-21 — Electronic rejection and precision

- **Target** Can a finite control distinguish the effect from zero and prove the small advantage?
- **Idea** Round two nested event cutoffs using the same uniform integer. Compare the event test with a separate full-code perturbation argument.
- **Outcome** CONDITIONAL. Three million trials test the coarse prediction under stated bias, while a conservative calibration protocol uses five trillion trials per probe.
- **Why it stops** The coarse contrast does not distinguish nearby thresholds and the tighter precision may be impractical.
- **Reopens if** Calibrated device data or a more powerful certificate is available.
- **Where** [SOURCE-OFF](../03-research/phase-013-charged-record/SOURCE-OFF.md).

### 013-22 — Priority of the underlying order

- **Target** Is the general submeasure comparison original to the detector?
- **Idea** Compare fusion, convex domination and qubit simulation literature. Check charged counters and energy filtering independently.
- **Outcome** CITED. The general order and rank-one trace comparison have antecedents, while the exact detector application remains unclassified for priority.
- **Why it stops** The searches were selective and some historical PDFs were unavailable.
- **Reopens if** Additional direct, citing or hardware equivalences are identified.
- **Where** [bibliography/ORDER-REVIEW](../03-research/phase-013-charged-record/bibliography/ORDER-REVIEW.md), [bibliography/PHYSICAL-REVIEW](../03-research/phase-013-charged-record/bibliography/PHYSICAL-REVIEW.md), [SOURCE-OFF](../03-research/phase-013-charged-record/SOURCE-OFF.md).

### 013-23 — Uniform finite-drive gap

- **Target** Can a finite passive drive attain the ideal weak-input off-rate bound?
- **Idea** Synthesize the collected weak state with the weighted capture adjoint. Use its zero traces and derivative budget to bound the uncollected norm.
- **Outcome** PROVED. The finite-drive correction is strictly above 0.0000968, giving a source-off floor above 0.28646 at the prescribed operating point.
- **Why it stops** The trace estimate does not optimize over the charged allocation and controls.
- **Reopens if** Sharpen the derivative inequality, include all logical directions, or change the budget.
- **Where** [SOURCE-OFF](../03-research/phase-013-charged-record/SOURCE-OFF.md), [DRIVE](../03-research/phase-013-charged-record/DRIVE.md).

### 014-1 — Prior methods

- **Target** Which parts of the charged simulation and control dual have predecessors?
- **Idea** Search constrained testing, simultaneous transport and random linear recourse. Compare the pulse and background assumptions with electronic studies.
- **Outcome** CITED. Binary tests, the transport dual, finite quantization and scalar resolvent inequalities have direct precedents.
- **Why it stops** Priority of the application and rotation theorem is unsettled.
- **Reopens if** A precise equivalence or dedicated expanded search is available.
- **Where** [bibliography/PRIORITY](../03-research/phase-014-background-floor/bibliography/PRIORITY.md).

### 014-2 — Best scalar aperture fit

- **Target** Can the endpoint penalty of 013-23 be sharpened?
- **Idea** Keep the strongest overlap direction and both scalar budgets. Complete a resolvent square and use an exponential trace witness.
- **Outcome** PROVED. BP1 gives a loss above 0.000203 over ideal collection.
- **Why it stops** This relaxation drops the survival dynamics.
- **Reopens if** A sharper scalar bound changes an active resource comparison.
- **Where** [PROJECTION](../03-research/phase-014-background-floor/PROJECTION.md).

### 014-3 — Asymmetric endpoint loss

- **Target** What does the entrance survival matrix cost?
- **Idea** Bound the weighted row at the two traces with separate exponential tests. Charge both to the same coupling derivative budget.
- **Outcome** PROVED. BP2–BP3 force off rate above 0.2874 for every admitted final measurement.
- **Why it stops** The single weak direction ignores other target constraints.
- **Reopens if** A coupled directional bound or a sharper survival envelope is available.
- **Where** [PROJECTION](../03-research/phase-014-background-floor/PROJECTION.md).

### 014-4 — All classical trace tests

- **Target** Can separate on-off distances for every state improve 013-19 without the drive?
- **Idea** Impose all subset tests on the same off law. Construct it proportional to the target centre.
- **Outcome** NO-GO. BG3 attains the bare floor in this relaxation for every label test.
- **Why it stops** The comparison discards the common physical memory.
- **Reopens if** A joint quantum or transfer constraint is imposed.
- **Where** [DUAL](../03-research/phase-014-background-floor/DUAL.md).

### 014-5 — Common effect

- **Target** Can all integrated inputs be priced at once?
- **Idea** Take signed combinations of the on and off states before diagonalization. Restrict the decision to charged diagonal entries for the physical test.
- **Outcome** PROVED. BG4 gives the positive-part bound and the single-score integrated relaxation.
- **Why it stops** It misses the cost of directional labels.
- **Reopens if** A finite collection class admits a sharper uniform joint bound.
- **Where** [DUAL](../03-research/phase-014-background-floor/DUAL.md).

### 014-6 — MIXED integrated price

- **Target** Is the integrated lower test 013-20 sharp for the complete law?
- **Idea** Resolve the equality conditions in the basis of 111, the 100 pair and 001. Look for a direction forcing a nonzero 110 coefficient.
- **Outcome** NO-GO. BF1–BF2 force a surcharge exceeding 0.00000021750.
- **Why it stops** The cap has strictly positive measure.
- **Reopens if** A different calibration or different target measure is compared.
- **Where** [FIXED](../03-research/phase-014-background-floor/FIXED.md).

### 014-7 — MIXED exact calibration

- **Target** How low can the old triple go over all decoders?
- **Idea** Price the mandatory cap in Haar blocks and saturate both favorable rows. Control the omitted blocks using their determinant ratios.
- **Outcome** NUMERICAL. BF2 encloses the minimum between 0.3781435244156875 and 0.3781435244156876.
- **Why it stops** Only this parent is fixed.
- **Reopens if** The parent or target changes.
- **Where** [FIXED](../03-research/phase-014-background-floor/FIXED.md), [experiments/fixed](../03-research/phase-014-background-floor/experiments/fixed.txt).

### 014-8 — Grouped search

- **Target** Can the old four-group rule beat the old optimal decoder by changing pulses?
- **Idea** Minimize the off probability with smooth penalties on radius and load. Retain the old grouping during the search.
- **Outcome** NUMERICAL. BR1 found an infeasible low-price iterate and a relaxed 0.37871316 trial.
- **Why it stops** The local trials do not exclude other optima.
- **Reopens if** A different initial frame or grouping is justified.
- **Where** [RECEIVER](../03-research/phase-014-background-floor/RECEIVER.md).

### 014-9 — Affine charged search

- **Target** Do separate affine rules for the extra rows settle the comparison?
- **Idea** Vary a difference of apex rules and the unused mirror pair. Penalize the minimum and load of each affine assignment.
- **Outcome** NUMERICAL. BR1 obtained a relaxed 0.37895348 and failed constraints on another trial.
- **Why it stops** Affine weights do not directly implement the forced cap.
- **Reopens if** A distinct initialization or a tight affine converse is available.
- **Where** [RECEIVER](../03-research/phase-014-background-floor/RECEIVER.md).

### 014-10 — Supply screen

- **Target** Can the cap allocation guide waveform search?
- **Idea** Use conservative mean tests for the favorable pair. Screen cost before adding the mandatory cap price.
- **Outcome** NUMERICAL. BR1 estimates 0.3753632 before the surcharge at a relaxed price.
- **Why it stops** Mean constraints lack directional sufficiency.
- **Reopens if** Evaluate the positive parts on the central blocks as in 014-11.
- **Where** [RECEIVER](../03-research/phase-014-background-floor/RECEIVER.md).

### 014-11 — Central supply search

- **Target** Which controls pass the directional screen?
- **Idea** Use the analytic supply from the central blocks and the corresponding cap price. Apply staged smoothing and search through 21 sine coefficients per gate.
- **Outcome** NUMERICAL. BR1 selects transmission 0.491479 with a 0.369511714 proxy.
- **Why it stops** The proxy needs price and tail verification.
- **Reopens if** A different gate class or exact cost gradient is tested.
- **Where** [RECEIVER](../03-research/phase-014-background-floor/RECEIVER.md), [experiments/search](../03-research/phase-014-background-floor/experiments/search.txt).

### 014-12 — Alternative positivity proxy

- **Target** Does using a convex mixture of the two pair ceilings help?
- **Idea** Change the positivity test to a weighted combination. Lower the central supply margin and repeat the exploratory search.
- **Outcome** NUMERICAL. BR1 found no better screen result in three trials.
- **Why it stops** Local search has no global implication.
- **Reopens if** A different feasible decoder class is available.
- **Where** [RECEIVER](../03-research/phase-014-background-floor/RECEIVER.md).

### 014-13 — Full physical ceiling

- **Target** Does the selected design beat every recalibration of MIXED?
- **Idea** Enclose the full 56-cell drive estimate and the angular inequalities. Use the determinant tail when the coarse mass cannot resolve the digital cutoffs.
- **Outcome** NUMERICAL. BR2 encloses the off rate below 0.369511724 and the RMS below 1.999633.
- **Why it stops** The certified upper bound uses one pulse triple.
- **Reopens if** A further pulse or an independent tighter lower certificate becomes available.
- **Where** [RECEIVER](../03-research/phase-014-background-floor/RECEIVER.md), [experiments/certificate](../03-research/phase-014-background-floor/experiments/certificate.txt).

### 014-14 — Independent time check

- **Target** Does a second representation reproduce the gain?
- **Idea** Integrate the sea directly in time. Split each angular integral at the cap crossings on two quadrature orders.
- **Outcome** NUMERICAL. BD1–BD2 reproduce 0.3695117235 and command RMS 1.9992584076.
- **Why it stops** Binary64 agreement cannot certify the infinite remainder.
- **Reopens if** An independent model or higher precision check disagrees.
- **Where** [DIRECT](../03-research/phase-014-background-floor/DIRECT.md), [experiments/direct](../03-research/phase-014-background-floor/experiments/direct.txt).

### 014-15 — Finite decision comparison

- **Target** Does a finite score description recover a decoder on boundary points?
- **Idea** Use common reduced-cost sign cells in each fibre. Solve the finite load program and price constrained words in the dual.
- **Outcome** PROVED. BG1 needs at most 35 scores per list and a mixture of at most four deterministic basis-selection rules.
- **Why it stops** The load integrals depend on the target and calibration.
- **Reopens if** A different comparison seeks a minimal decision count.
- **Where** [DUAL](../03-research/phase-014-background-floor/DUAL.md).

### 014-16 — Exact endpoint over gates

- **Target** Does the limit recover a physical receiver with no reduction of q or v?
- **Idea** Use rational lists and uniform outer grids of capture columns. Select a limiting parent and apply the finite load construction there.
- **Outcome** PROVED. BG2 gives converging global lower values, attainment and existential recovery.
- **Why it stops** The finite grids have no practical matching rate here.
- **Reopens if** A stronger relaxation or effective upper sequence is found.
- **Where** [DUAL](../03-research/phase-014-background-floor/DUAL.md).

### 014-17 — All projective pair bases

- **Target** Can a rotation of the selected equal pair lower background?
- **Idea** Compensate the tilted contrasts by two dual scores. Reflect the continuous target to bound the resulting hinge.
- **Outcome** PROVED. BV1 excludes any gain and gives strict cost off a line of tilts.
- **Why it stops** The collection plane is fixed.
- **Reopens if** A different capture space or a more general final measurement is priced.
- **Where** [ROTATION](../03-research/phase-014-background-floor/ROTATION.md).

### 014-18 — Uniqueness under rotation

- **Target** Is the circular readout the unique optimum on this plane?
- **Idea** Preserve the transverse half-differences with a small rescaling. Cancel the odd drift of the projected law and bound all budgets.
- **Outcome** NO-GO. BV2 constructs a continuum of exact ties, while feasible axes satisfy a tangent bound below 0.0444.
- **Why it stops** The whole feasible tie segment is unclassified.
- **Reopens if** A stability or manufacturing criterion requires the full segment.
- **Where** [ROTATION](../03-research/phase-014-background-floor/ROTATION.md), [experiments/rotation](../03-research/phase-014-background-floor/experiments/rotation.txt).

### 014-19 — Source-off discrimination of the two designs

- **Target** Is the achieved control gap testable with finite statistics?
- **Idea** Round all report probabilities to independent integer thresholds. Price a randomized two-arm experiment including a systematic allowance.
- **Outcome** CONDITIONAL. BR4 separates the two ideal predictions at half a million independent stationary windows per arm with the stated calibration budget.
- **Why it stops** This bit cannot certify the complete record and no device data exist.
- **Reopens if** A calibrated detector or a correlated-run model is supplied.
- **Where** [RECEIVER](../03-research/phase-014-background-floor/RECEIVER.md).

### 014-20 — Calibration slack

- **Target** Does the exact-law separation survive small perturbations of the two calibrated parents?
- **Idea** Give up part of the nominal optimum to create positive correction margins on four words. Apply a perturbed right inverse on the selected arm and the old one-score witness on MIXED.
- **Outcome** CONDITIONAL. BR5 preserves a gap above 0.006683 at coordinate and off drift at most five billionths with exact retuning.
- **Why it stops** This is a sufficient radius under exact calibration and matched resource certification.
- **Reopens if** A larger radius, finite estimation error or an identified instrumental perturbation is to be treated.
- **Where** [RECEIVER](../03-research/phase-014-background-floor/RECEIVER.md).

### 015-1 — Comparison precedents

- **Target** Is sufficiency of two decisions automatic for calibrated qubit laws?
- **Idea** Check classical comparison by action count and matrix order. Compare coexistence with simultaneous simulation in qubit measurements.
- **Outcome** CITED. Prior work gives failures of unrestricted binary sufficiency and a qubit example with other constraints.
- **Why it stops** The charged off objective and prescribed law are distinct.
- **Reopens if** A closer equivalence or a broader priority search becomes available.
- **Where** [bibliography/PRIORITY](../03-research/phase-015-spatial-scores/bibliography/PRIORITY.md).

### 015-2 — B supply with seven words

- **Target** How can the calibrated 014-13 receiver supply the spatial directions?
- **Idea** Eliminate three projected coefficients in the BF1 basis as in 014-7. Compare the increasing and decreasing bounds on the favorable pair and split both pairs in y.
- **Outcome** PROVED. SA1 gives three pointwise rules and exact lifts on the full sphere.
- **Why it stops** The rule densities need integrated capacity checks.
- **Reopens if** The calibrated parent, tilt or visibility changes.
- **Where** [ALLOCATION](../03-research/phase-015-spatial-scores/ALLOCATION.md).

### 015-3 — Overly strong C check

- **Target** Does the third expression for C have to be positive on the entire ball?
- **Idea** Minimize the extended linear expression globally. Compare its sign with the floor restricted to the active side of the cut.
- **Outcome** NO-GO. Its global floor is negative while the active part is strictly positive.
- **Why it stops** The unused side cannot constrain the rule.
- **Reopens if** A different decoder uses that expression on both sides.
- **Where** [CERTIFICATE](../03-research/phase-015-spatial-scores/CERTIFICATE.md), [ALLOCATION](../03-research/phase-015-spatial-scores/ALLOCATION.md).

### 015-4 — Spatial ceiling

- **Target** Which capacity controls maximal yield?
- **Idea** Use two different lower bounds on the 001 density. Interpolate unnormalized coefficients and verify all other projections by uniform ceilings.
- **Outcome** PROVED. SA2 gives the attainable interval for every centered y-reflected law, including its endpoint.
- **Why it stops** Different means can make other capacities bind.
- **Reopens if** A second law has a different mean, symmetry or receiver.
- **Where** [ALLOCATION](../03-research/phase-015-spatial-scores/ALLOCATION.md).

### 015-5 — Optimal off price

- **Target** Which two charged loads minimize the price at fixed yield?
- **Idea** Integrate the unavoidable cap and the joint A and B constraint. Prove strict decrease in the permitted B load on both pieces and realize equality.
- **Outcome** PROVED. SA3 gives the complete price and the forced integrated loads on all feasible branches.
- **Why it stops** The optimal individual label assignments need not be unique.
- **Reopens if** A fresh physical calibration or comparison class changes the loads.
- **Where** [ALLOCATION](../03-research/phase-015-spatial-scores/ALLOCATION.md).

### 015-6 — Fixed temporal witness

- **Target** Can the same temporal score pair serve every spatial demand?
- **Idea** Keep the price and calibrated forms from the last temporal branch. Compare the active constraints with the new centre measure.
- **Outcome** NO-GO. The last pair is sharp on the last spatial region but misses earlier regimes.
- **Why it stops** The target moments and B capacity change the active decision.
- **Reopens if** The target distribution or controls change.
- **Where** [ALLOCATION](../03-research/phase-015-spatial-scores/ALLOCATION.md), [SCORES](../03-research/phase-015-spatial-scores/SCORES.md).

### 015-7 — Value of coarse decisions

- **Target** How many scores are needed in the comparison of 014-15?
- **Idea** Dualize the finite grouping problem. Take the pointwise maximizing assignment for each list, leaving failure separate.
- **Outcome** PROVED. SS1 equates the restricted decision test to the best coarse price of the same count.
- **Why it stops** A price certificate can discard reconstruction information.
- **Reopens if** A different objective, abstention rule or resource is proposed.
- **Where** [SCORES](../03-research/phase-015-spatial-scores/SCORES.md).

### 015-8 — Two-score sufficiency

- **Target** Can two unrestricted scores expose every attainable price and the feasibility endpoint?
- **Idea** Build a pair for each price regime. Match the full primal at all transitions and separate forbidden yields by scaling two ray tests.
- **Outcome** PROVED. SS2 gives two scores per comparison and detects every forbidden spatial yield within the design domain.
- **Why it stops** These lists depend on the calibrated effects.
- **Reopens if** Another physical receiver, law or veto tests transfer.
- **Where** [SCORES](../03-research/phase-015-spatial-scores/SCORES.md).

### 015-9 — One-score falsifier

- **Target** Is a single integrated score enough anywhere at positive feasible yield?
- **Idea** Construct the optimal integrated allocation and its extended feasibility range. Use the strictly positive forced 110 cap of the full record.
- **Outcome** NO-GO. SS3 shows strict price error at each positive feasible yield and a spurious interval of feasibility.
- **Why it stops** At zero yield the distinction vanishes.
- **Reopens if** The cap loses positive measure or costs change.
- **Where** [SCORES](../03-research/phase-015-spatial-scores/SCORES.md).

### 015-10 — Common price partition

- **Target** Can a common two-cell test certify all yields after retuning its scores?
- **Idea** Use equality and slack on every active charge column. Require a shared random grouping to distinguish both nested cuts.
- **Outcome** PROVED. SS4–SS5 force five distinct active vectors across the interiors and exactly three successful cells for a common cost partition.
- **Why it stops** This does not give a sufficient statistic for tomography.
- **Reopens if** A different spherical law or optimization changes the active sets.
- **Where** [SCORES](../03-research/phase-015-spatial-scores/SCORES.md).

### 015-11 — Interval specialization

- **Target** What are the thresholds for JR17 and the cost at equal centre mass?
- **Idea** Use polar integrals with the outward word table of 014. Recheck the load signs and the dual lines on both sides of the breaks.
- **Outcome** NUMERICAL. SC1 gives maximum q about 0.752525834 and off 0.41557155 at the temporal centre mass.
- **Why it stops** Only the prescribed separate logical encodings are compared.
- **Reopens if** Improved inputs or different encodings are supplied.
- **Where** [CERTIFICATE](../03-research/phase-015-spatial-scores/CERTIFICATE.md), [experiments/spatial](../03-research/phase-015-spatial-scores/experiments/spatial.txt).

### 015-12 — Independent primal

- **Target** Does a second basis reproduce the three price regimes?
- **Idea** Keep F and G free and integrate each basis over its own spherical patch. Compare two quadrature orders and all capacity crossings.
- **Outcome** NUMERICAL. SI1 recovers three branches with the same changes in active charges.
- **Why it stops** Floating integration is a check of the exact analysis.
- **Reopens if** An independent calibration or a mismatch appears.
- **Where** [INDEPENDENT](../03-research/phase-015-spatial-scores/INDEPENDENT.md), [experiments/direct](../03-research/phase-015-spatial-scores/experiments/direct.txt).

### 015-13 — Unrestricted dual check

- **Target** Could a hidden tilt or an unbounded family improve the comparison?
- **Idea** Enumerate integer intersections and homogeneous directions before evaluating the score lines. Compare all branches to direct integration.
- **Outcome** NUMERICAL. SI2–SI3 find agreement below one part in a hundred billion on the comparisons for rounded inputs.
- **Why it stops** Near-degenerate cells may be numerically unresolved.
- **Reopens if** A changed parent, near-tie or contradiction warrants another search.
- **Where** [INDEPENDENT](../03-research/phase-015-spatial-scores/INDEPENDENT.md), [experiments/direct](../03-research/phase-015-spatial-scores/experiments/direct.txt).

### 015-14 — Spatial reconstruction

- **Target** What can be inferred from a full record with nulls?
- **Idea** Use the isotropic target and the least favorable pure-state prior. Compare to unpaired modular marginals and keep the erasure mass.
- **Outcome** PROVED. SE1 specializes the exact one-copy risk and advantage over separate modular histograms.
- **Why it stops** This compares reported laws on one code.
- **Reopens if** A changed measurement or code alters the likelihood.
- **Where** [ELECTRON](../03-research/phase-015-spatial-scores/ELECTRON.md).

### 015-15 — Repeated copies

- **Target** How many independent preparations suffice for a measurable reconstruction advantage?
- **Idea** Project the unbiased moment estimate onto the ball. Obtain a matching large-sample constant by a smooth interior prior and integration by parts.
- **Outcome** PROVED. SE2 gives finite bounds and the sharp asymptotic minimax constant at fixed visibility.
- **Why it stops** The exact finite-sample minimax function beyond one copy is open.
- **Reopens if** Finite sample precision, drift or a new likelihood requires analysis.
- **Where** [ELECTRON](../03-research/phase-015-spatial-scores/ELECTRON.md).

### 015-16 — Two-decoder trial

- **Target** Can the same spatial signal coexist with different background on a fixed receiver?
- **Idea** Compare optimal and B-suppressed kernels using a nested x event and any report. Set integer thresholds and a simultaneous rejection rule.
- **Outcome** CONDITIONAL. SE4–SE5 predict an off gap above 0.01483 at q equal to 0.45 under the stated controls.
- **Why it stops** The paired-label event cannot prove complete simulation or certify the price gap to a single score.
- **Reopens if** Calibrated counts or a different tolerance model becomes available.
- **Where** [ELECTRON](../03-research/phase-015-spatial-scores/ELECTRON.md).

### 015-17 — Finite cap price

- **Target** Which finite measurement exposes the full optimum at the low-yield trial?
- **Idea** Keep only the active cap and its successful complement. Integrate their coefficients and price the cap by the two active vectors.
- **Outcome** PROVED. SC2 matches the full unrounded cost with a two-region test.
- **Why it stops** The same partition cannot work at every yield.
- **Reopens if** A different price or a broader partition is required.
- **Where** [CERTIFICATE](../03-research/phase-015-spatial-scores/CERTIFICATE.md).

### 015-18 — Robust finite gap

- **Target** Can perturbations explain the separation from the integrated objective?
- **Idea** Use the nominal pair of scores as a lower bound under drift. Retune two finite assignments by inverse matrices and give a conservative calibration test.
- **Outcome** CONDITIONAL. SC3 keeps a strict gap above 0.00059 at the specified coordinate tolerance.
- **Why it stops** This deliberately large calibration budget does not guarantee full-law achievability under drift.
- **Reopens if** A practical noise model or measured calibration permits stronger checks.
- **Where** [CERTIFICATE](../03-research/phase-015-spatial-scores/CERTIFICATE.md).

### 016-1 — Prior ambiguity

- **Target** Do matching marginals and equal-prior scores by themselves suggest priority?
- **Idea** Check the cube and tetrahedron examples and their joint effects. Pack the three indices into two labels and compare the symmetrized laws.
- **Outcome** CITED. MP0 locates the underlying published ambiguity and rules out a broad novelty claim.
- **Why it stops** The earlier effects have no BR2 background objective or matched spatial wavefunctions in the cited construction.
- **Reopens if** An earlier charged Zak realization or theorem with those hypotheses is located.
- **Where** [bibliography/PRIORITY](../03-research/phase-016-matched-encodings/bibliography/PRIORITY.md).

### 016-2 — A single sign change

- **Target** Can opposite third harmonics alone exclude orientation as the explanation?
- **Idea** Rotate the azimuth by one sixth of a turn. Check its action on the angular factor and the sphere.
- **Outcome** NO-GO. Opposite signs of the same amplitude are related by that rotation.
- **Why it stops** Changing the orientation alone does not show an inequivalence beyond rotation.
- **Reopens if** never
- **Where** [ORBITALS](../03-research/phase-016-matched-encodings/ORBITALS.md).

### 016-3 — Four occupied cells

- **Target** Can a controlled angular weight be imposed without a tail of translated cells?
- **Idea** Remove the original relative twist and use a two-term spectral factor in the Zak row. Constrain its azimuthal average and two latitude integrals as operator identities.
- **Outcome** PROVED. MO1 gives matched marginal effects for every logical input in a common five-cell window.
- **Why it stops** The momentum marginal is sensitive to transverse coherence in this example.
- **Reopens if** Both marginals must be blind or a different support budget is imposed.
- **Where** [ORBITALS](../03-research/phase-016-matched-encodings/ORBITALS.md).

### 016-4 — Loose energy test

- **Target** Does the worst possible inverse denominator certify the chosen modulation?
- **Idea** Use the uniform amplitude bound throughout the kinetic integral. Insert the exact first derivative moment.
- **Outcome** NO-GO. The direct upper estimate exceeds the permitted ceiling at amplitude four fifths.
- **Why it stops** A large upper bound does not exclude the states.
- **Reopens if** A stronger derivative estimate or lower amplitude is considered.
- **Where** [ORBITALS](../03-research/phase-016-matched-encodings/ORBITALS.md).

### 016-5 — Matched kinetic form

- **Target** Can the same four-fifths perturbation meet the ceiling for all logical states?
- **Idea** Retain four geometric terms and bound the remainder by a fifth derivative moment of the weight. Add a common phase to the control and check the full kinetic matrix.
- **Outcome** PROVED. MO2 yields equal scalar kinetic forms strictly under the common ceiling.
- **Why it stops** This does not equate the occupied cells or preparation circuits.
- **Reopens if** A stronger matched resource or a prescribed compact support is required.
- **Where** [ORBITALS](../03-research/phase-016-matched-encodings/ORBITALS.md), [CROSSING](../03-research/phase-016-matched-encodings/CROSSING.md).

### 016-6 — All equiprobable decisions

- **Target** Can a pair evade every unbiased two-state check while matching central information and one-shot risk?
- **Idea** Take even parts of the two direction measures. Compute the central scores and the Bayes estimator under the uniform pure prior.
- **Outcome** PROVED. MT1 gives the same optimum for every equal-prior pair in the compact example at common report mass.
- **Why it stops** The argument is for one incident copy and a fixed setting.
- **Reopens if** A repeated-copy decision or another loss is specified.
- **Where** [SIGNATURE](../03-research/phase-016-matched-encodings/SIGNATURE.md).

### 016-7 — Two tilted priors

- **Target** What operational measurements recover both calibrated positive-part means?
- **Idea** Choose opposite input poles along each calibrated gradient. Use the offset to set its prior and count the null decisions.
- **Outcome** PROVED. MT2 maps two biased success probabilities to the entire charged price curve for centered reflected laws.
- **Why it stops** The projected transfer uses reflection to meet the two individual word capacities.
- **Reopens if** A changed symmetry, cost or calibration requires a different converse.
- **Where** [SIGNATURE](../03-research/phase-016-matched-encodings/SIGNATURE.md).

### 016-8 — Scalar compression

- **Target** Could a single continuous scalar and arbitrary finite moment data price the whole curve?
- **Idea** Separate the analytic moment kernels from the two latitude kernels. Realize a disk at constant kinetic form and apply the opposite-point argument.
- **Outcome** PROVED. MT3 needs two independent real values locally even after the prescribed matching.
- **Why it stops** A single demand can use fewer data. Discontinuous encodings are outside this statement.
- **Reopens if** Another code class or a different topology is specified.
- **Where** [SIGNATURE](../03-research/phase-016-matched-encodings/SIGNATURE.md).

### 016-9 — Fisher derivatives

- **Target** Can any finite derivative order supply the missing information?
- **Idea** Expand the affine Fisher integral with a geometric remainder. Match direction moments through two orders higher.
- **Outcome** NO-GO. MT4 leaves distinct prices at any prescribed finite jet order.
- **Why it stops** The witnesses may change with order and the entire analytic field is a stronger datum.
- **Reopens if** A quantitative approximation or a noisy measurement of the full field is required.
- **Where** [SIGNATURE](../03-research/phase-016-matched-encodings/SIGNATURE.md).

### 016-10 — Unique cost reversal

- **Target** Can the compact code change which law costs less at matched demand?
- **Idea** Use SA2–SA3 on the matched pair and compare the maxima of the three affine prices. Inspect the competing branches between the late transitions.
- **Outcome** PROVED. MC1 gives a unique positive crossing and opposite biased decisions on the common interval.
- **Why it stops** The sign after the crossing is sensitive to perturbations.
- **Reopens if** The calibration or law varies within an explicit tolerance.
- **Where** [CROSSING](../03-research/phase-016-matched-encodings/CROSSING.md), [SIGNATURE](../03-research/phase-016-matched-encodings/SIGNATURE.md).

### 016-11 — Rotated polar integration

- **Target** Can the small price differences be certified without a quadrature grid?
- **Idea** Rotate the polar axis along each demand. Expand the sphere polynomial and enclose every cap integral from the BR2 row intervals.
- **Outcome** NUMERICAL. MC2 puts the crossing between 0.5077006307651 and 0.5077006307655.
- **Why it stops** These enclosures describe the mathematical inputs and exclude drift.
- **Reopens if** More accurate physical inputs or a drift model is available.
- **Where** [CROSSING](../03-research/phase-016-matched-encodings/CROSSING.md), [checks/matched](../03-research/phase-016-matched-encodings/checks/matched.py), [experiments/matched](../03-research/phase-016-matched-encodings/experiments/matched.txt).

### 016-12 — Sector isometries

- **Target** Can the comparison survive when both individual histograms are blind?
- **Idea** Use three orthogonal great-circle planes and opposite angular sectors with a common boundary phase. Check the seam, derivative Gram matrix and second position moment.
- **Outcome** PROVED. MS1–MS2 match scalar marginals, energy, second position moment and all equiprobable tests.
- **Why it stops** The angular windows have infinite spatial tails.
- **Reopens if** A finite-cell implementation with the same blind marginals or a truncation budget is supplied.
- **Where** [SECTORS](../03-research/phase-016-matched-encodings/SECTORS.md).

### 016-13 — Sector price

- **Target** Does the charged cost separate the two sector laws?
- **Idea** Orient the common planes to give a fixed projected amplitude. Integrate the third harmonic on the active arc and test all word capacities.
- **Outcome** PROVED. MS3 gives different optimal costs and opposite preferences under two biased tests.
- **Why it stops** Both codes use the same receiver and a selected orientation.
- **Reopens if** The orientation, transmission or receiver family changes.
- **Where** [SECTORS](../03-research/phase-016-matched-encodings/SECTORS.md).

### 016-14 — Sign of the successful cap

- **Target** Must the higher-priced sector law put more mass in the active cap?
- **Idea** Compare the sine of the triple angle with the integrated positive part. Check the sign against the initial numerical assertion.
- **Outcome** NO-GO. The higher-priced law has fewer cap reports at the centre and greater positive-part mean.
- **Why it stops** Frequency alone omits the depth of the contrast inside the cap.
- **Reopens if** never
- **Where** [SECTORS](../03-research/phase-016-matched-encodings/SECTORS.md), [CROSSING](../03-research/phase-016-matched-encodings/CROSSING.md).

### 016-15 — Thresholds and loads

- **Target** Is the sector separation resolved away from the rounding grid?
- **Idea** Enclose the trigonometric terms and insert both sets of loads into the off table. Check individual capacities and two integer thresholds per charged word.
- **Outcome** NUMERICAL. MS4 and MD2 enclose a positive price gap above 0.00123 with the two twenty-bit settings.
- **Why it stops** Rounding approximates event probabilities and does not establish exact law simulation.
- **Reopens if** A different firmware or calibration tolerance is given.
- **Where** [DIGITAL](../03-research/phase-016-matched-encodings/DIGITAL.md), [SECTORS](../03-research/phase-016-matched-encodings/SECTORS.md), [experiments/matched](../03-research/phase-016-matched-encodings/experiments/matched.txt).

### 016-16 — Independent coordinates

- **Target** Can an azimuth calculation reproduce both examples without the rotated integrals?
- **Idea** Use the archived dual vectors to form an upper envelope of lower bounds. Integrate in azimuth and on the original sector labels.
- **Outcome** NUMERICAL. MC3 verifies both signs, the crossing within six billionths and both sector contrasts on rounded inputs.
- **Why it stops** The binary64 calculation shares the calibration and does not supply the proof.
- **Reopens if** Independent calibration or a different numerical precision is available.
- **Where** [CROSSING](../03-research/phase-016-matched-encodings/CROSSING.md), [checks/azimuth](../03-research/phase-016-matched-encodings/checks/azimuth.py), [experiments/azimuth](../03-research/phase-016-matched-encodings/experiments/azimuth.txt).

### 016-17 — Common spatial mask

- **Target** Is there one label region that tests the sector difference without changing the physical mask?
- **Idea** Apply the same two position cuts in each angular sector on both codes. Keep failures in the denominator and test a scrambled control.
- **Outcome** CONDITIONAL. MS5 predicts an excess above 0.01230 on the calibrated positive pole.
- **Why it stops** Finite resolution and preparation of the spatial states have not been demonstrated.
- **Reopens if** A calibrated analyzer or a controlled truncation is available.
- **Where** [SECTORS](../03-research/phase-016-matched-encodings/SECTORS.md).

### 016-18 — Blind higher moments

- **Target** Can equal moment order be raised without changing the kinetic and position ceilings or revealing either marginal?
- **Idea** Move to odd multiples of three with compensated modulation amplitude. Choose one of two nearby harmonics to stay away from the accidental zeros of the cut.
- **Outcome** PROVED. MS6 gives a strict sector price difference of order inverse harmonic cubed for every prescribed finite moment order.
- **Why it stops** The difference shrinks with order and the sampling budget for the third harmonic no longer applies.
- **Reopens if** A uniform resolution bound or an optimal rate at fixed resources is required.
- **Where** [SECTORS](../03-research/phase-016-matched-encodings/SECTORS.md).

### 016-19 — Coarse electronic optimum

- **Target** Is the ideal sector optimum certified by a cap, its complement and failure?
- **Idea** Group the full T decoder and compute the cap coefficients directly. Apply the matching pair of scores to the grouped task.
- **Outcome** PROVED. MD1 prices each ideal full sector law by the indicated three symbols at the selected demand.
- **Why it stops** These coarse symbols can lose information about other axes.
- **Reopens if** An alternate test or another yield regime is needed.
- **Where** [DIGITAL](../03-research/phase-016-matched-encodings/DIGITAL.md).

### 016-20 — Paired off control

- **Target** How can the small cost difference be resolved without unnecessary firmware randomization noise?
- **Idea** Evaluate the conditional difference of both report probabilities on the same raw off word. Check the full event frequencies independently of this calibration statistic.
- **Outcome** CONDITIONAL. MD3 gives a finite rejection test with the specified drift bounds and three million triggers.
- **Why it stops** The count excludes independent calibration data and has no conversion to seconds.
- **Reopens if** Trusted calibration and electronic trials or a different response model become available.
- **Where** [DIGITAL](../03-research/phase-016-matched-encodings/DIGITAL.md).

### 017-1 — Remove reflection

- **Target** Test the two-score transfer of 016-7.
- **Idea** Match the entire projected law of two antipodes and their reflected mixture. Preserve the null and signed marginal distributions.
- **Outcome** NO-GO. The individual 101 bound rules out one law at yield 0.60 while the other is feasible.
- **Why it stops** The two scores omit the assignment of signs.
- **Reopens if** A restriction restores a common transverse allocation.
- **Where** [PAIR](../03-research/phase-017-asymmetric-records/PAIR.md).

### 017-2 — Endpoint and cost

- **Target** Locate both full AP curves.
- **Idea** Use one individual sign inequality plus the projected face bounds. Saturate the active inequalities with separate word kernels and smooth the paired labels.
- **Outcome** PROVED. Each original law has three affine segments. The distinct endpoints and a strict half-yield gap persist under the smooth patch construction.
- **Why it stops** General perturbations need separate sign bounds.
- **Reopens if** Another law admits a different active set.
- **Where** [PAIR](../03-research/phase-017-asymmetric-records/PAIR.md), [experiments/calibrated](../03-research/phase-017-asymmetric-records/experiments/calibrated.txt).

### 017-3 — Individual temporal budgets

- **Target** Decide feasibility for every law of the original temporal mean.
- **Idea** Balance the B loads and solve the C imbalance. Mix with the residual rule and thin from the physical mass.
- **Outcome** PROVED. All such laws are feasible up to that mass, with an attained projected bound at low yield.
- **Why it stops** At higher yields feasibility alone leaves cost uncertain.
- **Reopens if** The physical mean or aperture changes.
- **Where** [TEMPORAL](../03-research/phase-017-asymmetric-records/TEMPORAL.md).

### 017-4 — Faulty chord normalization

- **Target** Find an admissible chord through the physical mean.
- **Idea** Project the norm computation into two coordinates. Restore the transverse square and check the unit identities.
- **Outcome** NO-GO. Ignoring 1/25 gives a wrong second direction.
- **Why it stops** An omitted coordinate changes the chord length.
- **Reopens if** never
- **Where** [DESIGN](../03-research/phase-017-asymmetric-records/DESIGN.md), [TEMPORAL](../03-research/phase-017-asymmetric-records/TEMPORAL.md), [checks/calibrated](../03-research/phase-017-asymmetric-records/checks/calibrated.py).

### 017-5 — Temporal sign price

- **Target** Separate matched temporal chord experiments.
- **Idea** Compute the individual transverse lower bound. Construct saturating decoders at each switch and check alternative processing on the same words.
- **Outcome** PROVED. At full mass the first chord costs strictly more than its reflection.
- **Why it stops** The two tests of this example differ from the actual rotor pair of scores.
- **Reopens if** A distinct physical apparatus changes either pairing.
- **Where** [TEMPORAL](../03-research/phase-017-asymmetric-records/TEMPORAL.md).

### 017-6 — Exact rotor match

- **Target** Retain the actual rotor tests and full effect.
- **Idea** Bound the central block and its remainder. Solve the chord using the exact integrals and replace the dependent unit-load sum by its identity.
- **Outcome** PROVED. A two-label compression with matching tests has strictly higher price. Smooth full-support alternatives retain a strict separation.
- **Why it stops** The changed analyzer has no verified laboratory implementation.
- **Reopens if** A prepared analyzer or another calibration is specified.
- **Where** [TEMPORAL](../03-research/phase-017-asymmetric-records/TEMPORAL.md), [experiments/calibrated](../03-research/phase-017-asymmetric-records/experiments/calibrated.txt).

### 017-7 — Local three-state price

- **Target** Identify a missing scalar for asymmetric mixtures.
- **Idea** Derive a three-plane upper constraint for the B mean. Saturate both B budgets at the anchors and shift the planes into physical input weights.
- **Outcome** PROVED. One fixed ternary success plus the total effect gives the local price.
- **Why it stops** The anchor margins need not persist throughout the ball.
- **Reopens if** Another active constraint permits a sharp construction elsewhere.
- **Where** [TERNARY](../03-research/phase-017-asymmetric-records/TERNARY.md).

### 017-8 — All fixed binary menus

- **Target** Determine whether any finite choice of binary tests restores universal prediction.
- **Idea** Compare slope changes on arcs with those of affine hinges. Use signed evaluations and then continuous perturbations to match the tests and finite moments.
- **Outcome** NO-GO. No finite list suffices even supplemented with every equiprobable score and the projected distribution.
- **Why it stops** The separating pair depends on the list and the discrepancy can shrink.
- **Reopens if** The support is specified before the tests or an approximation error is allowed.
- **Where** [TERNARY](../03-research/phase-017-asymmetric-records/TERNARY.md).

### 017-9 — Matched spatial pair

- **Target** Check whether AP is an artifact of unrestricted target effects.
- **Idea** Assign logical spinors to two by four Zak rectangles. Match both modular marginals and both position and kinetic forms.
- **Outcome** PROVED. The two costs and endpoints occur for matched finite energy line encodings.
- **Why it stops** An isometry does not realize a converter between input platforms.
- **Reopens if** A physical preparation channel or new orbital cap is specified.
- **Where** [ZAK](../03-research/phase-017-asymmetric-records/ZAK.md), [PAIR](../03-research/phase-017-asymmetric-records/PAIR.md).

### 017-10 — Finite direction obstacle

- **Target** Fit the general signed witness under the same kinetic ceiling with only finitely many directions.
- **Idea** Slice along the twisted circle at fixed angle. Apply the Dirichlet inequality on each interval and test its equality conditions.
- **Outcome** NO-GO. Finite direction support and a scalar angular marginal force antipodal symmetry at this ceiling.
- **Why it stops** All equiprobable tests would then fix the law.
- **Reopens if** The ceiling is increased, scalar marginal relaxed or a continuous component is present.
- **Where** [ZAK](../03-research/phase-017-asymmetric-records/ZAK.md).

### 017-11 — Uniform spatial resources

- **Target** Remove the finite-support obstacle of 017-10.
- **Idea** Insert a common continuous band of lower kinetic cost. Place the finite perturbations with weight decaying quadratically in the number of directions.
- **Outcome** PROVED. Both ceilings and the marginal matching survive for arbitrary finite binary lists.
- **Why it stops** No uniform resolution or gap follows.
- **Reopens if** Preparation precision enters the resource constraints.
- **Where** [ZAK](../03-research/phase-017-asymmetric-records/ZAK.md), [TERNARY](../03-research/phase-017-asymmetric-records/TERNARY.md).

### 017-12 — General finite prediction

- **Target** Replace the failed two-score criterion of 017-1.
- **Idea** Parameterize three free densities. Refine their normal fans and convert each required support to a guessing success including failure.
- **Outcome** PROVED. At most 42 fixed tests with at most 35 hypotheses recover the exact load polytope and frontier.
- **Why it stops** These general bounds leave redundant forms.
- **Reopens if** Calibration data permit a sign and incidence audit.
- **Where** [FINITE](../03-research/phase-017-asymmetric-records/FINITE.md).

### 017-13 — Calibrated directions

- **Target** Reduce 017-12 with interval sign evidence.
- **Idea** Enumerate all independent triples and pair crossings. Delete a form only with strict uniform domination and settle zero coordinates by incidence.
- **Outcome** NUMERICAL. Thirteen retained directions have at most three surviving forms each.
- **Why it stops** Pointwise dependencies between scores remain possible.
- **Reopens if** Exact identities identify redundant directions or the calibration changes.
- **Where** [MENU](../03-research/phase-017-asymmetric-records/MENU.md), [checks/rays](../03-research/phase-017-asymmetric-records/checks/rays.py), [experiments/rays](../03-research/phase-017-asymmetric-records/experiments/rays.txt).

### 017-14 — Sharp maximum test size

- **Target** Exploit the coincidences in 017-13.
- **Idea** Remove the planar redundant direction and split the separated third plane into two binary minima. Invoke the spatial obstruction against every fixed binary list.
- **Outcome** PROVED. Four binary and four three-state tests suffice, and the maximum of three hypotheses cannot be lowered.
- **Why it stops** The scalar price alone may admit fewer scores.
- **Reopens if** A different receiver, loss or restriction changes the necessary decision data.
- **Where** [MENU](../03-research/phase-017-asymmetric-records/MENU.md), [ZAK](../03-research/phase-017-asymmetric-records/ZAK.md).

### 017-15 — Exact count for the stronger task

- **Target** Determine the number needed for all feasible loads.
- **Idea** Separate active plane jumps and pass to signed measures. At light load all capacities are slack, so all directed supports are recoverable and the bounded spatial transfer applies.
- **Outcome** PROVED. Eight scores are necessary, at least four nonbinary, for all integrated loads even at mass 1/20.
- **Why it stops** Only some exposed faces may set the minimum off price.
- **Reopens if** A price-only argument identifies exactly which support variations remain visible.
- **Where** [MENU](../03-research/phase-017-asymmetric-records/MENU.md).

### 017-16 — Direct word optimization

- **Target** Independently check the projected formulas.
- **Idea** Solve rational linear programs on the seven individual words. Discover every AP vertex recursively and check the first temporal chord at fixed mass.
- **Outcome** NUMERICAL. All six yield knots, selected prices and the first temporal gap agree at midpoint calibration.
- **Why it stops** This shares the underlying raw measurement model.
- **Reopens if** The inputs change or a replay differs.
- **Where** [CERTIFICATE](../03-research/phase-017-asymmetric-records/CERTIFICATE.md), [checks/independent](../03-research/phase-017-asymmetric-records/checks/independent.py), [experiments/independent](../03-research/phase-017-asymmetric-records/experiments/independent.txt).

### 017-17 — Finite electronic rejection

- **Target** Specify a measurement that distinguishes the transverse assignment.
- **Idea** Quantize the conditional kernels. Interleave logical poles with off trials and bound event and paired statistic errors.
- **Outcome** CONDITIONAL. The paired rule predicts a y contrast of 0.0399 before rounding, with a separate temporal off-gap protocol.
- **Why it stops** No device calibration or measurement data were supplied.
- **Reopens if** An independent receiver characterization and stationary counts become available.
- **Where** [CERTIFICATE](../03-research/phase-017-asymmetric-records/CERTIFICATE.md), [TEMPORAL](../03-research/phase-017-asymmetric-records/TEMPORAL.md), [experiments/calibrated](../03-research/phase-017-asymmetric-records/experiments/calibrated.txt).

### 017-18 — Comparison with other results

- **Target** Check whether prior general geometry alone settles the calibrated count.
- **Idea** Search measurement comparisons, transport, finite actions and hinge representations. Separate the general reductions from the receiver-dependent claims.
- **Outcome** CITED. General geometric and decision ingredients have precedents, and the exact calibrated combination has unresolved priority.
- **Why it stops** Index coverage and citation checks are incomplete.
- **Reopens if** Additional coverage or a candidate equivalent result is available.
- **Where** [bibliography/PRIORITY](../03-research/phase-017-asymmetric-records/bibliography/PRIORITY.md).

### 018-1 — Arbitrary parent rank

- **Target** Transfer the finite prediction of 017-12 to changed columns.
- **Idea** Check the convex hull by positive parts. Work on the independent span and refine cost space by all dual slacks.
- **Outcome** PROVED. Finitely many integrals recover all attainable loads including degenerate fibers and pointwise failure.
- **Why it stops** The envelope sizes may be large.
- **Reopens if** The parent has infinitely many outcomes or coherent decoding replaces classical reporting.
- **Where** [REDUCTION](../03-research/phase-018-receiver-dependence/REDUCTION.md).

### 018-2 — Four hypotheses suffice

- **Target** Bound ensemble size independently of the finite hardware.
- **Idea** Apply the affine dependence formula to each dual maximum. Include the optimal decision on the failure effect.
- **Outcome** PROVED. Four hypotheses always suffice on the ball by HR3.
- **Why it stops** This upper bound alone leaves open physical necessity.
- **Reopens if** The input dimension or observable domain changes.
- **Where** [REDUCTION](../03-research/phase-018-receiver-dependence/REDUCTION.md), [bibliography/PRIORITY](../03-research/phase-018-receiver-dependence/bibliography/PRIORITY.md).

### 018-3 — Surface restriction

- **Target** Test the full-dimensional obstruction on a sphere.
- **Idea** Decompose balanced affine jumps along circles. Use two auxiliary points to combine arcs by maxima of three forms.
- **Outcome** PROVED. Every continuous finite affine selection on the sphere has a signed ternary representation.
- **Why it stops** The construction uses vanishing planes along circular arcs and is insufficient on open three-dimensional sets.
- **Reopens if** A different support surface is specified.
- **Where** [SPHERE](../03-research/phase-018-receiver-dependence/SPHERE.md).

### 018-4 — Sharp surface size

- **Target** Determine the worst case at common visibility.
- **Idea** Apply the arc identity to each directed cost. Import the physical obstruction against binary lists from 017-11 and reduce to switches on a circle for lower rank.
- **Outcome** PROVED. Size three is sharp for the fixed-radius class containing BR2, and two suffice at rank at most three.
- **Why it stops** This does not bound all mixed directions by three.
- **Reopens if** A fixed positive radius is replaced by a range of radii.
- **Where** [SPHERE](../03-research/phase-018-receiver-dependence/SPHERE.md).

### 018-5 — Equal-pair tilt

- **Target** Search BR2 rotations for an interior price junction.
- **Idea** Scan the planar coefficients of the readout sphere. Test normalized radii, rank and centered inradius.
- **Outcome** NUMERICAL. A tilt placed 101 within the desired radius but on the charge hull boundary, giving no required open neighborhood.
- **Why it stops** The finite grid and chosen test do not exclude other tilts.
- **Reopens if** A rigorous interior candidate or full rotation criterion is found.
- **Where** [DESIGN](../03-research/phase-018-receiver-dependence/DESIGN.md).

### 018-6 — Change capture modes

- **Target** Find a true interior four-piece cost under the command ceiling.
- **Idea** Use a seeded complex sine search, varying the capture plane rather than the readout alone. Screen the supporting simplices, both means and the pulse.
- **Outcome** NUMERICAL. The four-sine trial 17879 covers both means. A five-sine alternative failed the temporal mean check.
- **Why it stops** The selected gate does not cover every direction and the search is finite.
- **Reopens if** New calibration or full-ball coverage is required.
- **Where** [INDEPENDENT](../03-research/phase-018-receiver-dependence/INDEPENDENT.md), [checks/independent](../03-research/phase-018-receiver-dependence/checks/independent.py).

### 018-7 — Outward physical check

- **Target** Verify the pulse and all lifted inequalities independently of the search.
- **Idea** Enclose the phased projections and occupation minors. Reconstruct all planes and distinguish charge positivity from the visibility constraint.
- **Outcome** NUMERICAL. Squared RMS below 3.718 and slope determinant below −0.190519 with strict margins.
- **Why it stops** The numerical bounds concern one specified physical model.
- **Reopens if** A receiver parameter or the underlying sea changes.
- **Where** [FOUR](../03-research/phase-018-receiver-dependence/FOUR.md), [checks/receiver](../03-research/phase-018-receiver-dependence/checks/receiver.py), [experiments/receiver](../03-research/phase-018-receiver-dependence/experiments/receiver.txt).

### 018-8 — Attain the exposed cost

- **Target** Check that a changed envelope affects a feasible optimum.
- **Idea** Use the four tetrahedral coordinates to construct saturating word allocations. Add a common residual at each physical mean and bound all loads at the junction.
- **Outcome** PROVED. The pointwise four-piece lower bound gives the integrated optimum in both local families.
- **Why it stops** When a word saturates elsewhere the pointwise price may be too small.
- **Reopens if** An active capacity or a different fixed mean is specified.
- **Where** [FOUR](../03-research/phase-018-receiver-dependence/FOUR.md).

### 018-9 — Variable-length test size

- **Target** Decide whether the size-three result of 017-14 survives the new calibration.
- **Idea** Examine the change of the derivative jump across a line on a switching plane. Convert failure of a span identity into signed perturbations with prescribed mean.
- **Outcome** NO-GO. No finite ternary list plus the total effect determines the price for arbitrary directions in the ball, even at the two fixed masses separately.
- **Why it stops** The separating law depends on the list and the exact gap can shrink.
- **Reopens if** A uniform approximation criterion, a restricted support or a different receiver replaces this comparison.
- **Where** [FOUR](../03-research/phase-018-receiver-dependence/FOUR.md).

### 018-10 — Matched finite test

- **Target** Give an exact small set of alternative labels.
- **Idea** Form the two parity classes of four-bit perturbations at the junction. Check the residuals and every word allocation.
- **Outcome** PROVED. Every proper subset of the four weighted alternatives agrees, while the full optimal off costs differ by the stated rational amounts.
- **Why it stops** A different binary test separates this specific pair.
- **Reopens if** The chosen ensemble, required moments or tested support changes.
- **Where** [PARITY](../03-research/phase-018-receiver-dependence/PARITY.md), [INDEPENDENT](../03-research/phase-018-receiver-dependence/INDEPENDENT.md).

### 018-11 — Physical interpretation

- **Target** Realize local mixed directions on both platforms.
- **Idea** Normalize the temporal compression on the transmitted subspace. Place eight simultaneous modular directions on one box and pool their labels stochastically.
- **Outcome** PROVED. Both physical means and every local perturbation are achievable with the stated conventions.
- **Why it stops** The two target realizations are distinct and neither is an experimental converter.
- **Reopens if** An additional preparation or direct analyzer constraint is imposed.
- **Where** [PARITY](../03-research/phase-018-receiver-dependence/PARITY.md).

### 018-12 — Numerical challenge

- **Target** Check shares and prices by an independent primal calculation.
- **Idea** Recompute the physical laws using time quadrature at two orders. Enumerate admissible primal bases for all labels and both residuals.
- **Outcome** NUMERICAL. Sixteen local coordinates, both residuals, costs and separate loads agree. Direct RMS is about 1.90758.
- **Why it stops** The model and target parameters are shared.
- **Reopens if** A replay disagrees or a new calibration is introduced.
- **Where** [INDEPENDENT](../03-research/phase-018-receiver-dependence/INDEPENDENT.md), [experiments/independent](../03-research/phase-018-receiver-dependence/experiments/independent.txt).

### 018-13 — Independent electronic falsifier

- **Target** Test the finite contrast with explicit precision and systematics.
- **Idea** Use 24-bit conditional reporting and interleave six input poles with off trials. Bound the sampling error of both paired off statistics.
- **Outcome** CONDITIONAL. Under the specified calibration and stationarity both predicted gaps exceed twice their tolerances.
- **Why it stops** No measured device law or sample is supplied.
- **Reopens if** A measured law with documented uncertainty becomes available.
- **Where** [PARITY](../03-research/phase-018-receiver-dependence/PARITY.md), [experiments/receiver](../03-research/phase-018-receiver-dependence/experiments/receiver.txt).

### 018-14 — Priority separation

- **Target** Test equivalence to known maximum representations and measurement comparisons.
- **Idea** Compare Euclidean simplex results, spherical restrictions and measurement order. Separate known ingredients from the claims on the physical class.
- **Outcome** CITED. The ambient dimension bound and simplex obstruction are published results. The surface and physical priority questions remain unresolved.
- **Why it stops** Coverage is selective and independent review is absent.
- **Reopens if** New sources or a separate priority review become available.
- **Where** [bibliography/PRIORITY](../03-research/phase-018-receiver-dependence/bibliography/PRIORITY.md).

### 019-1 — Prior art and changed likelihood

- **Target** Does earlier tomography already settle the constrained design?
- **Idea** Check the original risk, channel and design theorems. Compare the observation model and null in 015-14 and 015-15 with the variable reported law.
- **Outcome** CITED. RP0 locates prior minimax and linear estimation results.
- **Why it stops** Priority of the combined result remains unverified.
- **Reopens if** A cited equivalent allocation theorem or independent broader search becomes available.
- **Where** [bibliography/PRIORITY](../03-research/phase-019-optimal-reconstruction/bibliography/PRIORITY.md), [DESIGN](../03-research/phase-019-optimal-reconstruction/DESIGN.md).

### 019-2 — Biased estimators and moving designs

- **Target** Derive the minimax coefficient without an unbiasedness assumption.
- **Idea** Reopen 015-15 with the changed observation laws and an observed asymmetric null. Pair a global linear reconstruction with a uniform interior prior bound.
- **Outcome** PROVED. RR1–RR3 cover the ball, singular designs and optimizers that vary with sample size.
- **Why it stops** The finite bounds need not coincide.
- **Reopens if** Finite exact minimaxity or dependent copies are required.
- **Where** [RISK](../03-research/phase-019-optimal-reconstruction/RISK.md).

### 019-3 — Finite output support

- **Target** Replace an arbitrary optimal output measure by a discrete design.
- **Idea** Match word loads, information and the gradient at a worst state. Reduce its connected moment hull and take limits at singular boundaries.
- **Outcome** PROVED. RR4 gives at most fifteen successful outputs here and RR5 supplies an optimality test.
- **Why it stops** This is sufficient support for the design problem, distinct from the test count in 018-9.
- **Reopens if** A sharp cardinality bound or marginal constraints are required.
- **Where** [RISK](../03-research/phase-019-optimal-reconstruction/RISK.md).

### 019-4 — Center-only design

- **Target** Is inverse information at the center the temporal risk?
- **Idea** Start with the isotropic spatial calculation. Evaluate the temporal axis at the boundary with its nonzero null vector.
- **Outcome** NO-GO. The temporal square has central value 1235.53 but worst value above 1345.
- **Why it stops** A local trace misses the least favorable preparation.
- **Reopens if** The null or the loss changes.
- **Where** [OPTIMUM](../03-research/phase-019-optimal-reconstruction/OPTIMUM.md), [experiments/precision](../03-research/phase-019-optimal-reconstruction/experiments/precision.txt).

### 019-5 — Optimal frames

- **Target** Find both exact global coefficient bounds and saturating rules.
- **Idea** Bound the trace at zero or trade longitudinal information for transverse trace at the axial state. Saturate with a tetrahedron and a square and implement via the BR2 densities.
- **Outcome** PROVED. RO1–RO5 realize both bounds at the respective minimum background for the common yield.
- **Why it stops** The successful labels can change with the task.
- **Reopens if** A target label or physical constraint changes.
- **Where** [OPTIMUM](../03-research/phase-019-optimal-reconstruction/OPTIMUM.md), [checks/precision](../03-research/phase-019-optimal-reconstruction/checks/precision.py).

### 019-6 — Centered active budget

- **Target** Can a physically binding cost worsen optimal precision?
- **Idea** Lower yield after the predeclared comparison left both optima feasible. Price the projected variance and solve the resulting moment problem.
- **Outcome** PROVED. RA1–RA5 give an exact low-yield curve and a bounded fixed spatial realization.
- **Why it stops** The analytic branch is restricted to the declared yields.
- **Reopens if** A larger yield or different projected cost is imposed.
- **Where** [ACTIVE](../03-research/phase-019-optimal-reconstruction/ACTIVE.md), [experiments/precision](../03-research/phase-019-optimal-reconstruction/experiments/precision.txt).

### 019-7 — Temporal background switches

- **Target** What is the cheapest temporal implementation with best precision?
- **Idea** Use the latitude equality condition to fix two scalar moments. Lift the sharp moment segment by reflection and price it using AT2.
- **Outcome** PROVED. RT1–RT3 give all optimal-precision price thresholds and a strictly costly small-yield regime.
- **Why it stops** The full sub-threshold coefficient uses the general variational solution.
- **Reopens if** A closed form below the precision threshold is required.
- **Where** [LATITUDE](../03-research/phase-019-optimal-reconstruction/LATITUDE.md), [checks/precision](../03-research/phase-019-optimal-reconstruction/checks/precision.py).

### 019-8 — Longitudinal grouping

- **Target** Separate the rotor from the optimum without reconstructing all angles.
- **Idea** A preliminary variance split using the positive-part h summary discarded details of the energy grouping. Retain the calibrated central pair and apply conditional convexity to longitudinal information.
- **Outcome** PROVED. RC4 gives an independent bound exceeding 1654.90 with the RC5 input check.
- **Why it stops** Pooling gives a converse and discards within-group variation.
- **Reopens if** Angular information is constrained or only the group effect is known.
- **Where** [ROTOR](../03-research/phase-019-optimal-reconstruction/ROTOR.md), [experiments/precision](../03-research/phase-019-optimal-reconstruction/experiments/precision.txt).

### 019-9 — Full rotor coefficient

- **Target** How large is the actual loss with all rotor labels retained?
- **Idea** In place of the group projection in 019-8 integrate the reflected angular blocks. Enclose the entire remaining tail and maximize by a supporting plane.
- **Outcome** NUMERICAL. RC1–RC5 enclose the coefficient in (2133.29743058, 2133.29743065) and give finite separation from five million copies.
- **Why it stops** A sufficient sample size need not be minimal.
- **Reopens if** A smaller exposure guarantee or altered rotor is requested.
- **Where** [ROTOR](../03-research/phase-019-optimal-reconstruction/ROTOR.md), [checks/rotor](../03-research/phase-019-optimal-reconstruction/checks/rotor.py), [experiments/rotor](../03-research/phase-019-optimal-reconstruction/experiments/rotor.txt).

### 019-10 — Maximum sign alone

- **Target** Can the most informative y-pole sign record remain complete?
- **Idea** Saturate the planar variance and absolute projection inequalities. Test the unseen direction by antipodes.
- **Outcome** NO-GO. RD1 forces worst squared risk one at maximal contrast for every sample size.
- **Why it stops** The obstruction uses exact saturation of the sign constraint.
- **Reopens if** Visibility, mean or copy processing changes.
- **Where** [TRADEOFF](../03-research/phase-019-optimal-reconstruction/TRADEOFF.md).

### 019-11 — Joint performance

- **Target** Find the full precision curve for a minimum sign contrast.
- **Idea** Allow slack in 019-10 and pinch the Fisher matrix along the test direction. Certify the resulting rectangles and triples using monotonicity of the projected price.
- **Outcome** PROVED. RD2–RD4 give sharp curves in both tasks with the same seven load capacities.
- **Why it stops** This compares logical y poles only.
- **Reopens if** A different test, prior or null is required.
- **Where** [TRADEOFF](../03-research/phase-019-optimal-reconstruction/TRADEOFF.md), [experiments/precision](../03-research/phase-019-optimal-reconstruction/experiments/precision.txt).

### 019-12 — Preservation of an energy event

- **Target** Can the four-label precision survive an exact original energy event?
- **Idea** Reopen the group bound 019-8 for an arbitrary randomized successful decoder with that prescribed effect. Adding independent coins leaves the information unchanged.
- **Outcome** PROVED. RD5 excludes the optimum and bounds every such coefficient below by the central-pair converse.
- **Why it stops** This does not solve both marginal constraints.
- **Reopens if** An exact marginal-constrained optimization or approximate calibration is posed.
- **Where** [TRADEOFF](../03-research/phase-019-optimal-reconstruction/TRADEOFF.md), [ROTOR](../03-research/phase-019-optimal-reconstruction/ROTOR.md).

### 019-13 — Electronics calibration

- **Target** Specify a falsifiable test of the two reporting rules.
- **Idea** Map the selected events to nested integer thresholds. Compare opposite preparations, off and randomized controls without dropping failures.
- **Outcome** CONDITIONAL. RE1–RE3 give contrast predictions and a simultaneous rejection rule under declared errors.
- **Why it stops** There are no experimental data and grouped counts alone cannot certify optimal risk.
- **Reopens if** Full label calibration or measured word rates become available.
- **Where** [TEST](../03-research/phase-019-optimal-reconstruction/TEST.md), [checks/precision](../03-research/phase-019-optimal-reconstruction/checks/precision.py).

### 020-1 — Fixed marginal prior art

- **Target** Identify precedents for different precision with the same marginal observables.
- **Idea** Compare qubit joint POVMs and coherent aperture restrictions to matrix couplings and conditional purification. Test a binary example derived from the tetrahedron in 019-5.
- **Outcome** CITED. MF0 identifies prior compatible measurements and purification results, with the BR2 comparison distinguished in MF1.
- **Why it stops** The search cannot establish independent priority.
- **Reopens if** A calibrated equivalent joint risk result or missed source emerges.
- **Where** [bibliography/PRIORITY](../03-research/phase-020-fixed-marginals/bibliography/PRIORITY.md).

### 020-2 — Planar changes at fixed calibration

- **Target** Can the two reflected central rows carry other correlations?
- **Idea** Reopen 019-12 with both exact operator marginals imposed. Perturb the paired scalar and planar entries and solve the remaining determinant equation.
- **Outcome** PROVED. MG1 keeps both complete weight-resolved calibrations and full visibility.
- **Why it stops** The construction relies on compressed rows sharing a span.
- **Reopens if** The target code or adjacency changes.
- **Where** [COUPLING](../03-research/phase-020-fixed-marginals/COUPLING.md).

### 020-3 — Tilt failures

- **Target** Can arbitrary tilts be used without checking the determinant?
- **Idea** Screen trial tilts on a midpoint grid. Replace the screen by a rigorous positivity test on the whole closed domain.
- **Outcome** NO-GO. Excess tilts violate positivity and a longitudinal adjustment can worsen the exploratory loss.
- **Why it stops** A single-state midpoint comparison cannot certify global precision.
- **Reopens if** A different admissible perturbation has a uniform positivity certificate.
- **Where** [CERTIFICATE](../03-research/phase-020-fixed-marginals/CERTIFICATE.md), [DESIGN](../03-research/phase-020-fixed-marginals/DESIGN.md).

### 020-4 — Cost of changing two rows

- **Target** Can BR2 finance the calibrated witness?
- **Idea** Use opposite changes of unnormalized scores. Bound the increment in their positive parts by a polynomial second moment and apply AT2.
- **Outcome** PROVED. MG2 gives full capacity feasibility and a background ceiling below 0.369692.
- **Why it stops** The two laws need not have identical off histograms.
- **Reopens if** Equal off effects per reported label or a tighter budget is imposed.
- **Where** [COUPLING](../03-research/phase-020-fixed-marginals/COUPLING.md), [checks/coupling](../03-research/phase-020-fixed-marginals/checks/coupling.py).

### 020-5 — Two separating tests

- **Target** Can the altered joint law be distinguished with one-copy probes?
- **Idea** Integrate the signed y contrast over both rows. Test a central energy and angular sector at the mixed state.
- **Outcome** PROVED. MG3 gives the sign improvement and a mixed-state event gap above 0.00533308.
- **Why it stops** Marginal histograms alone hide both changes.
- **Reopens if** A fixed digitization or new detector is specified.
- **Where** [COUPLING](../03-research/phase-020-fixed-marginals/COUPLING.md), [experiments/coupling](../03-research/phase-020-fixed-marginals/experiments/coupling.txt).

### 020-6 — Numerical enclosure repair

- **Target** Do the exploratory cubature and first precision settings certify the claim?
- **Idea** Check singular-value bounds, integer rescaling and polynomial degrees. Compare the proposed weight grid with the required exactness.
- **Outcome** NO-GO. The first constants, stale imported scales and degree-255 weight rule were insufficient.
- **Why it stops** Only the corrected 512-node enclosure is used.
- **Reopens if** never.
- **Where** [CERTIFICATE](../03-research/phase-020-fixed-marginals/CERTIFICATE.md), [checks/coupling](../03-research/phase-020-fixed-marginals/checks/coupling.py).

### 020-7 — Constructive risk comparison

- **Target** Give a certified full-record improvement under both calibrations.
- **Idea** Reopen 019-9 for the altered central pair using polynomial reciprocal errors. Bound five more integrated pairs and the infinite complement, then support the inverse trace over the ball.
- **Outcome** NUMERICAL. MK1–MK2 put the coefficient of this feasible law below 2104.63003.
- **Why it stops** This supplies an upper bound on the unknown optimal coefficient.
- **Reopens if** A sharper feasible design, sample-size bound or cell restriction is required.
- **Where** [CERTIFICATE](../03-research/phase-020-fixed-marginals/CERTIFICATE.md), [experiments/coupling](../03-research/phase-020-fixed-marginals/experiments/coupling.txt).

### 020-8 — Energy constraint alone

- **Target** How costly is preserving the entire energy and weight law?
- **Idea** Replace the coarse event in 019-8 by the complete projection and use an ellipsoidal trace inequality. Choose two transverse chords with the same conditional mean and certify the resource loads.
- **Outcome** NUMERICAL. MY1–MY5 enclose the optimal energy-only coefficient within 0.000005 near 1861.84830.
- **Why it stops** These chords need not preserve the time marginal.
- **Reopens if** Further calibration is imposed on this comparison.
- **Where** [CONVERSE](../03-research/phase-020-fixed-marginals/CONVERSE.md), [checks/conditional](../03-research/phase-020-fixed-marginals/checks/conditional.py).

### 020-9 — Angular residual

- **Target** Can full timing be added to the energy-only precision?
- **Idea** Reopen 020-8 with the angle effect prescribed. Bound the residual score variance on conditional angular strips using the two central rows and tail contributions.
- **Outcome** PROVED. MY3–MY5 separate the two coefficient optima strictly.
- **Why it stops** A single projected score retains a weak numerical gap.
- **Reopens if** A second projection uses the angular information directly.
- **Where** [CONVERSE](../03-research/phase-020-fixed-marginals/CONVERSE.md), [experiments/conditional](../03-research/phase-020-fixed-marginals/experiments/conditional.txt).

### 020-10 — Joint score bound

- **Target** Strengthen the bound of 020-9 with both marginal Fisher matrices.
- **Idea** Impose two distinct conditional score projections in one trace inequality. Lower bound the residual cost of reaching both conditional scores within the contrast ball.
- **Outcome** NUMERICAL. MY6 forces a coefficient above 1909.54567, exceeding the energy-only optimum by more than 47.69737.
- **Why it stops** No equality law at this bound is established.
- **Reopens if** A tighter matrix certificate or optimized finite hierarchy is available.
- **Where** [CONVERSE](../03-research/phase-020-fixed-marginals/CONVERSE.md), [checks/conditional](../03-research/phase-020-fixed-marginals/checks/conditional.py), [experiments/conditional](../03-research/phase-020-fixed-marginals/experiments/conditional.txt).

### 020-11 — Conditional support

- **Target** Can the optimum over infinitely many constrained outputs be attained?
- **Idea** Reopen 019-3 with complete marginal constraints at each weight. Sparsify a column conditionally and remove the apparent refinement by a finite-index localized perturbation.
- **Outcome** PROVED. ML1–ML3 recover an optimal graph with at most four positive energies at almost every column.
- **Why it stops** No finite bound on total energy support follows.
- **Reopens if** There is a digital, continuity or decoding-complexity constraint.
- **Where** [OPTIMIZATION](../03-research/phase-020-fixed-marginals/OPTIMIZATION.md).

### 020-12 — Two-sided approximation

- **Target** Recover physical reporting laws while closing the optimality gap.
- **Idea** Relax to increasing finite moment tests. In the opposite direction average with slack, replace the tail and exactly repair the prescribed operator measures.
- **Outcome** PROVED. ML4–ML6 give converging lower and feasible upper sequences.
- **Why it stops** Numerical evaluation of the full hierarchy has no proven fast rate.
- **Reopens if** A quantitative reduction or a sharper numerical enclosure is sought.
- **Where** [OPTIMIZATION](../03-research/phase-020-fixed-marginals/OPTIMIZATION.md), [RECOVERY](../03-research/phase-020-fixed-marginals/RECOVERY.md).

### 020-13 — Calibration before compression

- **Target** Does the two-row freedom persist for the whole aperture?
- **Idea** Track each neighbor matrix entry through the angular marginal. Use equality of positive matrix bounds then density of coherent restricted-band inputs.
- **Outcome** PROVED. MA1–MA2 force uniqueness under full ideal calibration.
- **Why it stops** A finite two-orbital promise lacks this density.
- **Reopens if** Only finite probe families or approximate calibration are available.
- **Where** [APERTURE](../03-research/phase-020-fixed-marginals/APERTURE.md).

### 020-14 — Increasing the probe space

- **Target** Can a finite gain survive arbitrarily large exact calibration spaces?
- **Idea** Reopen 020-13 along increasing dense subspaces. Use operator tightness, a rank-one lifted limit and uniform Fisher convergence after dilution.
- **Outcome** PROVED. MA3–MA4 force the gain to vanish in the limit.
- **Why it stops** There is no quantitative rate for any specified finite set of probes.
- **Reopens if** A finite resource or calibration tolerance is specified.
- **Where** [APERTURE](../03-research/phase-020-fixed-marginals/APERTURE.md).

### 020-15 — Scalar spatial calibration

- **Target** Do calibrated modular marginals impose the same loss?
- **Idea** Use the fixed Zak interpretation of 019-5 with a modular sum of quantiles. Construct two families with fixed off laws and unequal precision.
- **Outcome** PROVED. MX1–MX6 preserve optimal reconstruction and allow an invisible axis with the same marginals.
- **Why it stops** The marginal effects are scalar on the code and the lower temporal off cap is infeasible spatially.
- **Reopens if** State-dependent spatial marginal effects or different orbital constraints are required.
- **Where** [SPATIAL](../03-research/phase-020-fixed-marginals/SPATIAL.md), [checks/spatial_control](../03-research/phase-020-fixed-marginals/checks/spatial_control.py), [experiments/spatial_control](../03-research/phase-020-fixed-marginals/experiments/spatial_control.txt).

### 020-16 — Electronic event check

- **Target** Define a prospective rejection test independent of reconstruction.
- **Idea** Use a mixed input, randomized assignment and joint event frequencies per incident shot. Separate systematic and common sampling tolerances and keep a control with randomized central index.
- **Outcome** CONDITIONAL. MG5 predicts a separated event at five million trials per arm under the stated tolerances.
- **Why it stops** Grouped frequencies do not certify the entire detector or minimax precision.
- **Reopens if** Word calibrations or measured data with sufficient error budgets become available.
- **Where** [COUPLING](../03-research/phase-020-fixed-marginals/COUPLING.md).

### 021-1 — Priority of finite calibration

- **Target** Determine the closest established methods.
- **Idea** Search operator, spectral, detector and statistical equivalents using the phase design. Compare exact marginal constraints, testing costs and the code restriction separately.
- **Outcome** CITED. The main ingredients have precedents, and the checked sources do not settle priority for the combined comparison.
- **Why it stops** Search coverage and citation chains are incomplete.
- **Reopens if** An equivalent theorem, earlier version or additional citation chain becomes available.
- **Where** [bibliography/PRIORITY](../03-research/phase-021-finite-probes/bibliography/PRIORITY.md).

### 021-2 — Invisible angular changes

- **Target** Can a finite list determine the temporal coefficient exactly?
- **Idea** Impose the two logical rails and any finite set of calibrations as linear constraints. Change the densities on positive rows along a common null vector with higher angular harmonics.
- **Outcome** PROVED. The first marginal survives everywhere and the second survives on every prescribed probe, with a free perturbation.
- **Why it stops** A changed law need not improve risk.
- **Reopens if** The probe set itself is infinite or includes joint tests.
- **Where** [OBSTRUCTION](../03-research/phase-021-finite-probes/OBSTRUCTION.md).

### 021-3 — Risk derivative and maximizer motion

- **Target** Force every such constraint set to leave a strict gain.
- **Idea** Prove independence of the finite harmonic responses by their pole parameters. Control the moving worst state by curvature and price the modified rows using their support.
- **Outcome** PROVED. A positive dimension-dependent gain survives at both caps with all seven loads and the same off probability.
- **Why it stops** The uniform bound can be extremely small.
- **Reopens if** A quantitative lower estimate on the harmonic Gram eigenvalue or different raw parent is available.
- **Where** [OBSTRUCTION](../03-research/phase-021-finite-probes/OBSTRUCTION.md).

### 021-4 — Single statistic for information

- **Target** Transfer two separately observed marginals to a joint Fisher functional.
- **Idea** Use polarization and leakage to force approximate alignment with the ideal ray. Test the additional bounded angular function needed for the weight on that ray.
- **Outcome** PROVED. Equation (3) controls the entire projected row functional including singular laws and leakage from the complement.
- **Why it stops** An isolated row does not determine the total risk.
- **Reopens if** Improved stability or measured tolerances change the row bound.
- **Where** [TRANSFER](../03-research/phase-021-finite-probes/TRANSFER.md).

### 021-5 — Unobserved rows

- **Target** Exclude a specified gain without a mode cutoff assumption.
- **Idea** Pool untested rows and bound the lost trace using all directions of length at most the visibility. Optimize a supporting matrix and refine the retained block.
- **Outcome** PROVED. At most 10K plus one preparations with sufficiently small positive tolerances suffice for each positive gain using some finite K.
- **Why it stops** The proof gives no minimum count.
- **Reopens if** A sharper tail bound or lower bound on the required K becomes available.
- **Where** [TRANSFER](../03-research/phase-021-finite-probes/TRANSFER.md).

### 021-6 — One pair and signed rounding

- **Target** Test a one percent reduction against the full reference.
- **Idea** Reuse the one-pair support point and a rational test matrix. Correct the initial use of the lower cross endpoint and repeat with all four upper endpoints.
- **Outcome** NUMERICAL. Eleven settings at the FT4 tolerances force a coefficient above 2116.85311 and relative gain below 0.00770841.
- **Why it stops** The tolerances concern ideal aperture forms.
- **Reopens if** A better witness or changed tolerances are evaluated.
- **Where** [TRANSFER](../03-research/phase-021-finite-probes/TRANSFER.md), [PREPARATION](../03-research/phase-021-finite-probes/PREPARATION.md), [checks/probes](../03-research/phase-021-finite-probes/checks/probes.py), [experiments/probes](../03-research/phase-021-finite-probes/experiments/probes.txt).

### 021-7 — Untapered spectral kernel

- **Target** Prepare test vectors with finite temporal second moment.
- **Idea** Inspect endpoint values of the polynomial reproducing kernel. Test extension by zero for a jump.
- **Outcome** NO-GO. A nonzero endpoint trace gives infinite temporal second moment on the line.
- **Why it stops** This rules out that abrupt truncation only.
- **Reopens if** never
- **Where** [PREPARATION](../03-research/phase-021-finite-probes/PREPARATION.md).

### 021-8 — Endpoint repair and incident losses

- **Target** Realize the aperture tests in the declared band.
- **Idea** Correct both parity sums above the interpolation degree and bound the Taylor remainder. Normalize each coherent sum and row cancellation before computing probabilities.
- **Outcome** PROVED. Finite second moments and arbitrarily small restriction errors are attainable at each fixed index with explicit norm costs.
- **Why it stops** This gives no efficiency lower bound uniform in the row index.
- **Reopens if** A better band-constrained synthesis is derived.
- **Where** [PREPARATION](../03-research/phase-021-finite-probes/PREPARATION.md).

### 021-9 — Preparation conditioning

- **Target** Check the chosen degrees and the outer-row extrapolation.
- **Idea** Verify the moments independently with exact arithmetic. Increase the failed outer degrees and record the norm penalties.
- **Outcome** NUMERICAL. Degree 57 suffices centrally, while the successful outer choices have squared norms of 86, 153 and 224 integer digits.
- **Why it stops** Failure of the first Taylor estimates is not a lower bound on the true cost.
- **Reopens if** A sharper error estimator or smaller-norm synthesis is provided.
- **Where** [PREPARATION](../03-research/phase-021-finite-probes/PREPARATION.md), [checks/probes](../03-research/phase-021-finite-probes/checks/probes.py), [experiments/probes](../03-research/phase-021-finite-probes/experiments/probes.txt).

### 021-10 — Incident confidence

- **Target** Convert the aperture inequalities to a finite acceptance protocol.
- **Idea** Pool bounded statistics within each setting and test rare events separately. Reduce the raw leakage cutoff after the first choice fails the norm budget.
- **Outcome** CONDITIONAL. With FN3 independence and bias limits, 4.216 times ten to the 27 incidents give both stated errors below 0.001.
- **Why it stops** The bias and incident requirements are impractical.
- **Reopens if** A realistic response and error model or stronger concentration certificate is derived.
- **Where** [PREPARATION](../03-research/phase-021-finite-probes/PREPARATION.md), [experiments/probes](../03-research/phase-021-finite-probes/experiments/probes.txt).

### 021-11 — Adaptive lower bound

- **Target** Is there an unavoidable temporal penalty as the target vanishes?
- **Idea** Fix a single perturbation from the two logical rails. Lower-bound affinity for arbitrary probes adapted to classical history including failure.
- **Outcome** PROVED. At least inverse-square incident order is necessary for small gains at one percent errors.
- **Why it stops** The range need not include a one percent gain.
- **Reopens if** A matching upper rate, a calibrated alternative at one percent or a coherent input model is supplied.
- **Where** [SHOTS](../03-research/phase-021-finite-probes/SHOTS.md), [OBSTRUCTION](../03-research/phase-021-finite-probes/OBSTRUCTION.md).

### 021-12 — Single finite reporting register

- **Target** Can the diluted simulator also implement exact undiluted calibration?
- **Idea** Shrink positive-probability weight intervals on distinct positive rows. Compare limiting rays with the normalized convex hull of a fixed finite parent.
- **Outcome** NO-GO. Even the exact undiluted energy and weight marginal on the incident qubit requires infinitely many parent directions.
- **Why it stops** The diluted law used in the reconstruction comparison remains feasible.
- **Reopens if** An approximation tolerance or a different parent model is specified.
- **Where** [PARENT](../03-research/phase-021-finite-probes/PARENT.md).

### 021-13 — Finite register witness

- **Target** Test the seven-word obstruction without endpoint limits.
- **Idea** Bound the central row defect directly in the actual source basis. Add eight separated weight intervals on the same inputs.
- **Outcome** NO-GO. Passing the specified additional expectation tests excludes seven reporting words even at the relaxed tolerances.
- **Why it stops** Additional counts and absolute error control are needed.
- **Reopens if** A richer reporting architecture or changed binning is specified.
- **Where** [PARENT](../03-research/phase-021-finite-probes/PARENT.md).

### 021-14 — Spatial precision

- **Target** Do finite marginal tests have the same obstruction on a modular code?
- **Idea** Choose a nonisotropic twelve-cell reference with a feasible rotated improvement. Use positive contractions and the exact code totals to force each compressed cell ray.
- **Outcome** PROVED. Six exact preparations suffice for the full randomized reconstruction risk on this code.
- **Why it stops** The smallest count is unknown.
- **Reopens if** A smaller complete set, a necessity bound or a different spatial encoding is supplied.
- **Where** [SPATIAL](../03-research/phase-021-finite-probes/SPATIAL.md).

### 021-15 — Spatial sampling rate

- **Target** Bound the cost of excluding an improvement in the spatial example.
- **Idea** Bound information changes by the wrong-bin probability and test all twelve orbitals. Compare with a physical rotation and its adaptive affinity bound.
- **Outcome** PROVED. The ideal fresh-input cost has inverse-square order for vanishing gain under classical adaptation.
- **Why it stops** The leading constant and performance with quantum memory are unknown.
- **Reopens if** A tighter constant or a coherent strategy is tested.
- **Where** [SPATIAL](../03-research/phase-021-finite-probes/SPATIAL.md), [checks/spatial_probe](../03-research/phase-021-finite-probes/checks/spatial_probe.py), [experiments/spatial_probe](../03-research/phase-021-finite-probes/experiments/spatial_probe.txt).

### 021-16 — Spatial error budgets

- **Target** Quantify finite decisions at a one percent gain.
- **Idea** Compare a zero-error-count protocol with two bounded-bias protocols. Use exponential bounds on sums and a nearby rotation to audit necessity.
- **Outcome** CONDITIONAL. With FS4 assumptions 13.2 million ideal incidents give false acceptance below 0.00726, with larger sufficient counts at stated nonzero tolerances.
- **Why it stops** No validation of the required spatial access or error levels exists.
- **Reopens if** Calibrated device data or tighter budgets are available.
- **Where** [SPATIAL](../03-research/phase-021-finite-probes/SPATIAL.md), [experiments/spatial_probe](../03-research/phase-021-finite-probes/experiments/spatial_probe.txt).

### 021-17 — Subcell ambiguity

- **Target** Can finite spatial calibration identify the entire joint law?
- **Idea** Perturb the subcell distribution along a grid null vector preserving both marginals on a finite span. Compare the state dependence given the cell.
- **Outcome** PROVED. No finite pure-probe span determines the full law even when the reconstruction risks are fixed.
- **Why it stops** The obstruction uses unrestricted spatial POVMs.
- **Reopens if** A restricted family of physical extensions eliminates the perturbation.
- **Where** [SPATIAL](../03-research/phase-021-finite-probes/SPATIAL.md).

### 022-1 — Prior equivalences

- **Target** Test priority across representations and operational limits.
- **Idea** Compare positive kernels, multiparameter measurements, state preparation and calibrated noise. Trace antecedents of frame completion, blind tables and Gaussian displacement.
- **Outcome** CITED. KP0 and KK0 locate exact precedents for central ingredients including the unrestricted trace bound and the pure covariance construction.
- **Why it stops** The combined constrained comparisons lack independent priority review.
- **Reopens if** A missing equivalent, earlier version or citation chain appears.
- **Where** [bibliography/PRIORITY](../03-research/phase-022-positive-kernels/bibliography/PRIORITY.md), [KERNEL](../03-research/phase-022-positive-kernels/KERNEL.md).

### 022-2 — From states to event forms

- **Target** Does positivity predict physical feasibility?
- **Idea** Reopen 009-4 with the total preparation kernel. Complete the event forms and dilate by set intersection.
- **Outcome** PROVED. KK1–KK3 characterize POVMs on the span and their transformations, with extra constraints needed for a specified hardware parent.
- **Why it stops** The full representation alone does not price an apparatus or predict its quantum output.
- **Reopens if** A physically derived restriction changes the event cone.
- **Where** [KERNEL](../03-research/phase-022-positive-kernels/KERNEL.md).

### 022-3 — Canonical restriction

- **Target** Derive preparation and added joint noise under explicit domains.
- **Idea** Differentiate the total Weyl orbit and separate the orthogonal error components in the dilated event space. Track the signs of their imaginary parts and equality.
- **Outcome** PROVED. KC1–KC2 recover the preparation, joint-noise and output bounds without assuming covariance for the noise argument.
- **Why it stops** The global first-moment calibration matters.
- **Reopens if** A different calibration or a different physical action is imposed.
- **Where** [CANONICAL](../03-research/phase-022-positive-kernels/CANONICAL.md).

### 022-4 — Rigidity and stability

- **Target** Determine the measurement at sharp noise equality.
- **Idea** Use a faithful mixture with a graph core to force a common complex dependence. Intertwine the creation ladder and bound characteristic functions by truncated iteration.
- **Outcome** PROVED. KC3–KC4 identify the Gaussian law at equality and bound finite characteristic errors.
- **Why it stops** The stability estimate is weak and needs calibrated residuals.
- **Reopens if** Stronger tail hypotheses or additional regularity justify a stronger topology.
- **Where** [CANONICAL](../03-research/phase-022-positive-kernels/CANONICAL.md).

### 022-5 — Local calibration rival

- **Target** Can local precision stand in for globally unbiased pointers?
- **Idea** Track the displacement derivative of both pointer means. Compare with a finite Hermite estimator.
- **Outcome** PROVED. KC5 gives a local correction while the estimation product need not be a pointer noise product.
- **Why it stops** Second moments without derivatives do not impose the missing calibration.
- **Reopens if** A regularity condition or a different local estimator is specified.
- **Where** [CANONICAL](../03-research/phase-022-positive-kernels/CANONICAL.md).

### 022-6 — Finite equality obstruction

- **Target** Can exact saturation on a long finite list force the full Gaussian law?
- **Idea** Match radial moments on a polynomial subspace. Continue the ladder on additional rings to retain the calibrated operator means.
- **Outcome** PROVED. KC6 gives variation distance one even with exact saturation on an arbitrary prescribed initial Hermite block.
- **Why it stops** Characteristic stability is consistent with a singular distribution.
- **Reopens if** A density or resolution constraint excludes discrete rings.
- **Where** [CANONICAL](../03-research/phase-022-positive-kernels/CANONICAL.md).

### 022-7 — Radial discriminator

- **Target** Separate equal-noise laws at finite count.
- **Idea** Use a single radial event on the vacuum. Keep independent erasure and assigned systematic margins.
- **Outcome** CONDITIONAL. KC7 gives a 256-incident test under the specified assumptions.
- **Why it stops** No radial instrument was calibrated in hardware.
- **Reopens if** The radial response and error record become available.
- **Where** [CANONICAL](../03-research/phase-022-positive-kernels/CANONICAL.md).

### 022-8 — Coarse effect and hidden scores

- **Target** Decide feasibility of a prescribed local record.
- **Idea** Take the tangent Schur complement of each fixed coarse effect. Project imaginary scores onto the span of the centered real scores.
- **Outcome** PROVED. KT1 gives a necessary and sufficient matrix and rank test even at prescribed positive masses.
- **Why it stops** It is a first-order regular experiment.
- **Reopens if** A nonregular experiment, a global neighborhood or extra operator restrictions are specified.
- **Where** [TANGENT](../03-research/phase-022-positive-kernels/TANGENT.md).

### 022-9 — Two-parameter tradeoff

- **Target** How many refinement labels attain a weighted support value?
- **Idea** Compare binary score rank with the complex Gram bound. Force equality in the real matrix Cauchy inequality and construct centered labels.
- **Outcome** PROVED. KT2 gives separate one, two and three-label optima and equality.
- **Why it stops** The unrestricted support formula has established precedents.
- **Reopens if** A fixed physical reference, spectral sector or higher parameter count changes the constraints.
- **Where** [TANGENT](../03-research/phase-022-positive-kernels/TANGENT.md).

### 022-10 — Displacement at fixed energy

- **Target** Obtain the entire local matrix region for a single displaced mode.
- **Idea** Purify for the converse and spend the full signal variance. Use a pure state with the required covariance then scale the scores without adding labels.
- **Outcome** PROVED. KT3–KT4 give the trace and rank region and the sharp locally unbiased rms product.
- **Why it stops** It is an origin-specific optimum under mean energy with arbitrary readout.
- **Reopens if** A finite reference, hard cutoff, finite prior or conservation law changes the admissible operation.
- **Where** [TANGENT](../03-research/phase-022-positive-kernels/TANGENT.md).

### 022-11 — Two-level separation error

- **Target** Test the lowest nontrivial auxiliary Hermite index in a published covariance construction.
- **Idea** Compute the second lowering moment on the vacuum and second-level superposition. Check the corrected spacing of at least three.
- **Outcome** NO-GO. The two-level gap leaves a nonzero second lowering moment for a genuine superposition.
- **Why it stops** Only that index choice fails.
- **Reopens if** never
- **Where** [TANGENT](../03-research/phase-022-positive-kernels/TANGENT.md), [bibliography/PRIORITY](../03-research/phase-022-positive-kernels/bibliography/PRIORITY.md).

### 022-12 — Single Gaussian alternative

- **Target** Can one fixed Gaussian input reach the excited-state displacement determinant?
- **Idea** Unsqueeze to an isotropic thermal probe. Combine two latent score identities and test equality at finite label count.
- **Outcome** PROVED. KT5 gives the sharp thermal determinant and rules out finite-label equality for strictly mixed one-mode Gaussians.
- **Why it stops** A tagged family of differently squeezed preparations is a different experiment.
- **Reopens if** A correlated ancilla or labeled preparation is included.
- **Where** [TANGENT](../03-research/phase-022-positive-kernels/TANGENT.md).

### 022-13 — Three-port test

- **Target** Turn the local result into a finite electronic prediction.
- **Idea** Choose an explicit Hermite analyzer and bound the finite difference remainder in both models. Test the smaller singular value with complete miss accounting.
- **Outcome** CONDITIONAL. KD1–KD4 give a 960000-incident decision with each error below 0.0074 under the specified calibration.
- **Why it stops** The coherent mode analyzer and bias budget require independent tests.
- **Reopens if** A mode transfer matrix and calibrated input errors are supplied.
- **Where** [DISPLACEMENT](../03-research/phase-022-positive-kernels/DISPLACEMENT.md), [checks/displacement](../03-research/phase-022-positive-kernels/checks/displacement.py), [experiments/displacement](../03-research/phase-022-positive-kernels/experiments/displacement.txt).

### 022-14 — Finite information and mean return

- **Target** Characterize matrix floors and simultaneous return constraints with coarse qubit effects.
- **Idea** Use zero diagonal factorizations for constant radii. Apply frame completion to the remaining information eigenvalues.
- **Outcome** PROVED. KF1–KF2 reduce the task to the three tail sums and a fidelity test.
- **Why it stops** The test alone does not enforce a second marginal or a raw parent.
- **Reopens if** A different return functional or independent hardware constraint is specified.
- **Where** [REFINEMENT](../03-research/phase-022-positive-kernels/REFINEMENT.md).

### 022-15 — Minimal occupied pairs

- **Target** Determine whether the null changes the minimum alphabet when both coordinate marginals are blind.
- **Idea** Use cycle dimension of the bipartite support to bound score rank. Construct opposite rows with a transverse trine or spatial tetrahedron.
- **Outcome** PROVED. KL1–KL2 give sharp counts six temporal and eight spatial while preserving the corresponding global asymptotic optimum.
- **Why it stops** Only conditional blindness with the declared null is covered.
- **Reopens if** A nonblind marginal or another loss model is imposed.
- **Where** [CELLS](../03-research/phase-022-positive-kernels/CELLS.md), [READOUT](../03-research/phase-022-positive-kernels/READOUT.md).

### 022-16 — Undetectable change in one direction

- **Target** Keep all one-coordinate kernels fixed, even by raw word.
- **Idea** Attenuate the y term only and pair the increments across each row and column. Use inverse information on the axis and supporting gradients.
- **Outcome** PROVED. KL3 and KD5 give inverse-square risk degradation up to complete loss of identifiability with the same marginal kernels.
- **Why it stops** A full coincidence table detects the change.
- **Reopens if** Joint calibration or a physical limit on the paired increments is supplied.
- **Where** [CELLS](../03-research/phase-022-positive-kernels/CELLS.md), [READOUT](../03-research/phase-022-positive-kernels/READOUT.md).

### 022-17 — Aligned spatial split

- **Target** Does the direct planar orientation allow a shared split?
- **Idea** Intersect positivity intervals over all cells in the unrotated spatial T rule. Compare the largest lower and smallest upper endpoints.
- **Outcome** NO-GO. The required lower endpoint exceeds 0.5496 while an upper endpoint is below 0.4718 for that choice.
- **Why it stops** The obstruction is orientation dependent.
- **Reopens if** never
- **Where** [READOUT](../03-research/phase-022-positive-kernels/READOUT.md).

### 022-18 — BR2 orientation and price

- **Target** Exhibit feasible rules at full exposure.
- **Idea** Screen rational rotations and certify the selected angle with an interval calculation. Correct an exact zero and a stale branch check before accepting the receipt.
- **Outcome** NUMERICAL. KD6 and KL4 verify the two reconstruction coefficients and the respective off costs below 0.370 and 0.42.
- **Why it stops** Spatial price minimization over rotations was not required.
- **Reopens if** A smaller budget or changed raw receiver is specified.
- **Where** [READOUT](../03-research/phase-022-positive-kernels/READOUT.md), [checks/cells](../03-research/phase-022-positive-kernels/checks/cells.py), [experiments/cells](../03-research/phase-022-positive-kernels/experiments/cells.txt).

### 022-19 — Digital coincidence contrast

- **Target** Can quantized reporting preserve inter-arm calibration?
- **Idea** Floor the baseline once and round signed increments in common units. Retain every remainder as failure and compute the hidden y score.
- **Outcome** CONDITIONAL. KD7–KD8 give exact inter-arm marginal conservation and a sign test at 100000 incident trials per arm with error below one in 700 under the bias model.
- **Why it stops** Rounding need not conserve exact nominal blindness or the analytic optimum.
- **Reopens if** An actual prototype or a stricter digital fidelity requirement is available.
- **Where** [READOUT](../03-research/phase-022-positive-kernels/READOUT.md), [experiments/cells](../03-research/phase-022-positive-kernels/experiments/cells.txt).

### 022-20 — Instrument extension

- **Target** Determine what outcome positivity implies for quantum survival.
- **Idea** Add an output matrix index to the kernel. Optimize worst antipodal return with trace norms and the polar decomposition.
- **Outcome** PROVED. KI1–KI3 give a sharp return test with a measurable choice of rotations and a raw-versus-logical distinction.
- **Why it stops** A destructive device may have no coherent return at all.
- **Reopens if** A physical output channel or additional resource constraint is specified.
- **Where** [INSTRUMENT](../03-research/phase-022-positive-kernels/INSTRUMENT.md).

### 022-21 — Partial return calibration

- **Target** Can central information and average survival replace the full kernel?
- **Idea** Find the interval of best single-axis returns at fixed central information. Compare spatial laws at matched statistics for all axes together.
- **Outcome** PROVED. KI3a–KI4 give the sharp interval and a separation of worst-axis optima.
- **Why it stops** Central calibration does not fix the best simultaneous return.
- **Reopens if** Additional array entries or return measurements are specified.
- **Where** [INSTRUMENT](../03-research/phase-022-positive-kernels/INSTRUMENT.md).

### 022-22 — Return ambiguity

- **Target** Can identical classical data and central output tomography determine actual disturbance?
- **Idea** Use two coherent returns after the same word readout. Compare their conditional outputs on distinct preparations at fixed mean fidelity.
- **Outcome** NO-GO. KI5 supplies inequivalent disturbances with the stated complete classical calibration and matched center data.
- **Why it stops** One can discriminate them by testing the actual output system.
- **Reopens if** never
- **Where** [INSTRUMENT](../03-research/phase-022-positive-kernels/INSTRUMENT.md).

### 022-23 — Instrument discriminator

- **Target** Give an operational separation of the two hypothetical returns.
- **Idea** Test a joint charge-word and output-sign event. Allow bias and retain every incident in the decision.
- **Outcome** CONDITIONAL. KI6 gives a 100-incident decision under its coherent-return assumptions.
- **Why it stops** The return is not part of the demonstrated capture model.
- **Reopens if** An actual coherent output map or transfer model is available.
- **Where** [INSTRUMENT](../03-research/phase-022-positive-kernels/INSTRUMENT.md).

### 023-1 — Sector comparison

- **Target** Bound both signed derivatives with conserved total excitation.
- **Idea** Resolve the total number before pooling. Project both raw ladder vectors onto the observed amplitudes.
- **Outcome** PROVED. QT1 includes sector derivatives, zero mass and pooling losses for mixed inputs.
- **Why it stops** Requires an external drive relative to preparation.
- **Reopens if** Readout breaks charge conservation or the reference is correlated with the signal.
- **Where** [TAGGED](../03-research/phase-023-reference-limits/TAGGED.md).

### 023-2 — Radial information

- **Target** Can number counting alone on a number signal retain signed information?
- **Idea** Inspect the likelihood at opposite signs. Compare its ordinary derivative to a radial continuation.
- **Outcome** NO-GO. QT2 gives zero first derivatives with a diagonal reference despite radial sensitivity.
- **Why it stops** The signed origin and a nonzero radial operating point differ.
- **Reopens if** A coherent reference or a different input is supplied.
- **Where** [TAGGED](../03-research/phase-023-reference-limits/TAGGED.md), [bibliography/PRIORITY](../03-research/phase-023-reference-limits/bibliography/PRIORITY.md).

### 023-3 — Two arm lengths

- **Target** Find all local Fisher matrices for a number probe and finite standard.
- **Idea** Use adjacent coherence entries inside each sector. Apply the KT1 completion before summing observed derivatives.
- **Outcome** PROVED. QT2 gives an exact finite test and a tagged trine attaining isotropic precision.
- **Why it stops** The tangent test alone leaves finite shifts open.
- **Reopens if** A finite prior is specified.
- **Where** [TAGGED](../03-research/phase-023-reference-limits/TAGGED.md).

### 023-4 — Optimal ladder

- **Target** Optimize the standard under a hard support ceiling.
- **Idea** Separate the two parity blocks of the squared path matrix. Check every omitted row at a zero reference population.
- **Outcome** PROVED. QT3 gives the spectral supremum, attained at positive even ceilings and missed at odd ceilings.
- **Why it stops** The ideal eigenvector is blind for odd ceilings.
- **Reopens if** The reference cost is changed to mean energy alone.
- **Where** [TAGGED](../03-research/phase-023-reference-limits/TAGGED.md).

### 023-5 — Hiding the sector

- **Target** Can three reported labels attain the tagged optimum?
- **Idea** Use uniqueness of centered barycentric coordinates. Compare both endpoint equations for the top singular vector.
- **Outcome** NO-GO. QR1 excludes the support optimum with exactly three labels for every positive finite ceiling.
- **Why it stops** It does not exclude approximating sequences.
- **Reopens if** A fourth output or another signal is supplied.
- **Where** [THREE](../03-research/phase-023-reference-limits/THREE.md).

### 023-6 — Rare labels

- **Target** Recover the tagged precision with a small alphabet.
- **Idea** Use two low probability rows of a rotated analyzer. Add a zero score instead for exact recovery.
- **Outcome** PROVED. QR2 gives convergence with three labels and exact fixed-reference precision with four.
- **Why it stops** Rare labels require unbounded statistical resolution in the limit.
- **Reopens if** A lower bound on label probabilities is imposed.
- **Where** [THREE](../03-research/phase-023-reference-limits/THREE.md).

### 023-7 — Equal probabilities

- **Target** Price globally balanced outputs.
- **Idea** Whiten the three scores. Maximize the adjacent overlap on a path.
- **Outcome** PROVED. QR3 gives the squared cosine factor with a sine reference.
- **Why it stops** Unequal masses can do better.
- **Reopens if** The label floor is below one third.
- **Where** [THREE](../03-research/phase-023-reference-limits/THREE.md).

### 023-8 — Cost of the floor

- **Target** How quickly can precision recover as a reported probability floor is lowered?
- **Idea** Relate pooling loss to score lengths and parity leakage. Match with rare-label constructions and approximate the finite problem by isometries.
- **Outcome** PROVED. QR4–QR5 yield linear loss at even ceilings and square root loss at odd ceilings, with converging bounds for any fixed positive floor.
- **Why it stops** Constants need not remain uniform with ladder size.
- **Reopens if** A joint large-ladder and small-floor asymptotic is required.
- **Where** [THREE](../03-research/phase-023-reference-limits/THREE.md).

### 023-9 — Fixed incident count

- **Target** Does one near-optimal three-label sequence guarantee useful finite signs?
- **Idea** Reverse parity on the output rows. Compare affinities before and after erasure.
- **Outcome** NO-GO. QR6 exhibits finite gains over balance yet loss of all finite-count sign contrast along the limiting designs.
- **Why it stops** The complement convention matters.
- **Reopens if** Another analyzer is proposed at a fixed finite shift.
- **Where** [THREE](../03-research/phase-023-reference-limits/THREE.md).

### 023-10 — Forced signal populations

- **Target** Determine the equality conditions when the input may vary.
- **Idea** Cancel the reference in the equality recurrence. Normalize the signal series.
- **Outcome** PROVED. QS1 forces the even squeezed-vacuum population law regardless of signal phases.
- **Why it stops** Population information does not construct a joint readout.
- **Reopens if** Correlated initial preparations alter the convolution.
- **Where** [SIGNAL](../03-research/phase-023-reference-limits/SIGNAL.md).

### 023-11 — Phase allocation

- **Target** Test a universal finite-reference penalty at fixed signal mean.
- **Idea** Assign successive signal phase differences by a tail subdivision. Read each tangent in its own total sector.
- **Outcome** PROVED. QS2 achieves every free matrix with a coherent two-level standard and countable reporting.
- **Why it stops** Requires drive-aligned preparation and no hard signal cutoff.
- **Reopens if** A cost on preparation coherence or sector access is specified.
- **Where** [SIGNAL](../03-research/phase-023-reference-limits/SIGNAL.md).

### 023-12 — No readout token

- **Target** Find the closure for finite labels with a variable probe.
- **Idea** Introduce tiny odd amplitudes aligned with the two axes. Pool number outcomes by axis and restore the mean bound.
- **Outcome** PROVED. QS3 recovers the free trace and rank region in closure even at D zero.
- **Why it stops** The limiting probe itself has zero first derivative.
- **Reopens if** An outcome probability floor or a finite prior is given.
- **Where** [SIGNAL](../03-research/phase-023-reference-limits/SIGNAL.md).

### 023-13 — Population stability

- **Target** Can a hard cutoff or second moment below five approach free trace?
- **Idea** Convert the trace deficit into a bound on a generating function. Test tails by finite differences and the second moment by Taylor bounds.
- **Outcome** PROVED. QB1–QB2 give explicit uniform gaps and the sharp second moment threshold five.
- **Why it stops** A finite mean alone allows long tails.
- **Reopens if** A different moment or combined preparation cost is imposed.
- **Where** [ROBUST](../03-research/phase-023-reference-limits/ROBUST.md).

### 023-14 — Reporting stability

- **Target** Can bounded scores achieve the ideal product?
- **Idea** Test the raising mass on a high sector tail. Combine a tilted sector sum with centering of three scores.
- **Outcome** PROVED. QB3–QB4 exclude finite-alphabet equality and force two rare labels near the three-label optimum.
- **Why it stops** A label count alone leaves a singular limit.
- **Reopens if** A fixed finite risk is required.
- **Where** [ROBUST](../03-research/phase-023-reference-limits/ROBUST.md).

### 023-15 — Finite signed decisions

- **Target** Is the optimal local matrix with signal and mean charges sufficient for finite signs?
- **Idea** Use parity to bound every invariant record of one standard. Lower bound a sector contrast of an equally priced second standard with the same optimal information.
- **Outcome** NO-GO. QS4–QS5 separate the two sign decisions at four nanometres despite exact local agreement.
- **Why it stops** These are bounds for one pair of standards and a specific signal.
- **Reopens if** A candidate invariant retains more of the charge distribution or predicts a finite decision frontier.
- **Where** [SIGNAL](../03-research/phase-023-reference-limits/SIGNAL.md).

### 023-16 — Three-port response

- **Target** Can a small standard give a nonsingular finite test?
- **Idea** Resolve all three amplitudes including the edge sectors. Difference the signed responses to cancel the second harmonic.
- **Outcome** PROVED. QE1 gives an exact finite response and dephased control.
- **Why it stops** The sector unitary remains a hardware assumption.
- **Reopens if** A calibrated detector map replaces the ideal sorter.
- **Where** [ELECTRON](../03-research/phase-023-reference-limits/ELECTRON.md).

### 023-17 — Spectral and response audit

- **Target** Check the claimed finite margins without solving a trigonometric root numerically.
- **Idea** Bisect both parity chains with rational leading minors. Enclose the finite slope and check the raw amplitude derivatives.
- **Outcome** NUMERICAL. QE2–QE3 enclose the slope near 0.954665 and give first ceilings 8 and 29 at 90 and 99 percent.
- **Why it stops** The two-level signal diagnostics use floating point.
- **Reopens if** The step, cost, probe number or detector family changes.
- **Where** [ELECTRON](../03-research/phase-023-reference-limits/ELECTRON.md), [checks/ladder](../03-research/phase-023-reference-limits/checks/ladder.py), [experiments/ladder](../03-research/phase-023-reference-limits/experiments/ladder.txt).

### 023-18 — Finite electron counts

- **Target** Can a blind contrast separate the balanced design from the fixed Gaussian family?
- **Idea** Bound eight incident means and their drift. Perturb the smaller singular value using the matrix error.
- **Outcome** CONDITIONAL. QE4 suffices with seven million incidents and systematic error at most one thousandth per coordinate.
- **Why it stops** No data or bias calibration are available.
- **Reopens if** An independent calibration or observed counts are supplied.
- **Where** [ELECTRON](../03-research/phase-023-reference-limits/ELECTRON.md).

### 023-19 — Reference priority

- **Target** Does the comparison duplicate an established sensing result?
- **Idea** Inspect number symmetry, Fock probes and singular statistics. Compare signed and radial measurements as well as finite costs.
- **Outcome** CITED. QP0 identifies prior ingredients and leaves priority of the combined optimization unresolved.
- **Why it stops** The targeted review does not exhaust adjacent work.
- **Reopens if** An independent or extended citation and equivalence check is available.
- **Where** [bibliography/PRIORITY](../03-research/phase-023-reference-limits/bibliography/PRIORITY.md).

### 023-20 — Single-axis audit

- **Target** How does the best known-axis sign advantage vary with the full reference profile in 023-15?
- **Idea** Allow a binary readout tuned to one known pair instead of requiring local estimation. Diagonalize the rank-two sector differences and sum their positive parts.
- **Outcome** PROVED. QS7 factors the exact gain into a signal affinity and the geometric mean of the two reference parity masses.
- **Why it stops** This separate optimization leaves a single common two-axis analyzer open.
- **Reopens if** The decoder learns the axis only after measurement or the reference has additional occupied levels.
- **Where** [SIGNAL](../03-research/phase-023-reference-limits/SIGNAL.md), [bibliography/PRIORITY](../03-research/phase-023-reference-limits/bibliography/PRIORITY.md).

### 024-1 — Posterior decision reduction

- **Target** Price a single invariant readout before the axis is known.
- **Idea** Encode a report by its two decisions. Take sector duals for a fixed common menu.
- **Outcome** PROVED. DA1 gives the exact optimum and four-report ceiling.
- **Why it stops** The game is known and gives no hardware by itself.
- **Reopens if** Another utility or a retained quantum record is allowed.
- **Where** [DECISION](../03-research/phase-024-delayed-axis/DECISION.md).

### 024-2 — Kernel optimization

- **Target** Identify the input required for reference optimization.
- **Idea** Price the reference by a common population variable. Complete positive sector kernels with a uniform omitted-sector bound.
- **Outcome** PROVED. DA2 gives convergent programs with physical effects and a mean-energy bound.
- **Why it stops** Unrestricted operations inside sectors are assumed.
- **Reopens if** A coherent control cost or correlated standard is imposed.
- **Where** [DECISION](../03-research/phase-024-delayed-axis/DECISION.md).

### 024-3 — Off-diagonal blocks

- **Target** Solve the gain for parity-reversing payoffs.
- **Idea** Keep the odd blocks of the effects fixed. Optimize their cross terms by a polar contraction.
- **Outcome** PROVED. DB1 gives a matrix covariance and a constructive optimum.
- **Why it stops** Requires a sector grading.
- **Reopens if** The physical differences lack the common grading.
- **Where** [PARITY](../03-research/phase-024-delayed-axis/PARITY.md).

### 024-4 — Three-level law

- **Target** Determine the information lost to reporting limits.
- **Idea** Reduce scalar odd blocks to column covariances. Compare two diagonals, a triangle and the full square.
- **Outcome** PROVED. DB2–DB3 give a closed support, global triangle certificate and optimal mean-one populations.
- **Why it stops** Small ladders have only one odd coordinate.
- **Reopens if** A larger odd block appears.
- **Where** [PARITY](../03-research/phase-024-delayed-axis/PARITY.md).

### 024-5 — Intermediate plateau

- **Target** Can exactly three reports be sufficient and necessary with parity?
- **Idea** Normalize the optimal dual. Resolve the last effect into the two opposite graphs.
- **Outcome** NO-GO. DF2 proves equality of all three values or two strict increments.
- **Why it stops** The involution is essential to the proof.
- **Reopens if** An asymmetric output channel changes the grading.
- **Where** [FOCK](../03-research/phase-024-delayed-axis/FOCK.md).

### 024-6 — Mixed coherence graph

- **Target** Predict strict increments and early-information loss.
- **Idea** Group incident terms by total excitation. Test the anticommutator on the factorial tail.
- **Outcome** PROVED. DF1–DF3 give a residue criterion and strict early advantage for every informative finite number standard on a number probe.
- **Why it stops** A tail gap can be experimentally tiny.
- **Reopens if** An unbounded reference or a different input family is used.
- **Where** [FOCK](../03-research/phase-024-delayed-axis/FOCK.md).

### 024-7 — Weighted number probe

- **Target** Survive optimization of the reference profile.
- **Idea** Use real frames on four occupied residues. Exclude unsplit reference supports by bounding their best gain.
- **Outcome** PROVED. DF4–DF5 give the weighted formulas and strict optimized increments at the declared step for the specified constraints.
- **Why it stops** Non-number inputs need not have the symmetry.
- **Reopens if** The preparation family is enlarged.
- **Where** [FOCK](../03-research/phase-024-delayed-axis/FOCK.md).

### 024-8 — Missing prior factor

- **Target** Test the raw displacement program against early disclosure.
- **Idea** Compare the upper known-axis optimum and the four-label result. Audit the half difference and prior factors.
- **Outcome** RETRACTED. The original balanced four-label value above the early bound missed the axis weight and was corrected on 12 December 2026.
- **Why it stops** The original calculation double counted delayed gains.
- **Reopens if** never
- **Where** [PRIMARY](../03-research/phase-024-delayed-axis/PRIMARY.md).

### 024-9 — Finite shifts

- **Target** Certify the two prepared probes without an uncontrolled cutoff.
- **Idea** Bound the state tail and displacement remainder. Enclose the triangle by a tangent and a witness.
- **Outcome** NUMERICAL. DN1 gives strict reporting losses for both probes including weak references.
- **Why it stops** The early and delayed tests allow different optimal analyzers.
- **Reopens if** Another step or a new probe is specified.
- **Where** [PRIMARY](../03-research/phase-024-delayed-axis/PRIMARY.md), [checks/pure](../03-research/phase-024-delayed-axis/checks/pure.py), [experiments/pure](../03-research/phase-024-delayed-axis/experiments/pure.txt).

### 024-10 — Matched separate tests

- **Target** Are both early optima and binary performance sufficient?
- **Idea** Keep the reference spectrum and populations fixed. Match two distinct coherence allocations by a concave equation.
- **Outcome** NO-GO. DM1–DM3 exhibit different four-label values with the same separate and common binary values.
- **Why it stops** The full outcome laws are not matched.
- **Reopens if** An invariant also retains the distribution of adjacent coherences.
- **Where** [MATCHED](../03-research/phase-024-delayed-axis/MATCHED.md), [checks/matched](../03-research/phase-024-delayed-axis/checks/matched.py), [experiments/matched](../03-research/phase-024-delayed-axis/experiments/matched.txt).

### 024-11 — Reference count test

- **Target** Make the separation visible with finite incidents.
- **Idea** Use a common phase-aligned four-effect measurement. Bound the error of a difference of two incident means.
- **Outcome** CONDITIONAL. DM4 gives a proposed test with 200000 trials per setting and bounded bias.
- **Why it stops** The calibration is hypothetical.
- **Reopens if** Preparation, counts and detector errors are available.
- **Where** [MATCHED](../03-research/phase-024-delayed-axis/MATCHED.md).

### 024-12 — Temporal transfer

- **Target** Price the physical word restriction for two coherence signs.
- **Idea** Resolve the two occupation-word contrasts. Optimize their common basis via the projection ellipse.
- **Outcome** PROVED. DT1–DT2 reduce the fixed-plane problem to a finite maximization.
- **Why it stops** Only the imaginary pair has both blind densities.
- **Reopens if** Additional word effects or orbital rails are available.
- **Where** [TEMPORAL](../03-research/phase-024-delayed-axis/TEMPORAL.md).

### 024-13 — Reoptimization

- **Target** Does the timing cost survive changing the capture plane?
- **Idea** Use the common determinant to exclude simultaneous binary optimality. Bound planes with tiny determinant by a known temporal witness.
- **Outcome** PROVED. DT3 and DT6 give a uniform gap and a converging ideal characterization.
- **Why it stops** Finite-price lower recovery at every hard budget is unresolved.
- **Reopens if** A cost-continuity test or tighter finite witness is available.
- **Where** [TEMPORAL](../03-research/phase-024-delayed-axis/TEMPORAL.md).

### 024-14 — Physical labels

- **Target** Check whether the priced temporal alphabet changes the result.
- **Idea** Enumerate admissible sign assignments. Test the best assignments by a qubit dual after capture.
- **Outcome** NUMERICAL. DT4–DT5 distinguish the two axis priors and the unrestricted stored-mode rival.
- **Why it stops** Plane C is fixed.
- **Reopens if** Another calibrated frame or larger memory is supplied.
- **Where** [TEMPORAL](../03-research/phase-024-delayed-axis/TEMPORAL.md), [checks/temporal](../03-research/phase-024-delayed-axis/checks/temporal.py), [experiments/temporal](../03-research/phase-024-delayed-axis/experiments/temporal.txt).

### 024-15 — Temporal incident test

- **Target** Separate three from four reports in one physical plane.
- **Idea** Reflect the selected basis and price its commands. Bound the weighted empirical sign score.
- **Outcome** CONDITIONAL. DT7 gives a count and drift test at the tilted prior.
- **Why it stops** No transfer or bias data exist here.
- **Reopens if** Calibration data become available.
- **Where** [TEMPORAL](../03-research/phase-024-delayed-axis/TEMPORAL.md).

### 024-16 — Center and constituents

- **Target** Can the preparation bound reside only in constituents?
- **Idea** Move to center and relative coordinates. Apply Gram positivity with arbitrary internal multiplicity.
- **Outcome** NO-GO. DC1–DC3 preserve the external preparation bound even given one common record.
- **Why it stops** The model is nonrelativistic with canonical translations.
- **Reopens if** A different operational position or relativistic translation model is specified.
- **Where** [COMPOSITE-MOTION](../02-foundations/COMPOSITE-MOTION.md).

### 024-17 — Internal record

- **Target** Can reading internal information improve sign recovery?
- **Idea** Make a finite orthogonal address set by disjoint translates and three phases. Compare using and ignoring the correlated preparation tag.
- **Outcome** PROVED. DI1–DI2 give incident success of 70 and 90 percent in the separate idealized control.
- **Why it stops** A classical record also suffices and the excitation price is different.
- **Reopens if** The same budget is imposed with a coherent memory rival.
- **Where** [INTERNAL](../03-research/phase-024-delayed-axis/INTERNAL.md).

### 024-18 — Priority and error comparison

- **Target** Which parts of the decision law have predecessors?
- **Idea** Compare delayed discrimination and compatibility. Reconstruct the zero-mean dichotomic bound with a Gram dilation.
- **Outcome** CITED. DP0 identifies a prior game, overlap criterion, real covariance dual and error inequality.
- **Why it stops** No exhaustive priority determination follows.
- **Reopens if** An independent search or equivalent construction is located.
- **Where** [bibliography/PRIORITY](../03-research/phase-024-delayed-axis/bibliography/PRIORITY.md).

### 025-1 — Preparation tags versus a coherent extension

- **Target** Does the classical tag of 024-17 exhaust all uses of fixed marginal side information?
- **Idea** Include all ensembles and channels on a minimal purification. Insert a conditional spectator-first stage between a common flag and arbitrary joint readout.
- **Outcome** PROVED. WA1 gives two nonnegative losses, a simultaneous attainment test and at most rank squared optimizing flags.
- **Why it stops** The charge representation on memory is trivial.
- **Reopens if** The channel touches the spectator or charges its controls.
- **Where** [MEMORY](../03-research/phase-025-coherent-record/MEMORY.md), [DESIGN](../03-research/phase-025-coherent-record/DESIGN.md).

### 025-2 — One unitary pair

- **Target** Can retained coherence always improve decisions even for a single binary unitary question?
- **Idea** Match the complex overlap on all decomposition members. Split the density matrix along support directions preserving two expectations.
- **Outcome** PROVED. WA2 attains the unrestricted purification value classically.
- **Why it stops** This equality uses an unrestricted output measurement.
- **Reopens if** There is another question or a restriction on the readout.
- **Where** [MEMORY](../03-research/phase-025-coherent-record/MEMORY.md), [bibliography/PRIORITY](../03-research/phase-025-coherent-record/bibliography/PRIORITY.md).

### 025-3 — Four rotation residues

- **Target** What is the global delayed sign optimum over all extensions?
- **Idea** Charge the reference and include the initial phases in the four quarter-turn residues. Apply DF4 to the resulting compressed amplitude vectors.
- **Outcome** PROVED. WC1 and WC6 give the optimal quantum gains, strict ordering from two through four answers and a further gain with early disclosure.
- **Why it stops** An arbitrary invariant POVM within each sector is allowed.
- **Reopens if** An explicit control constraint limits sector operations.
- **Where** [CHARGED](../03-research/phase-025-coherent-record/CHARGED.md).

### 025-4 — Classical pilot

- **Target** Is the number log the strongest classical competitor?
- **Idea** Scan populations and phase moduli, then take a sampled upper hull. Compare with the number preparation and a balanced imaginary pair.
- **Outcome** NUMERICAL. The pilot favored the two imaginary-phase flags at both steps and the number log underperformed them.
- **Why it stops** A sampled envelope can miss nonorthogonal ensembles.
- **Reopens if** A new support requires finding potential contacts before proving them.
- **Where** [DESIGN](../03-research/phase-025-coherent-record/DESIGN.md), [CHARGED](../03-research/phase-025-coherent-record/CHARGED.md), [TEST](../03-research/phase-025-coherent-record/TEST.md).

### 025-5 — Common classical support

- **Target** Can infinitely many possible flags beat the imaginary pair in the prescribed tests?
- **Idea** Use the scalar two-level dual for each flag and then the true upper concave envelope. Support the two low sectors together and the tail individually.
- **Outcome** PROVED. WC2–WC3 prove the balanced pair uniquely optimal up to refinement for steps through 0.8 and price every ensemble at arbitrary step by a roof.
- **Why it stops** The simple affine support is range limited.
- **Reopens if** A step outside the interval or a larger standard is tested.
- **Where** [CHARGED](../03-research/phase-025-coherent-record/CHARGED.md).

### 025-6 — Which measurement goes first

- **Target** Can reading number before choosing a spin measurement recover the joint optimum?
- **Idea** Allow a different ensemble in each block. Solve both low-sector envelopes separately and compare with a remote sector for any fixed step.
- **Outcome** PROVED. WC4 gives the exact ordered optimum through 0.8 and a strict four-report joint gain above it at every positive finite step.
- **Why it stops** This order excludes a reversed or interactive local readout.
- **Reopens if** The other order or separable measurements are specified.
- **Where** [CHARGED](../03-research/phase-025-coherent-record/CHARGED.md), [MEMORY](../03-research/phase-025-coherent-record/MEMORY.md).

### 025-7 — Small displacement diagnostic

- **Target** Does the comparison show up at leading order in displacement?
- **Idea** Determine the exact gap in each of the first three sectors. Bound the remaining terms by a factorial series.
- **Outcome** PROVED. WC5 gives a positive cubic leading success gap, with no linear or quadratic term.
- **Why it stops** The standard and marginal are fixed.
- **Reopens if** Their charge profiles change with displacement.
- **Where** [CHARGED](../03-research/phase-025-coherent-record/CHARGED.md).

### 025-8 — Visibility and spin

- **Target** What happens if the apparent spin advantage hides a phase reference?
- **Idea** Check the reference off-diagonal and the effect of an exactly conserved spin splitting. Compare number dephasing and the best imaginary spin basis.
- **Outcome** PROVED. WC6 and WE2 give linear attenuation and no coherent improvement with noninteger splitting under exact energy invariance.
- **Why it stops** Finite-time leakage, timing resources and preparation cost remain open.
- **Reopens if** An explicit clock or preparation constraint is priced.
- **Where** [CHARGED](../03-research/phase-025-coherent-record/CHARGED.md), [TEST](../03-research/phase-025-coherent-record/TEST.md).

### 025-9 — Two charged scales

- **Target** Is the difference visible without a remote-sector implementation?
- **Idea** Bracket spectral gains using alternating sums and rational square roots. Check the complement from column normalization.
- **Outcome** NUMERICAL. WE1 gives joint minus optimal classical gains above 0.00000447 and 0.01723297 per incident respectively.
- **Why it stops** The small step would be difficult to resolve.
- **Reopens if** Different steps, priors, or a different retained band are specified.
- **Where** [TEST](../03-research/phase-025-coherent-record/TEST.md), [checks/charged](../03-research/phase-025-coherent-record/checks/charged.py), [experiments/charged](../03-research/phase-025-coherent-record/experiments/charged.txt).

### 025-10 — Failure of a five-sector threshold

- **Target** Can five active sectors clear the ordered local ceiling by 0.012 at the large step?
- **Idea** Use the optimal joint effects through sector five. Guess fairly outside those sectors and keep the unrestricted rival.
- **Outcome** NO-GO. WE4 gives only about 0.010880 excess with this cutoff.
- **Why it stops** Loss outside the retained band is too large for this extra target.
- **Reopens if** A larger cutoff or a nonconstant tail strategy is allowed.
- **Where** [TEST](../03-research/phase-025-coherent-record/TEST.md), [experiments/charged](../03-research/phase-025-coherent-record/experiments/charged.txt).

### 025-11 — Finite detector prediction

- **Target** Can the smaller five-sector margin support a blinded test?
- **Idea** Specify the drive, control settings, fair erasure and uniform systematic allowance. Use bounded independent scores to price a count test.
- **Outcome** CONDITIONAL. WE3 gives a crossing against the ordered ceiling at 400000 incidents at the stated errors.
- **Why it stops** No suitable spin circuit or uniform calibration is verified.
- **Reopens if** A device specification or calibration data become available.
- **Where** [TEST](../03-research/phase-025-coherent-record/TEST.md).

### 025-12 — Zero reference

- **Target** Is a number-only receiver always blind as for the prescribed marginal?
- **Idea** Change to a parity-symmetric marginal on the lowest three levels. Compare an optimal finite ensemble with the conditional quantum norm on the count tail.
- **Outcome** PROVED. WN1–WN2 show strict four-report improvement exactly for three positive populations with adequate spectator rank and nonzero step.
- **Why it stops** This changes the input and the preparation coherence.
- **Reopens if** Larger supports, parity breaking or a lower spectator dimension are specified.
- **Where** [NO-TOKEN](../03-research/phase-025-coherent-record/NO-TOKEN.md).

### 025-13 — Diagonal phase guess

- **Target** Do flags at forty-five degrees saturate all diagonal examples?
- **Idea** Force equality of the two real triangle inequalities and of Cauchy–Schwarz. Compare opposite signs of the displaced second column at different counts.
- **Outcome** NO-GO. The phase choices conflict even at a diagonal marginal with all three populations positive.
- **Why it stops** The same flag must work before seeing the count.
- **Reopens if** A prior restriction removes one of the conflicting counts.
- **Where** [NO-TOKEN](../03-research/phase-025-coherent-record/NO-TOKEN.md).

### 025-14 — Small coherent memory

- **Target** Can a binary report with no standard beat four reports and perfect classical side information?
- **Idea** Use a coherent even superposition and an odd level. Compare the sum of lengths with the length of the sum and test full rank perturbations.
- **Outcome** PROVED. WN3–WN4 give a strict qubit witness and separate robustness bounds with a three-dimensional spectator.
- **Why it stops** The robustness example changes the memory dimension.
- **Reopens if** A two-state memory is imposed at full rank.
- **Where** [NO-TOKEN](../03-research/phase-025-coherent-record/NO-TOKEN.md).

### 025-15 — Zero-standard numbers

- **Target** How large is the gap on the alternative support?
- **Idea** Enclose thirty number outcomes with rational arithmetic. Substitute fair guesses at larger counts and bound omitted column norms.
- **Outcome** NUMERICAL. WN5 gives more than 0.028089 per incident at step 0.8 for the rank-two witness.
- **Why it stops** The preparation uses known axes and joint number coherence.
- **Reopens if** Fresh coherence constraints are charged.
- **Where** [NO-TOKEN](../03-research/phase-025-coherent-record/NO-TOKEN.md), [checks/token](../03-research/phase-025-coherent-record/checks/token.py), [experiments/token](../03-research/phase-025-coherent-record/experiments/token.txt).

### 025-16 — From charge words to the memory

- **Target** Does the two-rail sign test of 024-14 admit a coherent analogue?
- **Idea** Encode a sign by a local rotation and preserve the spectator until after occupations are read. Price each common menu by the radius of a sum and a sum of radii.
- **Outcome** PROVED. WT1–WT2 characterize both optimal scores at fixed orbital effects and the two-flag alternative.
- **Why it stops** The sign labels an operation on a mixed code.
- **Reopens if** The marginal, orbital channel or memory access changes.
- **Where** [TEMPORAL](../03-research/phase-025-coherent-record/TEMPORAL.md).

### 025-17 — Classical change of basis

- **Target** Could the temporal advantage disappear on reoptimizing the classical basis?
- **Idea** Allow flag-dependent counter rotations in plane C. Optimize the antipodal law by a projected singular value and enumerate all corner assignments.
- **Outcome** NUMERICAL. WT3–WT4 certify 0.729119649 classically versus a coherent 0.732832634 at that same basis with four answers, rounded.
- **Why it stops** Optimal coherent basis and enlargement beyond C are separate questions.
- **Reopens if** The basis objective or the feasible plane set changes.
- **Where** [TEMPORAL](../03-research/phase-025-coherent-record/TEMPORAL.md), [checks/temporal](../03-research/phase-025-coherent-record/checks/temporal.py), [experiments/temporal](../03-research/phase-025-coherent-record/experiments/temporal.txt).

### 025-18 — Merge charge words

- **Target** Can the classically sufficient occupation bit preserve the coherent gain?
- **Idea** Merge before reading the spectator and examine the two opposite response vectors. Also allow arbitrary orbital measurements with conditional spectator readout.
- **Outcome** PROVED. WT5 shows a loss of all coherent gain under the binary merge and a tie with the stated enlarged orbital measurement class.
- **Why it stops** These are different timing or detector restrictions.
- **Reopens if** A different word constraint or noisy feedback is modeled.
- **Where** [TEMPORAL](../03-research/phase-025-coherent-record/TEMPORAL.md).

### 025-19 — Temporal experiment

- **Target** What would the ordered temporal readout require?
- **Idea** Use the reflected plane with its prior pulse cost. Charge the spectator lifetime and predict counts under explicit tolerances.
- **Outcome** CONDITIONAL. WT6 specifies a two-million-incident test at 100 ps given the stated calibration, control and memory assumptions.
- **Why it stops** Memory survival and active encoding have no device calibration.
- **Reopens if** A response law or data are supplied.
- **Where** [TEMPORAL](../03-research/phase-025-coherent-record/TEMPORAL.md).

### 025-20 — Priority comparison

- **Target** Are these memory mechanisms already available?
- **Idea** Compare channel testers and convex roofs, binary discrimination and physical readout precedents. Separate exact matching hypotheses from resource analogies.
- **Outcome** CITED. WP0 identifies prior general mechanisms and leaves priority of the combined constrained results open.
- **Why it stops** The review is selective and no independent replication is available.
- **Reopens if** A dedicated equivalence review, citing-paper audit or concrete device claim is undertaken.
- **Where** [bibliography/PRIORITY](../03-research/phase-025-coherent-record/bibliography/PRIORITY.md).

### 025-21 — Input support sensitivity

- **Target** Can measured populations constrain all rival ensembles with coherent leakage?
- **Idea** Project the full preparation once in the comparison bound and price the resulting trace distance. Use the affine supports of the two ceilings at the shifted population.
- **Outcome** PROVED. WE5 bounds the excess by retention times the square root of leakage plus the rescaled population imbalance term for either rival.
- **Why it stops** WE6 uses separate calibration assumptions for remaining errors and memory resources.
- **Reopens if** A different code, adversarial reference or measured tolerance set is specified.
- **Where** [TEST](../03-research/phase-025-coherent-record/TEST.md), [CHARGED](../03-research/phase-025-coherent-record/CHARGED.md), [DESIGN](../03-research/phase-025-coherent-record/DESIGN.md).

### 026-1 — Charging preparation

- **Target** Can one four-level reference fund the primary probe?
- **Idea** Conserve the entire charge law and allow arbitrary neutral flags. Saturate the probability above the signal threshold.
- **Outcome** PROVED. ZS1 forces four equal weights and leaves a two-level oscillator.
- **Why it stops** Only the stated nondegenerate standard carries energy.
- **Reopens if** The total law, allowed charge carriers or marginal changes.
- **Where** [PREPARATION](../03-research/phase-026-shared-standard/PREPARATION.md), [DESIGN](../03-research/phase-026-shared-standard/DESIGN.md).

### 026-2 — Neutral dimension

- **Target** Does a quantum attacker need more than a qubit?
- **Idea** Apply a flagged quarter rotation. Pull all larger memories back by a single isometry controlled on the surviving charge.
- **Outcome** PROVED. ZS2 gives the four-answer quantum optimum for every allowed weight array.
- **Why it stops** The symmetry uses the prior and answer menu.
- **Reopens if** The rotation symmetry or available answers change.
- **Where** [PREPARATION](../03-research/phase-026-shared-standard/PREPARATION.md).

### 026-3 — Use of the remaining clock

- **Target** Can the standard be dropped, or replaced by any other of the same ceiling and mean?
- **Idea** Compare discarding it with reading it and resolve the role of parity coherence. Test a two-point law of the same mean and maximum.
- **Outcome** PROVED. ZS3 gives blindness after discard, a linear visibility control and an equal-cost source where classical memory suffices.
- **Why it stops** The second law has a different charge distribution.
- **Reopens if** Charge calibration, noise or active controls differ.
- **Where** [PREPARATION](../03-research/phase-026-shared-standard/PREPARATION.md).

### 026-4 — All classical instruments

- **Target** Can the residual oscillator be assumed independent?
- **Idea** Resolve neutral environments into flags and retain the oscillator coherently. Pair rotated versions and optimize the mean population constraints.
- **Outcome** PROVED. ZC1 and ZC4 give an attainable envelope and converging source optimization even for correlated branches.
- **Why it stops** Freely varying the source introduces other populations.
- **Reopens if** A freely designed source is compared at specified error targets.
- **Where** [CLASSICAL](../03-research/phase-026-shared-standard/CLASSICAL.md).

### 026-5 — Conflict of blocks

- **Target** Can the best conditional phase in each final charge be used by a common preparation?
- **Idea** Prove a sharp ceiling by two column norms. Force its equality pattern on the tail, then test a conflicting pair of adjacent ratios.
- **Outcome** PROVED. ZC2–ZC3 exclude common saturation for every finite positive step and positive retention on the uniform standard.
- **Why it stops** The proof alone gives no useful finite margin.
- **Reopens if** The support or charge law changes.
- **Where** [CLASSICAL](../03-research/phase-026-shared-standard/CLASSICAL.md).

### 026-6 — Equal amplitudes

- **Target** Is the opposite-phase strategy at the small step also optimal at the larger one?
- **Idea** Scan two phases at constant moduli and test the proposed diagonal support. Allow different filters on the four original charge columns.
- **Outcome** NUMERICAL. ZB3 gives 0.7737764755 with the filtered flags compared with 0.7723129908 for that opposite-phase strategy.
- **Why it stops** A phase scan and a failed support cannot exclude all other strategies.
- **Reopens if** A sharper optimization than the present brackets is required.
- **Where** [CERTIFICATE](../03-research/phase-026-shared-standard/CERTIFICATE.md), [checks/shared](../03-research/phase-026-shared-standard/checks/shared.py), [experiments/shared](../03-research/phase-026-shared-standard/experiments/shared.txt).

### 026-7 — Two-block phase bound

- **Target** Can common flags be priced without discretizing the preparation?
- **Idea** Group two sign matrices and introduce one relative phase. Reduce weighted contraction to trace and quadratic determinant inequalities.
- **Outcome** PROVED. ZB1–ZB2 give an upper support and saturate it at the smaller prescribed step.
- **Why it stops** The larger step has no matching witness yet.
- **Reopens if** A larger grouping or a matching set of filters is available.
- **Where** [CERTIFICATE](../03-research/phase-026-shared-standard/CERTIFICATE.md), [CLASSICAL](../03-research/phase-026-shared-standard/CLASSICAL.md).

### 026-8 — Shared-standard brackets

- **Target** How large is the guaranteed separation on the full oscillator?
- **Idea** Fractionally allocate the second sector among four pair tests. Use individual quantum ceilings on the rest and bound the omitted columns by unitarity.
- **Outcome** NUMERICAL. ZB3 certifies an excess of 0.00000187045963 at the small step within rounding and more than 0.00388980 at the large step.
- **Why it stops** The exact upper endpoint at the large step is an enclosure of a bound.
- **Reopens if** The gap between the two bounds becomes the target or different probes are required.
- **Where** [CERTIFICATE](../03-research/phase-026-shared-standard/CERTIFICATE.md), [checks/shared](../03-research/phase-026-shared-standard/checks/shared.py), [experiments/shared](../03-research/phase-026-shared-standard/experiments/shared.txt).

### 026-9 — Finite cost control

- **Target** Can a finite readout witness the effect?
- **Idea** Keep the first eight positive sectors and answer randomly otherwise. Budget independent count and calibration errors.
- **Outcome** CONDITIONAL. ZB4 retains over 0.000688 margin at two million incidents given uniform bias limits.
- **Why it stops** Unpriced block controls and no device data.
- **Reopens if** Measured calibration or a control Hamiltonian becomes available.
- **Where** [CERTIFICATE](../03-research/phase-026-shared-standard/CERTIFICATE.md), [experiments/shared](../03-research/phase-026-shared-standard/experiments/shared.txt).

### 026-10 — Clock exhaustion

- **Target** Can the zero-reference example of 025-15 be prepared without another source?
- **Idea** Force the equality of two components of the changed marginal. Compare the minimum mean and the original uniform source after discarding the remnant.
- **Outcome** PROVED. ZR1–ZR2 identify the required coherence, a unique exhausted law and the lost-arm factor.
- **Why it stops** Inaccessible purification of clock noise cannot be used as free memory.
- **Reopens if** A noise record or another energy source is admitted.
- **Where** [REMNANT](../03-research/phase-026-shared-standard/REMNANT.md).

### 026-11 — Residual charge two

- **Target** What does keeping the charged oscillator add on the alternative marginal?
- **Idea** Track the extra quarter-turn phase of the second odd arm. Allocate classical quadratures under each block cap with one common scalar.
- **Outcome** PROVED. ZR3–ZR4 give both quantum values and the classical optimum on the restricted clock family.
- **Why it stops** Equating the two phase factors drops a term and an extra odd arm at charge one changes the block structure outside the family.
- **Reopens if** That third arm is occupied or the rotation interval changes.
- **Where** [REMNANT](../03-research/phase-026-shared-standard/REMNANT.md).

### 026-12 — Alternative signal numbers

- **Target** Does the remaining clock matter at accessible probabilities?
- **Idea** Bracket the concave maximum and compare lost, exhausted and retained laws. Include all omitted number probabilities.
- **Outcome** NUMERICAL. ZR5 gives 0.791285677 versus 0.740370102 at the larger step with the uniform source and four reports, rounded.
- **Why it stops** This is a changed marginal.
- **Reopens if** A different signal or clock ensemble is specified.
- **Where** [REMNANT](../03-research/phase-026-shared-standard/REMNANT.md), [checks/remnant](../03-research/phase-026-shared-standard/checks/remnant.py), [experiments/remnant](../03-research/phase-026-shared-standard/experiments/remnant.txt).

### 026-13 — Autonomous operation

- **Target** Can an independent pump implement the exact two-rail rotation?
- **Idea** Require purity on all superpositions and compare input and output energy characteristic functions. Test a second moment which does not commute with the desired operation.
- **Outcome** NO-GO. ZT1 excludes the autonomous exact unitary with a normal independent pump.
- **Why it stops** The analysis grants the query as an external operation.
- **Reopens if** The operation is approximated, correlated or defined on a smaller promise.
- **Where** [TEMPORAL](../03-research/phase-026-shared-standard/TEMPORAL.md).

### 026-14 — Spectral supply

- **Target** Does a finite discrete standard suffice for the temporal wave packet?
- **Idea** Project total energy onto a null set and use absolute continuity of the traveling sector. Test concentrated supports by Cauchy–Schwarz.
- **Outcome** NO-GO. ZT2 excludes even partial emission from a bound level under an exactly singular supply.
- **Why it stops** A localized input and exact energy conservation are assumed.
- **Reopens if** A continuum input, approximate conservation or an additional reservoir is specified.
- **Where** [TEMPORAL](../03-research/phase-026-shared-standard/TEMPORAL.md).

### 026-15 — Spent continuous standard

- **Target** Can a bounded energy source meet the signal law and leave no detector clock?
- **Idea** Transfer a continuous charge density by a fiber swap. Check the residual energy at the mean lower bound.
- **Outcome** PROVED. ZT3 attains the minimum mean and ceiling with an infinite-dimensional standard exhausted at preparation.
- **Why it stops** This does not implement the original timed gate.
- **Reopens if** A controlled aperture or paid excess clock is specified.
- **Where** [TEMPORAL](../03-research/phase-026-shared-standard/TEMPORAL.md).

### 026-16 — Stationary signs

- **Target** Does conditional spin readout help with a stationary measurement?
- **Idea** Compress to multiplication effects and price the two possible sign answers. Reduce the continuous classical maximum to a threshold and a single cubic.
- **Outcome** PROVED. ZT4–ZT5 give both optima and a strict advantage under the stated drive.
- **Why it stops** Two bins alone lose the effect at matched resolution.
- **Reopens if** Energy-dependent degeneracy or the response class changes.
- **Where** [TEMPORAL](../03-research/phase-026-shared-standard/TEMPORAL.md).

### 026-17 — Finite bands

- **Target** Can a small number of bands beat all classical spectra?
- **Idea** Integrate four symmetric pairs and compare to the full spectral optimum. Control the continuous integral by analytic continuation.
- **Outcome** NUMERICAL. ZT6 gives at least 0.7093519222 with four bands versus less than 0.6953639471 classically.
- **Why it stops** Energy support alone does not set the detector speed.
- **Reopens if** The filters must be realized with time or power constraints.
- **Where** [TEMPORAL](../03-research/phase-026-shared-standard/TEMPORAL.md), [checks/temporal](../03-research/phase-026-shared-standard/checks/temporal.py), [experiments/temporal](../03-research/phase-026-shared-standard/experiments/temporal.txt).

### 026-18 — Stationary experimental test

- **Target** What timing and resolution checks are needed?
- **Idea** Bound frequency misclassification and timing perturbations. Include sampling and uniform bias separately.
- **Outcome** CONDITIONAL. ZT7 gives a 200000-incident threshold at the assumed tolerances.
- **Why it stops** A sharp spectral analyzer and ideal drive have not been built.
- **Reopens if** Physical filters or measured output laws are specified.
- **Where** [TEMPORAL](../03-research/phase-026-shared-standard/TEMPORAL.md).

### 026-19 — Microscopic inference

- **Target** Can measuring a correlated spin prove hidden constituents?
- **Idea** Intertwine preparations, conditional operations and readouts with an encoded doublet. Compare the complete adaptive laws rather than selected averages.
- **Outcome** PROVED. ZE2 gives observational equivalence and a countermodel to that inference.
- **Why it stops** The equivalence need only hold on tested settings.
- **Reopens if** A proposed coupling breaks the equivalence with a distinct measurable prediction.
- **Where** [](../03-research/phase-026-shared-standard/../../02-foundations/INTERNAL-RECORDS.md).

### 026-20 — Memory dimension test

- **Target** Can a third perfect message establish a particle inside the electron?
- **Idea** Bound the isolated spin channel by its dimension. Use three orthogonal joint states with identical marginals to test for environmental information.
- **Outcome** PROVED. ZE3 gives the two-thirds bound and defeats attribution based on individual marginal checks.
- **Why it stops** Separation of spin from orbital and external memory requires a joint test.
- **Reopens if** A resource-calibrated multi-setting experiment or a model of extra coupling is specified.
- **Where** [](../03-research/phase-026-shared-standard/../../02-foundations/INTERNAL-RECORDS.md).

### 026-21 — Priority and experiments

- **Target** Which mechanisms and physical tests have established precedents?
- **Idea** Compare invariant transformations and sequential clock uses with the constrained trial. Check magnetic measurements and excited-lepton searches independently.
- **Outcome** CITED. ZP0 and ZE1 locate prior mechanisms and model-dependent tests without establishing priority for the combined task.
- **Why it stops** Selective review leaves coverage, experimental implementation and independent priority open.
- **Reopens if** A dedicated equivalence search or proposed device is evaluated.
- **Where** [bibliography/PRIORITY](../03-research/phase-026-shared-standard/bibliography/PRIORITY.md), [](../03-research/phase-026-shared-standard/../../02-foundations/INTERNAL-RECORDS.md).

### 026-22 — Variable external correlation

- **Target** Can external information explain a continuous excess over the isolated spin bound?
- **Idea** Start with a partially entangled pair and encode three messages by spin-only operations. Resolve parity and optimize the remaining two-state problem under dephasing.
- **Outcome** PROVED. ZE5 produces a continuous excess and even perfect joint recovery at identical one-body marginals.
- **Why it stops** The ideal message task does not locate a constituent or emulate displacement sensing.
- **Reopens if** An independent bound on admissible external correlations is imposed.
- **Where** [](../03-research/phase-026-shared-standard/../../02-foundations/INTERNAL-RECORDS.md), [](../03-research/phase-026-shared-standard/../../05-meta-and-planning/12-CORRELATIONS.html).

### 027-1 — Prior dimension envelope

- **Target** Has the leakage curve appeared?
- **Idea** Compare almost-qudit hypotheses and guessing. Check the range of monotone dependence.
- **Outcome** CITED. WP1. Almost-dimension guessing has an earlier upper curve in the increasing range.
- **Why it stops** The earlier text discusses incomplete general tightness.
- **Reopens if** A tighter result or different overlap constraint is found.
- **Where** [bibliography/PRIORITY](../03-research/phase-027-memory-witness/bibliography/PRIORITY.md).

### 027-2 — Priority of charge tools

- **Target** Which parts of the charge optimum have precedents?
- **Idea** Search phase coding and robustness. Compare the sine profile and negative three-state reference directly.
- **Outcome** CITED. WP2. Symmetric Fourier discrimination, the coherence dual, sine ladder and central example have published antecedents.
- **Why it stops** The common code across overlapping windows requires a separate comparison.
- **Reopens if** An equivalent optimization over all encodings is located.
- **Where** [bibliography/PRIORITY](../03-research/phase-027-memory-witness/bibliography/PRIORITY.md).

### 027-3 — Assisted guessing and memory

- **Target** Does a common auxiliary marginal ensure independence?
- **Idea** Review entanglement-assisted communication and sequential tests. Compare trusted resource assumptions.
- **Outcome** CITED. WP3. Prior work prices entanglement and identifies memory assumptions in dimension tests.
- **Why it stops** Device calibration is a separate input.
- **Reopens if** An experiment tests the actual external systems.
- **Where** [bibliography/PRIORITY](../03-research/phase-027-memory-witness/bibliography/PRIORITY.md).

### 027-4 — Sharp rank ceiling

- **Target** What can arbitrary leakage buy at the cut?
- **Idea** Dilate the reports and price the complement of the reset projection. Attain the envelope with complementary Fourier weights.
- **Outcome** PROVED. YD2. For N uniform messages and a rank d reset the almost-dimension envelope is sharp given at least N dimensions and an unrestricted reader.
- **Why it stops** The nominal sector must be known.
- **Reopens if** An additional control constraint changes the feasible POVMs.
- **Where** [CUT](../03-research/phase-027-memory-witness/CUT.md).

### 027-5 — Joint leakage test

- **Target** Can local flags constrain correlated external records?
- **Idea** Use trusted pure reset projectors. Bound joint failure by their sum to meet the reopening condition of 026-20 and 026-22.
- **Outcome** PROVED. YD3. The sum of local reset failures bounds joint departure even with arbitrary entanglement.
- **Why it stops** Exhaustive coverage of the accessible registers is required.
- **Reopens if** The reset target is mixed or not directly accessible.
- **Where** [CUT](../03-research/phase-027-memory-witness/CUT.md).

### 027-6 — Unobserved substitute

- **Target** Would a third effective state identify a constituent?
- **Idea** Leave an external factor untested. Intertwine the operations with a charge-matched external encoding.
- **Outcome** NO-GO. YD4. A freely addressed omitted carrier can reproduce the complete record of an internal code.
- **Why it stops** This requires the same charge representation on the accessible subspace.
- **Reopens if** A dynamical prediction excludes the external realization.
- **Where** [CUT](../03-research/phase-027-memory-witness/CUT.md).

### 027-7 — Common code across charges

- **Target** Can one encoding attain every mixed-reference block optimum?
- **Idea** Use positive Gram matrices for each sector. Assign disjoint Fourier rows inside each active window and reuse them outside.
- **Outcome** PROVED. YQ1. The sum of weighted coherence programs divided by the alphabet size is exact when each active window fits the alphabet.
- **Why it stops** Wider windows may have incompatible row requirements.
- **Reopens if** The overlap constraint is replaced by a sharper dimension condition.
- **Where** [CHARGE](../03-research/phase-027-memory-witness/CHARGE.md).

### 027-8 — Finite standard cost

- **Target** Which pure profile maximizes the score?
- **Idea** Optimize a nonnegative quadratic form. Specialize the two-charge case to the path matrix.
- **Outcome** PROVED. YQ2 gives the sharp factor cos(π/(D+2)) for two charges at fixed per-label populations.
- **Why it stops** The reference must be independent of the code.
- **Reopens if** Correlated readout resources or a different ladder are specified.
- **Where** [CHARGE](../03-research/phase-027-memory-witness/CHARGE.md).

### 027-9 — Matched coherence magnitudes

- **Target** Do pairwise absolute coherences suffice?
- **Idea** Reverse the loop sign on a three-level reference. Optimize the central correlation matrix in both cases.
- **Outcome** PROVED. YQ3. At identical populations and coherence moduli the two optimal scores are 14/27 and 25/54.
- **Why it stops** The qubit case has no loop.
- **Reopens if** A different calibration resolves the loop phase.
- **Where** [CHARGE](../03-research/phase-027-memory-witness/CHARGE.md).

### 027-10 — Shared relabeling

- **Target** Does equality of observed rates guarantee a symmetric strategy?
- **Idea** Randomize cyclic permutations with a shared seed. Undo the permutation in the receiver.
- **Outcome** PROVED. YA1. A common permutation conceals unequal populations from calibration averaged over seeds.
- **Why it stops** Within-seed equality is a stronger promise.
- **Reopens if** The shared random variable becomes inaccessible.
- **Where** [ASYMMETRY](../03-research/phase-027-memory-witness/ASYMMETRY.md).

### 027-11 — Unequal leakage ceiling

- **Target** What limits mean leakage with a balanced two-level reference?
- **Idea** Price the largest high population separately. Maximize the middle-sector eigenvalue bound over basis overlaps.
- **Outcome** PROVED. YA2. A scalar price bounds three messages on charges of multiplicities two and one at fixed mean leakage.
- **Why it stops** Separate sectors may favor distinct encodings.
- **Reopens if** A joint optimizer or better joint constraint is proposed.
- **Where** [ASYMMETRY](../03-research/phase-027-memory-witness/ASYMMETRY.md).

### 027-12 — Asymmetric encoding

- **Target** Can the equal-population code be beaten?
- **Idea** Perturb the Fourier amplitudes. Compare a binary pair with a reflected pair of codewords.
- **Outcome** PROVED. YA3. Unequal leakage beats the equal-population optimum at every interior mean for the balanced two-level standard.
- **Why it stops** The spin-only branch may change optimal guess.
- **Reopens if** The charge multiplicity or allowed population spread changes.
- **Where** [ASYMMETRY](../03-research/phase-027-memory-witness/ASYMMETRY.md).

### 027-13 — Endpoint prices

- **Target** How large is the asymmetry gain?
- **Idea** Use limiting trine geometry for the first correction. Match the opposite supporting line with the binary pair.
- **Outcome** PROVED. YA4. At zero mean p the leading excess is 3 p^(3/2) divided by 8√2 and near first perfection the loss is asymptotic to √2 times (1−3p)/6.
- **Why it stops** An interior optimum is unresolved.
- **Reopens if** A higher order term or a joint interior maximizer is required.
- **Where** [ASYMMETRY](../03-research/phase-027-memory-witness/ASYMMETRY.md).

### 027-14 — Nine leakage brackets

- **Target** Can the interior gap be bounded numerically?
- **Idea** Freeze rational witnesses and prices. Evaluate all radicals with directed arithmetic.
- **Outcome** NUMERICAL. YA5. Upper and achievable scores differ by less than 0.003 at nine sampled leakage budgets.
- **Why it stops** The samples do not certify a uniform width.
- **Reopens if** Further budgets or a sharper price are needed.
- **Where** [ASYMMETRY](../03-research/phase-027-memory-witness/ASYMMETRY.md), [checks/asymmetry](../03-research/phase-027-memory-witness/checks/asymmetry.py), [experiments/asymmetry](../03-research/phase-027-memory-witness/experiments/asymmetry.txt).

### 027-15 — Orbital reset

- **Target** Can the calibration leave all internal labels untouched?
- **Idea** Compare the orbital coordinates with a fresh packet. Use a fair coin outside its band.
- **Outcome** PROVED. WM1. A conserving orbital exchange test rejects with probability half the leakage for arbitrary correlations.
- **Why it stops** Exact orbital exchange and an independent comparison state are trusted.
- **Reopens if** A different dispersion or additional sectors enter.
- **Where** [MOTION](../03-research/phase-027-memory-witness/MOTION.md).

### 027-16 — Calibration power

- **Target** Can invariant readout improve the comparison?
- **Idea** Use the total energy derivative in the kernel of the rejection effect. Compare with the symmetric projection for multiple copies.
- **Outcome** PROVED. WM2. With no false alarms the uniform power is at most V/(V+σ²) and is k/(k+1) for k matched copies.
- **Why it stops** Finite variance does not specify the reference spectrum.
- **Reopens if** A fixed reference law is supplied as in YH2 or a nonzero rejection budget is required.
- **Where** [MOTION](../03-research/phase-027-memory-witness/MOTION.md).

### 027-17 — Timing budget

- **Target** How accurate must relative timing be for the proposed control?
- **Idea** Remove the carrier phase. Bound the projector error by the centered energy spread.
- **Outcome** CONDITIONAL. WM3. For the ideal orbital comparison at 100 ps a 20 fs offset contributes under 0.00023 to rejection probability error.
- **Why it stops** This prices alignment only.
- **Reopens if** An actual interaction and uncertainty budget are specified.
- **Where** [MOTION](../03-research/phase-027-memory-witness/MOTION.md).

### 027-18 — Delayed impostor

- **Target** Can identical energy spectra mask an external record?
- **Idea** Translate the packet by one period and read spin and exchange parity. Test a three-electron interference alternative.
- **Outcome** PROVED. WM4. Ordinary spin and delay permit 5/6 success at identical energy densities and full fermionic interference can reject a third internal label.
- **Why it stops** A phase-sensitive reader is needed to exploit this delay.
- **Reopens if** A detector imposes a different delay restriction.
- **Where** [MOTION](../03-research/phase-027-memory-witness/MOTION.md).

### 027-19 — Gap test

- **Target** Does every orbital need a phase standard for reset?
- **Idea** Read the unique ground projection of a trap. Check the gapless limit.
- **Outcome** PROVED. WM5. A gapped simple ground permits stationary leakage calibration by excitation.
- **Why it stops** A traveling continuum lacks that ground state.
- **Reopens if** A different spectral or trap model is supplied.
- **Where** [MOTION](../03-research/phase-027-memory-witness/MOTION.md).

### 027-20 — Prior maximal correlation

- **Target** What is the relevant classical operator?
- **Idea** Check the definition by conditional expectation. Compare sums of identical independent variables.
- **Outcome** CITED. YH1. The centered conditional norm and the independent partial-sums law are known results.
- **Why it stops** Their use as orbital test power requires the quantum reduction.
- **Reopens if** An earlier operational reduction is identified.
- **Where** [CLOCK](../03-research/phase-027-memory-witness/CLOCK.md).

### 027-21 — Optimal reference diagnostic

- **Target** What is the exact answer for a given pure reference?
- **Idea** Use the spectral cyclic space generated by the passing state. Project a perturbed input onto functions of total energy.
- **Outcome** PROVED. YH2. Uniform orthogonal rejection at zero false alarms equals one minus squared maximal correlation of target and total energy for an independent pure standard.
- **Why it stops** The largest invariant effect may be difficult to implement.
- **Reopens if** Local controls, mixed references or false alarms change the admissible class.
- **Where** [CLOCK](../03-research/phase-027-memory-witness/CLOCK.md).

### 027-22 — Recurrent reference

- **Target** Can the variance ceiling certify adequate power?
- **Idea** Use recurrence of atomic phases on integer delays. Match the first moments and both spectral edges to an effective continuous copy.
- **Outcome** PROVED. YH3. Any pure point energy standard has zero uniform power without false alarms on the unrestricted packet alternatives.
- **Why it stops** Arbitrarily delayed inputs may be excluded by additional preparation controls.
- **Reopens if** A finite allowed set of offsets or delay cost is certified.
- **Where** [CLOCK](../03-research/phase-027-memory-witness/CLOCK.md).

### 027-23 — Continuum guarantee

- **Target** Which references ensure a nonzero gap?
- **Idea** Use a positive density component of the additive law. Lower bound the conditional variance locally and join neighboring cells.
- **Outcome** PROVED. YH4. A nonzero absolutely continuous component suffices for positive power with the specified packet and pure independent standard.
- **Why it stops** The bound is law dependent.
- **Reopens if** A quantitative shape constraint is imposed.
- **Where** [CLOCK](../03-research/phase-027-memory-witness/CLOCK.md).

### 027-24 — Singular clocks

- **Target** Does spectral type alone give a classification?
- **Idea** Interlace complementary digit measures to obtain overlap. Compare with factorial recurrence.
- **Outcome** PROVED. YH5. Pure singular continuous standards can have either positive or zero uniform power.
- **Why it stops** The examples are abstract energy distributions.
- **Reopens if** A full spectral criterion or physical approximation is specified.
- **Where** [CLOCK](../03-research/phase-027-memory-witness/CLOCK.md).

### 027-25 — Random interleaved decision

- **Target** How can a finite trial reject the entire calibrated null?
- **Idea** Interleave guessing, orbital comparison and reset flags after preparation. Bound the conditional mean and one-sided concentration.
- **Outcome** PROVED. YT1. The specified million-trial rule has false rejection probability below 0.005 under conditional calibration assumptions.
- **Why it stops** It does not verify its own apparatus assumptions.
- **Reopens if** A different error or incident budget is available.
- **Where** [TEST](../03-research/phase-027-memory-witness/TEST.md).

### 027-26 — Independent third level

- **Target** Is the finite test powerful under a concrete alternative?
- **Idea** Supply three addressable orthogonal labels on the same orbital. Include symmetric error and independent retention.
- **Outcome** CONDITIONAL. YT2. At 95 percent retained accuracy and 80 percent retention the stipulated third-level alternative is missed with probability below 0.005 given the conditional tolerances.
- **Why it stops** No such additional internal state or device has been observed here.
- **Reopens if** A calibrated implementation or microscopic dynamics is available.
- **Where** [TEST](../03-research/phase-027-memory-witness/TEST.md).

### 027-27 — Matrix and clock controls

- **Target** Do explicit finite encoders and error bounds agree with the theory?
- **Idea** Construct Fourier effects block by block and check normalization. Evaluate the timing, delay, digit and decision examples independently.
- **Outcome** NUMERICAL. YT3. Finite matrix, spectral, digit and decision controls reproduce the reported examples.
- **Why it stops** Finite checks cannot establish physical feasibility or a universal statement.
- **Reopens if** A model parameter or control changes.
- **Where** [TEST](../03-research/phase-027-memory-witness/TEST.md), [checks/witness](../03-research/phase-027-memory-witness/checks/witness.py), [checks/clock](../03-research/phase-027-memory-witness/checks/clock.py), [experiments/witness](../03-research/phase-027-memory-witness/experiments/witness.txt), [experiments/clock](../03-research/phase-027-memory-witness/experiments/clock.txt).

### 028-1 — Electron splitter overlap

- **Target** What is tested by electronic coincidences?
- **Idea** Review electronic Hong–Ou–Mandel sources. Compare spin and orbital indices in the swap.
- **Outcome** CITED. BP10. Electronic splitters already read joint overlap and exchange signatures.
- **Why it stops** The restricted detector optimum requires additional analysis.
- **Reopens if** An equivalent bound or a calibrated implementation is identified.
- **Where** [bibliography/PRIORITY](../03-research/phase-028-orbital-readout/bibliography/PRIORITY.md).

### 028-2 — Hidden labels in linear networks

- **Target** Which symmetries survive counting?
- **Idea** Read the visible and internal mode decompositions. Compare unknown label rotations and local oscillator assumptions.
- **Outcome** CITED. BP11. Linear network symmetries have direct optical and fermionic antecedents.
- **Why it stops** The restricted detector optimum requires additional analysis.
- **Reopens if** An equivalent bound or a calibrated implementation is identified.
- **Where** [bibliography/PRIORITY](../03-research/phase-028-orbital-readout/bibliography/PRIORITY.md).

### 028-3 — Cyclic comparator

- **Target** Is the antisymmetric filter original?
- **Idea** Compare Fourier suppression rules and singlet inputs. Separate preparation success from a comparator converse.
- **Outcome** CITED. BP12. Cyclic suppression and singlet projection have explicit precedents.
- **Why it stops** The restricted detector optimum requires additional analysis.
- **Reopens if** An equivalent bound or a calibrated implementation is identified.
- **Where** [bibliography/PRIORITY](../03-research/phase-028-orbital-readout/bibliography/PRIORITY.md).

### 028-4 — Phase and device controls

- **Target** Can an observed dip certify the coupling?
- **Idea** Compare calibrated references to unobserved internal information. Review phase and coherence limitations.
- **Outcome** CITED. BP13. Imperfect references and distinguishability are prior concerns in interpreting interference.
- **Why it stops** The restricted detector optimum requires additional analysis.
- **Reopens if** An equivalent bound or a calibrated implementation is identified.
- **Where** [bibliography/PRIORITY](../03-research/phase-028-orbital-readout/bibliography/PRIORITY.md).

### 028-5 — Parallel chains

- **Target** Have controlled collisions been proposed?
- **Idea** Inspect lattice phase gates and bypass paths. Compare treatment of reflected waves.
- **Outcome** CITED. GP1. A parallel-chain collision gate with a bypass precedes this study.
- **Why it stops** No independent priority determination covers the combined readout.
- **Reopens if** An equivalent parity test or localization theorem is found.
- **Where** [bibliography/GUIDES](../03-research/phase-028-orbital-readout/bibliography/GUIDES.md).

### 028-6 — Two-electron interferometers

- **Target** Does comparison by paths have device precedents?
- **Idea** Check interference in guides and exchanged momenta. Compare the readout with a phase-only approximation.
- **Outcome** CITED. GP2. Interacting electron interferometers and momentum exchange are established ingredients.
- **Why it stops** No independent priority determination covers the combined readout.
- **Reopens if** An equivalent parity test or localization theorem is found.
- **Where** [bibliography/GUIDES](../03-research/phase-028-orbital-readout/bibliography/GUIDES.md).

### 028-7 — Truncation literature

- **Target** Which finite evolutions have been controlled?
- **Idea** Separate finite propagation time from finite interaction support. Search interacting graph and guide constructions.
- **Outcome** CITED. GP3. Published finite-time wave-packet truncation results have distinct assumptions.
- **Why it stops** No independent priority determination covers the combined readout.
- **Reopens if** An equivalent parity test or localization theorem is found.
- **Where** [bibliography/GUIDES](../03-research/phase-028-orbital-readout/bibliography/GUIDES.md).

### 028-8 — Passive invariance

- **Target** Which transformations are invisible to the network?
- **Idea** Lift an energy-dependent internal unitary to every port. Commute it through all branch effects.
- **Outcome** PROVED. GD1. Elastic internal-blind networks and spectral counters preserve the common energy-dependent label symmetry.
- **Why it stops** The action must be the same at all ports.
- **Reopens if** A counted control breaks the symmetry.
- **Where** [PASSIVE](../03-research/phase-028-orbital-readout/PASSIVE.md).

### 028-9 — Missing coverage

- **Target** Can any finite mean reference cost cover arbitrary labels?
- **Idea** Dephase a joint occupation before counting. Use a full-period delay on an uncovered label.
- **Outcome** PROVED. GD2. The event difference is at most the occupied reference weight in that label and uniform separation is at most mean count divided by dimension.
- **Why it stops** A fixed finite alphabet permits coverage.
- **Reopens if** The reference has certified support on a finite alphabet.
- **Where** [PASSIVE](../03-research/phase-028-orbital-readout/PASSIVE.md).

### 028-10 — Subcritical count

- **Target** What if the reference uses coherent labels?
- **Idea** Decompose its label occupations. Move a phase-dependent matrix unit across the dark effect.
- **Outcome** PROVED. GD3. Below the alphabet size a zero false alarm implies zero rejection on the whole supported band.
- **Why it stops** Approximate darkness has a separate price.
- **Reopens if** A phase-sensitive ancillary channel is allowed.
- **Where** [PASSIVE](../03-research/phase-028-orbital-readout/PASSIVE.md).

### 028-11 — Passive universal test

- **Target** Can unrepresented labels be certified by passive counters?
- **Idea** Apply GD2 to an orthogonal delay. Compare all decisions under the two input laws.
- **Outcome** NO-GO. GD4. A passive test cannot separate an orthogonal delay on a wholly unrepresented label.
- **Why it stops** This excludes a class of counters only.
- **Reopens if** A two-body or time-dependent control is added.
- **Where** [PASSIVE](../03-research/phase-028-orbital-readout/PASSIVE.md).

### 028-12 — Fourier singlet

- **Target** Can a known finite alphabet be covered?
- **Idea** Use a wedge of internal labels across distinct input ports. Read the occupation residue after a Fourier network.
- **Outcome** PROVED. GK1. A singlet on r levels implements the complement of the covered target projector divided by r+1.
- **Why it stops** The entangled reference is supplied.
- **Reopens if** The cost to prepare it is specified.
- **Where** [KNOWN](../03-research/phase-028-orbital-readout/KNOWN.md).

### 028-13 — Long-delay reduction

- **Target** Can dispersion or arbitrary ancillary orbitals improve the budget?
- **Idea** Trace internal labels in ordered slots. Compare with long delays using the same decomposable effect.
- **Outcome** PROVED. GK2. At mean count n the uniform passive gap is at most √n/(2d) and approximating the ideal half test costs at least d²(1−4δ)² for δ below one quarter.
- **Why it stops** The alternative set contains arbitrarily long delays.
- **Reopens if** A controlled delay or localization restriction is imposed.
- **Where** [KNOWN](../03-research/phase-028-orbital-readout/KNOWN.md).

### 028-14 — Exact count threshold

- **Target** What hard count suffices at zero false alarm?
- **Idea** Analyze the highest eigenspace of the slot exchange sum. Bound its weight by its diagonal compressions.
- **Outcome** PROVED. GK3. For d labels the minimum hard cap is d and the largest uniform power at that cap is 1/(d+1).
- **Why it stops** Dilution changes the interpretation of a mean budget.
- **Reopens if** Mean cost at prescribed power is requested.
- **Where** [KNOWN](../03-research/phase-028-orbital-readout/KNOWN.md).

### 028-15 — Allow false alarms

- **Target** Can a small number of references give a larger gap?
- **Idea** Compute the absolute exchange sum on auxiliary symmetry sectors. Compare to a random covered singlet.
- **Outcome** PROVED. GK4. For r from one to three with r at most d the sharp gap is r/[d(r+1)].
- **Why it stops** The sharp comparison here stops at three.
- **Reopens if** A higher-count representation analysis is available.
- **Where** [KNOWN](../03-research/phase-028-orbital-readout/KNOWN.md).

### 028-16 — Common input port

- **Target** Can all references enter through one port at no cost?
- **Idea** Analyze zero-probability output words. Optimize the mass at fixed column ratio.
- **Outcome** PROVED. GK5. The one-port optima at d equal two and three are 1/4 and 1/8.
- **Why it stops** The references occupy the common target and the readout is a single network.
- **Reopens if** Split or entangled inputs are supplied.
- **Where** [KNOWN](../03-research/phase-028-orbital-readout/KNOWN.md).

### 028-17 — Alphabet-aware decision

- **Target** Can the calibrated test use the singlet?
- **Idea** Use the achieved comparison coefficient to reweight the score. Check finite-trial errors with fixed receiver alphabet.
- **Outcome** CONDITIONAL. GK6. Three million trials suffice under the stated known-level and calibration assumptions.
- **Why it stops** Every level under test must be covered.
- **Reopens if** An independently certified larger alphabet is available.
- **Where** [KNOWN](../03-research/phase-028-orbital-readout/KNOWN.md).

### 028-18 — Fermionic count check

- **Target** Do the exchange signs give the claimed outputs?
- **Idea** Sum all amplitudes in occupation order. Compute exact probabilities with roots of unity.
- **Outcome** NUMERICAL. GK7. The first three Fourier comparators reproduce the predicted residues.
- **Why it stops** Finite examples only.
- **Reopens if** The number of inputs changes.
- **Where** [KNOWN](../03-research/phase-028-orbital-readout/KNOWN.md), [checks/known](../03-research/phase-028-orbital-readout/checks/known.py), [experiments/known](../03-research/phase-028-orbital-readout/experiments/known.txt).

### 028-19 — Two scattering phases

- **Target** Can a collision pay for exchange?
- **Idea** Resolve both parity channels in a quadratic guide. Compress the port effect with an independent reference.
- **Outcome** PROVED. GM1. The joint comparison error is controlled by squared parity phase errors.
- **Why it stops** The interaction is translation invariant and carriers have equal dispersion.
- **Reopens if** A specific profile is imposed.
- **Where** [RANGE](../03-research/phase-028-orbital-readout/RANGE.md).

### 028-20 — Square barrier

- **Target** Does finite range admit accurate phases?
- **Idea** Balance the low-energy slopes. Use nonzero transmission to test exact equality.
- **Outcome** PROVED. GM2. A finite square barrier gives a uniform approximation but bounded short-range profiles of the stated class cannot realize the exact nominal effect.
- **Why it stops** An uncontrolled width has its own phase.
- **Reopens if** The profile or permitted compensation changes.
- **Where** [RANGE](../03-research/phase-028-orbital-readout/RANGE.md).

### 028-21 — Smooth profile

- **Target** Does the square step matter?
- **Idea** Propagate two bounds on logarithmic derivatives. Bound the omitted tail by its Gaussian envelope.
- **Outcome** PROVED. GM3. The smooth-profile phase errors are at most 0.357 times dimensionless relative wave number.
- **Why it stops** Screening remains hypothetical.
- **Reopens if** A measured interaction law is supplied.
- **Where** [RANGE](../03-research/phase-028-orbital-readout/RANGE.md).

### 028-22 — Physical scales of smooth and square controls

- **Target** Can either example fit the orbital error allowance?
- **Idea** Use a nominal mass and two heights. Charge phase and timing error separately.
- **Outcome** NUMERICAL. GM4. Both translation-invariant examples have error below 0.00047 at the declared budgets.
- **Why it stops** Unmeasured apparatus effects are excluded.
- **Reopens if** A material and error model are specified.
- **Where** [RANGE](../03-research/phase-028-orbital-readout/RANGE.md), [checks/range](../03-research/phase-028-orbital-readout/checks/range.py), [experiments/range](../03-research/phase-028-orbital-readout/experiments/range.txt).

### 028-23 — Finite center aperture

- **Target** Does the same port remain uniformly accurate after spatial truncation?
- **Idea** Apply a Duhamel bound to two translated packets. Use time Plancherel and decorrelation.
- **Outcome** NO-GO. GM5. The finite-center port fails bilateral calibration on unbounded delays.
- **Why it stops** This does not exclude one-sided calibration.
- **Reopens if** Use a different observable or restricted delays.
- **Where** [RANGE](../03-research/phase-028-orbital-readout/RANGE.md).

### 028-24 — Three commuting readouts

- **Target** Can the scattering phase be measured without inspecting spin?
- **Idea** Interfere an interacting path with a bypass. Multiply its path sign by both direction parities.
- **Outcome** PROVED. GL2. A binary decision reads the real overlap of the scattered wave with the jointly inverted bypass.
- **Why it stops** The outputs must be routed coherently.
- **Reopens if** Routing or count limitations are supplied.
- **Where** [COLLISION](../03-research/phase-028-orbital-readout/COLLISION.md).

### 028-25 — Protected antisymmetric sector

- **Target** Can a finite contact protect a whole subspace?
- **Idea** Combine exchange with spatial inversion. Keep both directions and use the free exchange-odd subspace.
- **Outcome** PROVED. GL3. The effective rejection dominates one quarter of orbital leakage for all internal dimensions in the finite contact model.
- **Why it stops** The target requires an upper estimate.
- **Reopens if** A more general coupling has a controlled action on antisymmetric waves.
- **Where** [COLLISION](../03-research/phase-028-orbital-readout/COLLISION.md).

### 028-26 — Exact finite scattering input

- **Target** Is a finite matrix already known?
- **Idea** Check the lattice and graph scattering formulas. Compare normalizations and the distinction from a circulant limit.
- **Outcome** CITED. GL4. The restricted on-site interaction has a prior stationary finite-matrix solution.
- **Why it stops** It does not alone give the rejection bound.
- **Reopens if** A prior bound on this observable is identified.
- **Where** [LENGTH](../03-research/phase-028-orbital-readout/LENGTH.md).

### 028-27 — Weighted approximation

- **Target** Can the target probability be bounded without diagonalizing an enormous matrix?
- **Idea** Work at fixed total energy. Rotate the form to bound the residual of a polynomial approximant.
- **Outcome** PROVED. GL5. A coercive finite-section estimate bounds the dark-port norm by approximation error and inverse interaction.
- **Why it stops** The sign of the closed-channel term depends on the band.
- **Reopens if** Different hopping or energy range is imposed.
- **Where** [LENGTH](../03-research/phase-028-orbital-readout/LENGTH.md).

### 028-28 — Finite cost

- **Target** Which finite design suffices?
- **Idea** Use the counterpropagating target to remove a threshold discontinuity. Approximate its shell profile with a positive polynomial kernel.
- **Outcome** PROVED. GL6. At 240001 paired sites and U equal to 2000 the ideal false alarm is below 0.000141.
- **Why it stops** This is a sufficient cost with infinite leads.
- **Reopens if** A sharper certificate is needed at short length.
- **Where** [LENGTH](../03-research/phase-028-orbital-readout/LENGTH.md).

### 028-29 — One-sided decision

- **Target** Does a lower leakage coefficient still suffice?
- **Idea** Change the branch probabilities and weights. Bound the history-dependent statistic.
- **Outcome** PROVED. GT1. A fixed four-million-incident rule has conditional size below 0.005 under the cut and calibration assumptions.
- **Why it stops** Physical error control remains external.
- **Reopens if** Different trial costs or errors are measured.
- **Where** [TRIAL](../03-research/phase-028-orbital-readout/TRIAL.md).

### 028-30 — Third-state control

- **Target** Does the changed rule separate the hypothetical alternative?
- **Idea** Include reference timing and estimate the alternative score. Use the same trial allocation.
- **Outcome** CONDITIONAL. GT2. The specified third-level model has conditional miss probability below 0.005.
- **Why it stops** No evidence of an actual third state is supplied.
- **Reopens if** A physical model and alternative calibration are available.
- **Where** [TRIAL](../03-research/phase-028-orbital-readout/TRIAL.md).

### 028-31 — Short lattice estimates

- **Target** How conservative is the sufficient design?
- **Idea** Resolve the two square-root endpoints. Solve cosine systems at two quadrature orders.
- **Outcome** NUMERICAL. GT3. The 81-site target rejection at U equal to 2000 is estimated as 0.0000182305.
- **Why it stops** The sampled integral has no rigorous remainder bound.
- **Reopens if** An interval or analytic certificate is developed.
- **Where** [TRIAL](../03-research/phase-028-orbital-readout/TRIAL.md), [checks/finite](../03-research/phase-028-orbital-readout/checks/finite.py), [experiments/finite](../03-research/phase-028-orbital-readout/experiments/finite.txt).

### 028-32 — Dual reconstruction

- **Target** What does the same leakage certificate imply for spatial and temporal recovery?
- **Idea** Retain a trigonometric energy report and the orbital decision with private randomization. Invert four probabilities on each specified span.
- **Outcome** PROVED. GX2. One four-report design with a pair-specific energy template gives trace-distance inverse coefficient at most 20 under the calibrated model.
- **Why it stops** The interface to canonical momentum is an assumption.
- **Reopens if** A finite-band interface and calibration uncertainty are specified.
- **Where** [RECOVERY](../03-research/phase-028-orbital-readout/RECOVERY.md).

### 028-33 — Matched passive comparison

- **Target** Can noninteracting routing of the same incoming resource do as well?
- **Idea** Use an internal ray orthogonal to the reference. Compare the phase-ramp decision with GD2.
- **Outcome** PROVED. GX3. The four-report success exceeds 0.56025 on either pair while the unmatched passive decision is at chance.
- **Why it stops** A covered alphabet changes the passive null.
- **Reopens if** Different prior information about the internal alphabet is supplied.
- **Where** [RECOVERY](../03-research/phase-028-orbital-readout/RECOVERY.md).

### 028-34 — Two compressed detectors

- **Target** What do shorter circuits predict on actual phase ramps?
- **Idea** Solve both magnitude symmetry blocks. Polarize the correction and reconstruct coherent mixtures.
- **Outcome** NUMERICAL. GX4. Both 81-site equal-prior four-report successes are between 0.62499 and 0.625 numerically.
- **Why it stops** This is a finite numerical check at selected parameters.
- **Reopens if** A certified length or different code is considered.
- **Where** [RECOVERY](../03-research/phase-028-orbital-readout/RECOVERY.md), [checks/recovery](../03-research/phase-028-orbital-readout/checks/recovery.py), [experiments/recovery](../03-research/phase-028-orbital-readout/experiments/recovery.txt).

### 028-35 — Finite recovery budget

- **Target** How many observations control both reconstructed laws?
- **Idea** Fit a physical state to all four frequencies. Bound fourteen empirical subset deviations and use the stable inverse.
- **Outcome** PROVED. GX5 bounds trace distance by 0.05 at four million independent incidents under the ideal known detector with 80 percent uniform whole-report retention.
- **Why it stops** The sufficient budget excludes calibration uncertainty and does not prove optimality.
- **Reopens if** A device error budget or a sharper estimator is available.
- **Where** [RECOVERY](../03-research/phase-028-orbital-readout/RECOVERY.md).

### 029-1 — Scope of precedent

- **Target** Which prior results cover timed scattering and readout?
- **Idea** Compare finite paths and propagators. Check detection, polynomial folding and clocked tomography by their operational assumptions.
- **Outcome** CITED. JP1–JP5 locate separate precedents for these ingredients.
- **Why it stops** The targeted search does not establish combined priority.
- **Reopens if** A direct equivalent, a hardware claim or a priority submission is proposed.
- **Where** [bibliography/PRIORITY](../03-research/phase-029-finite-collection/bibliography/PRIORITY.md).

### 029-2 — Clocked capture

- **Target** Can the incident test be defined with a hard stop?
- **Idea** Reopen 028-31 by replacing the asymptotic output with an open-chain instrument. Include load misses, delayed outputs and all collected signs.
- **Outcome** PROVED. NC1 gives three nonnegative rejection terms per incident.
- **Why it stops** The sites measure presence at a clock time.
- **Reopens if** A different mask or capture instrument is specified.
- **Where** [CAPTURE](../03-research/phase-029-finite-collection/CAPTURE.md).

### 029-3 — Sensitivity after filtering

- **Target** Does unequal capture of an unknown packet destroy sensitivity?
- **Idea** Split exchanged orbital coordinates at the finite deadline as in GL3. Pull the swap bound back through the launch contraction, charging both losses.
- **Outcome** PROVED. NC2 gives a quarter of the leakage for every stop.
- **Why it stops** The reference transfer must match the signal up to inversion.
- **Reopens if** The matched transfer or spectator symmetry is changed.
- **Where** [CAPTURE](../03-research/phase-029-finite-collection/CAPTURE.md).

### 029-4 — Stopping cost

- **Target** How long is the finite circuit allowed to run?
- **Idea** Include mirror mixing on folded guides. Supply an explicit outer reporting allowance.
- **Outcome** CONDITIONAL. NC3 uses 1.783 ns of propagation and a total deadline below 2.083 ns under the declared allowances.
- **Why it stops** There is no measured switching or latency record.
- **Reopens if** A causal capture, switch or storage model replaces the allowance.
- **Where** [CAPTURE](../03-research/phase-029-finite-collection/CAPTURE.md).

### 029-5 — Folded generator

- **Target** Can the upper interaction band be retained cheaply?
- **Idea** Square the centered generator. Bound interpolation of the two scalar factors by an ellipse containing both spectral images.
- **Outcome** PROVED. NE1 bounds both uniform errors by 1e-33 at degree 1151.
- **Why it stops** This interval depends on the hopping and contact ratio.
- **Reopens if** That ratio or the stop time changes.
- **Where** [ERROR](../03-research/phase-029-finite-collection/ERROR.md), [checks/evolve](../03-research/phase-029-finite-collection/checks/evolve.py), [checks/step](../03-research/phase-029-finite-collection/checks/step.c), [experiments/evolve](../03-research/phase-029-finite-collection/experiments/evolve.txt).

### 029-6 — Numerical error

- **Target** Are small target counts robust to quadrature and rounding?
- **Idea** Propagate absolute local residuals by second-kind polynomials. Bound the incident quadrature before forming the tensor.
- **Outcome** PROVED. NE2 bounds each active vector error by six parts per million under the arithmetic assumptions.
- **Why it stops** This does not validate the physical Hamiltonian.
- **Reopens if** Arithmetic assumptions, implementation or parameters change.
- **Where** [ERROR](../03-research/phase-029-finite-collection/ERROR.md), [checks/evolve](../03-research/phase-029-finite-collection/checks/evolve.py), [checks/step](../03-research/phase-029-finite-collection/checks/step.c), [experiments/evolve](../03-research/phase-029-finite-collection/experiments/evolve.txt).

### 029-7 — Short contact

- **Target** Can 81 sites be tested at a finite deadline?
- **Idea** Reopen 028-28 with actual time evolution on two finite arms. Keep the upper band and compare the bypass with independent sine evolution.
- **Outcome** NUMERICAL. NE3 gives target rejection .000041911 and the two alternative rates .500014715 and .503985897.
- **Why it stops** These values pertain to a finite observation and its own masks.
- **Reopens if** Another model, budget or independent implementation is available.
- **Where** [ERROR](../03-research/phase-029-finite-collection/ERROR.md), [checks/evolve](../03-research/phase-029-finite-collection/checks/evolve.py), [checks/step](../03-research/phase-029-finite-collection/checks/step.c), [experiments/evolve](../03-research/phase-029-finite-collection/experiments/evolve.txt).

### 029-8 — Detection margin

- **Target** Do the small rejection and large gaps survive errors?
- **Idea** Bound the rejection vector directly on the target. Apply the accepted half-difference bound to the other two states.
- **Outcome** CONDITIONAL. NE4 gives target below .000043 and gaps above .499 with NE2 arithmetic.
- **Why it stops** The source is a specified incident packet.
- **Reopens if** The source or coherent transfer changes.
- **Where** [ERROR](../03-research/phase-029-finite-collection/ERROR.md), [checks/evolve](../03-research/phase-029-finite-collection/checks/evolve.py), [checks/step](../03-research/phase-029-finite-collection/checks/step.c), [experiments/evolve](../03-research/phase-029-finite-collection/experiments/evolve.txt).

### 029-9 — Finite phase aperture

- **Target** Does loading spoil recovery on the codes?
- **Idea** Reopen 028-34 with a symmetric aperture. Bound all required tails after a phase shift by integration by parts.
- **Outcome** PROVED. NI1 gives lost probability below .000175.
- **Why it stops** Only the two declared spans are covered.
- **Reopens if** Additional modes or delays are charged.
- **Where** [INTERFACE](../03-research/phase-029-finite-collection/INTERFACE.md), [checks/interface](../03-research/phase-029-finite-collection/checks/interface.py), [experiments/interface](../03-research/phase-029-finite-collection/experiments/interface.txt).

### 029-10 — Compressed phase

- **Target** Can the ideal energy labels be read without infinite resolution?
- **Idea** Dilate the contraction on two finite rails. Recombine amplitudes in a trine and route all misses to the merged report.
- **Outcome** PROVED. NI2 bounds variation quadratically in tail amplitude.
- **Why it stops** The contraction needs coherent, phase-sensitive controls.
- **Reopens if** An alternative topology or resource cap is proposed.
- **Where** [INTERFACE](../03-research/phase-029-finite-collection/INTERFACE.md), [checks/interface](../03-research/phase-029-finite-collection/checks/interface.py), [experiments/interface](../03-research/phase-029-finite-collection/experiments/interface.txt).

### 029-11 — Synthesis cost

- **Target** Can the phase contraction be realized by a finite mesh?
- **Idea** Use positive quadrature on the one-body spectrum. Decompose the extension into adjacent controlled unitaries.
- **Outcome** PROVED. NI3 costs at most 3079 layers within 97 units at control strength 200.
- **Why it stops** The bound assumes ideal local programming.
- **Reopens if** A causal switch model, fabrication limits or a lower depth becomes available.
- **Where** [INTERFACE](../03-research/phase-029-finite-collection/INTERFACE.md), [checks/interface](../03-research/phase-029-finite-collection/checks/interface.py), [experiments/interface](../03-research/phase-029-finite-collection/experiments/interface.txt).

### 029-12 — Free delay

- **Target** Does free evolution give the phase?
- **Idea** Compare free-arm dispersion to the two phase functions. Include boundary forcing on a finite chain.
- **Outcome** PROVED. NI3 bounds the temporal contribution below .0034 and excludes an exact rigid translation plus free delay for the spatial template.
- **Why it stops** This simpler temporal bound misses the tighter tolerance.
- **Reopens if** A different dispersion or boundary correction is included.
- **Where** [INTERFACE](../03-research/phase-029-finite-collection/INTERFACE.md), [checks/interface](../03-research/phase-029-finite-collection/checks/interface.py), [experiments/interface](../03-research/phase-029-finite-collection/experiments/interface.txt).

### 029-13 — Signed validation

- **Target** Can a held-out input falsify phase readout?
- **Idea** Prespecify a normalized superposition and signed imbalance. Propagate an implementation tolerance and independent sampling error.
- **Outcome** CONDITIONAL. NI4 predicts imbalance above .165 at the stated budget.
- **Why it stops** A single check cannot certify a transfer norm.
- **Reopens if** An independently calibrated test or contrary data arrive.
- **Where** [INTERFACE](../03-research/phase-029-finite-collection/INTERFACE.md), [checks/interface](../03-research/phase-029-finite-collection/checks/interface.py), [experiments/interface](../03-research/phase-029-finite-collection/experiments/interface.txt).

### 029-14 — Independent phase computation

- **Target** Does sampled site propagation agree with direct phase integration?
- **Idea** Transform two grids to the retained sites. Compare both trine laws on the held-out signal.
- **Outcome** NUMERICAL. NI5 reproduces the stated probabilities within the analytic tolerance.
- **Why it stops** No individual physical switch was simulated.
- **Reopens if** Pulse data or additional codes enter.
- **Where** [INTERFACE](../03-research/phase-029-finite-collection/INTERFACE.md), [checks/interface](../03-research/phase-029-finite-collection/checks/interface.py), [experiments/interface](../03-research/phase-029-finite-collection/experiments/interface.txt).

### 029-15 — Clocked null

- **Target** Does the uncovered-label obstruction survive timed site counts?
- **Idea** Reopen 028-33 with a different readout algebra. Separate mirror parity from the fired index.
- **Outcome** PROVED. NP1 identifies an extra energy-off-diagonal resource.
- **Why it stops** The trigger and coherent aperture must be counted.
- **Reopens if** Independent energy phase symmetry is restored.
- **Where** [PASSIVE](../03-research/phase-029-finite-collection/PASSIVE.md), [checks/passive](../03-research/phase-029-finite-collection/checks/passive.py), [experiments/passive](../03-research/phase-029-finite-collection/experiments/passive.txt).

### 029-16 — Free reconstruction

- **Target** Can the free arm alone reconstruct both codes?
- **Idea** Use a common partition of the detector indices. Include both losses in report four.
- **Outcome** NUMERICAL. NP2 gives inverse below 14 and accuracies .6109282 and .7246152.
- **Why it stops** Two spans and a fixed stop only.
- **Reopens if** A new code, stop or restricted counter access is required.
- **Where** [PASSIVE](../03-research/phase-029-finite-collection/PASSIVE.md), [checks/passive](../03-research/phase-029-finite-collection/checks/passive.py), [experiments/passive](../03-research/phase-029-finite-collection/experiments/passive.txt).

### 029-17 — Classical processing of free counters

- **Target** Can unchanged free counters also certify leakage?
- **Idea** Retain all mirror indices and signs. Bound the best rejection gap using total variation on the delay.
- **Outcome** PROVED. NP3 gives variation below .2261 and excludes the two requirements together.
- **Why it stops** The obstruction covers this fixed counter circuit.
- **Reopens if** Dynamics, launch or mode analysis changes.
- **Where** [PASSIVE](../03-research/phase-029-finite-collection/PASSIVE.md), [checks/passive](../03-research/phase-029-finite-collection/checks/passive.py), [experiments/passive](../03-research/phase-029-finite-collection/experiments/passive.txt).

### 029-18 — Coherent free sorter

- **Target** Can linear mode sorting replace the contact?
- **Idea** Sort the target among the 688 collected modes. Attenuate acceptance and account for missing pairs.
- **Outcome** PROVED. NP4 gives quarter sensitivity with target below .000036 under the capture bound.
- **Why it stops** The sorter uses up to 687 additional rotations.
- **Reopens if** A locality, depth or timing limit is imposed.
- **Where** [PASSIVE](../03-research/phase-029-finite-collection/PASSIVE.md), [checks/passive](../03-research/phase-029-finite-collection/checks/passive.py), [experiments/passive](../03-research/phase-029-finite-collection/experiments/passive.txt).

### 029-19 — Escape of late packets

- **Target** Does code reconstruction imply uniform recovery?
- **Idea** Delay a sequence by integer periods. Test the finite storage amplitudes and the common loss record.
- **Outcome** NO-GO. NP4 gives orthogonal packets with vanishing report distance.
- **Why it stops** A one-sided rejection bound does not need uniform collection.
- **Reopens if** A bounded delay family or expanding aperture is specified.
- **Where** [PASSIVE](../03-research/phase-029-finite-collection/PASSIVE.md), [checks/passive](../03-research/phase-029-finite-collection/checks/passive.py), [experiments/passive](../03-research/phase-029-finite-collection/experiments/passive.txt).

### 029-20 — Independent free calculation

- **Target** Can a different propagator verify the uncollected mass?
- **Idea** Use fixed-point energy integration. Evolve by a discrete sine basis and retain absolute incident weights.
- **Outcome** NUMERICAL. NP5 agrees with the bypass launch and collection losses within 3e-9.
- **Why it stops** This validates the free channel separately.
- **Reopens if** An additional free transfer or discretization is proposed.
- **Where** [PASSIVE](../03-research/phase-029-finite-collection/PASSIVE.md), [checks/passive](../03-research/phase-029-finite-collection/checks/passive.py), [experiments/passive](../03-research/phase-029-finite-collection/experiments/passive.txt).

### 029-21 — Perturbed inversion

- **Target** What precision survives finite collection and phase errors?
- **Idea** Reopen 028-35 with the actual mixed parent and charged perturbations. Bound inversion on traceless differences.
- **Outcome** CONDITIONAL. ND1 gives coefficients below 12 before and 15 after independent report retention.
- **Why it stops** A common calibrated linear orbital law is required.
- **Reopens if** State-dependent loss or a larger promise changes the map.
- **Where** [DECISION](../03-research/phase-029-finite-collection/DECISION.md), [experiments/evolve](../03-research/phase-029-finite-collection/experiments/evolve.txt).

### 029-22 — Comparison of two decisions

- **Target** Which fixed apparatus distinguishes the two preparations better?
- **Idea** Compare first-report classification to the four site groups. Check a coherent superposition separately.
- **Outcome** NUMERICAL. ND2 finds opposite orderings on temporal and spatial pairs.
- **Why it stops** This comparison is not an optimization over the apparatus classes.
- **Reopens if** An optimized rival with explicit readout resources is supplied.
- **Where** [DECISION](../03-research/phase-029-finite-collection/DECISION.md), [experiments/evolve](../03-research/phase-029-finite-collection/experiments/evolve.txt), [experiments/passive](../03-research/phase-029-finite-collection/experiments/passive.txt).

### 029-23 — Physical allocation

- **Target** Does the monitored third-level trial remain discriminating?
- **Idea** Insert the finite costs into the trial score. Test an integrated error allocation and charge the other memory separately.
- **Outcome** CONDITIONAL. ND3 preserves one-sided error below .00337 per decision under all monitoring promises.
- **Why it stops** Extremely small switch errors and isolation are assumed.
- **Reopens if** A measured or analytic implementation error is available.
- **Where** [DECISION](../03-research/phase-029-finite-collection/DECISION.md), [experiments/evolve](../03-research/phase-029-finite-collection/experiments/evolve.txt).

### 029-24 — Throughput control

- **Target** Can measured energy transmission alone certify the detector?
- **Idea** Change only the incident phase. Then test an unknown leakage channel outside the calibrated spans.
- **Outcome** NO-GO. ND4 preserves the energy law with a rejection change above .499, and in-code probes miss complement replacement.
- **Why it stops** The orbital test needs independent control outside its calibration code.
- **Reopens if** Independent phase-sensitive and sector constraints exclude both counterexamples.
- **Where** [DECISION](../03-research/phase-029-finite-collection/DECISION.md).

### 030-1 — Prior verification and wave processing

- **Target** Which parts already occur in earlier work?
- **Idea** Compare local circuit, projection and path results by their admissible inputs. Search randomized Chebyshev, optical, tomography and hardware equivalents.
- **Outcome** CITED. QA30a–g locate precedents for the ingredients.
- **Why it stops** The selective review does not establish priority for the combination.
- **Reopens if** An exact match, submission or revised physical claim appears.
- **Where** [bibliography/PRIORITY](../03-research/phase-030-local-readout/bibliography/PRIORITY.md).

### 030-2 — Depth as a resource

- **Target** Which independent shots and decisions are allowed?
- **Idea** Reopen 029-17 and 029-18 using a nearest-neighbor depth constraint. Absorb independent reference counting into the decision weights.
- **Outcome** PROVED. LD1 describes the compact convex set of effects at fixed depth.
- **Why it stops** It excludes interference between different occupied guides.
- **Reopens if** Feedback, a shared resource or a new graph is allowed.
- **Where** [MODEL](../03-research/phase-030-local-readout/MODEL.md).

### 030-3 — Exact finite value

- **Target** Does the incident continuum require infinitely many tested inputs?
- **Idea** Conjugate the leakage constraint by its positive reference operator. Express the objective and dual by the output Gram matrices.
- **Outcome** PROVED. LD2 gives the exact value using the target output and full transfer Gram matrix.
- **Why it stops** The direct circuit enumeration may be very large.
- **Reopens if** A smaller sufficient representation or a new transfer is available.
- **Where** [MODEL](../03-research/phase-030-local-readout/MODEL.md).

### 030-4 — Converging depth test

- **Target** Can the fixed-depth optimum be bracketed in principle?
- **Idea** Cover every disjoint circuit by layerwise nets. Downscale the rounded acceptance to restore feasibility.
- **Outcome** PROVED. LD2 bounds objective loss by the effect-net radius times one plus the norm of B.
- **Why it stops** No efficient global enumeration was performed.
- **Reopens if** A symmetry or tractable relaxation reduces the complexity.
- **Where** [MODEL](../03-research/phase-030-local-readout/MODEL.md).

### 030-5 — Full incident certificate

- **Target** Can a stored-space gap suffice despite capture errors?
- **Idea** Bound the output Gram by identity. Compare two commuting rank-one majorants after charging projector error.
- **Outcome** PROVED. LD3 gives a uniform sufficient condition for matched transfer.
- **Why it stops** This criterion may be conservative on the actual range.
- **Reopens if** A transfer-specific gap or a different reference is used.
- **Where** [MODEL](../03-research/phase-030-local-readout/MODEL.md).

### 030-6 — Unrestricted comparator

- **Target** What is the lowest rejection with arbitrary stored mixing?
- **Idea** Compress a feasible effect to rank one at its target score. Optimize over two ellipsoids with a scalar mixing parameter.
- **Outcome** PROVED. LS1 computes the value, attaining the loss floor for a matched reference at quarter sensitivity.
- **Why it stops** No depth is charged in this benchmark.
- **Reopens if** A further admissibility constraint changes the sorter.
- **Where** [SEPARATION](../03-research/phase-030-local-readout/SEPARATION.md).

### 030-7 — Distant pair

- **Target** What is the exact depth law for two point inputs?
- **Idea** Use disjoint past supports to exclude cross terms. Transport both amplitudes inward before the last comparison.
- **Outcome** PROVED. LS2 gives the two values separated at floor of half the distance plus one.
- **Why it stops** Additional inputs must satisfy the transfer conditions.
- **Reopens if** Nonorthogonal residual transfers or shortcuts are priced.
- **Where** [SEPARATION](../03-research/phase-030-local-readout/SEPARATION.md).

### 030-8 — Several separated groups

- **Target** Can the obstruction extend beyond point signals?
- **Idea** Separate the successful support into noninterfering groups. Optimize diagonal rejection with one possible dominant mass.
- **Outcome** PROVED. LS3 gives the bound and explicit equality cases.
- **Why it stops** Unsorted broad groups may need extra control.
- **Reopens if** The local cost inside a group is specified.
- **Where** [SEPARATION](../03-research/phase-030-local-readout/SEPARATION.md).

### 030-9 — Banded dilation

- **Target** Does a short spatial range suffice up to a constant factor?
- **Idea** Factor both positive bands and stack their triangular factors. Route cell halves on paths with extra empty tracks.
- **Outcome** PROVED. LS4 uses at most 12mk−6 layers with m additional tracks at positive bandwidth k.
- **Why it stops** The extra tracks and arbitrary pair gates are resources.
- **Reopens if** Ancillary tracks are restricted or a sharper synthesis is proposed.
- **Where** [SEPARATION](../03-research/phase-030-local-readout/SEPARATION.md).

### 030-10 — Range alone

- **Target** Is band one enough for a single layer?
- **Idea** Use a three-site target and symmetrize the rejection. Optimize mixtures of the two available edges with the leakage constraint.
- **Outcome** PROVED. LS5 gives rejection above .00842867 at depth one and zero at depth two.
- **Why it stops** This is an obstruction on a specified graph.
- **Reopens if** The three-site resource class changes.
- **Where** [SEPARATION](../03-research/phase-030-local-readout/SEPARATION.md).

### 030-11 — Equal target collection

- **Target** Does matching throughput fix verification depth?
- **Idea** Price two filters at the same target throughput. Compare a local mask with scalar loss at separated supports.
- **Outcome** CONDITIONAL. LS6 permits zero versus growing depth depending on the transfer.
- **Why it stops** Topology and full transfer are needed for the comparison.
- **Reopens if** A fixed converter class removes the distinction.
- **Where** [SEPARATION](../03-research/phase-030-local-readout/SEPARATION.md).

### 030-12 — Finite dilation check

- **Target** Do singular banded examples reproduce their effects?
- **Idea** Test four complex examples and the small scalar obstructions. Check the compressed effect entrywise.
- **Outcome** NUMERICAL. LS7 gives maximum entry error below 1e-11.
- **Why it stops** Finite test of the construction only.
- **Reopens if** An implementation changes or additional ranks are needed.
- **Where** [SEPARATION](../03-research/phase-030-local-readout/SEPARATION.md), [checks/separation](../03-research/phase-030-local-readout/checks/separation.py), [experiments/separation](../03-research/phase-030-local-readout/experiments/separation.txt).

### 030-13 — Last gate locality

- **Target** How fast can a folded ramp change the rejection probability?
- **Idea** Trace a counted row backward through its last gate. Interpolate the even part at Chebyshev extrema.
- **Outcome** PROVED. LN1 bounds its degree by 2d−1 and the increment by the stated sine square.
- **Why it stops** The extreme polynomial need not be a physical effect.
- **Reopens if** An attainable response or extra links are specified.
- **Where** [NECESSITY](../03-research/phase-030-local-readout/NECESSITY.md).

### 030-14 — Incident tilt probes

- **Target** Is a spatial phase after flight an allowed incident perturbation?
- **Idea** Large tilts left substantial clipping residuals. Clip smaller opposite shifts to the original band and weight their true collection errors separately.
- **Outcome** PROVED. LN2 bounds a physical input mixture by the aligned rejection plus a controlled correction.
- **Why it stops** A folded ramp is only approximate after finite flight.
- **Reopens if** A smaller residual or a new probe becomes available.
- **Where** [NECESSITY](../03-research/phase-030-local-readout/NECESSITY.md).

### 030-15 — Excluding shallow controls

- **Target** Which depths fail the incident requirements?
- **Idea** Evaluate the signed .014 and .006 tilts by controlled quadrature. Include lost weight and both possible signs in the finite-chain estimates.
- **Outcome** NUMERICAL. LN3 gives lower depths 16, 18 and 18 at the three ideal caps.
- **Why it stops** The probes supply necessary bounds only.
- **Reopens if** A stronger probe or a matching construction is supplied.
- **Where** [NECESSITY](../03-research/phase-030-local-readout/NECESSITY.md), [checks/necessary](../03-research/phase-030-local-readout/checks/necessary.py), [experiments/necessary](../03-research/phase-030-local-readout/experiments/necessary.txt).

### 030-16 — Continuous timing

- **Target** Can arbitrarily many weak local layers operate instantaneously?
- **Idea** Commute the count effect twice with the folded position. Integrate backward through disjoint links of bounded strength.
- **Outcome** PROVED. LN4 bounds the symmetric change by a quadratic in the integrated action.
- **Why it stops** No simultaneous overlapping couplings are included.
- **Reopens if** An overlapping or nonlocal Hamiltonian is specified.
- **Where** [NECESSITY](../03-research/phase-030-local-readout/NECESSITY.md), [checks/necessary](../03-research/phase-030-local-readout/checks/necessary.py), [experiments/necessary](../03-research/phase-030-local-readout/experiments/necessary.txt).

### 030-17 — Overlapping wide blocks

- **Target** Can wide shifted partitions beat an unrestricted serial sorter?
- **Idea** Compress the target within each block. Count singular values of the normalized overlaps by inertia.
- **Outcome** NUMERICAL. LF4 verifies that the tested width 92 passes the stored criterion while width 88 fails.
- **Why it stops** Only selected partitions were compared.
- **Reopens if** A different layout is required or a global partition converse is available.
- **Where** [FILTER](../03-research/phase-030-local-readout/FILTER.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-18 — Local reflections

- **Target** Do short single-particle words give usable global effects?
- **Idea** Fold one pair per column. Alternate two reflection matchings and measure the next matching once.
- **Outcome** PROVED. LF1 gives odd Chebyshev polynomials of one self-adjoint path matrix.
- **Why it stops** Each word alone can pass undesired directions.
- **Reopens if** A different target graph or setting rule is specified.
- **Where** [FILTER](../03-research/phase-030-local-readout/FILTER.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-19 — Positive minimax filter

- **Target** How should the number of alternations be chosen?
- **Idea** Expand the normalized interval polynomial in first-kind polynomials. Sample its positive coefficients and use alternation for the converse.
- **Outcome** PROVED. LF2 minimizes the worst polynomial residual on a symmetric interval.
- **Why it stops** The actual finite spectrum is not the whole interval.
- **Reopens if** A discrete spectrum or other class of polynomial controls is imposed.
- **Where** [FILTER](../03-research/phase-030-local-readout/FILTER.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-20 — One layer less

- **Target** Could the discrete spectrum permit shorter alternating tests?
- **Idea** After LF2 optimize the finite lengths against a list of spectral points. Certify a signed dual on bracketed eigenvalues and compare the two starts.
- **Outcome** NUMERICAL. LF3 excludes degrees through 47 at the stored quarter criterion and degree 49 succeeds.
- **Why it stops** The obstruction is for the specified alternating family and stored comparator.
- **Reopens if** Change gates, permitted decisions or the subspace on which the gap is required.
- **Where** [FILTER](../03-research/phase-030-local-readout/FILTER.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-21 — Physical folded verifier

- **Target** What depth suffices on the full incident space?
- **Idea** Check the finite filter against the rounded target and LD3. Convert worst depth to timing under a positive bounded generator.
- **Outcome** CONDITIONAL. LF4 gives 26 layers, 13 ps and target rejection below .000029 in the ideal model.
- **Why it stops** The switch, gate precision and transfer remain hypothetical.
- **Reopens if** A calibrated implementation or a shallower construction appears.
- **Where** [FILTER](../03-research/phase-030-local-readout/FILTER.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-22 — Grouping by position

- **Target** Are two thresholds on accepted positions well conditioned?
- **Idea** Scan two cuts and a shifted variant. Keep the rejection event unmodified.
- **Outcome** NUMERICAL. LR1 found loose inverse costs near 35 and 33 in exploration.
- **Why it stops** A loose upper estimate is not a converse.
- **Reopens if** A certified optimum for simple cuts is needed.
- **Where** [REPORTS](../03-research/phase-030-local-readout/REPORTS.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-23 — Common lookup

- **Target** Can the bright cells carry the remaining orbital information?
- **Idea** Use both known waveform templates in one angular lookup. Retain the fourth event for rejection including losses.
- **Outcome** PROVED. LR1 preserves the entire binary effect without extra layers.
- **Why it stops** Control settings must be available to internal processing.
- **Reopens if** Fixed unlabelled counts or a different set of templates is required.
- **Where** [REPORTS](../03-research/phase-030-local-readout/REPORTS.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-24 — Exact stability

- **Target** What is the sharp inverse coefficient for a fixed known code?
- **Idea** Use the Gram determinant for a traceless change. Check the extreme differences of report probabilities.
- **Outcome** PROVED. LR2 gives the maximum over six pair directions.
- **Why it stops** The map must have rank three on the specified code.
- **Reopens if** The alphabet, loss or promise changes.
- **Where** [REPORTS](../03-research/phase-030-local-readout/REPORTS.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-25 — Replaying the parent

- **Target** Can one apparatus handle both preparations and held phases?
- **Idea** Compute physical bright counts and an independent spectral marginal. Use the complementary fourth row to remove an inconsistent final rounding in the first exact check.
- **Outcome** NUMERICAL. LR3 gives computed inverse coefficients below 5.66 and decision accuracies .809386 and .781799.
- **Why it stops** The selection used the analytic templates and no experimental data.
- **Reopens if** An independent physical implementation or a changed law is available.
- **Where** [REPORTS](../03-research/phase-030-local-readout/REPORTS.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-26 — Finite error margin

- **Target** Does the calibration tolerance preserve the phase and stability tests?
- **Idea** Propagate incident and layer errors in variation. Check opposite quadratures and add whole-report erasure separately.
- **Outcome** CONDITIONAL. LR4 gives coefficients below 7 before and 9 after independent retention.
- **Why it stops** Unknown spectator coupling or setting drift invalidates the fixed map.
- **Reopens if** A changed controller or measured systematic bound is available.
- **Where** [REPORTS](../03-research/phase-030-local-readout/REPORTS.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 030-27 — Withheld code label

- **Target** Do four reports also identify the unknown union?
- **Idea** Invert a common perturbation toward rejection in each code. Use the small cross term from positivity to establish both perturbed states.
- **Outcome** PROVED. LR5 gives two distinct states with an identical law for the stated stability and rejection class.
- **Why it stops** The decoder needs a code label or a changed measurement.
- **Reopens if** Increase the alphabet or relax the rejection and conditioning requirements.
- **Where** [REPORTS](../03-research/phase-030-local-readout/REPORTS.md), [checks/filter](../03-research/phase-030-local-readout/checks/filter.py), [experiments/filter](../03-research/phase-030-local-readout/experiments/filter.txt).

### 031-1 — Priority under simultaneous restrictions

- **Target** Do prior outcome counts decide 030-27 when the code is withheld?
- **Idea** Search for constrained tomography, overlapping supports, dimension bounds and verification. Compare generic constructions with a fixed physical flag and matching response budgets.
- **Outcome** CITED. QA31a–f locate general criteria and generic sufficient counts.
- **Why it stops** The sources checked do not settle this constrained electronic optimum or its originality.
- **Reopens if** Another equivalent construction or an independent citing-paper audit becomes available.
- **Where** [bibliography/PRIORITY](../03-research/phase-031-code-union/bibliography/PRIORITY.md), [DESIGN](../03-research/phase-031-code-union/DESIGN.md).

### 031-2 — Population signs

- **Target** What are the exact directions for mixed inputs on either code?
- **Idea** Take differences before closing the set. Test the population signs and scale cross-code perturbations at the shared pure state.
- **Outcome** PROVED. UG1 gives the closed cone of nonpositive products and a minimum of six for stability.
- **Why it stops** Allowing arbitrary mixtures changes the test.
- **Reopens if** The promise or overlap changes.
- **Where** [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md).

### 031-3 — A singular inverse

- **Target** Can exact recovery survive a zero stability margin?
- **Idea** Extract a separating population form from the row space. Perturb the zero populations quadratically along a limiting null direction.
- **Outcome** PROVED. UG2 gives a sharp one-half exponent in every injective unstable case.
- **Why it stops** This does not give a minimax sampling rate.
- **Reopens if** Sampling loss or model constraints are fixed separately.
- **Where** [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md).

### 031-4 — Mandatory rejection

- **Target** Which abstract counts are possible with fixed Q?
- **Idea** Retain the two coherence forms of rejection. Split acceptance by a basis and lift by a compressed isometry.
- **Outcome** PROVED. UG3 gives four or five for identification and six or seven for stability.
- **Why it stops** The construction assumes strictly positive compressed acceptance.
- **Reopens if** A singular compression or restricted gates change the admissible split.
- **Where** [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md).

### 031-5 — Fine records and split dark reports

- **Target** Are these counts accessible by stochastic postprocessing?
- **Idea** Select separating forms in the span of accepted rows. Count how many tangent rows disappear on a dark marked label.
- **Outcome** PROVED. UG4 attains the counts on stable fine records and gives the extra minima for marked reports.
- **Why it stops** Exact randomization may require arbitrary precision and axis kernels obstruct a four-report compression.
- **Reopens if** A precision grid or a different marking rule is imposed.
- **Where** [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md).

### 031-6 — Nearly dark conditioning

- **Target** Can a very small false rejection coexist with reliable six-report inversion?
- **Idea** Move a same-sign kernel generator to both population faces. Use the Schur complement of the monitoring inequality and cancel the rejection increment.
- **Outcome** PROVED. UG5 gives inverse-square-root growth in the false-alarm cap, sharp in order for abstract measurements.
- **Why it stops** The additional acceptance-mass factor needs a single rejection.
- **Reopens if** A different operator bound or fine flag is supplied.
- **Where** [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md).

### 031-7 — Actual electronic coherences

- **Target** How strongly does the LF4 rejection see the four tangents?
- **Idea** Orthogonalize each template and invert the residual Gram matrix. Charge the element errors and allowed all-input variation.
- **Outcome** CONDITIONAL. UG6 gives K above 14000 nominally and above 2170 within the calibration allowance for one rejection.
- **Why it stops** This bound discards the fine bright cells.
- **Reopens if** A different Q or fine-law restriction is specified.
- **Where** [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md), [checks/geometry](../03-research/phase-031-code-union/checks/geometry.py), [experiments/geometry](../03-research/phase-031-code-union/experiments/geometry.txt).

### 031-8 — Unrestricted measurement radius

- **Target** What perturbation can defeat exact identification?
- **Idea** Decompose a traceless direction into its positive and negative states. Mix an opposite test along a nearly worst actual difference.
- **Outcome** PROVED. UG7 places the distance to collision between 1/(2K) and 1/(K+1).
- **Why it stops** The mixture can change the rejection effect.
- **Reopens if** The flag or electronic implementation must be preserved exactly.
- **Where** [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md).

### 031-9 — Full Gram matrix

- **Target** Can the two codes safely be treated as orthogonal alternatives?
- **Idea** Integrate the cross overlap using the same finite aperture as 030. Control both phase factors and the two residual vectors.
- **Outcome** NUMERICAL. US1 certifies a small nonzero cross overlap and Gram spectrum in (.995,1.005).
- **Why it stops** The comparison uses a fixed positive quadratic spectral interface.
- **Reopens if** A dispersion or packet change is calibrated.
- **Where** [SEVEN](../03-research/phase-031-code-union/SEVEN.md), [checks/seven](../03-research/phase-031-code-union/checks/seven.py), [experiments/seven](../03-research/phase-031-code-union/experiments/seven.txt).

### 031-10 — A seven-report norm certificate

- **Target** How can an inverse over a continuum be checked finitely?
- **Idea** Write the six-dimensional traceless model in its nonorthogonal frame. Test pair differences in report space by two signed Schur complements.
- **Outcome** PROVED. US2 reduces the full-span coefficient to 21 tests.
- **Why it stops** An arbitrary three-dimensional state carries two additional real coherences.
- **Reopens if** A full-span measurement or a different norm is considered.
- **Where** [SEVEN](../03-research/phase-031-code-union/SEVEN.md).

### 031-11 — Angular and adjusted partitions

- **Target** Can the unchanged LF4 terminal cells provide all six independent slopes?
- **Idea** Initialize with two triples of angular scores. Vary the population offsets and the linear scores, then freeze a rounded integer table and bound its exact inverse.
- **Outcome** NUMERICAL. US3 gives gain above .1506 for the full span, with all losses and the calibration ball included.
- **Why it stops** The initial trines were less favorable and the best seven-report conditioning remains unknown.
- **Reopens if** A better table or a matching lower bound is available.
- **Where** [SEVEN](../03-research/phase-031-code-union/SEVEN.md), [checks/seven](../03-research/phase-031-code-union/checks/seven.py), [experiments/seven](../03-research/phase-031-code-union/experiments/seven.txt).

### 031-12 — A six-report quotient

- **Target** Can one bound an inverse with a nontrivial kernel?
- **Idea** Invert on both population faces separately. Interpolate between them along the same-sign kernel line.
- **Outcome** PROVED. UW1 gives an exact maximum over 30 report comparisons.
- **Why it stops** The promise excludes mixtures between codes.
- **Reopens if** An expanded family or loss is required.
- **Where** [SIX](../03-research/phase-031-code-union/SIX.md).

### 031-13 — Balance a small response

- **Target** Can six deterministic labels be stable at nominal operation?
- **Idea** Split on a population contrast and balance the almost null coherence direction. Improve the initial poorly conditioned lookup by aggregate balancing and sign alignment.
- **Outcome** NUMERICAL. UW2–UW3 give a fixed table with K below 22330.
- **Why it stops** The certified inverse needs an exceptionally precise map.
- **Reopens if** A different raw record or conditioning objective is allowed.
- **Where** [SIX](../03-research/phase-031-code-union/SIX.md), [checks/six](../03-research/phase-031-code-union/checks/six.py), [experiments/six](../03-research/phase-031-code-union/experiments/six.txt).

### 031-14 — Raw contrast converse

- **Target** Can another assignment of the accepted cells dramatically improve six reports?
- **Idea** Subtract a population contrast until the nearer axis is reached. Contract raw variation under arbitrary stochastic assignment.
- **Outcome** NUMERICAL. UW3 gives K above 22200 for every stable grouping with a single rejection.
- **Why it stops** The measured raw law and the designated flag enter the proof.
- **Reopens if** A changed instrument alters the raw law or permits a different rejection.
- **Where** [SIX](../03-research/phase-031-code-union/SIX.md), [checks/six](../03-research/phase-031-code-union/checks/six.py), [experiments/six](../03-research/phase-031-code-union/experiments/six.txt).

### 031-15 — Reassignment preserving the full effect

- **Target** Can the failure in the unrestricted radius test persist with Q fixed?
- **Idea** Correct the contrast to make rejection exactly stationary. Reassign positive and negative raw differences against the compressed imbalance.
- **Outcome** PROVED. UW4 converts any six-report processing into a noninjective one by a raw stochastic change below .000300 given the certified bounds.
- **Why it stops** Access to unmerged records and the aggregate error model matter.
- **Reopens if** A fixed precision grid or only downstream substitutions are allowed.
- **Where** [SIX](../03-research/phase-031-code-union/SIX.md), [SEVEN](../03-research/phase-031-code-union/SEVEN.md).

### 031-16 — Coherent calibration change

- **Target** Is the dependence on raw cells essential to a stability obstruction?
- **Idea** Rotate the aligned vector to the lowest eigenvector of the compressed rejection. Bound the change in every report law using the off-diagonal block.
- **Outcome** PROVED. UR1 eliminates all rejection coherence slopes at a cost controlled by the spectral gap.
- **Why it stops** The perturbation can change Q and need not belong to a particular gate set.
- **Reopens if** A component model is imposed or the spectral gap changes.
- **Where** [ROBUST](../03-research/phase-031-code-union/ROBUST.md).

### 031-17 — Three different minimum counts

- **Target** Which count survives the declared calibration neighborhood?
- **Idea** Apply the rotation and recoding controls to LF4. Compare the exact stochastic construction and six deterministic labels with the seven-report gain.
- **Outcome** CONDITIONAL. UR2 resolves four for exact uniqueness, six for stable nominal recovery and seven for stable recovery throughout the ball.
- **Why it stops** The physical accuracy, storage and transfer requirements remain unvalidated.
- **Reopens if** Componentwise calibration bounds replace the aggregate model.
- **Where** [ROBUST](../03-research/phase-031-code-union/ROBUST.md), [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md), [SIX](../03-research/phase-031-code-union/SIX.md), [SEVEN](../03-research/phase-031-code-union/SEVEN.md).

### 031-18 — Old four-report collision

- **Target** Does the additional information have an observable consequence?
- **Idea** Reconstruct the two rounded LR5 mixtures. Compare a fixed event and both relative-phase signs while retaining missed collections.
- **Outcome** NUMERICAL. UR3 gives TV about .0046362 on the old pair and positive held-sign contrasts.
- **Why it stops** This checks particular inputs.
- **Reopens if** Experimental frequencies or independent preparation error bounds are supplied.
- **Where** [ROBUST](../03-research/phase-031-code-union/ROBUST.md), [experiments/seven](../03-research/phase-031-code-union/experiments/seven.txt).

### 031-19 — Finite-shot decoding

- **Target** What sample budget gives a trace-distance guarantee?
- **Idea** Fit the closest allowed probability law. Apply one-sided concentration to the nontrivial event subsets and charge calibration error separately.
- **Outcome** CONDITIONAL. UR4 gives trace error below .0189 at four million independent incidents and 4/5 retention with exact calibration and failure below .0047.
- **Why it stops** The count is sufficient and may be conservative.
- **Reopens if** A lower sampling bound or a drift model is supplied.
- **Where** [ROBUST](../03-research/phase-031-code-union/ROBUST.md).

### 031-20 — Seven equally weighted messages

- **Target** What can a fully isolated two-level carrier transmit here?
- **Idea** Apply the trace bound conditional on shared classical information. Account explicitly for an independently replaced report.
- **Outcome** PROVED. UM1 gives 2/7 or (1+eta)/7 with verified common replacement.
- **Why it stops** The bound concerns the full label-dependent carrier at the chosen cut.
- **Reopens if** Prior entanglement or an additional channel is admitted.
- **Where** [MESSAGES](../03-research/phase-031-code-union/MESSAGES.md).

### 031-21 — Orbital alternative to a constituent

- **Target** Can an ordinary orbital signal surpass that benchmark without varying spin?
- **Idea** Optimize individual bin responses approximately on each code. Round six superposition coefficients and use the delay alone for message seven.
- **Outcome** NUMERICAL. UM2 gives .292962864 before optional replacement and .262941720 at 4/5.
- **Why it stops** The second exceeds the matched benchmark only and no hardware is certified.
- **Reopens if** A new packet set, independent data or a stronger converse is obtained.
- **Where** [MESSAGES](../03-research/phase-031-code-union/MESSAGES.md), [checks/seven](../03-research/phase-031-code-union/checks/seven.py), [experiments/seven](../03-research/phase-031-code-union/experiments/seven.txt).

### 031-22 — Attribution after a dimension test

- **Target** Does an excess over the isolated bound identify internal constituents?
- **Idea** Use the orbital construction and check the unrestricted leakage curve. Compare identical accessible instruments under an internal isometry.
- **Outcome** CONDITIONAL. UM3 exhibits an ordinary electronic explanation and a finite falsification test of the isolated-carrier premise.
- **Why it stops** The aggregate score cannot distinguish microscopic mechanisms.
- **Reopens if** An alternative predicts a distinct observable with independently bounded external contributions.
- **Where** [MESSAGES](../03-research/phase-031-code-union/MESSAGES.md).

### 031-23 — Coherence outside the union

- **Target** What is missing if the source can coherently combine delay and translation?
- **Idea** Compare the six-dimensional affine span with all three-dimensional density matrices. Require the same reader to test the two missing cross terms before attributing an anomaly to an extra degree of freedom.
- **Outcome** OPEN. Seven reports cannot be informationally complete on the unrestricted three-packet span.
- **Why it stops** The eight independent differences need at least nine labels and raw sensitivity has not been tested here.
- **Reopens if** Admit the larger preparation class and at least nine reports.
- **Where** [GEOMETRY](../03-research/phase-031-code-union/GEOMETRY.md), [SEVEN](../03-research/phase-031-code-union/SEVEN.md), [FINAL-MEMO](../03-research/phase-031-code-union/FINAL-MEMO.md).

### 032-1 — Qutrit comparison

- **Target** Do earlier outcome counts settle the constrained experiment of 031-23?
- **Idea** Admit the entire span and nine reports. Compare tomography, generalized SICs, data hiding and electronic probes.
- **Outcome** CITED. QA32a–f locate close and exact precedents.
- **Why it stops** Neither the count nor the norm formula selects the LF4 grouping.
- **Reopens if** An exact device or optimality antecedent becomes available.
- **Where** [bibliography/PRIORITY](../03-research/phase-032-three-packets/bibliography/PRIORITY.md), [DESIGN](../03-research/phase-032-three-packets/DESIGN.md).

### 032-2 — Operational diameter

- **Target** What does the inverse gain mean for a finite experiment?
- **Idea** Normalize differences by trace distance and take the two Jordan parts. Invert a minimal law by matching probability mass.
- **Outcome** PROVED. QF1 relates worst orthogonal-pair accuracy to the dual diameter.
- **Why it stops** More reports can restrict the range of the inverse.
- **Reopens if** The alphabet or loss changes.
- **Where** [FRAME](../03-research/phase-032-three-packets/FRAME.md).

### 032-3 — A subset of the measurement

- **Target** Can the presence of a large designated effect matter independently of hardware?
- **Idea** Center duals and normalized effects at their trace-weighted means within a subset. Bound covariance by the maximal pair distance.
- **Outcome** PROVED. QF2 gives a bound from the subset sum and characterizes equality.
- **Why it stops** Sharpness can depend on the remaining effects.
- **Reopens if** A prescribed spectrum or further effect constraints are imposed.
- **Where** [FRAME](../03-research/phase-032-three-packets/FRAME.md).

### 032-4 — Free minimal optimality

- **Target** Which minimal measurement optimizes the gain without a flag?
- **Idea** Use all effects in the subset bound. Check the eigenvalues of projector differences and construct nine symmetric qutrit effects.
- **Outcome** PROVED. QF3 gives K at least sqrt(d(d+1)) with equality exactly for SICs.
- **Why it stops** Existence is unnecessary for the bound and unresolved here in general dimension.
- **Reopens if** A different loss, dimension existence test or resource is required.
- **Where** [FRAME](../03-research/phase-032-three-packets/FRAME.md), [bibliography/PRIORITY](../03-research/phase-032-three-packets/bibliography/PRIORITY.md).

### 032-5 — Rejection price

- **Target** Can a receiver attain the free optimum with the commissioned flag?
- **Idea** Bound the trace and purity of the physical compression by its true Gram matrix. Apply the subset result to the accepted reports.
- **Outcome** NUMERICAL. QF4 forces K above 5.27 even before imposing the raw cell law.
- **Why it stops** The lower bound alone need not be attainable.
- **Reopens if** A new flag or sharper constrained design is proposed.
- **Where** [FRAME](../03-research/phase-032-three-packets/FRAME.md), [experiments/nine](../03-research/phase-032-three-packets/experiments/nine.txt).

### 032-6 — Finite search convergence

- **Target** Does the number of raw records prevent a certified optimization?
- **Idea** Discretize the stochastic simplexes at a common denominator. Bound every change in gain by the largest row variation.
- **Outcome** PROVED. QF5 gives a convergent nominal optimization with explicit 8/L gap.
- **Why it stops** The full grid is computationally expensive.
- **Reopens if** A tractable relaxation or smaller record allows sharp evaluation.
- **Where** [FRAME](../03-research/phase-032-three-packets/FRAME.md).

### 032-7 — Two missing coherences

- **Target** Does the old transfer extend to the three-dimensional state?
- **Idea** Expand the terminal amplitude with both alternatives present. Normalize the eight-coordinate change and use a traceless cubic on each report contrast.
- **Outcome** PROVED. QN1 gives the complete slopes and a finite certificate.
- **Why it stops** The spectrum depends on true overlaps.
- **Reopens if** The packet or circuit varies.
- **Where** [NINE](../03-research/phase-032-three-packets/NINE.md).

### 032-8 — Angular sectors and score adjustment

- **Target** Can eight bright sectors resolve all eight slopes?
- **Idea** Test harmonics and an alternating population contrast on the aligned cells. Adjust the linear scores with small perturbations and directional steps.
- **Outcome** NUMERICAL. QN2 records exploratory estimates about 13.77 and 12.04 before individual reassignments.
- **Why it stops** The approximate identity Gram metric and these tables were superseded.
- **Reopens if** A constraint favors a linear score table.
- **Where** [NINE](../03-research/phase-032-three-packets/NINE.md).

### 032-9 — Fixed cell assignment

- **Target** Can the same hardware achieve the minimal count at useful precision?
- **Idea** Reassign each bright cell against powers of the pair costs. Freeze the lookup and integrate all wave packets again, checking the cross term by a distinct recurrence.
- **Outcome** NUMERICAL. QN2 gives the deterministic 8625 entries and 36 exact rational brackets.
- **Why it stops** This is an achievable cost.
- **Reopens if** A better table or model becomes available.
- **Where** [NINE](../03-research/phase-032-three-packets/NINE.md), [checks/nine](../03-research/phase-032-three-packets/checks/nine.py), [experiments/nine](../03-research/phase-032-three-packets/experiments/nine.txt).

### 032-10 — Calibration stability

- **Target** What survives aggregate error and retention?
- **Idea** Transfer computed pair bounds to the true Gram and response. Price the perturbed signal through its positive and negative parts.
- **Outcome** CONDITIONAL. QN3 proves K below 11.63 throughout the ball before optional erasure.
- **Why it stops** A full linear calibrated law is assumed.
- **Reopens if** Independent component limits or a different retention model are provided.
- **Where** [NINE](../03-research/phase-032-three-packets/NINE.md).

### 032-11 — Blind earlier directions

- **Target** What information was lost on the old seven outcomes?
- **Idea** Fix each missing coherence and solve away the old six increments. Test the resulting kernel directions on the commissioned table.
- **Outcome** NUMERICAL. QN4 gives nominal variations above .122 and .125 on unnormalized changes. For both normalized pairs the spectral TV exceeds .49, the old nominal TV is below 1e-7 and the nine-report TV exceeds .122.
- **Why it stops** The actual collision uses the detector's own calibrated inverse.
- **Reopens if** A different earlier map is compared.
- **Where** [NINE](../03-research/phase-032-three-packets/NINE.md), [experiments/nine](../03-research/phase-032-three-packets/experiments/nine.txt).

### 032-12 — Relative-phase probe

- **Target** How can the response be challenged on an electron?
- **Idea** Interchange the signs on the normalized delay and translation superpositions. Fix two event subsets and bound the independent trial errors.
- **Outcome** CONDITIONAL. QN5 gives two gaps above .1228 and .1258 at the allowed errors.
- **Why it stops** Actual pulses and measurements are absent.
- **Reopens if** Physical calibration or count data arrive.
- **Where** [NINE](../03-research/phase-032-three-packets/NINE.md), [experiments/nine](../03-research/phase-032-three-packets/experiments/nine.txt).

### 032-13 — The price of a raw contrast

- **Target** Could access to every accepted label recover the free gain?
- **Idea** Search angular directions and adjust other coordinates. Evaluate a frozen witness against all bright rows and bound its norm by a Rayleigh quotient.
- **Outcome** NUMERICAL. QL1 forces K above 6.8848 even on the full LF4 count.
- **Why it stops** The weak direction need not be extremal.
- **Reopens if** A tighter raw converse is obtained.
- **Where** [CONVERSE](../03-research/phase-032-three-packets/CONVERSE.md), [checks/converse](../03-research/phase-032-three-packets/checks/converse.py), [experiments/converse](../03-research/phase-032-three-packets/experiments/converse.txt).

### 032-14 — Weighted diameter

- **Target** Can a scalar variance estimate account for weak cross directions?
- **Idea** Center the eight projected inverse columns. Expand the fourth moment of an independent pair and use a weighted covariance inequality.
- **Outcome** PROVED. QL2 controls the anisotropic variance by the inverse cost.
- **Why it stops** It needs the loss of information from grouping.
- **Reopens if** Further simplex constraints become available.
- **Where** [CONVERSE](../03-research/phase-032-three-packets/CONVERSE.md).

### 032-15 — Conditional score cost

- **Target** Can randomizing every cell evade assignment bounds?
- **Idea** Construct a coupling of two cells with a common output label. Bound the kernel by its rank and positivity, then clip its dot products.
- **Outcome** PROVED. QL3 bounds conditional score dispersion for every stochastic grouping.
- **Why it stops** The relaxation forgets the exact label rule.
- **Reopens if** Additional coupling constraints tighten the estimate.
- **Where** [CONVERSE](../03-research/phase-032-three-packets/CONVERSE.md).

### 032-16 — Grouping converse

- **Target** What lower bound survives the entire physical grouping class?
- **Idea** Compare the scalar moment and clipped direction tests. Freeze weighted directions and sum over all cell pairs with an explicit Gram error.
- **Outcome** NUMERICAL. QL4 improves preliminary bounds near 7.7 and 8.6 to above 9.062 nominally.
- **Why it stops** The exact optimal grouping is still unknown.
- **Reopens if** Better direction weights or an improved lookup narrow the interval.
- **Where** [CONVERSE](../03-research/phase-032-three-packets/CONVERSE.md), [checks/converse](../03-research/phase-032-three-packets/checks/converse.py), [experiments/converse](../03-research/phase-032-three-packets/experiments/converse.txt).

### 032-17 — Positive completion

- **Target** What do correct responses on the older codes constrain?
- **Idea** Take a Schur complement in the aligned entry. Impose normalization and quotient out the earlier seven columns.
- **Outcome** PROVED. QC1 describes the remaining disks and a rank criterion.
- **Why it stops** This permits arbitrary physical effects on the span.
- **Reopens if** A particular implementation class is required.
- **Where** [CALIBRATION](../03-research/phase-032-three-packets/CALIBRATION.md).

### 032-18 — Calibrated superpositions

- **Target** How many extra probe states suffice?
- **Idea** Use the real and imaginary superpositions of the missing pair. Expand traceless changes in the nine projectors.
- **Outcome** PROVED. QC2 gives two additional probes and a 12.5 error factor.
- **Why it stops** Preparation errors require an independent charge.
- **Reopens if** Different probe costs or side information are admitted.
- **Where** [CALIBRATION](../03-research/phase-032-three-packets/CALIBRATION.md).

### 032-19 — One more law

- **Target** Can a single new probe remove every orthogonal collision?
- **Idea** Project toward a singular completion conserving its one tested component. Use scaled disk comparisons including the small seventh cell.
- **Outcome** CONDITIONAL. QC3 gives failure with any one additional law among all positive completions.
- **Why it stops** These completions need not be LF4 groupings.
- **Reopens if** The rival is restricted to a specific processor.
- **Where** [CALIBRATION](../03-research/phase-032-three-packets/CALIBRATION.md), [checks/calibration](../03-research/phase-032-three-packets/checks/calibration.py), [experiments/calibration](../03-research/phase-032-three-packets/experiments/calibration.txt).

### 032-20 — Raw calibration

- **Target** Can the phase response be inferred with the seven original probes?
- **Idea** Retain internal records and use the nonzero aligned rung masses. Apply equality of the rank-one Schur bounds.
- **Outcome** CONDITIONAL. QC4 fixes all ideal bright cells with the known assignment.
- **Why it stops** Aggregation or deviations from rank one can invalidate saturation.
- **Reopens if** A quantitative noisy-cell allowance is imposed.
- **Where** [CALIBRATION](../03-research/phase-032-three-packets/CALIBRATION.md), [NINE](../03-research/phase-032-three-packets/NINE.md).

### 032-21 — An assignment hidden from calibration

- **Target** Can a physical assignment on the same LF4 cells defeat the old data?
- **Idea** After failed separation and larger floor trials, project cell scores to a simplex with floor .00002. Correct the residual through an invertible accepted block.
- **Outcome** CONDITIONAL. QC5 realizes a collision while preserving the old grouped data and exact rejection.
- **Why it stops** The rival lies outside the all-input ball. Necessity of two probes for this particular grouping among LF4 processors is open.
- **Reopens if** A deterministic constraint or an additional probe is imposed.
- **Where** [CALIBRATION](../03-research/phase-032-three-packets/CALIBRATION.md), [checks/calibration](../03-research/phase-032-three-packets/checks/calibration.py), [experiments/calibration](../03-research/phase-032-three-packets/experiments/calibration.txt).

### 032-22 — Span-only certification

- **Target** What does independent probe sampling establish?
- **Idea** Compare each empirical law with the predicted law by subset tests. Apply a union bound before inversion.
- **Outcome** CONDITIONAL. QC6 bounds false certification of K below 14 on the span.
- **Why it stops** It does not certify continuum rejection.
- **Reopens if** A trusted joint preparation or finite-error protocol changes.
- **Where** [CALIBRATION](../03-research/phase-032-three-packets/CALIBRATION.md).

### 032-23 — Pauli problem precedents

- **Target** Is marginal reconstruction automatically equivalent to complete tomography?
- **Idea** Search Pauli partners, subspaces, phase retrieval, coherence masks and shifted autocorrelation. Compare mixed-state and pure-state information.
- **Outcome** CITED. QA32g–i give counterexamples and precedents for the component arguments.
- **Why it stops** Exact priority of the full restricted result is open.
- **Reopens if** A more specific comparison or independent audit is available.
- **Where** [bibliography/MARGINALS](../03-research/phase-032-three-packets/bibliography/MARGINALS.md), [DESIGN](../03-research/phase-032-three-packets/DESIGN.md).

### 032-24 — Two marginal pairs

- **Target** Do the separate target distributions force full rank?
- **Idea** Use six centered spectral features and independence of exponential polynomials. Separate the two population changes by one complex Fourier shift with opposite phase slopes.
- **Outcome** PROVED. QM2 shows either pair identifies all states of the three templates for positive scales.
- **Why it stops** A nonnegative envelope and the two specified spectral phases matter.
- **Reopens if** A wider packet family or a different dispersion is supplied.
- **Where** [MARGINALS](../03-research/phase-032-three-packets/MARGINALS.md).

### 032-25 — Stability of marginal recovery

- **Target** Do useful finite bounded tests exist for both pairs?
- **Idea** Check the moment covariance and two shift matrices. Bound the operator reconstruction error and quantize each bounded feature.
- **Outcome** CONDITIONAL. QM3–4 give trace distance at most 20 times the larger marginal variation and finite-resolution stability.
- **Why it stops** Physical acceptance windows can truncate the ideal laws.
- **Reopens if** A finite cutoff, clock or blur law is fixed.
- **Where** [MARGINALS](../03-research/phase-032-three-packets/MARGINALS.md), [checks/marginals](../03-research/phase-032-three-packets/checks/marginals.py), [experiments/marginals](../03-research/phase-032-three-packets/experiments/marginals.txt).

### 032-26 — Balanced affine rival

- **Target** Does the paired identification survive a change of dispersion?
- **Idea** Balance affine phases around a real even packet. Use conjugate combinations with the same spectral and transformed intensities.
- **Outcome** NO-GO. QM5 gives distinct rays with identical laws for each pair.
- **Why it stops** This known symmetry does not persist for the present quadratic phases.
- **Reopens if** The phase or envelope symmetry changes.
- **Where** [MARGINALS](../03-research/phase-032-three-packets/MARGINALS.md), [bibliography/MARGINALS](../03-research/phase-032-three-packets/bibliography/MARGINALS.md).

### 032-27 — Positive decoding

- **Target** How much of this reconstruction can be realized by honest joint samples?
- **Idea** Require an ordinary stochastic rule for a pair of coordinates after each report. Compare its positive marginals with the signed linear inversion at fixed white noise.
- **Outcome** OPEN. QF1 and QM2 solve different decision and reconstruction tasks.
- **Why it stops** The positive processing threshold has not been tested.
- **Reopens if** Specify target blur and require a sample from each retained incident report.
- **Where** [FRAME](../03-research/phase-032-three-packets/FRAME.md), [MARGINALS](../03-research/phase-032-three-packets/MARGINALS.md), [FINAL-MEMO](../03-research/phase-032-three-packets/FINAL-MEMO.md).

### 033-1 — Positive marginals

- **Target** Can the 032-27 decoder sample marginals with the prescribed blur?
- **Idea** Fix noise at the mixed-state law. Invert each marginal on the minimal parent and couple positive rows independently.
- **Outcome** PROVED. SD1 gives the sharp reciprocal support cost for any finite list.
- **Why it stops** It fixes a minimal parent.
- **Reopens if** A parent has redundant effects.
- **Where** [DUAL](../03-research/phase-033-single-shot/DUAL.md), [DESIGN](../03-research/phase-033-single-shot/DESIGN.md).

### 033-2 — Signed coordinates

- **Target** Is the finite dual or noise remedy original?
- **Idea** Check MIC coefficients and classical simulation theorems. Compare noise conventions and dimensional hypotheses.
- **Outcome** CITED. SD0 identifies published finite coefficients and a noise remedy.
- **Why it stops** Trace weights need not be equal.
- **Reopens if** An exact earlier continuous or device-specific formula is located.
- **Where** [bibliography/PRIORITY](../03-research/phase-033-single-shot/bibliography/PRIORITY.md), [DUAL](../03-research/phase-033-single-shot/DUAL.md).

### 033-3 — Simplex

- **Target** What structure survives reparametrization?
- **Idea** Use trace-normalized directions. Reconstruct their unique barycentric coordinates.
- **Outcome** PROVED. SD2 gives centered simplex containment and recovers the qubit sphere case.
- **Why it stops** Redundant parents can require integral constraints.
- **Reopens if** The receiver changes.
- **Where** [DUAL](../03-research/phase-033-single-shot/DUAL.md).

### 033-4 — Spectral metric

- **Target** Can the free spectral laws be used without the Gram correction?
- **Idea** Compress each evaluation to the given span. Compare its mass on the span projector and the signed dual.
- **Outcome** PROVED. SD3 needs the inverse Gram metric and gives one common spectral curve.
- **Why it stops** Conjugate directions require further tests.
- **Reopens if** The dispersion or packet family changes.
- **Where** [DUAL](../03-research/phase-033-single-shot/DUAL.md).

### 033-5 — All-ray bound

- **Target** Does a universal positivity test give the sharp cost on the packets?
- **Idea** Use rational leading minors for all directions. Compare with the restricted support tests.
- **Outcome** NO-GO. SVC1 gives universal cost above 24.0177 and both actual costs below 23.644.
- **Why it stops** The most negative ray is inaccessible.
- **Reopens if** A target reaches the minimizing eigenspace.
- **Where** [CERTIFICATE](../03-research/phase-033-single-shot/CERTIFICATE.md).

### 033-6 — Exploratory grids

- **Target** Which row and argument might force a negative probability?
- **Idea** Scan the two Fourier ranges and spectral band. Refine the dominant near peaks.
- **Outcome** NUMERICAL. SVC1 selects row 7 near 5.368 and minus 14.481.
- **Why it stops** Grids do not bound omitted tails.
- **Reopens if** The table is changed.
- **Where** [CERTIFICATE](../03-research/phase-033-single-shot/CERTIFICATE.md).

### 033-7 — Position tail

- **Target** Does a simple exponential contour estimate force the desired ratio?
- **Idea** Bound both endpoint contributions separately. Keep the hyperbolic cosine average when the crude estimate fails.
- **Outcome** PROVED. ST1 replaces the crude .353 ratio guarantee by a bound above .4 at 64 and beyond.
- **Why it stops** The endpoint comparison uses the stated envelope.
- **Reopens if** A different envelope is proposed.
- **Where** [TAILS](../03-research/phase-033-single-shot/TAILS.md).

### 033-8 — Common time zeros

- **Target** Do the simultaneous cosine zeros invalidate a normalized curve?
- **Idea** Test the translated column at all remaining odd half multiples. Bound the rest vertically beyond 320.
- **Outcome** NUMERICAL. ST2 excludes common zeros with 204 finite tests and a tail estimate.
- **Why it stops** The phase 32 is fixed.
- **Reopens if** The phase is changed.
- **Where** [TAILS](../03-research/phase-033-single-shot/TAILS.md), [experiments/tails](../03-research/phase-033-single-shot/experiments/tails.txt).

### 033-9 — Tail closure

- **Target** Can the tails be replaced by one point?
- **Idea** Derive the endpoint asymptotics and keep the recurring phase. Enclose the compact part and the limit set separately.
- **Outcome** PROVED. ST3 adds a projective circle and gives a convergent support algorithm.
- **Why it stops** Requires nonvanishing and computable inputs.
- **Reopens if** The aperture has more endpoints or common zeros.
- **Where** [TAILS](../03-research/phase-033-single-shot/TAILS.md).

### 033-10 — Cone multiplier

- **Target** Can both tails and both spectral targets clear cost 23 for row 7?
- **Idea** Subtract a nonnegative diagonal form on the cone. Try multipliers seven and ten.
- **Outcome** NUMERICAL. SVC1 gives a negative determinant at seven and all positive minors at ten.
- **Why it stops** Only the cone is certified.
- **Reopens if** The support leaves this cone.
- **Where** [CERTIFICATE](../03-research/phase-033-single-shot/CERTIFICATE.md).

### 033-11 — Polynomial sign

- **Target** Can a violation occur between sampled arguments?
- **Idea** Integrate Taylor coefficients on certified panels. Subdivide real polynomials and test a negative point on each axis.
- **Outcome** NUMERICAL. SVC1 brackets both optima with 81 and 153 leaves and strict opposing witnesses.
- **Why it stops** The table is rounded.
- **Reopens if** Tighter input precision is available.
- **Where** [CERTIFICATE](../03-research/phase-033-single-shot/CERTIFICATE.md), [experiments/visibility](../03-research/phase-033-single-shot/experiments/visibility.txt).

### 033-12 — Nominal transfer

- **Target** How far can the true nominal optimum move?
- **Idea** Correct the impulse trace and propagate its report residual. Include the inverse Gram perturbation.
- **Outcome** NUMERICAL. SVC2 and SVC2a allow .000010 in cost independently of the target ray.
- **Why it stops** No calibration drift is included.
- **Reopens if** The rounding model changes.
- **Where** [CERTIFICATE](../03-research/phase-033-single-shot/CERTIFICATE.md).

### 033-13 — Calibration

- **Target** Is one fixed exact decoder enough for uncertain electronics?
- **Idea** Compare a small common replacement against the nominal map. Bound the dual drift for known recalibration.
- **Outcome** CONDITIONAL. SVC3 guarantees .0415 after recalibration and rules out fixed exact positive visibility throughout the ball.
- **Why it stops** The guarantee is conservative.
- **Reopens if** A structured calibration model is specified.
- **Where** [CERTIFICATE](../03-research/phase-033-single-shot/CERTIFICATE.md).

### 033-14 — Replacement rule

- **Target** What hidden replacement can preserve full visibility?
- **Idea** Transform all dual costs by the affine inverse. At a maximizing direction test the unique limiting row.
- **Outcome** PROVED. SL1 forces that symbol and gives a sharp retention ratio.
- **Why it stops** Uniqueness matters.
- **Reopens if** More rows share equality.
- **Where** [LOSS](../03-research/phase-033-single-shot/LOSS.md).

### 033-15 — Identical distances

- **Target** Do all pairwise report distances determine the threshold?
- **Idea** Fix retention and compare replacement by 7 with the mixed-state law. Use all-ray tests on the nonlimiting rows.
- **Outcome** NO-GO. SL2 preserves both thresholds at .83 for one law while the other multiplies them by .83.
- **Why it stops** The laws differ in their offsets.
- **Reopens if** An invariant includes the offset or the whole experiment.
- **Where** [LOSS](../03-research/phase-033-single-shot/LOSS.md).

### 033-16 — Spatial substitution

- **Target** Does replacement by 7 still work at four fifths?
- **Idea** Use equal spectral moduli and extend spatial blocks to 224. Test the shifted tail against a separate cone.
- **Outcome** NUMERICAL. SL2 certifies all other costs below 23.500015 with 1081 additional finite leaves.
- **Why it stops** This certificate controls the spatial task.
- **Reopens if** The retention or model changes.
- **Where** [LOSS](../03-research/phase-033-single-shot/LOSS.md), [CERTIFICATE](../03-research/phase-033-single-shot/CERTIFICATE.md).

### 033-17 — Temporal substitution

- **Target** Can any hidden replacement at four fifths retain the temporal threshold?
- **Idea** Test row 4 at a rare Fourier argument. Combine its loss with the penalty at row 7 for changing the replacement law.
- **Outcome** NUMERICAL. SL2 forces temporal cost above 23.678 and constructs one below 24.721.
- **Why it stops** The best common replacement is not numerically identified.
- **Reopens if** An optimum or tighter tradeoff is needed.
- **Where** [LOSS](../03-research/phase-033-single-shot/LOSS.md).

### 033-18 — Erasure symbol

- **Target** Does a flag suffice if erased shots still need both labels?
- **Idea** Apply common submeasure minorization separately to both marginal rows. Add the slack accumulated on the central time interval.
- **Outcome** NUMERICAL. SL3–4 restore both original thresholds with a tenth symbol at .8.
- **Why it stops** Physical heralding is assumed downstream.
- **Reopens if** A different erasure mechanism is specified.
- **Where** [LOSS](../03-research/phase-033-single-shot/LOSS.md).

### 033-19 — Free lower

- **Target** What if the parent is unconstrained?
- **Idea** Integrate the known shifted square against both trace measures. Compare zero shift with the optimized shift.
- **Outcome** PROVED. SF1 improves 5/8 to at least (1+sqrt(17))/8. Identical observables refute universal equality.
- **Why it stops** No unrestricted optimizer for these packets follows.
- **Reopens if** A better parent is constructed.
- **Where** [FREE](../03-research/phase-033-single-shot/FREE.md), [bibliography/FREE](../03-research/phase-033-single-shot/bibliography/FREE.md).

### 033-20 — Endpoint

- **Target** Could perfect visibility be compatible?
- **Idea** Use domination by the rank-one spectral marginal. Test the equal spectra of the three templates.
- **Outcome** NO-GO. SF1 excludes perfect visibility via identical spectral laws and different conjugate laws.
- **Why it stops** This argument alone gives no numeric gap.
- **Reopens if** The marginals change rank.
- **Where** [FREE](../03-research/phase-033-single-shot/FREE.md).

### 033-21 — Guessing witness

- **Target** Can one bound arbitrary continuous parents with a finite test?
- **Idea** Pair the spectral density with a label guess from the other coordinate. Use the exact Gram correction and a two-projector norm.
- **Outcome** PROVED. SF2 gives the three-label upper bound even for singular joint laws.
- **Why it stops** Depends on an attainable guess.
- **Reopens if** A sharper guess or witness is available.
- **Where** [FREE](../03-research/phase-033-single-shot/FREE.md).

### 033-22 — Window choice

- **Target** How large is the exclusion gap?
- **Idea** Integrate three disjoint Fourier windows. Scan alternative spatial boundaries after the first split.
- **Outcome** NUMERICAL. SF2a improves the spatial ceiling from .701653 to .692244 and obtains .688904 for time.
- **Why it stops** Binning is not proved optimal.
- **Reopens if** A stronger measurable selector is certified.
- **Where** [FREE](../03-research/phase-033-single-shot/FREE.md), [experiments/free](../03-research/phase-033-single-shot/experiments/free.txt).

### 033-23 — Positive repair

- **Target** Can finite joint tables give rigorous two-sided continuum bounds?
- **Idea** Check the failed naive lift to averaged directions. Add positive missing measures and a noise budget to restore the exact marginals.
- **Outcome** PROVED. SF3 encloses the attained optimum by a converging sequence of finite programs.
- **Why it stops** There is no practical runtime estimate.
- **Reopens if** Effective rates or sharper numbers are needed.
- **Where** [FREE](../03-research/phase-033-single-shot/FREE.md).

### 033-24 — Finite obstruction

- **Target** Do accessible bins already force negative rows?
- **Idea** Integrate the polynomial coefficients on selected intervals. Evaluate the seventh dual at visibility .043.
- **Outcome** NUMERICAL. SEV1 rejects both selected bins at that visibility.
- **Why it stops** Finite bins do not attain the exact ceiling.
- **Reopens if** A different coarse detector is specified.
- **Where** [TRIAL](../03-research/phase-033-single-shot/TRIAL.md).

### 033-25 — Electronic test

- **Target** Can the prediction be checked with finite precision?
- **Idea** Round the stochastic maps to 20 bits and apply them to the physical reports. Separate distributional calibration from counting error.
- **Outcome** CONDITIONAL. SEV2 predicts three gaps above .015 with specified controls.
- **Why it stops** No laboratory data or priority approval.
- **Reopens if** Independent experimental results arrive.
- **Where** [TRIAL](../03-research/phase-033-single-shot/TRIAL.md), [experiments/visibility](../03-research/phase-033-single-shot/experiments/visibility.txt).

### 033-26 — Full record

- **Target** How much simultaneous contrast survives if the same electronic readout retains all 8625 bright cell labels and the common rejection instead of the nine-symbol grouping?
- **Idea** Keep every accepted cell with its existing setting and keep all failures together. Replace the unique inverse by a normalized family of positive marginal kernels.
- **Outcome** OPEN. The reader restriction and the quantum parent comparison leave a wide interval.
- **Why it stops** The raw record has many dependent effects.
- **Reopens if** Require the ungrouped raw record at the same coherent resource budget.
- **Where** [DUAL](../03-research/phase-033-single-shot/DUAL.md), [FREE](../03-research/phase-033-single-shot/FREE.md).

### 033-27 — Deterministic control audit

- **Target** Can the three positive signs certify the proposed sampling rule?
- **Idea** Compare the single report 4 with the three gaps. Test the absolute rate on f against all deterministic subsets, controlling the two smallest weights separately.
- **Outcome** NO-GO. SEV3 gives a sign impostor and an absolute probability gap over .020 from every fixed subset.
- **Why it stops** The additional SEV4 control constrains deterministic functions of only the public nine labels.
- **Reopens if** The observer can use a clock, memory or hidden cells.
- **Where** [TRIAL](../03-research/phase-033-single-shot/TRIAL.md), [FINAL-MEMO](../03-research/phase-033-single-shot/FINAL-MEMO.md).

### 034-1 — Historical comparison

- **Target** Is the order criterion prior work?
- **Idea** Trace the barycentric order and comparison of experiments. Check the distinction between binary and common assignments.
- **Outcome** CITED. QA34a–c give the classical precedents.
- **Why it stops** The finite electronic constants require separate work.
- **Reopens if** A closer theorem with the same apparatus or lifting cost is located.
- **Where** [bibliography/PRIORITY](../03-research/phase-034-full-record/bibliography/PRIORITY.md).

### 034-2 — Complete record

- **Target** What order determines the exact threshold?
- **Idea** Use the labels made available by 033-26. Couple normalized directions at their prescribed masses and disintegrate.
- **Outcome** PROVED. ROA1 gives an attained convex-order threshold for each pair.
- **Why it stops** It has infinitely many tests.
- **Reopens if** A different noise center or state domain is required.
- **Where** [ORDER](../03-research/phase-034-full-record/ORDER.md).

### 034-3 — Surviving directions

- **Target** Can checking the hull alone replace the order?
- **Idea** Retain one in a thousand records with an independent flag. Compare a spectral event before and after that change.
- **Outcome** NO-GO. ROA4 preserves the hull at .041 while the actual threshold is at most pi/2000.
- **Why it stops** This is a control with a changed parent.
- **Reopens if** The question concerns tightness for the unmodified LF4 alone.
- **Where** [ORDER](../03-research/phase-034-full-record/ORDER.md).

### 034-4 — Mass within bins

- **Target** How can a binned solution give continuous rows?
- **Idea** Spreading the bin mass uniformly generally misses the internal direction. Add a centered section with a common reserve and control moment residuals.
- **Outcome** PROVED. ROA2–3 bound the extra reciprocal visibility by the direction allowance plus twice the residual tolerance.
- **Why it stops** Small bin masses demand precision.
- **Reopens if** A quantitative complexity bound is required.
- **Where** [ORDER](../03-research/phase-034-full-record/ORDER.md).

### 034-5 — Tail and rank

- **Target** Can missing zeros or infinite tails prevent convergence?
- **Idea** Partition both tails by phase and enclose the endpoints. Run rank and kernel tests together.
- **Outcome** PROVED. ROA3 gives converging two-sided bounds including the rank-deficient case.
- **Why it stops** The result assumes the specified computable target.
- **Reopens if** The spectral band, oscillatory endpoints or tomography premise changes.
- **Where** [ORDER](../03-research/phase-034-full-record/ORDER.md).

### 034-6 — Uniform section

- **Target** How costly is section repair after drift?
- **Idea** Repeat the old inverse over raw cells. Contract drift under grouping before correcting the inverse.
- **Outcome** CONDITIONAL. ROA3a permits 72 times projector diameter at known .0005 raw error.
- **Why it stops** The bound need not be the best constant.
- **Reopens if** The cost of binning becomes decisive.
- **Where** [ORDER](../03-research/phase-034-full-record/ORDER.md).

### 034-7 — Fixed responses in prior work

- **Target** Is there already a separation between fixed states and context-dependent sampling?
- **Idea** Check effect representations and channel conversion. Trace the Haar parent and depolarization bounds.
- **Outcome** CITED. QH34a–c establish qualitative precedents including a common continuous parent.
- **Why it stops** Priority for the finite test is unresolved.
- **Reopens if** A closer finite fixed-parent theorem is identified.
- **Where** [bibliography/CHANNEL](../03-research/phase-034-full-record/bibliography/CHANNEL.md).

### 034-8 — State for every report

- **Target** What is the exact universal state-response program?
- **Idea** Equate the eight traceless coordinates for every input. Separate the attainable moments along the depolarization direction.
- **Outcome** PROVED. RCH1 gives an attained primal value and equal dual infimum.
- **Why it stops** One response must serve every measurement.
- **Reopens if** The decoder class changes.
- **Where** [CHANNEL](../03-research/phase-034-full-record/CHANNEL.md).

### 034-9 — Imaginary slope

- **Target** Did the first coordinate conversion give the requisite moment identity?
- **Idea** Compare the 10 term against the full inverse congruence. Inspect the complex conjugations.
- **Outcome** NO-GO. A wrong conjugation left a residual near .01784 and was corrected in RCH3. A separate 36-state transfer audit checks the repair.
- **Why it stops** The first conversion is algebraically incorrect.
- **Reopens if** never.
- **Where** [CHANNEL](../03-research/phase-034-full-record/CHANNEL.md), [checks/SEARCH](../03-research/phase-034-full-record/checks/SEARCH.md), [audit](../03-research/phase-034-full-record/checks/README.md#coordinate-transfer-audit).

### 034-10 — Frozen scores

- **Target** Can the numerical search certify a universal reader?
- **Idea** Fit a smoothed support function after the conversion fix. Freeze the score and test the matrices with integers independent of optimizer accuracy.
- **Outcome** NUMERICAL. RCH3 with RCH2 bounds the optimum between .08741578 and .08741630.
- **Why it stops** This does not bound measurement-dependent sampling from above.
- **Reopens if** A tighter response-state value is needed.
- **Where** [CHANNEL](../03-research/phase-034-full-record/CHANNEL.md), [checks/SEARCH](../03-research/phase-034-full-record/checks/SEARCH.md), [experiments/channel](../03-research/phase-034-full-record/experiments/channel.txt).

### 034-11 — Exact normalization

- **Target** How is the computed moment error removed?
- **Idea** Recenter the preliminary vectors. Invert the slope block and contract to cover the positivity loss.
- **Outcome** PROVED. RCH2 repairs the responses at the stated margin.
- **Why it stops** A known response is required.
- **Reopens if** A nonaffine perturbation is specified.
- **Where** [CHANNEL](../03-research/phase-034-full-record/CHANNEL.md).

### 034-12 — Fixed drift

- **Target** How much remains with measured calibration changes?
- **Idea** Bound the bias and slope errors on signed inputs. Apply the repair to the corrected nominal states.
- **Outcome** CONDITIONAL. RCH4 guarantees .0837 for known uniform .0005 raw TV.
- **Why it stops** The former grouped tolerance alone does not suffice.
- **Reopens if** A different raw tolerance or uncertainty set is measured.
- **Where** [CHANNEL](../03-research/phase-034-full-record/CHANNEL.md).

### 034-13 — Pair correction

- **Target** Can the requested measurement enter the row law?
- **Idea** Transfer probability between pairs of target directions. Use an inverse weighted by both conditional densities.
- **Outcome** PROVED. RPA1 adds a uniform amount under its spectral condition without changing any row mass.
- **Why it stops** The condition needs a continuum check.
- **Reopens if** The pair inverse or gain bound is to be sharpened.
- **Where** [PAIR](../03-research/phase-034-full-record/PAIR.md).

### 034-14 — Uncorrected symmetric square

- **Target** Does the simplest tensor lower bound certify the condition?
- **Idea** Test the full matrix after subtracting a millionth. Inspect exact leading pivots.
- **Outcome** NO-GO. The direct test passed 51 pivots before failure.
- **Why it stops** It tests more vectors than required.
- **Reopens if** The baseline score or tensor changes.
- **Where** [PAIR](../03-research/phase-034-full-record/PAIR.md), [experiments/channel](../03-research/phase-034-full-record/experiments/channel.txt).

### 034-15 — Real factor

- **Target** Can the failed tensor test be relaxed exactly on its intended inputs?
- **Idea** Add a difference under partial transposition on the real block. Contract on a real vector then use symmetric mass.
- **Outcome** PROVED. RPA2 converts one positive matrix into a uniform lower bound for every pair.
- **Why it stops** This condition is sufficient only.
- **Reopens if** A necessity result or another dimension is required.
- **Where** [PAIR](../03-research/phase-034-full-record/PAIR.md).

### 034-16 — Shifted certificate

- **Target** Does this device beat every universal state table?
- **Idea** Freeze a regularized inverse multiplier and verify exact integer minors. Transfer errors for weights and repaired responses separately.
- **Outcome** NUMERICAL. RPA3 passes all 54 pivots and attains .08761578 for each pair.
- **Why it stops** The small additional gap is nominal.
- **Reopens if** A robust separation or sharper gain is required.
- **Where** [PAIR](../03-research/phase-034-full-record/PAIR.md), [experiments/channel](../03-research/phase-034-full-record/experiments/channel.txt).

### 034-17 — Population contrast

- **Target** Does exchanging delayed populations give a useful spectral ceiling?
- **Idea** Take the difference of their input densities. Compare the two unconditioned output laws.
- **Outcome** NO-GO. The raw TV is about .31661038 with zero spectral contrast.
- **Why it stops** The spectral densities coincide.
- **Reopens if** A different envelope is used.
- **Where** [UPPER](../03-research/phase-034-full-record/UPPER.md), [experiments/upper](../03-research/phase-034-full-record/experiments/upper.txt).

### 034-18 — Spectral decision

- **Target** Can a single contrast bound all stochastic rules?
- **Idea** Compare best raw actions with fixed selected spectral cells. Test the imaginary unit and rounded direction before refining QL1 to 1600 bins.
- **Outcome** NUMERICAL. RU1–2 give .228871 for both pairs against .230982 and .228875 for the controls.
- **Why it stops** This is a necessary test only.
- **Reopens if** A stronger signed direction or selector is found.
- **Where** [UPPER](../03-research/phase-034-full-record/UPPER.md), [experiments/upper](../03-research/phase-034-full-record/experiments/upper.txt).

### 034-19 — Biased decisions

- **Target** Can a binary bias improve the ceiling?
- **Idea** Rotate the initial scores. Tie at rejection and re-evaluate all labels.
- **Outcome** NUMERICAL. The retained biased trial gives .229014.
- **Why it stops** Weaker than 034-18.
- **Reopens if** A better verified binary menu is available.
- **Where** [UPPER](../03-research/phase-034-full-record/UPPER.md), [experiments/upper](../03-research/phase-034-full-record/experiments/upper.txt).

### 034-20 — Reduced search

- **Target** Do menus suggested by grouping or sampling beat the binary ceiling?
- **Idea** Check 2, 6, 12 and 16 actions on all cells. Compare with the apparent .17 and .212 estimates and the unstable full update.
- **Outcome** NO-GO. Corrected bounds .229026, .229679, .230257, .230743 and .593973 do not improve 034-18.
- **Why it stops** The approximations misprice the raw best reply.
- **Reopens if** An independently certified menu improves the full test.
- **Where** [UPPER](../03-research/phase-034-full-record/UPPER.md), [experiments/upper](../03-research/phase-034-full-record/experiments/upper.txt).

### 034-21 — Upper drift

- **Target** What ceiling survives measured raw error?
- **Idea** Bound signed law changes by trace norms. Charge score ranges before optimizing the response.
- **Outcome** CONDITIONAL. RU3 gives .230561 at uniform .0005 raw TV.
- **Why it stops** The old grouped tolerance is insufficient.
- **Reopens if** The physical error model changes.
- **Where** [UPPER](../03-research/phase-034-full-record/UPPER.md).

### 034-22 — Digital events

- **Target** Can the gain be tested without continuous output electronics?
- **Idea** Contract the uncorrected shrunken states against three integrated events. Round each threshold to a 20-bit coin.
- **Outcome** NUMERICAL. RTE1 gives .08 visibility within .000002 nominal probability per event.
- **Why it stops** Only three events are tested.
- **Reopens if** Another event or digital tolerance is specified.
- **Where** [TRIAL](../03-research/phase-034-full-record/TRIAL.md), [experiments/channel](../03-research/phase-034-full-record/experiments/channel.txt).

### 034-23 — Blind grouped control

- **Target** Can ordinary preparations exclude all rules on the old grouping?
- **Idea** Decompose its seventh dual into fifteen probes. Use signed weights on observed frequencies.
- **Outcome** PROVED. RTE2 gives a nonnegative nominal score for every stochastic event on those labels.
- **Why it stops** Other groupings can evade the test.
- **Reopens if** The grouping or probe set changes.
- **Where** [TRIAL](../03-research/phase-034-full-record/TRIAL.md).

### 034-24 — Trial separation

- **Target** Does the score withstand the stated errors?
- **Idea** Bound calibration shift and finite threshold errors. Test both axes and both arms at a common cutoff.
- **Outcome** CONDITIONAL. RTE3 gives family error below .0000022 with 500000 launches per probe per pair under its assumptions.
- **Why it stops** There are no experimental counts.
- **Reopens if** A calibrated count record or measured error budget is available.
- **Where** [TRIAL](../03-research/phase-034-full-record/TRIAL.md).

### 034-25 — Classical storage

- **Target** What is the smallest output alphabet that preserves .08 single-shot visibility for both pairs with the same coherent controls, separate rejection and calibrated raw error allowance?
- **Idea** Allow a redesigned compression of these cells before either pair is requested. Compare achievable codes with a lower bound valid for every admissible code.
- **Outcome** OPEN. The comparison to one old table leaves the minimum unresolved.
- **Why it stops** Full labels cost 14 fixed-width bits and the old four-bit table alone cannot imply a size converse.
- **Reopens if** The output budget becomes the design variable with a specified calibration and rejection convention.
- **Where** [DESIGN](../03-research/phase-034-full-record/DESIGN.md), [ORDER](../03-research/phase-034-full-record/ORDER.md), [TRIAL](../03-research/phase-034-full-record/TRIAL.md).

### 034-26 — Shared effect in two measurements

- **Target** Does the normalized sampler reproduce the same marginal for a common projector in two bases?
- **Idea** As a finite audit of 034-16, integrate each pair correction directly. Compare conditional probabilities and all affine coefficients before and after summing the raw responses.
- **Outcome** NUMERICAL. RPA4 finds a conditional difference above .0036 and coefficient differences below 1e-12.
- **Why it stops** Two three-outcome measurements provide a finite control only.
- **Reopens if** A different sampler or shared effect calls for another direct check.
- **Where** [Direct comparison](../03-research/phase-034-full-record/checks/README.md#supplementary-comparison-of-one-shared-effect), [proof](../03-research/phase-034-full-record/PAIR.md).

### 035-1 — Reporting precedents

- **Target** Which outcome counts and comparison criteria are established?
- **Idea** Trace informational completeness and nested simplex conditions. Compare common parents, assistance and classical communication.
- **Outcome** CITED. QA35a–d identify precedents and distinguish the information constraints.
- **Why it stops** They do not determine the fixed robust threshold.
- **Reopens if** A matching apparatus or robustness theorem is identified.
- **Where** [bibliography/PRIORITY](../03-research/phase-035-alphabet/bibliography/PRIORITY.md).

### 035-2 — Rank versus visibility

- **Target** Does the earlier tomography minimum settle .08?
- **Idea** Trigger 034-25 by making the alphabet variable before the request and drift. Contrast QM2 with the earlier sampler.
- **Outcome** NO-GO. Rank excludes fewer than nine, but the old nine labels cannot reach .08.
- **Why it stops** This control addresses only one table.
- **Reopens if** A new grouping or all-table converse is specified.
- **Where** [DESIGN](../03-research/phase-035-alphabet/DESIGN.md), [LOWER](../03-research/phase-035-alphabet/LOWER.md).

### 035-3 — Warm start

- **Target** Can the earlier bright table be tuned directly?
- **Idea** Minimize a smoothed maximum on projected stochastic rows. Recheck the winner on a denser set.
- **Outcome** NUMERICAL. An early warm start reached a sampled cost near 14.95 before further tail screening.
- **Why it stops** This exceeds 12.5 and misses directions.
- **Reopens if** A genuinely different initialization or objective is available.
- **Where** [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md).

### 035-4 — Multiple nine-message starts

- **Target** Can the warm-start obstruction be avoided?
- **Idea** Whiten seven bright features and seed angular or random centers. Project the updates onto the row simplices.
- **Outcome** NUMERICAL. The first 266-start search suggested costs around 13.4.
- **Why it stops** The uniform grid is inadequate.
- **Reopens if** Time nodes near common zeros and far tails can be covered independently.
- **Where** [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md), [SPECTRA](../03-research/phase-035-alphabet/SPECTRA.md).

### 035-5 — Missed directions

- **Target** Does the original search grid price the continuous tasks?
- **Idea** Sample closer to shared temporal zeros. Compare finite and limiting tail rays with intermediate exterior frequencies.
- **Outcome** NO-GO. A larger row cost near minus 536 escaped the initial window and near-zero peaks moved.
- **Why it stops** Finite samples cannot give the required uniform guarantee.
- **Reopens if** never.
- **Where** [SPECTRA](../03-research/phase-035-alphabet/SPECTRA.md), [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md).

### 035-6 — Expanded nine-label search

- **Target** What is a credible nine-label candidate with broader screening?
- **Idea** Correct the initially coarse refit and include near-zero directions. Compare randomized, largest-entry and four further refined candidates.
- **Outcome** NUMERICAL. Seed 407 in the expanded search gave sampled cost around 13.256 against 13.77 after hard assignment.
- **Why it stops** The screen alone remains insufficient.
- **Reopens if** The full continuum and calibration test is available.
- **Where** [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md), [NINE](../03-research/phase-035-alphabet/NINE.md).

### 035-7 — Tenth affine response

- **Target** Can one more row improve affine responses?
- **Idea** Augment the response matrix by one null direction. Optimize the affine section with the table.
- **Outcome** NUMERICAL. The sampled costs around 12.7 failed to supply a robust .08 demonstration.
- **Why it stops** Forcing a common affine rule can lose freedom.
- **Reopens if** The direction-dependent null component is allowed.
- **Where** [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md), [ASSIGNMENT](../03-research/phase-035-alphabet/ASSIGNMENT.md).

### 035-8 — Interval criterion

- **Target** Which constraint is missing in a directional test?
- **Idea** Project the density constraints onto the only free scalar. Interpolate its two endpoints with a common weight.
- **Outcome** PROVED. ALT1 characterizes the positive sampler by opposite-sign tests and two integrals per law.
- **Why it stops** One-dimensional kernel and the trace blur are required.
- **Reopens if** More than one redundant message or another blur is used.
- **Where** [ASSIGNMENT](../03-research/phase-035-alphabet/ASSIGNMENT.md).

### 035-9 — Directional optimizer

- **Target** Does ignoring the integrated bounds work in practice?
- **Idea** Optimize just the paired upper costs. Test the resulting designs against each probability budget.
- **Outcome** NUMERICAL. Seed 602 had sampled cost 9.707 on directions but about 55.2 for one spectral budget.
- **Why it stops** This diagnostic is not a rigorous threshold for that table.
- **Reopens if** Integrated budgets become part of the objective.
- **Where** [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md).

### 035-10 — Mass-aware optimizer

- **Target** Can the previous budget failure be removed?
- **Idea** Add the roots of the six selected-envelope sums to the objective. Round seed 314 to a deterministic assignment and regenerate the full guide.
- **Outcome** NUMERICAL. ALT2 gives the ten rounded response rows and frozen lookup.
- **Why it stops** The table still needs positive continuous responses and a drift margin.
- **Reopens if** The apparatus coefficients or available message count change.
- **Where** [ASSIGNMENT](../03-research/phase-035-alphabet/ASSIGNMENT.md), [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md), [experiments/table](../03-research/phase-035-alphabet/experiments/table.txt).

### 035-11 — All finite windows

- **Target** Can small positive probabilities hide a sign violation?
- **Idea** Compute Fourier block coefficients by fixed-point FFT. Subdivide each polynomial until its sign is constant with a margin.
- **Outcome** NUMERICAL. ACS1 covers all 25 pairs with 971 spectral, 5142 position and 84224 time leaves.
- **Why it stops** This covers compact windows only.
- **Reopens if** The window or the test matrices change.
- **Where** [SPECTRA](../03-research/phase-035-alphabet/SPECTRA.md), [experiments/spectra](../03-research/phase-035-alphabet/experiments/spectra.txt).

### 035-12 — Exterior lines

- **Target** Do both oscillatory ends satisfy the sign conditions?
- **Idea** Deform each endpoint and control its Taylor remainder. Eliminate the relative phase before testing the polynomial inequalities.
- **Outcome** NUMERICAL. ACS2 certifies both tails from 768 in time and 250 in position.
- **Why it stops** The bounds use the specific dispersion and envelope.
- **Reopens if** The envelope or coefficient matrices change.
- **Where** [SPECTRA](../03-research/phase-035-alphabet/SPECTRA.md), [experiments/spectra](../03-research/phase-035-alphabet/experiments/spectra.txt).

### 035-13 — Transfer of direction tests

- **Target** Do the tests correspond to the tabulated apparatus?
- **Idea** Match the 25 arrays to a rational inverse and the printed overlaps. Transfer the maximum and bound each density by two weighted pair inequalities.
- **Outcome** NUMERICAL. ACS3 and ALT3 give pointwise feasibility at 11.12 and upper density 6.81.
- **Why it stops** No mass constraint follows from these comparisons.
- **Reopens if** The input precision or calibration convention changes.
- **Where** [SPECTRA](../03-research/phase-035-alphabet/SPECTRA.md), [ASSIGNMENT](../03-research/phase-035-alphabet/ASSIGNMENT.md), [experiments/assignment](../03-research/phase-035-alphabet/experiments/assignment.txt).

### 035-14 — Integrated normalization

- **Target** Do these particular intervals allow mean zero?
- **Idea** Interpolate the separate quadratic functions and use concavity of the minimum. Charge the tails against the missing total intensity.
- **Outcome** NUMERICAL. ALT4 gives a positive margin above .15 for each integral.
- **Why it stops** The proof uses the actual three-packet bandwidth.
- **Reopens if** New targets or threshold require different envelope bounds.
- **Where** [ASSIGNMENT](../03-research/phase-035-alphabet/ASSIGNMENT.md), [experiments/assignment](../03-research/phase-035-alphabet/experiments/assignment.txt).

### 035-15 — Recalibration

- **Target** Can every allowed drift be corrected?
- **Idea** Apply a right inverse to the response change. Mix toward the known marginal center to cover its possible negative part.
- **Outcome** CONDITIONAL. ALT5–6 give 1/12 at known uniform raw error .0005 using the same encoder.
- **Why it stops** Unknown drift gives output error instead of an exact inverse.
- **Reopens if** The drift class or calibration order changes.
- **Where** [ASSIGNMENT](../03-research/phase-035-alphabet/ASSIGNMENT.md).

### 035-16 — Unpriced converse

- **Target** Can support or eight-center iteration alone exclude nine labels?
- **Idea** Eliminate rejection and optimize the weighted trace. Compare independent supports with eight alternating centers.
- **Outcome** NO-GO. The numerical relaxations did not exclude .08, even at about 1.01 of the target trace.
- **Why it stops** Local maxima do not give a converse.
- **Reopens if** A verified uniform upper bound replaces local maximization.
- **Where** [LOWER](../03-research/phase-035-alphabet/LOWER.md).

### 035-17 — Prices

- **Target** Can a price per raw label give a uniform obstruction?
- **Idea** Subtract a common allocation price on each label before bounding each bright contribution separately. Charge eight copies of the same positive excess.
- **Outcome** PROVED. PL1 gives a necessary trace inequality in seven dimensions.
- **Why it stops** The maximizers may be mutually inconsistent as inverse columns.
- **Reopens if** Cross-column conditions enter the relaxation.
- **Where** [LOWER](../03-research/phase-035-alphabet/LOWER.md).

### 035-18 — Price at requested level

- **Target** Does this particular relaxation rule out .08?
- **Idea** Try adjusted prices and a per-vector inverse constraint. Compare coarse clipping with additional active half-spaces.
- **Outcome** NO-GO. The numerical ratio remained above one at 12.5, with no exclusion at .08.
- **Why it stops** Inadequate bound with these prices.
- **Reopens if** A stronger joint constraint or better witness is found.
- **Where** [LOWER](../03-research/phase-035-alphabet/LOWER.md).

### 035-19 — Exact clipping

- **Target** Does any strict ceiling follow at a neighboring level?
- **Idea** Lower the trial cost and clip a seven-dimensional box with outward-rounded cuts. Evaluate the convex score at all surviving vertices.
- **Outcome** NUMERICAL. PL2 gives cost above 12.125 for every stochastic nine-label encoder after checking 259276 vertices.
- **Why it stops** This leaves the target cost 12.5 possible.
- **Reopens if** A stronger price or joint constraint becomes available.
- **Where** [LOWER](../03-research/phase-035-alphabet/LOWER.md), [experiments/lower](../03-research/phase-035-alphabet/experiments/lower.txt).

### 035-20 — Calibration adversaries

- **Target** Can the nominal ceiling tighten under drift?
- **Idea** Try uniform depolarization before encoder selection. For a fixed code target the worst projector with a measure-and-prepare perturbation.
- **Outcome** PROVED. PL3 transfers the nominal obstruction to the respective .99925 and .999 formulas.
- **Why it stops** Both allow .08.
- **Reopens if** A sharper adversary or a smaller physical drift class is specified.
- **Where** [LOWER](../03-research/phase-035-alphabet/LOWER.md).

### 035-21 — Digital trial

- **Target** Can both guaranteed levels be tested with ordinary counts?
- **Idea** Solve the event and complement interval at each level. Round the midpoint to a 20-bit threshold.
- **Outcome** NUMERICAL. ALF1 gives a finite implementation with nominal error below .000002.
- **Why it stops** The finite marginals do not settle the continuous question.
- **Reopens if** Another bit depth or event is required.
- **Where** [TRIAL](../03-research/phase-035-alphabet/TRIAL.md), [experiments/assignment](../03-research/phase-035-alphabet/experiments/assignment.txt).

### 035-22 — Probe prediction

- **Target** Can the new encoding be distinguished from the previous four-bit design?
- **Idea** Use the fifteen normalized probe preparations. Charge the drift before processing and use a common blinded cutoff.
- **Outcome** CONDITIONAL. ALF2 bounds the four-comparison family error below .0000022 at one preselected visibility.
- **Why it stops** Only the specific old reader is the experimental control.
- **Reopens if** Calibrated count data become available.
- **Where** [TRIAL](../03-research/phase-035-alphabet/TRIAL.md).

### 035-23 — Nine-message certificate

- **Target** Can the updated nine-message table be certified on the continuum?
- **Idea** Retain 16-bit allocations after the expanded screen in 035-6. After the unscaled test exceeded the matrix guard, scale by .9 and rerun the sign and drift tests.
- **Outcome** CONDITIONAL. ALN1–2 give at least 1/14 with known recalibration.
- **Why it stops** The achieved value is below .08.
- **Reopens if** A different assignment or better certificate crosses the threshold.
- **Where** [NINE](../03-research/phase-035-alphabet/NINE.md), [checks/NINE-AUDIT](../03-research/phase-035-alphabet/checks/NINE-AUDIT.md).

### 035-24 — Joint determinant sign

- **Target** Can one keep every inverse identity under all drifts?
- **Idea** Use a lower bound on the singular values from QM4. Test a common orientation and all row replacements with a positive determinant floor.
- **Outcome** CONDITIONAL. ALG1 makes the robust minimum a signed decision at .08.
- **Why it stops** The sign has not been evaluated globally.
- **Reopens if** A computable enclosure or restricted cell argument is required.
- **Where** [ORIENTATION](../03-research/phase-035-alphabet/ORIENTATION.md).

### 035-25 — Finite enclosures

- **Target** Can this sign test be approximated without assuming an inverse margin from the search?
- **Idea** Use interior mixing to mesh the raw POVMs. Enclose directions and use separate affinity on each allocation row.
- **Outcome** PROVED. ALG2 gives converging bounds and a necessary finite-menu test.
- **Why it stops** Direct mesh sizes are prohibitive and exact equality need not terminate.
- **Reopens if** A practical subdivision or reduction of the active directions is available.
- **Where** [ORIENTATION](../03-research/phase-035-alphabet/ORIENTATION.md).

### 035-26 — Fixed-width bit threshold

- **Target** What part of the reporting cost is sharp even while the nine-label decision remains open?
- **Idea** Intersect the two constructive intervals with the rank and price obstructions. Convert total label counts to fixed-width fields and keep separate track of local storage.
- **Outcome** CONDITIONAL. ALB1 gives exactly four bits at .08 and exactly ten messages from .999/12.1255 to 1/12 under known recalibration of the preselected table.
- **Why it stops** Four bits cover either possible count at .08.
- **Reopens if** The coding convention, available side information or calibration class changes.
- **Where** [Corollary](../03-research/phase-035-alphabet/ORIENTATION.md), [cost accounting](../03-research/phase-035-alphabet/TRIAL.md).

### 035-27 — Coupled inverse columns

- **Target** Can the relaxation in 035-17 enforce a common column of the same inverse?
- **Idea** Reopen 035-17 by pricing the zero cross-responses to a shared anchor. Use the identity along a fixed direction to restrict that anchor to two caps.
- **Outcome** PROVED. ALG3 yields the finite vertex inequality with one set of multipliers across each anchor cell.
- **Why it stops** The inequality has not yet been made strict uniformly over both caps at 12.5.
- **Reopens if** A verified price system and covering of the caps, or tighter joint moment conditions, are available.
- **Where** [Coupled inequality](../03-research/phase-035-alphabet/ORIENTATION.md), [independent bound](../03-research/phase-035-alphabet/LOWER.md).

### 035-28 — Single anchors and separate volumes

- **Target** Do fixed trial columns or separately maximized volumes settle the robust sign?
- **Idea** Hold individual approximate columns fixed during the price search. Compare the result with separate determinant optimizations on the two sides.
- **Outcome** ARGUED. ALG4 finds no uniform inference from the exploratory controls and mixed anchor scores.
- **Why it stops** A support estimate at one point cannot bound every column in a cap. Independently maximizing determinants loses the pairing of encoder and inverse.
- **Reopens if** Certified bounds hold across all admissible anchor cells.
- **Where** [Screening limits](../03-research/phase-035-alphabet/ORIENTATION.md).

### 035-29 — Prior calibration comparisons

- **Target** Are the distance and visibility conventions precedented?
- **Idea** Compare operational distance, noisy targets and correction of aggregate detector statistics. Check the order of decisions in each case.
- **Outcome** CITED. ALR0 locates the definitions and separates aggregate mitigation from positive one-shot sampling.
- **Why it stops** No priority conclusion about the calibrated price certificate.
- **Reopens if** An equivalent fixed-encoder result or a dedicated priority survey becomes available.
- **Where** [bibliography/DRIFT](../03-research/phase-035-alphabet/bibliography/DRIFT.md), [bibliography/PRIORITY](../03-research/phase-035-alphabet/bibliography/PRIORITY.md).

### 035-30 — Price refinement without drift

- **Target** Does a better nominal witness settle the point left by 035-18?
- **Idea** Use the enlarged direction set and warm-started trace projections. Compare the change in the score with refinement of the cut list.
- **Outcome** ARGUED. ALR4 records a nominal score still near 1.00015 after 727 cuts.
- **Why it stops** The floating run reached a vertex budget with no strict upper certificate.
- **Reopens if** A calibrated direction-dependent constraint or a strict nominal witness becomes available.
- **Where** [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md), [LOWER](../03-research/phase-035-alphabet/LOWER.md).

### 035-31 — Raw replacement after a fixed encoder choice

- **Target** Can 035-20 exploit two arbitrary raw outcomes despite recalibration?
- **Idea** Replace the incoming-state perturbation by a binary measurement with selected raw labels. Maximize a difference divided by the exact calibration factor.
- **Outcome** PROVED. ALR1 prices the negative mass of each nominal dual using the extremes of the adapted scores.
- **Why it stops** Requires a fixed table and the full effective drift allowance.
- **Reopens if** The admissible binary replacements or the encoder order change.
- **Where** [ROBUST](../03-research/phase-035-alphabet/ROBUST.md), [LOWER](../03-research/phase-035-alphabet/LOWER.md).

### 035-32 — Per-direction calibration margins

- **Target** Can an adverse calibration shrink the outer set of every bright dual?
- **Idea** Price each direction by contrasts on traceless inputs. Compare axis probes, integer combinations and the last two coherences.
- **Outcome** PROVED. ALR2 supplies the positive shift in each PL1 constraint under the binary mixture.
- **Why it stops** The oscillation lower bound can depend on the chosen probes.
- **Reopens if** Additional contrasts or a different calibrated device change the achievable shifts.
- **Where** [ROBUST](../03-research/phase-035-alphabet/ROBUST.md), [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md).

### 035-33 — Remote temporal directions

- **Target** Are all selected directions covered by the first extended Fourier grid?
- **Idea** Recompute finite times directly by quadrature. Test the maximum frequency allowed by the stride inequality.
- **Outcome** NO-GO. Stretch 16 fails on arguments above 5120 including two near 6411.
- **Why it stops** That grid cannot justify the remote error bound.
- **Reopens if** A larger verified grid is used, as in 035-34.
- **Where** [checks/SEARCH](../03-research/phase-035-alphabet/checks/SEARCH.md), [ROBUST](../03-research/phase-035-alphabet/ROBUST.md).

### 035-34 — Uniform calibrated converse

- **Target** Can the stronger constraints from 035-31 and 035-32 resolve the trace gap?
- **Idea** Use stretch 24 and the refined trace matrix from 035-30. Intersect all 450 outward half-spaces and bound the score on every surviving vertex.
- **Outcome** NUMERICAL. ALR3 bounds the trace below .9992853751 against required value one.
- **Why it stops** This is an obstruction for the common table, with the decoder allowed to adapt.
- **Reopens if** A different request set, drift class or order of choices is priced.
- **Where** [ROBUST](../03-research/phase-035-alphabet/ROBUST.md), [experiments/robust](../03-research/phase-035-alphabet/experiments/robust.txt).

### 035-35 — Exact common count

- **Target** What is the minimum robust alphabet for the original request?
- **Idea** Combine 035-34 with 035-15 and rank. Compare a per-trial sampler against repeated-state reconstruction and retain the electronic control.
- **Outcome** CONDITIONAL. ALR5 gives exactly ten reports including rejection throughout [.08, 1/12].
- **Why it stops** The lower bound uses directions from both requests.
- **Reopens if** The pair can be disclosed before choosing the table or the resource assumptions change.
- **Where** [FINAL-MEMO](../03-research/phase-035-alphabet/FINAL-MEMO.md), [ROBUST](../03-research/phase-035-alphabet/ROBUST.md), [ASSIGNMENT](../03-research/phase-035-alphabet/ASSIGNMENT.md), [TRIAL](../03-research/phase-035-alphabet/TRIAL.md).

### 036-1 — Earlier announcement

- **Target** Does the timing literature imply either count?
- **Idea** Reopen 035-35 by disclosing just the pair in advance. Check the cost being optimized in guessing, programming and parent size results.
- **Outcome** CITED. EP0 concerns comparisons with different resources or objectives.
- **Why it stops** The exact calibrated simulator has separate constraints.
- **Reopens if** An equivalent objective and resource order is located.
- **Where** [DESIGN](../03-research/phase-036-early-request/DESIGN.md), [bibliography/PRIORITY](../03-research/phase-036-early-request/bibliography/PRIORITY.md).

### 036-2 — Fractional PX designs

- **Target** Find a PX nine-message grouping without time constraints.
- **Idea** Remove all temporal directions from the previous search. Refine 222 warm starts on sampled spectral and position rows.
- **Outcome** ARGUED. ES1 reached about 11.991 on the sampled grid.
- **Why it stops** No continuum guarantee follows from the grid.
- **Reopens if** The stochastic map is needed as a separate implementation.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md).

### 036-3 — Rounding the table

- **Target** Retain enough margin for a deterministic PX table.
- **Idea** First round each label independently. Improve the weighted matrix error and change individual labels using the inverse update.
- **Outcome** ARGUED. ES1 selected start 529 near 12.00007 after improving the simple rounding.
- **Why it stops** Array warnings make a screening-only inference unreliable.
- **Reopens if** A different visibility or table budget is required.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md).

### 036-4 — PX whole domain

- **Target** Does the frozen deterministic grouping work on all requested outcomes?
- **Idea** Use exact elimination for the rounded response. Cover both spectral and spatial effects with ACS, including the two tails.
- **Outcome** NUMERICAL. EX1 passes 577 spectral, 2010 finite spatial and 25 tail leaves and achieves cost 12.06 after transfer.
- **Why it stops** This check precedes drift.
- **Reopens if** A different envelope, table or Gram error is proposed.
- **Where** [PX](../03-research/phase-036-early-request/PX.md), [experiments/px](../03-research/phase-036-early-request/experiments/px.txt).

### 036-5 — Recalibrating nine labels

- **Target** Can PX retain .08 after every allowed calibration?
- **Idea** Bound the trace norm of the rounded dual and the inverse correction. Apply the normalized ALT5 mixing and check the rank floor.
- **Outcome** CONDITIONAL. EX2 gives cost below 12.46 and minimal count nine at .08 for the specified raw TV ball.
- **Why it stops** The decoder knows the calibration.
- **Reopens if** Drift is unknown or the target visibility exceeds the certified value.
- **Where** [PX](../03-research/phase-036-early-request/PX.md).

### 036-6 — Reuse on the other pair

- **Target** Can the PX table deliver time at .08?
- **Idea** Evaluate its fourth dual at the negative temporal frequency −69/8. Transfer the sign to the physical reader by continuity and norm estimates.
- **Outcome** NO-GO. EX3 gives a negative temporal density even before calibration drift.
- **Why it stops** Only this particular grouping is excluded.
- **Reopens if** A different grouping or lower contrast is proposed.
- **Where** [PX](../03-research/phase-036-early-request/PX.md), [experiments/px](../03-research/phase-036-early-request/experiments/px.txt).

### 036-7 — ET warm starts

- **Target** Can a previously good table serve ET alone?
- **Idea** Drop position and rerun the 222 starting points. Score the results on the original ET rows.
- **Outcome** ARGUED. ES2 reached about 13.20603 at index 504.
- **Why it stops** The threshold is 12.5 and the search is local.
- **Reopens if** A new restricted table family is needed.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md).

### 036-8 — ET independent starts

- **Target** Does a different basin of attraction give a nine-message ET reader?
- **Idea** Try 180 fresh starts. Adapt the active directions inside blocks and rescore densely.
- **Outcome** ARGUED. ES2 reached about 13.20134 at seed 1166.
- **Why it stops** A failed search cannot settle minimality.
- **Reopens if** The goal changes to an approximation or lower contrast.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md).

### 036-9 — Separate prices

- **Target** Can 035 pricing already exclude either pair alone?
- **Idea** Split the earlier directions. Refine the matrix and individual prices in passes A through C.
- **Outcome** ARGUED. ES3 estimated 1.00375 on ET and 1.10029 on PX.
- **Why it stops** Neither estimate is below one.
- **Reopens if** A stronger necessary constraint is supplied.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md).

### 036-10 — Traceless contrast test

- **Target** Does an adaptive negative mass cut suffice?
- **Idea** Choose negative spectral effects at current candidates. Use improved traceless probes and test sensitivity to a larger oscillation.
- **Outcome** ARGUED. Pass F still gave about 1.00064 and enlarging the oscillation by hand lacked justification.
- **Why it stops** A bound on oscillation loses the contribution of positive trace.
- **Reopens if** A physical constraint gives a sharper oscillation floor.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md).

### 036-11 — Positive signed mass

- **Target** Can calibration force larger scores than oscillation alone?
- **Idea** Choose probes with unrestricted trace. Compare the positive mass before and after the binary replacement of ALR1.
- **Outcome** PROVED. ER1 bounds the raw maximum from below by the ratio of the target evaluation to a perturbed positive mass.
- **Why it stops** Nonnegative raw scores are essential.
- **Reopens if** The decoder may output signed weights.
- **Where** [ET](../03-research/phase-036-early-request/ET.md).

### 036-12 — Randomized labels

- **Target** Can a stochastic encoder evade the signed cuts?
- **Idea** Use the largest assignment to each message instead of assuming a deterministic anchor. Charge the summed deficit to the score range.
- **Outcome** PROVED. ER2 gives the stated deficit bound under the negative mass cap.
- **Why it stops** The cap needs an independent bound.
- **Reopens if** The rejection convention changes or the cap fails.
- **Where** [ET](../03-research/phase-036-early-request/ET.md).

### 036-13 — Simultaneous contraction

- **Target** Can one certify every deficit without enumerating its value?
- **Idea** Replace repeated local bootstrap estimates by a common rescaling of all dual columns. Extend along a ray and charge the contraction to the trace price.
- **Outcome** PROVED. Under the checked hypotheses ER3 costs at most .021 times the capped deficit.
- **Why it stops** The tradeoff requires a sufficiently large positive-part price bound and a tight base sum.
- **Reopens if** The fractional cost in another task exceeds the price saving.
- **Where** [ET](../03-research/phase-036-early-request/ET.md).

### 036-14 — Clipping the first prices

- **Target** Does a below-one search score suffice for ET?
- **Idea** Use reweighted least squares to select nonzero-trace probes. Challenge the G prices by adaptive clipping.
- **Outcome** ARGUED. ES3 found 1.00231 after 619 cuts despite the initial .99976 estimate.
- **Why it stops** Missing extreme points reverse the proposed conclusion.
- **Reopens if** Revised prices handle the difficult vertices.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md).

### 036-15 — Feedback and sparse grid

- **Target** Can feedback eliminate the uncovered vertices?
- **Idea** Include 439 difficult G vertices in H. Test the resulting prices with sparse clipping and inspect a diagonal inverse alternative.
- **Outcome** ARGUED. The sparse check remained above one at about 1024 cuts and the diagonal alternative supplied no certificate used here.
- **Why it stops** A small search score again fails to control all vertices.
- **Reopens if** A denser independent set of challengers is used.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md).

### 036-16 — Dense supporting planes

- **Target** Can the H prices be used with denser challengers?
- **Idea** Add 264091 rows to the pool and choose violated cuts and supporting projectors. Repair the scratch export name clash and retain only integer witnesses.
- **Outcome** ARGUED. ES3 selected 1260 ET cuts for a separate certified replay.
- **Why it stops** Floating vertices and proposed supports provide no proof.
- **Reopens if** A smaller witness or a changed raw model is required.
- **Where** [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md), [ET](../03-research/phase-036-early-request/ET.md).

### 036-17 — Calibrated ET exclusion

- **Target** Is nine impossible even for stochastic encoders?
- **Idea** Rebuild outward-rounded ET cuts and bound the box and all vertex scores by integer clipping. Use the price decrease to dominate ER3 for every nonzero deficit.
- **Outcome** NUMERICAL. ER4 gives 6751582 final vertices and a zero-deficit trace upper bound below .9999050446, excluding nine.
- **Why it stops** The calibration family and choice order are fixed.
- **Reopens if** Calibration shrinks, the output can be approximate or the table adapts to drift.
- **Where** [ET](../03-research/phase-036-early-request/ET.md), [experiments/et](../03-research/phase-036-early-request/experiments/et.txt).

### 036-18 — Rounded event control

- **Target** Do binary thresholds furnish a testable comparison?
- **Idea** Replace the failed 500 parts per billion score allowance by the mapped signed probe norm times half a rounding step. Test the two specified readers at a fixed score threshold.
- **Outcome** CONDITIONAL. EX4 separates them with combined decision error below .0000011 at 500000 launches per probe under the stated assumptions.
- **Why it stops** No laboratory counts or uniform comparison against arbitrary groupings are available.
- **Reopens if** Actual calibrated counts, probe errors or dependence estimates become available.
- **Where** [PX](../03-research/phase-036-early-request/PX.md), [checks/SEARCH](../03-research/phase-036-early-request/checks/SEARCH.md), [experiments/px](../03-research/phase-036-early-request/experiments/px.txt).

### 036-19 — Relabeling control

- **Target** Could changing energy coordinates alone account for different counts?
- **Idea** Review kernel comparison and use total variation contraction. Transport every admissible encoder and decoder along a reversible equivalence.
- **Outcome** PROVED. EY1 preserves both costs under common relabeling and simultaneous conjugation.
- **Why it stops** The two conjugate requests do not have that equivalence given the certified minima.
- **Reopens if** A different comparison class of transformations is proposed.
- **Where** [STABILITY](../03-research/phase-036-early-request/STABILITY.md).

### 036-20 — Approximation loophole

- **Target** Can nine ET messages approach the exact target arbitrarily closely?
- **Idea** Take a convergent encoder subsequence and fix each calibration in turn. Rule out singularity by QM2 and recover the conditional laws by variation-norm inversion.
- **Outcome** PROVED. EY2 forces exact feasibility at zero infimum, so the ER4 obstruction implies a positive error.
- **Why it stops** This compactness argument supplies no useful numerical size.
- **Reopens if** A quantitative approximate target is specified.
- **Where** [STABILITY](../03-research/phase-036-early-request/STABILITY.md).

### 036-21 — Finite resolution

- **Target** Does every finite partition lose the obstruction?
- **Idea** Lift bin counts by the maximally mixed law. Bound the derivative contribution on bounded intervals and use Plancherel on the tails.
- **Outcome** PROVED. EY3 preserves a positive gap for some finite partition under the stated model.
- **Why it stops** It gives no practical partition size without a quantitative gap.
- **Reopens if** An explicit error bound or detector resolution is targeted.
- **Where** [STABILITY](../03-research/phase-036-early-request/STABILITY.md).

### 036-22 — Separate optima

- **Target** Which request fixes the common count?
- **Idea** Combine the calibrated ET exclusion with the 035 ten-message construction. Match the explicit PX table to the dimension floor.
- **Outcome** CONDITIONAL. EQR1 gives minima ten for ET and nine for PX including rejection on [.08, 1/12.46] under the fixed calibration model.
- **Why it stops** Exact sampling alone cannot quantify the cost of output errors.
- **Reopens if** A marginal error allowance is introduced or resources change.
- **Where** [FINAL-MEMO](../03-research/phase-036-early-request/FINAL-MEMO.md), [ET](../03-research/phase-036-early-request/ET.md), [PX](../03-research/phase-036-early-request/PX.md), [STABILITY](../03-research/phase-036-early-request/STABILITY.md).

### 037-1 — Allow output error

- **Target** Does earlier simulation theory settle the tolerance?
- **Idea** Change exactness as permitted by 036-22. Compare the statistical tasks and assistance allowed.
- **Outcome** CITED. XMP0. Half variation as measurement distance, signed corrections, projection costs and simulation precede this application.
- **Why it stops** The prior resources differ.
- **Reopens if** An equivalent order of choices is found.
- **Where** [bibliography/README](../03-research/phase-037-marginal-error/bibliography/README.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-2 — Peak versus mass

- **Target** Can 036 tables solve this directly?
- **Idea** Rescore their integrated deficits. Compare maxima and averages.
- **Outcome** ARGUED. XMS1. Previous ET starts and maximum score screening alone did not certify the TV threshold.
- **Why it stops** Grid counts and floating warnings preclude certification.
- **Reopens if** The objective or start family changes.
- **Where** [checks/SEARCH](../03-research/phase-037-marginal-error/checks/SEARCH.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-3 — Correction within bins

- **Target** How much does an honest sampler cost?
- **Idea** Bound every event on a signed dual. Normalize positive mass separately in each prescribed bin.
- **Outcome** PROVED. XMA1. On an independent minimal reader dual negative masses divided by trace norms and their weighted effect bound the worst TV error from below and above.
- **Why it stops** An invertible minimal reader is assumed.
- **Reopens if** Joint correlations or more labels are required.
- **Where** [ERROR](../03-research/phase-037-marginal-error/ERROR.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-4 — Per-calibration inverse

- **Target** Can one bound all perturbed signed scores?
- **Idea** Use trace preservation to center the action on scores. Bound dispersion by pairwise dual differences.
- **Outcome** PROVED. XMA2. A zero-sum row perturbation controls a recalibrated signed score through its oscillation when the half row norm is below one half.
- **Why it stops** A large inverse could lose the slack.
- **Reopens if** The calibration radius changes.
- **Where** [ERROR](../03-research/phase-037-marginal-error/ERROR.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-5 — Smoothed maximum

- **Target** Can integrated search improve the earlier tables?
- **Idea** Change to a smoothed hinge and aggregate with a soft maximum. Compare the pilot with the sharper maximum pass.
- **Outcome** ARGUED. XMS2. Integrated loss gave small preliminary scores but sharpened maximum optimization stalled on the tested starts.
- **Why it stops** Sampled objectives did not prove either side.
- **Reopens if** A different search geometry is used.
- **Where** [checks/SEARCH](../03-research/phase-037-marginal-error/checks/SEARCH.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-6 — Near-sum and rounding

- **Target** Does near-sum optimization produce exact energy?
- **Idea** Flatten the maximum and extend time sampling. Test simple rounding and inverse correction.
- **Outcome** ARGUED. XMS2. Integrated loss gave small preliminary scores but sharpened maximum optimization stalled on the tested starts.
- **Why it stops** The continuum energy sign remained unprotected.
- **Reopens if** Energy directions receive an independent penalty.
- **Where** [checks/SEARCH](../03-research/phase-037-marginal-error/checks/SEARCH.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-7 — Spectral floor

- **Target** Can one keep all energy directions?
- **Idea** Add a weight floor and separate the two margins. Reduce the inverse-weighted residual after rounding.
- **Outcome** ARGUED. XMS3. Spectral reweighting and inverse residual rounding selected a deterministic grouping from seed 1081.
- **Why it stops** The selected table needs outward checks.
- **Reopens if** An improved bound is required.
- **Where** [checks/SEARCH](../03-research/phase-037-marginal-error/checks/SEARCH.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-8 — Energy certificate

- **Target** Does the energy reader survive drift?
- **Idea** Check the physical dual spectra by exact minors. Transfer polynomial signs across recalibration.
- **Outcome** NUMERICAL. XMC1. The 8625-entry deterministic bright assignment passes inverse, diameter, calibration and whole-band energy checks.
- **Why it stops** Only energy is covered.
- **Reopens if** The table or drift changes.
- **Where** [CERTIFICATE](../03-research/phase-037-marginal-error/CERTIFICATE.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-9 — Time grid screening

- **Target** Can ordinary time bins hide the sign defect?
- **Idea** Compare candidate grids, including remote times. Look for violations before integrating exactly.
- **Outcome** ARGUED. XMS4. Nonnested histogram screens gave nonmonotonic signs. The retained bins and opposite-tail events followed inspection.
- **Why it stops** A floating sign near a zero is inconclusive.
- **Reopens if** A finer or shifted grid is requested.
- **Where** [checks/SEARCH](../03-research/phase-037-marginal-error/checks/SEARCH.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-10 — Exterior included

- **Target** Can all histogram weights remain positive?
- **Idea** Integrate lower envelopes over each bin. Bound the complement by subtracting upper sums with overlap correction.
- **Outcome** NUMERICAL. XMC2. All 1836 interior time-bin weights and the nine exterior weights are positive under the uniform envelope.
- **Why it stops** A single exterior cell combines both tails.
- **Reopens if** Tail resolution or a different aperture is required.
- **Where** [CERTIFICATE](../03-research/phase-037-marginal-error/CERTIFICATE.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-11 — Integrated deficit

- **Target** Can one bound the full time error?
- **Idea** Integrate polynomial negative parts recursively. Bound the tails analytically and average the integer budgets in operator order.
- **Outcome** NUMERICAL. XMC3. Adaptive polynomial integration and tail bounds give a weighted negative budget below 435000 units of 1e-12.
- **Why it stops** This is an achievable upper certificate.
- **Reopens if** A smaller output tolerance needs a better bound.
- **Where** [CERTIFICATE](../03-research/phase-037-marginal-error/CERTIFICATE.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-12 — One positive sampler

- **Target** Can the same sampler keep exact bins and low full error?
- **Idea** Apply within-bin positive normalization. Couple the two calibrated conditional laws privately.
- **Outcome** CONDITIONAL. XMC4. Under known .0005 uniform drift the 037 reader achieves exact diluted energy and prescribed time bins with full time error below 4.35e-7.
- **Why it stops** The continuum law uses exact arithmetic.
- **Reopens if** Additional output correlations are prescribed.
- **Where** [CERTIFICATE](../03-research/phase-037-marginal-error/CERTIFICATE.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-13 — Common mass

- **Target** Can correction destroy all drift contraction?
- **Idea** Compare the common parts before and after deleting mass. Apply the pairwise contraction inequality.
- **Outcome** PROVED. XMA3. Common positive mass minus twice the largest deleted mass controls frozen response contraction.
- **Why it stops** The common mass needs a lower estimate.
- **Reopens if** A reader with different positive overlap is tested.
- **Where** [ERROR](../03-research/phase-037-marginal-error/ERROR.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-14 — Shared density test

- **Target** How large a common component survives?
- **Idea** Subdivide central spectral and time panels. Lower-bound the shared positive part before correction.
- **Outcome** NUMERICAL. XMC5. Certified common positive masses exceed .012 and .232 in energy and time respectively.
- **Why it stops** The resulting lower estimate is conservative.
- **Reopens if** A better frozen bound is sought.
- **Where** [CERTIFICATE](../03-research/phase-037-marginal-error/CERTIFICATE.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-15 — Withheld calibration

- **Target** Can the nominal decoder remain fixed?
- **Idea** Apply the verified overlap and row budgets. Compare the contracted drift and nominal errors with the threshold.
- **Outcome** CONDITIONAL. XMC6. With the nominal decoder frozen, both errors are at most .000494 on the raw .0005 ball.
- **Why it stops** The frozen decoder loses exactness.
- **Reopens if** One needs a smaller tolerance or a different apparatus.
- **Where** [CERTIFICATE](../03-research/phase-037-marginal-error/CERTIFICATE.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-16 — Finite event selection

- **Target** Can eight messages be excluded with simple bins?
- **Idea** Screen six spectral signs and two temporal windows. Enclose the inverse over every cube corner.
- **Outcome** NUMERICAL. XME2. The eight signed event rows admit an exact rounded inverse with squared trace norm amplification below 332.
- **Why it stops** The inverse test alone needs a kernel argument.
- **Reopens if** A different resolution is specified.
- **Where** [EIGHT](../03-research/phase-037-marginal-error/EIGHT.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-17 — Eight-message converse

- **Target** Can a singular or smaller reader evade the bound?
- **Idea** Normalize a traceless null element. Compare its two sign states on the same eight tests.
- **Outcome** CONDITIONAL. XME1. Under the .08 three-packet targets every reader of at most eight labels without side information has error above .00439 even for the stated finite bins.
- **Why it stops** The obstruction stops at nine independent effects.
- **Reopens if** Side information or another state domain is allowed.
- **Where** [EIGHT](../03-research/phase-037-marginal-error/EIGHT.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-18 — Limit frequency replacement

- **Target** Can one remove ideal limiting projectors from 036?
- **Idea** Compare a remote single interval and a large comb. Use opposite signs to cancel the first-order term with two intervals.
- **Outcome** PROVED. XML1. Given ER4 guards all cut directions are approximable within 1e-6 on the 3P scale by events above 1.8e-32 in mixed mass.
- **Why it stops** The event masses are extremely small.
- **Reopens if** A physically accessible lower bound is required.
- **Where** [LOWER](../03-research/phase-037-marginal-error/LOWER.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-19 — Finite witness inventory

- **Target** How many test intervals are needed?
- **Idea** Deduplicate cut IDs and locate the endpoint and limiting phases. Count both intervals of each paired event.
- **Outcome** NUMERICAL. XML2. The finite ET construction uses at most 1251 component intervals from 1249 distinct IDs.
- **Why it stops** No event minimality is implied.
- **Reopens if** A smaller test family is certified.
- **Where** [LOWER](../03-research/phase-037-marginal-error/LOWER.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-20 — Approximate extreme labels

- **Target** Can one choose adverse labels without a perturbed inverse?
- **Idea** Compare the earlier ratio argument to fixed-point selection. Check the compact convex form used in the extension.
- **Outcome** CITED. XMP1. The compact convex fixed point theorem and stochastic row contraction are established results.
- **Why it stops** The theorem alone gives no trace margin.
- **Reopens if** Calibration changes the feasible correspondence.
- **Where** [bibliography/README](../03-research/phase-037-marginal-error/bibliography/README.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-21 — Stable trace bound

- **Target** Does the pricing argument tolerate imperfect scores?
- **Idea** Exclude singular nominal maps along a kernel ray. Select consistent perturbations and pay the residual in the rescaling inequality.
- **Outcome** PROVED. XML3. Given ER4 constraints, approximate event scores with operator residual 8e-6 still contradict the calibrated trace bound for nine labels.
- **Why it stops** The floor uses the specific cut inventory.
- **Reopens if** Better prices or a new model change the slack.
- **Where** [LOWER](../03-research/phase-037-marginal-error/LOWER.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-22 — Absolute event lower bound

- **Target** Can the trace certificate be expressed as a probability bound?
- **Idea** Normalize each finite event by its actual mixed mass. Use the uniform residual threshold in the trace contradiction.
- **Outcome** CONDITIONAL. XML4. For the ER4 model, finite events give the lower bound 1e-38 on calibrated nine-message worst marginal TV at .08.
- **Why it stops** The floor does not establish a practical trial size.
- **Reopens if** A quantitative practical lower bound is needed.
- **Where** [LOWER](../03-research/phase-037-marginal-error/LOWER.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-23 — Rational decisions

- **Target** Are finite rational instances decidable?
- **Idea** Check real-field elimination. Distinguish effectiveness from efficiency.
- **Outcome** CITED. XMP2. First-order real quantifier elimination is effective for the finite rational tests.
- **Why it stops** This step does not treat a continuous axis.
- **Reopens if** A tractable elimination is proposed.
- **Where** [bibliography/README](../03-research/phase-037-marginal-error/bibliography/README.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-24 — Refinement

- **Target** Can the interval be refined in principle?
- **Idea** Combine rational data perturbation with finite TV tests and quantifier elimination. Invoke EY3 to restore both full laws.
- **Outcome** PROVED. XMA4. Finite interval lifting, data perturbation and real quantifier elimination give converging bounds in principle under the stated calibration quantifiers.
- **Why it stops** The cost can be prohibitive.
- **Reopens if** A tighter numerical decision or a faster algorithm is required.
- **Where** [ERROR](../03-research/phase-037-marginal-error/ERROR.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-25 — Digital rounding

- **Target** Can finite arithmetic fit the error allowance?
- **Idea** Quantize the cumulative laws with monotone cutoffs. Add the TV rounding allowance to the frozen guarantee.
- **Outcome** CONDITIONAL. XMT1. Frozen 28-bit cumulative rounding fits the .0005 output budget on 16 energy bins and 205 time outcomes.
- **Why it stops** No latency or fabricated device is provided.
- **Reopens if** A concrete clock and arithmetic design is specified.
- **Where** [TRIAL](../03-research/phase-037-marginal-error/TRIAL.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-26 — Signed trial

- **Target** Can one distinguish the old and proposed readers?
- **Idea** Freeze two binary event tables. Combine observable frequencies with the earlier probe weights and a fixed score cutoff.
- **Outcome** CONDITIONAL. XMT2. The specified 15-probe comparison distinguishes two readers at 3.75 million independent launches with error below 6e-8 under the stated allowances.
- **Why it stops** The comparison controls two specified tables.
- **Reopens if** Incident data or preparation errors become available.
- **Where** [TRIAL](../03-research/phase-037-marginal-error/TRIAL.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-27 — Minimum at fixed accuracy

- **Target** Which count survives the output allowance?
- **Idea** Match the eight-label obstruction to the nine-label construction. Compare the early ET and PX requests with their exact costs.
- **Outcome** CONDITIONAL. XMQ1. The ET minimum at .08 contrast and .0005 output error is nine with known or withheld raw calibration in the .0005 ball.
- **Why it stops** The encoders for the two requests differ.
- **Reopens if** A common table must be chosen before the request or the tolerance changes.
- **Where** [FINAL-MEMO](../03-research/phase-037-marginal-error/FINAL-MEMO.md), [design](../03-research/phase-037-marginal-error/DESIGN.md).

### 037-28 — Export the complete frozen sampler

- **Target** Does direct computation improve the specification in 037-25?
- **Idea** Compute nominal bin integrals and round each cumulative row. Evaluate exact pair distances instead of using a common-density lower bound.
- **Outcome** NUMERICAL. XMT3 gives row diameters 125817677 and 150649628 in units of 2⁻²⁸ for 16 and 205 outcomes.
- **Why it stops** This is a classical response table with no hardware latency model.
- **Reopens if** The partition, arithmetic or calibrated response changes.
- **Where** [Trial](../03-research/phase-037-marginal-error/TRIAL.md), [cutoffs](../03-research/phase-037-marginal-error/experiments/digital.txt).

### 037-29 — Propagate drift on the printed sampler

- **Target** Does the full rounded table work with calibration withheld?
- **Idea** Use the Dobrushin diameters of 037-28 on the raw law perturbation. Add nominal response rounding and cumulative quadrature errors.
- **Outcome** CONDITIONAL. XMT4 bounds the two errors by .000234531 and .000281145 under .0005 raw drift.
- **Why it stops** The tighter bounds concern these finite labels only.
- **Reopens if** Another pair must use the same compressed report or the clock and control budgets change.
- **Where** [Trial](../03-research/phase-037-marginal-error/TRIAL.md), [driver](../03-research/phase-037-marginal-error/checks/digital.py).

### 037-30 — Direct timing frequencies

- **Target** Can one see a difference in one event without reconstructing a signed statistic?
- **Idea** Keep the time aggregate of 037-16 and the actual rounded table of 037-28. Contract the count vector with the two preparation columns and use the event range to price drift.
- **Outcome** CONDITIONAL. XMT5 gives a delayed-minus-first difference above .07593 on the LF4 model, despite equality of ideal energy densities.
- **Why it stops** This tests one contrast only and uses a fixed origin and reference.
- **Reopens if** Counts, time-origin uncertainty or a common reader for both requests are supplied.
- **Where** [Direct trial](../03-research/phase-037-marginal-error/TRIAL.md), [digital counts](../03-research/phase-037-marginal-error/experiments/digital.txt), [response](../03-research/phase-037-marginal-error/experiments/error.txt).

### 038-1 — Change the question time

- **Target** Does the earlier minimum settle both requests together?
- **Idea** Apply the change permitted by 037-27. Compare bounded-message simulation, aggregation conventions and classical contamination.
- **Outcome** CITED. JXP0. Previously published frameworks vary the measurement, loss or sender information relative to the delayed LF4 test.
- **Why it stops** No common table under these exact restrictions follows from those comparisons.
- **Reopens if** An equivalent model with a sharp bound is located.
- **Where** [bibliography/README](../03-research/phase-038-common-accuracy/bibliography/README.md).

### 038-2 — Fit the three axes

- **Target** Can one assignment serve both pairs?
- **Idea** Extend the integrated loss to a common encoder. Screen direct rounding and weighted response rounding of twenty starts.
- **Outcome** ARGUED. JXS1. Direct rounding of seed 412 appeared competitive on all three grids, with no optimizer guarantee.
- **Why it stops** The grid omits tails and exact overlap transfer.
- **Reopens if** The certified construction fails or a tighter threshold is imposed.
- **Where** [checks/SEARCH](../03-research/phase-038-common-accuracy/checks/SEARCH.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-3 — Replace a global minimum

- **Target** Can one avoid losing all overlap and obtain a useful converse?
- **Idea** Compare pairwise and all-row overlap in the screen. Inspect all eight basis contrasts for a frozen event obstruction.
- **Outcome** ARGUED. JXS2. Pair overlaps and a real cross-coherence event were selected after screening weaker bounds.
- **Why it stops** Both choices still need complete error checks.
- **Reopens if** A different physical drift class or stronger bound is required.
- **Where** [checks/SEARCH](../03-research/phase-038-common-accuracy/checks/SEARCH.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-4 — Conditional coupling

- **Target** How many kernels must the reader store?
- **Idea** Relabel the spectral variable. Combine the three conditional distributions on one report.
- **Outcome** PROVED. JXA1. For the delayed marginal loss three output kernels suffice and can be combined on one label.
- **Why it stops** The cost ignores joint correlations.
- **Reopens if** The target includes a specified correlation.
- **Where** [CERTIFICATE](../03-research/phase-038-common-accuracy/CERTIFICATE.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-5 — Invert one common grouping

- **Target** Is the response stable throughout the calibration set?
- **Idea** Check rational inverse and principal minors. Apply the earlier oscillation estimate to both requests.
- **Outcome** NUMERICAL. JXA2. The fixed grouping has dual diameter below 13.21 and admits a .38 score subtraction throughout the raw TV ball.
- **Why it stops** Signed densities may cross zero.
- **Reopens if** The grouping, contrast or neighborhood changes.
- **Where** [CERTIFICATE](../03-research/phase-038-common-accuracy/CERTIFICATE.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-6 — Account for negative mass

- **Target** How much mass must be removed on all axes?
- **Idea** Restore the energy weight and enclose the conjugate profiles. Bound both exterior regions and take the state-weighted operator norm.
- **Outcome** NUMERICAL. JXA3. On the stated LF4 span, verified integration bounds all signed negative masses, including both Fourier tails.
- **Why it stops** The envelopes include slack.
- **Reopens if** A tighter error, larger span or different support is required.
- **Where** [CERTIFICATE](../03-research/phase-038-common-accuracy/CERTIFICATE.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-7 — Bound the frozen diameter

- **Target** Does drift necessarily consume the full tolerance?
- **Idea** Normalize the positive parts. Integrate lower pair overlaps from Bernstein coefficients and apply contraction.
- **Outcome** PROVED. JXA4. Pair overlap c and negative mass ceiling m give corrected TV diameter at most 1 − c/(1+m).
- **Why it stops** This gives an upper bound for one frozen kernel.
- **Reopens if** The class includes joint scores or non-TV loss.
- **Where** [CERTIFICATE](../03-research/phase-038-common-accuracy/CERTIFICATE.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-8 — Three calibrated and frozen ceilings

- **Target** Does a common reader pass the tolerance?
- **Idea** Evaluate the panel sums and exact order checks. Separate perturbation costs from the two tail charges.
- **Outcome** NUMERICAL. JXA5. Common worst marginal TV is below .000025 when calibrated and .000336 when frozen for the archived grouping.
- **Why it stops** The decoder uses exact real sampling.
- **Reopens if** A tighter budget, discretized output law or finite calibration is required.
- **Where** [CERTIFICATE](../03-research/phase-038-common-accuracy/CERTIFICATE.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-9 — Any fixed rule

- **Target** Can more raw values replace knowledge of drift?
- **Idea** Force two point replacements at opposite event probabilities. Use the same state first and two contrasting states next.
- **Outcome** PROVED. JXB1. Two extremal raw replacements force a lower bound on any frozen single-trial event decoder.
- **Why it stops** The converse requires admissibility of both replacements.
- **Reopens if** A restricted drift family excludes the replacements or training data are allowed.
- **Where** [CALIBRATION](../03-research/phase-038-common-accuracy/CALIBRATION.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-10 — Separate calibrated and frozen

- **Target** Is the effect strictly separated numerically?
- **Idea** Use the real TX slope and energy mask five. Compare all raw labels with the calibrated common ceiling.
- **Outcome** CONDITIONAL. JXB2. With arbitrary linear raw measurements in the .0005 ball, every frozen reader incurs more than .000070 marginal error even at full raw resolution.
- **Why it stops** The cost of obtaining calibration was excluded.
- **Reopens if** A calibration budget, other radius or measured noise family is specified.
- **Where** [CALIBRATION](../03-research/phase-038-common-accuracy/CALIBRATION.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-11 — Finite electronic control

- **Target** Can the new assignment be distinguished from a previous nine-report grouping?
- **Idea** Use the three direct cutoffs at the late request. Compare the signed counts with the old grouping on matched trials.
- **Outcome** CONDITIONAL. JXT1. Three LF4 event rules at 20 bits per draw have errors below .000188 with the same grouping and bounded drift.
- **Why it stops** No laboratory counts or probe calibration have been supplied.
- **Reopens if** Independent trial data or further preparation error bounds arrive.
- **Where** [CALIBRATION](../03-research/phase-038-common-accuracy/CALIBRATION.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 038-12 — Close the common question

- **Target** Is there an extra message cost for delayed choice?
- **Idea** Match the three-axis ceiling to the inherited eight-message obstruction. Compare the exact and finite-error requirements.
- **Outcome** CONDITIONAL. JXQ1. At .08 contrast and .0005 raw and output tolerances a late request still requires exactly nine messages, including rejection, with or without calibration.
- **Why it stops** The number of calibration trials and sharper common minimax error remain unknown.
- **Reopens if** Quantify finite calibration data, change the tolerance or add a joint requirement.
- **Where** [FINAL-MEMO](../03-research/phase-038-common-accuracy/FINAL-MEMO.md), [receipt](../03-research/phase-038-common-accuracy/experiments/common.txt).

### 039-1 — Price the learned decision

- **Target** Does a full tomography rate settle 038-12 with a training budget?
- **Idea** Compare which measurement is learned and which inputs are allowed. Check membership problems against the fixed success criterion.
- **Outcome** CITED. FCR1. Prior tomography and membership tests motivate full versus partial calibration but concern other losses or unknowns.
- **Why it stops** The estimation objectives differ.
- **Reopens if** A prior result prices this local simulation loss.
- **Where** [bibliography/README](../03-research/phase-039-training-cost/bibliography/README.md).

### 039-2 — Noise and probe precedents

- **Target** Are the operator and concentration tools established?
- **Idea** Check the uncertainty operator in the dilation literature. Compare symmetric probes and Gaussian integration in their original settings.
- **Outcome** CITED. FCR2. The intrinsic noise operator, Naimark representation, qutrit SIC and auxiliary Gaussian method have prior sources.
- **Why it stops** This check cannot settle priority of their combined application.
- **Reopens if** Conduct a dedicated equivalence and citation search.
- **Where** [bibliography/README](../03-research/phase-039-training-cost/bibliography/README.md).

### 039-3 — Choose a stronger event

- **Target** Can the raw TX slope force learning on one event?
- **Idea** Refine the 037 energy sign mask using the packet phases. Compare sixteen to several hundred bins and freeze 128 with 4096 midpoint cells.
- **Outcome** NUMERICAL. FCP1. The fixed 128-bin spectral event has ideal real TX slope above .633 and the raw half-norm in that direction is below .149.
- **Why it stops** It is one spectral witness.
- **Reopens if** A stronger certified contrast or hardware resolution is specified.
- **Where** [MENU](../03-research/phase-039-training-cost/MENU.md).

### 039-4 — Decouple two directions

- **Target** Can the target force learning along an arbitrary missing calibration direction?
- **Idea** Mix the detector with oppositely biased replacements. Keep the raw contrast distribution fixed while changing the operator that controls the replacement.
- **Outcome** PROVED. FCP2. Under the displayed contrast inequality, a missing direction in the fixed calibration menu gives indistinguishable training laws with disjoint success sets.
- **Why it stops** The allowed ball includes these linear devices.
- **Reopens if** The apparatus allows fewer perturbations or a different error threshold.
- **Where** [MENU](../03-research/phase-039-training-cost/MENU.md).

### 039-5 — Earlier plane restriction

- **Target** Do both old calibration planes suffice together?
- **Idea** Kill both diagonal blocks of a test operator in packet coordinates. Challenge learners with hidden TX perturbations.
- **Outcome** NO-GO. FCP3. Calibration limited to the two old planes fails at any count under the stated ball and confidence.
- **Why it stops** A full family of preparations was deliberately withheld.
- **Reopens if** Additional cross phases or a tighter device model are provided.
- **Where** [MENU](../03-research/phase-039-training-cost/MENU.md).

### 039-6 — Weak probing

- **Target** How strongly must each direction be excited?
- **Idea** Flag the contamination and lower-bound affinity. Telescope conditional losses through the adaptive tree.
- **Outcome** PROVED. FCP4. The two replacement devices require more than 5641 expected squared probe responses along each associated unit direction.
- **Why it stops** The expectation depends on the pair being compared.
- **Reopens if** A common prior or simultaneous information bound is available.
- **Where** [MENU](../03-research/phase-039-training-cost/MENU.md).

### 039-7 — Minimum menu

- **Target** Can every full-span menu be used at finite cost?
- **Idea** Select nine independent states. Pay for the largest expansion norm in a uniform frequency bound.
- **Outcome** CONDITIONAL. FCP5. For the fixed-menu 039 task finite calibration is possible exactly for full real Hermitian span, with minimum nine preparations.
- **Why it stops** The guarantee can be expensive for nearly dependent probes.
- **Reopens if** The design has preparation error, changing menus or a fixed sample cap.
- **Where** [MENU](../03-research/phase-039-training-cost/MENU.md).

### 039-8 — Adaptive two-device floor

- **Target** Can feedback evade a one-step affinity bound?
- **Idea** Condition on every coincident history. Compare with the binary event determined by a successful decoder.
- **Outcome** PROVED. FCB1. A uniform affinity floor gives a necessary adaptive count for disjoint calibration success sets.
- **Why it stops** A pair may omit costs of learning several independent parameters.
- **Reopens if** A multiple-hypothesis packing is available.
- **Where** [LOWER](../03-research/phase-039-training-cost/LOWER.md).

### 039-9 — Tilt a dilation

- **Target** Can a POVM noise operator control susceptibility to calibration?
- **Idea** Project weighted amplitudes away from the measurement isometry. Add and subtract the residual and normalize before applying the common-event test.
- **Outcome** PROVED. FCB2. The residual of a POVM noise operator constructs an explicit pair of admissible calibrations and a contrast inequality for common rules.
- **Why it stops** This gives a necessary inequality and does not specify an optimal perturbation.
- **Reopens if** A larger modulus or matching constructive upper bound is found.
- **Where** [LOWER](../03-research/phase-039-training-cost/LOWER.md).

### 039-10 — Weight the raw tilt

- **Target** Can the residual construction use an actual nominal response?
- **Idea** Screen mixtures and contrast coordinates in the original packet space. Round the raw weights once and transfer both matrix moments with column error allowances.
- **Outcome** NUMERICAL. FCB3. The synthetic weighting and transferred packet bounds give noise norm below .189 and a response slope above .048415939.
- **Why it stops** No search optimality is claimed.
- **Reopens if** A stronger state or score and exact certificate are available.
- **Where** [LOWER](../03-research/phase-039-training-cost/LOWER.md).

### 039-11 — Exclude short training

- **Target** How many shots are excluded by the weighted spectral attack?
- **Idea** Combine the response slope with the per-probe overlap. Lower-bound the product of affinities by rational series.
- **Outcome** CONDITIONAL. FCB4. All 039 adaptive procedures need at least 8180001 probes even for the common spectral event alone.
- **Why it stops** Access to all raw outcomes was allowed.
- **Reopens if** Restrict the measured training alphabet or enforce simultaneous direction costs.
- **Where** [LOWER](../03-research/phase-039-training-cost/LOWER.md).

### 039-12 — Test both conjugates

- **Target** Does a different obstruction survive without the spectral request?
- **Idea** Pre-rotate the orbital plane and split off invariant rejection mass. Use inverse-rotated signal states and independent Fourier event checks.
- **Outcome** CONDITIONAL. FCB5. Each individual conjugate window requires at least 2425978 probes for the declared accuracy and confidence.
- **Why it stops** These windows give a weaker count than the spectral attack.
- **Reopens if** Stronger phase-sensitive probes or a tighter noise family are specified.
- **Where** [LOWER](../03-research/phase-039-training-cost/LOWER.md).

### 039-13 — A normalized probe frame

- **Target** Can one fixed menu span all calibration directions?
- **Idea** Use the orthonormalized temporal and spatial packet basis. Interpolate the nine known SIC frequencies and control the dual coefficients.
- **Outcome** PROVED. FCL1. Nine cyclic qutrit probes interpolate the trace-preserving response with squared expansion norm at most one on states and below 161 on nominal duals.
- **Why it stops** The preparation phases are assumed trusted.
- **Reopens if** Test uncertain input states or a different control budget.
- **Where** [LEARNING](../03-research/phase-039-training-cost/LEARNING.md).

### 039-14 — Uniform frequency event

- **Target** Can the training probability hold simultaneously on all states?
- **Idea** Bound all nontrivial outcome subsets up to complement. Treat state interpolation and inverse dual columns separately.
- **Outcome** PROVED. FCL2. Subset and dual concentration control all input states, with 255 complement classes and nine inverse columns.
- **Why it stops** This pays for more than the final task.
- **Reopens if** Replace the subset union by a directional estimate.
- **Where** [LEARNING](../03-research/phase-039-training-cost/LEARNING.md).

### 039-15 — Learn with a signed interpolant

- **Target** Does positivity of the final output require physical tomography first?
- **Idea** Keep the empirical model linear and invert only on the stable event. Correct signed laws and weight their errors using actual probabilities.
- **Outcome** CONDITIONAL. FCL3. Signed empirical inversion and clipping attain the joint calibration criterion with 54 billion training probes in the baseline construction.
- **Why it stops** The first count uses the worst common diameter on all axes.
- **Reopens if** A sharper request-specific confidence estimate is provided.
- **Where** [LEARNING](../03-research/phase-039-training-cost/LEARNING.md).

### 039-16 — Exploit the energy covariance

- **Target** Which empirical direction drives the largest upper error?
- **Idea** Pull the error back to six spectral coefficients. Test their stacked norm by integrating a truncated exponential over a Gaussian vector.
- **Outcome** PROVED. FCL4. The spectral-coordinate covariance bounds the nominal error while truncated Gaussian moments control its nine-block estimate.
- **Why it stops** Conjugate axes retain a uniform diameter estimate.
- **Reopens if** A direct Fourier covariance bound or a sharper training statistic is proved.
- **Where** [LEARNING](../03-research/phase-039-training-cost/LEARNING.md).

### 039-17 — Verify probability margins

- **Target** Do the finite covariance estimates cover actual probe probabilities?
- **Idea** Inflate each nominal cell by a uniform probability guard. Test every pivot and the determinant product with rational arithmetic.
- **Outcome** NUMERICAL. FCL5. The determinant tests and probability estimates give failure below .035083 and worst TV below .000049950 on the good event.
- **Why it stops** The determinant estimate has slack and assumes independent launches.
- **Reopens if** A new concentration test or resource regime is proposed.
- **Where** [LEARNING](../03-research/phase-039-training-cost/LEARNING.md).

### 039-18 — Reduce sufficient launches

- **Target** Can the spectral estimate beat the first 54 billion schedule?
- **Idea** Retain the same menu and encoder. Combine the stronger spectral bound with simultaneous dual and state guarantees.
- **Outcome** CONDITIONAL. FCL6. At most 24300000000 known incident probes suffice with nine output messages at the 039 specifications.
- **Why it stops** Uniform coverage still costs many more shots than the converse.
- **Reopens if** Match uncertainty to the compressed directions or use a smaller verified budget.
- **Where** [LEARNING](../03-research/phase-039-training-cost/LEARNING.md).

### 039-19 — Resolve strictness

- **Target** Can a randomized policy be tested without switching a strict inequality?
- **Idea** Compactify the Fourier lines. Use countably many inner margins with closed success sets and one fixed encoder.
- **Outcome** PROVED. FCG1. Compactified randomized strategies admit a nested margin criterion at strict error and inclusive confidence.
- **Why it stops** A schedule of margins is still quantified.
- **Reopens if** A continuity or attainment result eliminates that quantifier.
- **Where** [CRITERION](../03-research/phase-039-training-cost/CRITERION.md).

### 039-20 — Finite policy tests

- **Target** Can adaptive continuous feasibility be reduced to finite games?
- **Idea** Use raw measurement nets and conditional bin lifting. Reduce the policy mixture by the finite-dimensional vector of payoffs.
- **Outcome** PROVED. FCG2. Finite binned real-algebraic games indexed by a margin sequence characterize fixed-count feasibility without a decision-time guarantee.
- **Why it stops** No terminating equality algorithm or exact optimum was computed.
- **Reopens if** A computable modulus or smaller optimization determines the count.
- **Where** [CRITERION](../03-research/phase-039-training-cost/CRITERION.md).

### 039-21 — Cross-coherence control

- **Target** Is the missing direction visible with the common table?
- **Idea** Combine the first three labels of the 038 assignment. Compare normalized opposite phases and a randomized mixture control.
- **Outcome** CONDITIONAL. FCT1. The common encoder predicts a three-word event gap above .109 for opposite real TX phases under the LF4 assumptions.
- **Why it stops** One event cannot establish uniform calibration.
- **Reopens if** Independent counts or quantified probe imperfections become available.
- **Where** [TRIAL](../03-research/phase-039-training-cost/TRIAL.md).

### 039-22 — Clock and storage

- **Target** What resources are needed at the sufficient count?
- **Idea** Separate calibration and signal launches, references and validation. Price classical counters and state a conditional throughput example.
- **Outcome** CONDITIONAL. FCT2. The sufficient training schedule uses one reference attempt per signal and fits 81 counters at 32 bits each.
- **Why it stops** Independent rate and long-run stability are unmeasured.
- **Reopens if** A repetition or reset model is supplied.
- **Where** [TRIAL](../03-research/phase-039-training-cost/TRIAL.md).

### 039-23 — Compare the relevant statistical tools

- **Target** Do previous trade-off and score formulas already apply directly?
- **Idea** Locate the exact losses and conditional experiments. Compare quantized observations with conditional event probabilities.
- **Outcome** CITED. FCR3. Prior results on weighted POVM duals, quantization, ordered clustering and sequential testing cover distinct ingredients.
- **Why it stops** The comparison covers selected precedents only.
- **Reopens if** A closer finite training guarantee or a full citation audit is available.
- **Where** [bibliography/README](../03-research/phase-039-training-cost/bibliography/README.md).

### 039-24 — Adaptive likelihood increments

- **Target** Can a finite comparison improve the affinity product in 039-8?
- **Idea** Write transcript densities relative to conditional midpoints. Telescope a smoothed likelihood minimum with a third-order error allowance.
- **Outcome** PROVED. FCO1. Bounded conditional half contrasts and second moments imply a finite Gaussian overlap lower bound with explicit remainders.
- **Why it stops** The upper derivative guards need uniform increment bounds.
- **Reopens if** A smaller remainder follows from extra conditional information.
- **Where** [OVERLAP](../03-research/phase-039-training-cost/OVERLAP.md).

### 039-25 — Smooth the detector alternatives

- **Target** Can near-dark cells keep finite likelihood ratios under perturbation?
- **Idea** Use a common squared correction in two orthogonal copies. Forget the copy and retain exactly the original raw labels.
- **Outcome** PROVED. FCO2. A normalized two-copy dilation gives a pair or triple with explicit drift, conditional moments and simultaneous event constraints.
- **Why it stops** A larger correction consumes drift budget.
- **Reopens if** The physical fault class supplies a more efficient common center.
- **Where** [OVERLAP](../03-research/phase-039-training-cost/OVERLAP.md).

### 039-26 — Charge the center once

- **Target** Does a third device strengthen the binary test?
- **Idea** Compare adjacent success regions along the affine tilt. Bound both overlaps by total failure over the three devices.
- **Outcome** PROVED. FCO3. For three disjoint success sets with confidence .95 the two adjacent overlaps must sum to at most .15.
- **Why it stops** Three devices must fit inside the same drift ball.
- **Reopens if** A higher packing fits or non-collinear directions improve the lower test.
- **Where** [OVERLAP](../03-research/phase-039-training-cost/OVERLAP.md).

### 039-27 — Choose a common adverse direction

- **Target** Can the direction in 039-9 cover every acceptable learned score?
- **Idea** Separate the convex residual image from an open norm ball. Factor the supporting functional by polar decomposition.
- **Outcome** PROVED. FCS1. The smallest dilation residual norm for a feasible raw event equals the largest guaranteed transverse response of one contraction and state.
- **Why it stops** This identity optimizes only the stated linear response.
- **Reopens if** A different fault model or a simultaneous event construction is available.
- **Where** [PRICE](../03-research/phase-039-training-cost/PRICE.md).

### 039-28 — Project the physical score

- **Target** What replaces a single fitted score in 039-10?
- **Idea** Write the residual variance as a difference of two variances. Project the input contrast onto the raw range of the encoder.
- **Outcome** PROVED. FCS2. A projected score norm and target variance bound the squared residual from below for any fixed stochastic assignment.
- **Why it stops** One event may miss joint costs.
- **Reopens if** A multi-event test or a sharper dual is supplied.
- **Where** [PRICE](../03-research/phase-039-training-cost/PRICE.md).

### 039-29 — Test the grouped Fisher shortcut

- **Target** Does the ordinary grouped score replace the projected score for random assignments?
- **Idea** Pass a symmetric binary contrast through a random bit flip. Compare the raw variance with the variance paid by the observed label.
- **Outcome** NO-GO. FCS3. A randomized binary encoder violates the proposed raw variance inequality with grouped Fisher information.
- **Why it stops** The observed label adds independent noise.
- **Reopens if** The assignment is deterministic or the allowed perturbation includes the label coins.
- **Where** [PRICE](../03-research/phase-039-training-cost/PRICE.md).

### 039-30 — Use the finite bright alphabet

- **Target** Does quantization force a uniform loss for deterministic encoders?
- **Idea** Order the bright scores and fit weighted means on intervals. Prove monotone optimal splits and preserve the dedicated rejection.
- **Outcome** PROVED. FCS4. Every deterministic eight-word bright assignment loses at least the optimal weighted eight-center distortion of the scalar score.
- **Why it stops** The scalar minimization relaxes simultaneous constraints.
- **Reopens if** A joint score distortion or a valid extension to randomized assignments is available.
- **Where** [PRICE](../03-research/phase-039-training-cost/PRICE.md).

### 039-31 — Transfer the finite scores

- **Target** Can low-mass cells invalidate the nominal calculation?
- **Idea** Bound true scores using positivity instead of dividing by small measured probabilities. Transfer the variational expression before optimizing the assignment.
- **Outcome** NUMERICAL. FCS5. The mask, Gram, column and rounding guards give the five residual floors and bright distortion above .006907003.
- **Why it stops** Mixtures and contrasts were selected after inspection.
- **Reopens if** New direction choices survive the same transfer or the model inputs change.
- **Where** [PRICE](../03-research/phase-039-training-cost/PRICE.md).

### 039-32 — Exclude short training after compression

- **Target** Which adaptive budgets fail for the specified event demands?
- **Idea** Apply the smoothed triple to the common spectral witness and the fixed-table Fourier tests. Use a pair on the raw conjugate test where triple drift would exceed the allowance.
- **Outcome** CONDITIONAL. FCS6. At least 18200001 launches are needed overall, 19100001 with deterministic assignment and 46400001 with the table of 038.
- **Why it stops** The counts are separate floors and cannot be added.
- **Reopens if** Costs across events can be combined or all admissible stochastic encoders can be further restricted.
- **Where** [PRICE](../03-research/phase-039-training-cost/PRICE.md).

### 039-33 — Separate the nominal response

- **Target** Can 039-15 avoid the same diameter charge on the leading contribution?
- **Idea** Keep the signed inverse relation exact. Bound only the product of interpolation and inverse errors by the full diameter.
- **Outcome** PROVED. FCU1. On the stated good events the empirical decoder error separates into weighted clipping, a bounded inverse correction and a nominal response term.
- **Why it stops** The nominal term still depends on the requested axis.
- **Reopens if** A smaller nonlinear remainder or a different decoder is available.
- **Where** [CONCENTRATION](../03-research/phase-039-training-cost/CONCENTRATION.md).

### 039-34 — Control negative energy density

- **Target** How much energy clipping is required by the confidence envelope?
- **Idea** Bound the pointwise oscillation under the inverse map. Interpolate the signed forms and integrate convex chords with inflated weights.
- **Outcome** NUMERICAL. FCU2. Panel interpolation and the pointwise oscillation give energy clipping below .00001048 including drift.
- **Why it stops** Each envelope treats the label perturbations separately.
- **Reopens if** Joint perturbation constraints or a smaller verified envelope become available.
- **Where** [CONCENTRATION](../03-research/phase-039-training-cost/CONCENTRATION.md).

### 039-35 — Both Fourier responses

- **Target** Can one control the full conjugate laws without the diameter bound of 039-16?
- **Idea** Use the sum of the packet intensities as a Cauchy weight. Apply Parseval to the first two derivatives and remove common zeros.
- **Outcome** PROVED. FCU3. The Fourier quadratic integral dominates nominal marginal TV after scaling and has midpoint error at most 16.5 times squared step for unit Frobenius inputs.
- **Why it stops** The integral is a majorant.
- **Reopens if** A sharper positive weighting or exact directional norm is certified.
- **Where** [CONCENTRATION](../03-research/phase-039-training-cost/CONCENTRATION.md).

### 039-36 — Enclose the two Grams

- **Target** Do the finite blocks cover the continuous Fourier lines?
- **Idea** Use 512 midpoints per block. Restore the native widths and omitted mixed mass with explicit rounding guards.
- **Outcome** NUMERICAL. FCU4. The two Fourier Gram calculations cover quadrature, tails and rounding with squared-norm additions .0026 and .0072.
- **Why it stops** Both tails are bounded using the mixed state.
- **Reopens if** More precise tail bounds or native grids change the risk calculation.
- **Where** [CONCENTRATION](../03-research/phase-039-training-cost/CONCENTRATION.md).

### 039-37 — Control learned directional errors

- **Target** How can the probability test in 039-17 treat any of the three Grams?
- **Idea** Factor each matrix into nine real feature rows. Integrate the exponential against a truncated Gaussian in 81 dimensions.
- **Outcome** PROVED. FCU5. A nine-block Gaussian integral and covariance order give a simultaneous state bound for each of the three response Grams.
- **Why it stops** The three norms are tested separately.
- **Reopens if** A joint concentration test exploits their dependence.
- **Where** [CONCENTRATION](../03-research/phase-039-training-cost/CONCENTRATION.md).

### 039-38 — Check training margins

- **Target** Are both confidence and strict physical error covered after interpolation?
- **Idea** Verify the determinant products by rational pivots. Recheck the printed floors with enough digits to certify each multiplier.
- **Outcome** NUMERICAL. FCU6. The five failure ceilings sum to .045302774 and the largest TV ceiling is .000049911790.
- **Why it stops** No count optimization was performed.
- **Reopens if** A stronger probability estimate or smaller feasible choice is available.
- **Where** [CONCENTRATION](../03-research/phase-039-training-cost/CONCENTRATION.md).

### 039-39 — Reduce the 039-18 budget

- **Target** Can all delayed requests pass with fewer than ten billion calibrated signals?
- **Idea** Combine the five confidence controls with the new clipping charges. Keep the same trusted inputs and matching reference attempts.
- **Outcome** CONDITIONAL. FCU7. The 038 table with nine blocks of 1100000000 trusted probes satisfies the 039 task in 9900000000 launches.
- **Why it stops** Independent resets and sustained stationarity are assumed.
- **Reopens if** A lower budget, tighter construction or calibrated hardware model is available.
- **Where** [CONCENTRATION](../03-research/phase-039-training-cost/CONCENTRATION.md).

### 039-40 — Finite identification test

- **Target** How much conditional separation is needed to identify two physical models?
- **Idea** Couple matching outputs until the first discrepancy. Check sharpness with exclusive flags on otherwise blank records.
- **Outcome** PROVED. FCI1. A per-history TV discrepancy at most epsilon forces the sum of two identification errors to be at least the Nth power of one minus epsilon.
- **Why it stops** This uses only uniform conditional TV.
- **Reopens if** A specific alternative predicts more detailed probabilities or energy dependence.
- **Where** [IDENTIFICATION](../03-research/phase-039-training-cost/IDENTIFICATION.md).

### 039-41 — Test the constituent interpretation

- **Target** Can added information on electron motion alone identify a smaller constituent?
- **Idea** Compare a one-electron model and a hidden-factor encoding on all accessible controls. Propagate the equivalence through learning and readout.
- **Outcome** NO-GO. FCI2. Identical raw responses on the accessible subspace preclude constituent identification at every training budget even with a measurable inference gain.
- **Why it stops** The example does not decide models with distinct interactions.
- **Reopens if** A specific constituent model makes distinguishable predictions after nuisance controls.
- **Where** [IDENTIFICATION](../03-research/phase-039-training-cost/IDENTIFICATION.md).

### 039-42 — Check simultaneous precedents

- **Target** Which previous results cover the projected score argument?
- **Idea** Compare minimum-variance duals and common projections with a dedicated rejection. Check the conditional statistic against the observed word and locate the Haar measure result.
- **Outcome** CITED. FCR4. Efficient duals, Pearson information, Fisher order maps, common subspace limits and complex simplex averages have prior sources.
- **Why it stops** These precedents do not establish priority of the combined calculation.
- **Reopens if** A dedicated equivalence or citation audit is undertaken.
- **Where** [bibliography/README](../03-research/phase-039-training-cost/bibliography/README.md).

### 039-43 — A shared full response space

- **Target** Can stochastic assignments avoid every loss in 039-28?
- **Idea** Center the raw event probabilities in a common state. Use the bijection between the small function space and responses to express the rejection indicator by the same rules.
- **Outcome** PROVED. FCD1. At full response rank a dedicated rejection forces a common residual and an excess variance at least its squared norm divided by the squared minimum coefficient one-norm.
- **Why it stops** The event attaining the lower bound is unspecified.
- **Reopens if** The cost can be transferred to a particular event or training loss.
- **Where** [SHARING](../03-research/phase-039-training-cost/SHARING.md).

### 039-44 — Solve the signed comparison

- **Target** Is the rejection bound exact for unrestricted real scores?
- **Idea** Choose a supporting functional of the symmetric response hull. Embed the restricted function space into small stochastic perturbations of a uniform bright assignment.
- **Outcome** PROVED. FCD2. The common excess bound is attained for real conditional scores by a linear section from a supporting plane, including bounded spanning families.
- **Why it stops** Word scores can be negative and the emitted word variance can be larger.
- **Reopens if** Probability constraints or an exact decoder construction control the signs.
- **Where** [SHARING](../03-research/phase-039-training-cost/SHARING.md).

### 039-45 — Test the source of the cost

- **Target** Is a word count alone sufficient to predict loss?
- **Idea** Keep only a smaller list and include the rejection separately. Compare with an extra bright word and with a free alphabet of the original size.
- **Outcome** PROVED. FCD3. In the signed comparison a deficient response list, one extra bright label or release of the dedicated rejection permits zero excess.
- **Why it stops** The statements concern conditional real scores.
- **Reopens if** An analogous result is established under positive normalization.
- **Where** [SHARING](../03-research/phase-039-training-cost/SHARING.md).

### 039-46 — Two Fourier windows on the shared record

- **Target** Does a full-rank list survive the allowed error and the column uncertainty?
- **Idea** Replace one time window of 037 by a position window. Bound the residual with a block matrix and transfer the response inverse uniformly.
- **Outcome** NUMERICAL. FCD4. Six band masks and one window on each conjugate axis force conditional variance excess above .000461954 on some event for every nominally successful rule.
- **Why it stops** The reference state and nominal measurement are fixed.
- **Reopens if** Another raw law or a stronger family-wide certificate is available.
- **Where** [SHARING](../03-research/phase-039-training-cost/SHARING.md).

### 039-47 — Test the word variance

- **Target** Can one test the prediction without seeing raw cells?
- **Idea** Bound the efficient benchmark from below. Measure paired conditional word scores on one trusted mixture after freezing the rule.
- **Outcome** CONDITIONAL. FCD5. At nominal response successful calibration forces an observable variance excess above .00037 on one event, with a separate ten-million-pair falsification test.
- **Why it stops** A pass cannot establish full calibration and response drift changes the thresholds.
- **Reopens if** Validation data or a uniform physical drift comparison are supplied.
- **Where** [SHARING](../03-research/phase-039-training-cost/SHARING.md).

### 039-48 — Control likelihood skew

- **Target** Can the remainder in 039-24 be reduced using the same amplitude budget?
- **Idea** Retain the squared amplitude spent on each increment. Complete a square against the spatial derivative of the smoothed binary minimum.
- **Outcome** PROVED. FCH1. A conditional quadratic penalty on large likelihood increments bounds finite weighted overlap under adaptive probing.
- **Why it stops** The comparison still uses a worst-case derivative envelope.
- **Reopens if** A stronger moment control or a matching testing experiment is specified.
- **Where** [PACKING](../03-research/phase-039-training-cost/PACKING.md).

### 039-49 — Share the central failure across directions

- **Target** Can 039-26 use more than two outer alternatives?
- **Idea** Place a two-dimensional perturbation in one copy. Use two residual copies for the fixed normalization and compare a least-favored outer decision with the center.
- **Outcome** PROVED. FCH2. A common center with k disjoint alternatives imposes a weighted edge test, and the three-copy family has uniform conditional increment bounds.
- **Why it stops** All outer successes must also be disjoint.
- **Reopens if** A denser packing or another resource allocation is feasible.
- **Where** [PACKING](../03-research/phase-039-training-cost/PACKING.md).

### 039-50 — Normalize all perturbations together

- **Target** How can one separate the outer pairs with the same raw devices?
- **Idea** Right-multiply both residuals by a common inverse. Test the direction of each difference using that same matrix as an input state after normalization.
- **Outcome** PROVED. FCH3. A common positive matrix normalizes the two score lifts while preserving linear differences on every edge of the hexagon.
- **Why it stops** The sufficient matrix inequalities can waste information.
- **Reopens if** A sharper common majorant or a higher-dimensional family is certified.
- **Where** [PACKING](../03-research/phase-039-training-cost/PACKING.md).

### 039-51 — Check the spectral packing

- **Target** Can rounded score directions satisfy all physical separation tests?
- **Idea** Form five raw moments and enclose the packet matrices. Integrate six sign masks with directed errors and test the common order before counting probes.
- **Outcome** NUMERICAL. FCH4. The six directional mask contrasts exceed .6372 and one positive majorant of trace below .405 covers all lifted scores.
- **Why it stops** Directions and smoothing constants were screened on the model.
- **Reopens if** A new set of physical directions improves the count.
- **Where** [PACKING](../03-research/phase-039-training-cost/PACKING.md).

### 039-52 — Price the seven devices

- **Target** Does the planar packing improve the full adaptive lower bound of 039-32?
- **Idea** Use the same common center for six alternatives and compare weighted overlaps. Repeat the scalar tests with sharper finite increments for the restricted comparators.
- **Outcome** CONDITIONAL. FCH5. The universal floor is 23600001 launches even for the spectral request, and table 038 needs at least 49500001 on a Fourier request.
- **Why it stops** Raw access was allowed during training and simultaneous event costs were not added.
- **Reopens if** An encoder-dependent comparison or a joint directional experiment is certified.
- **Where** [PACKING](../03-research/phase-039-training-cost/PACKING.md).

### 039-53 — Control the dual columns separately

- **Target** Can different inverse columns consume different confidence budgets?
- **Idea** Test printed dual orders one at a time. Transfer label-specific oscillations and use the exterior mixed density directly for position.
- **Outcome** NUMERICAL. FCV1. Individual dual guards preserve the signed diameter and give clipping ceilings .00001063, .000004331 and .00000612.
- **Why it stops** Calibration still uses the same SIC frequencies.
- **Reopens if** Sharper response-specific errors or a different frame are available.
- **Where** [DIRECTIONS](../03-research/phase-039-training-cost/DIRECTIONS.md).

### 039-54 — Weight the two Fourier laws

- **Target** Can a sharper common state bound retain full Fourier tails?
- **Idea** Change the positive intensity denominator and compensate in the coefficient matrix. Keep the actual spectral cross covariances in place of a common eigenvalue ceiling.
- **Outcome** PROVED. FCV2. A diagonal Fourier weight of trace three preserves the derivative bound in transformed coordinates, and the full spectral covariance bounds the energy term.
- **Why it stops** These weights are choices of majorant.
- **Reopens if** A sharper certified weight or other directional estimate is provided.
- **Where** [DIRECTIONS](../03-research/phase-039-training-cost/DIRECTIONS.md).

### 039-55 — Bound the true state supremum

- **Target** Can the learner avoid paying for the entire probe stack in 039-37?
- **Idea** Project onto a maximizing response direction after training. Integrate its Hermitian expectation using the complex simplex law and a tangent bound.
- **Outcome** PROVED. FCV3. Averaging the twentieth power of a real linear qutrit response norm over pure inputs lower-bounds .0015 times the twentieth power of its maximum.
- **Why it stops** The power estimate loses information about other output directions.
- **Reopens if** A smaller moment cost or exact distribution of the maximum is available.
- **Where** [DIRECTIONS](../03-research/phase-039-training-cost/DIRECTIONS.md).

### 039-56 — Integrate the calibration fluctuations

- **Target** Can the pure-state comparison be used at finite count?
- **Idea** Bound coefficients of centered scalar generating series. Average weights over the probes and integrate an auxiliary Gaussian exactly by power traces.
- **Outcome** PROVED. FCV4. The vector prediction moment is controlled by nine covariance power traces and explicit finite-block corrections for independent bounded draws.
- **Why it stops** Jensen and the final moment tail can be loose.
- **Reopens if** Dependence between directions or a sharper finite-sample estimate is available.
- **Where** [DIRECTIONS](../03-research/phase-039-training-cost/DIRECTIONS.md).

### 039-57 — Verify directional margins

- **Target** Do the modified clipping and moment bounds hold together?
- **Idea** Use rational products on the three Gram matrices. Check the tangent, finite correction terms and all confidence ceilings.
- **Outcome** NUMERICAL. FCV5. The directional confidence ceilings sum to .046196180 and the largest TV ceiling is .000049941235.
- **Why it stops** No search optimality follows from a passing budget.
- **Reopens if** The input weights, moment order or claimed budget change.
- **Where** [DIRECTIONS](../03-research/phase-039-training-cost/DIRECTIONS.md).

### 039-58 — Lower the sufficient count

- **Target** Can the same physical learner beat the budget of 039-39?
- **Idea** Use the directional confidence estimates for the actual signal-state family. Combine them with the two empirical frequency events and preserve the same inverse and positive correction.
- **Outcome** CONDITIONAL. FCV6. The unchanged nine-probe learner and table 038 suffice at 5310000000 trusted launches for the original 039 task.
- **Why it stops** The upper and necessary counts differ and stationarity is untested.
- **Reopens if** A more efficient construction, matched converse or physical rate model is established.
- **Where** [DIRECTIONS](../03-research/phase-039-training-cost/DIRECTIONS.md).

### 039-59 — Test positivity at equality

- **Target** Can an optimal signed score fit a single energy law on every raw cell?
- **Idea** Expand the residual sum around the equality scores. Compare the forced values with the range of a linear combination of overlapping events.
- **Outcome** PROVED. FCC1. The weighted residual identity turns a violated incidence inequality into a strictly positive excess beyond the real-score minimum.
- **Why it stops** The gap bound depends on a nonzero coefficient and a physical cell mass.
- **Reopens if** A stronger integrated consistency or many-cell witness is available.
- **Where** [CONSISTENCY](../03-research/phase-039-training-cost/CONSISTENCY.md).

### 039-60 — Protect the active coefficient signs

- **Target** Does the contradiction survive transfer to physical response columns?
- **Idea** Test both the initial six-mask combination and the three-mask control. Bound signed inverse coefficients by trace norms and enclose the physical score Gram.
- **Outcome** NUMERICAL. FCC2. The two signed combinations at cell 5982 exceed 2.172974 and 1.027895 with physical ceilings two and one, for the respective test weights.
- **Why it stops** The two comparisons use different probe weights and error assumptions.
- **Reopens if** A new mask or state gives a stronger stable violation.
- **Where** [CONSISTENCY](../03-research/phase-039-training-cost/CONSISTENCY.md).

### 039-61 — Separate the signed and physical optima

- **Target** Can a stochastic assignment attain the signed comparison under the original marginal tolerance?
- **Idea** Use the common rejection identity and the three-mask constraint. Lower-bound the additional conditional variance using the probability of the violating cell.
- **Outcome** NO-GO. FCC3. For the nominal LF4 reader at w equal to .002, the allowed approximate task precludes equality in the signed variance minimum for the achieved responses.
- **Why it stops** The certified additional gap is tiny and does not yet price training.
- **Reopens if** A quantitative positive-kernel optimum or a calibration-rate transfer is provided.
- **Where** [CONSISTENCY](../03-research/phase-039-training-cost/CONSISTENCY.md).

### 039-62 — Compare intrinsic noise and spherical moments

- **Target** Which parts of the noise and moment calculations have direct antecedents?
- **Idea** Compare conditional noise of a parent POVM with the projection in FCS1. Check the extraction of mixed moments of uniform vector states by reciprocal determinants.
- **Outcome** CITED. FCR5. Polterovich treats noise after smearing and Dunkl et al. give the reciprocal determinant method for spherical moments.
- **Why it stops** The two antecedents do not decide the calibration task.
- **Reopens if** Check full priority for the combined sampler before asserting novelty.
- **Where** [bibliography/README](../03-research/phase-039-training-cost/bibliography/README.md).

### 039-63 — Apply one positive decoder to many trial directions

- **Target** Can imposed probabilities constrain a list of separately optimized trial scores?
- **Idea** Use the nominally successful decoder only to pick positive laws. Pull each event back to the common eight-dimensional centered image of the fixed encoder and add lower tests with nonnegative coefficients.
- **Outcome** PROVED. FCJ1. A common inverse turns positive marginal laws into an integrated lower bound on the average excess of even separately chosen scores.
- **Why it stops** Full response rank and a fixed encoder are essential.
- **Reopens if** A larger alphabet or rank-deficient task needs an alternative to the inverse.
- **Where** [LAWS](../03-research/phase-039-training-cost/LAWS.md).

### 039-64 — Aggregate the raw cell constraints

- **Target** How far is the conditional optimum for physical laws from the signed comparison?
- **Idea** Choose unions of spectral and Fourier bins with negative predicted mass at each raw output. Combine the deficits after transferring the inverse, target errors and probe weights.
- **Outcome** NUMERICAL. FCJ2. At w equal to .88 and .99 the common average excess exceeds .000050769 and .000126259 respectively, over five and 1797 times the corresponding signed upper bounds.
- **Why it stops** These ratios concern excess variance for eight specified responses.
- **Reopens if** A different mask family or a sharper joint bound on the achieved response is certified.
- **Where** [LAWS](../03-research/phase-039-training-cost/LAWS.md).

### 039-65 — Move the integrated constraint into the physical calibration test

- **Target** Does a lower bound on many event scores select one calibration adversary?
- **Idea** Choose the minimizing intrinsic noise separately for each trial event after fixing the encoder. Apply the common excess inequality to this list and separate on the largest intrinsic norm.
- **Outcome** PROVED. FCJ3. The average excess adds to an average baseline in a bound on the largest of eight minimized intrinsic noises for any feasible encoder.
- **Why it stops** The averaging step can dilute evidence on the most costly event.
- **Reopens if** A weighted inequality retains the signal direction with the largest training cost.
- **Where** [LAWS](../03-research/phase-039-training-cost/LAWS.md).

### 039-66 — Test a symmetric pair with joint positivity

- **Target** Can combining several cuts on one cell change a finite training test?
- **Idea** Put the separation threshold between the single-cut and joint certificates for the .88 probe. Apply FCH1 to the symmetric devices selected by FCJ3.
- **Outcome** CONDITIONAL. FCJ4. The combined certificate excludes 3100000 launches, while the single-cut version misses that selected separation threshold.
- **Why it stops** The pair and threshold are retrospective and give a weaker count than the spectral test.
- **Reopens if** An integrated constraint improves an unrestricted or table-specific converse.
- **Where** [LAWS](../03-research/phase-039-training-cost/LAWS.md).

### 039-67 — Check the count effect of averaging

- **Target** Does the tested joint certificate raise the strongest known universal exclusion?
- **Idea** Compare its guaranteed squared slope and finite count with the FCH5 test. Retain the entire accounting of independent event choices.
- **Outcome** NO-GO. FCJ5. The averaged certificate alone falls below the earlier universal exclusion despite its strict positivity penalty.
- **Why it stops** It does not characterize the largest slope or information available from the emitted words.
- **Reopens if** The compressed calibration distributions or a sharper directional certificate change the comparison.
- **Where** [LAWS](../03-research/phase-039-training-cost/LAWS.md).

### 039-68 — Bound an arbitrary pair of tilted devices

- **Target** Can the full drift penalty be avoided in the contrast error of the six alternatives?
- **Idea** Keep the first moment squared in the dilation norm. Pull a common successful effect through the shared normalization and control the tilt by its actual pairing with the contrast.
- **Outcome** PROVED. FCN1. Centering at one half and testing the tilt in its contrast direction gives a separation inequality for every pair in the seven-device family.
- **Why it stops** The inequality requires one common normalization and bounds on the mask center.
- **Reopens if** A higher dimensional family admits the same kind of common control.
- **Where** [COHERENT](../03-research/phase-039-training-cost/COHERENT.md).

### 039-69 — Use a coherent analysis state

- **Target** Can a nondiagonal qutrit improve the normalized spectral perturbation?
- **Idea** Compute the score with the coherent probe and certify the packet Gram and six moments by positive pivots. Compare radial clipping, narrower mass guards and the diagonal probe.
- **Outcome** NUMERICAL. FCN2. All six spectral contrasts exceed .6376 and the normalized separation numerator exceeds .0503704 with normalization .3958.
- **Why it stops** The state search and spectral masks are not proved optimal.
- **Reopens if** Other coherent directions improve the normalized response with controlled drift.
- **Where** [COHERENT](../03-research/phase-039-training-cost/COHERENT.md).

### 039-70 — Price six closer alternatives

- **Target** What training count does the coherent-state construction exclude?
- **Idea** Test all pairs including the outer pairs using FCN1 and FCN2. Bound the weighted adaptive overlap at the reduced radius.
- **Outcome** CONDITIONAL. FCN3. At least 26000001 calibration launches are necessary even for the spectral law alone under the full stationary drift ball.
- **Why it stops** The comparison allows raw training access and gives no matching learner.
- **Reopens if** A stricter statistical comparison or a matching upper bound is available.
- **Where** [COHERENT](../03-research/phase-039-training-cost/COHERENT.md).

### 039-71 — Distribute launches unequally

- **Target** How should probe-specific variances and common drift enter simultaneous confidence?
- **Idea** Use the sample size of each probe in the exponential bound. Optimize the sum over subset tails on the vertices of the common signed shift ball.
- **Outcome** PROVED. FCW1. The unequal-block frequency bound uses one common shift per dual and a weighted variance envelope for each subset.
- **Why it stops** The exponential and subset union bounds may be loose.
- **Reopens if** A sharper joint confidence set or a changed schedule is checked.
- **Where** [PAIRED](../03-research/phase-039-training-cost/PAIRED.md).

### 039-72 — Reserve a state-dependent clipping allowance

- **Target** Can favorable clipping on a given state leave room for more calibration error on that state?
- **Idea** Recompute the energy panels and bound the signed ends of the position integral separately. Use SIC interpolation to reserve an operator-valued remainder for every input.
- **Outcome** NUMERICAL. FCW2. Each residual allowance exceeds 35 times the identity in micro-TV units, with exterior X charge below .43 in those units.
- **Why it stops** This is a certificate for the specific positive correction.
- **Reopens if** Another correction or tighter exterior bound changes the state-wise budget.
- **Where** [PAIRED](../03-research/phase-039-training-cost/PAIRED.md).

### 039-73 — Retain paired coefficients in the moment inequality

- **Target** How can the worst calibrated state be bounded with its own residual allowance?
- **Idea** Change input by the square root of the allowance and keep pairs of squared SIC coefficients in Jensen averaging. Extract mixed moments from the reciprocal determinant by a complex Gaussian integral.
- **Outcome** PROVED. FCW3. The transformed twentieth moment controls the worst prediction direction and admits an exact finite paired sum for unequal blocks.
- **Why it stops** Jensen and finite-moment tail estimates lose information about higher correlations.
- **Reopens if** A sharper dependence bound or different loss is tested.
- **Where** [PAIRED](../03-research/phase-039-training-cost/PAIRED.md).

### 039-74 — Check all five failure ceilings

- **Target** Does the new schedule retain the full simultaneous guarantee?
- **Idea** Check the phase factors, detector perturbations, covariance powers and clipping transfers in rational arithmetic. Compare equal blocks and the unsuccessful coarser moment tests.
- **Outcome** NUMERICAL. FCW4. The two frequency and three direction failure ceilings sum to .048080266 with positive state-wise slack.
- **Why it stops** The search is finite and selected after inspecting the same model.
- **Reopens if** A new sample allocation or threshold changes at least one ceiling.
- **Where** [PAIRED](../03-research/phase-039-training-cost/PAIRED.md).

### 039-75 — Lower the sufficient count with the same nine labels

- **Target** Can the count of 039-58 be reduced while retaining the target and drift class?
- **Idea** Use 484, 352 and 484 million incident signals per phase factor on the three cyclic pairs. Normalize each block separately and use the unchanged positive decoder.
- **Outcome** CONDITIONAL. FCW5. 3960000000 trusted launches suffice at confidence above .951919 for both delayed tasks with strict .00005 worst marginal TV.
- **Why it stops** The minimum and physical stability over this schedule are unknown.
- **Reopens if** A smaller budget, matching lower bound or measured stability model is available.
- **Where** [PAIRED](../03-research/phase-039-training-cost/PAIRED.md).

### 039-76 — Take a physical midpoint after transmission

- **Target** Which slope can a learner see on 039-70?
- **Idea** Retain the normalized device family and the actual grouping from 038. Differentiate with respect to twice the physical tilt.
- **Outcome** PROVED. FCX1. The word law is affine in twice the tilt with a common input metric on each center-to-outer edge.
- **Why it stops** Local slopes alone give no finite error rate.
- **Reopens if** A different admissible physical path or encoding is specified.
- **Where** [WORDS](../03-research/phase-039-training-cost/WORDS.md).

### 039-77 — Check the proposed attainability theorem

- **Target** What does the journal version claim for one scalar parameter?
- **Idea** Check the published supplement against preprint v2. Match the block optimization and permitted probes.
- **Outcome** CITED. FCM1. Das et al. state general equality to the bare optimum in supplementary Theorem 4 and Corollary 1.
- **Why it stops** The citation documents the statement. Its validity requires a separate check.
- **Reopens if** A correction or different operational restriction appears.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-78 — Test two random Pauli axes

- **Target** Can an accessible reference raise the maximum Fisher information for one detector parameter?
- **Idea** Encrypt an ideal sign with a random flip and disclose the axis at output. Compare the best Bloch vector with a conditional measurement on a Bell partner.
- **Outcome** PROVED. FCM2. At visibility one half, four full-rank qubit effects give exact optima 2/3 bare and 4/3 assisted.
- **Why it stops** This control measures detector visibility.
- **Reopens if** An altered preparation budget or readout architecture is required.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-79 — Identify the extension optimum

- **Target** What does the free skew optimization compute?
- **Idea** Solve the conditional Sylvester equations and extend the skew action off the input support. Separate the matrix upper set from smaller scalar matrices.
- **Outcome** PROVED. FCM3. For strictly positive finite POVMs the extension equals the one-use optimum with a retained purification.
- **Why it stops** This is a local scalar result.
- **Reopens if** Singular effects, several parameters or restricted readout are specified.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-80 — Remove the reference after exchanging extrema

- **Target** Does the pure-state argument following SM.II.20 always work?
- **Idea** Compare linear maximization for fixed corrections with maximization of the lower envelope. Apply the full-rank example and test a common eigenbasis.
- **Outcome** NO-GO. FCM4. Universal bare attainment fails because a minimizing envelope can prefer a mixed input marginal strictly.
- **Why it stops** The upper bound and commuting case survive.
- **Reopens if** A restricted class with a provably pure optimizer is identified.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-81 — Compare decompositions of one marginal

- **Target** When can classical preparation information replace the retained system?
- **Idea** Use the purification representation from 025. Resolve each conditional measurement into vectors and compare the maximizing ensembles.
- **Outcome** PROVED. FCM5. Equality holds exactly when one maximizing marginal admits a common optimal decomposition across all report terms.
- **Why it stops** This criterion alone gives no stability margin.
- **Reopens if** An approximate equality or a test under costs is proposed.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-82 — Use spin as the accessible system

- **Target** Could ordinary electron spin produce the gain of the random-axis experiment?
- **Idea** Assume spin-preserving orbital routing and independent binary spin noise. Compare dephasing and loss of the spin record.
- **Outcome** CONDITIONAL. FCM6. At visibility one half, spin contrast above 2 over square root seven suffices and is necessary for this protocol to beat the ideal bare optimum.
- **Why it stops** Independent calibration is assumed and ordinary spin already explains the advantage.
- **Reopens if** A calibrated joint response including spin errors or a distinct constituent prediction is available.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-83 — Optimize a noisy informationally complete detector

- **Target** Does the separation require redundant effects?
- **Idea** Control Fisher information and affinity with the first two design moments. Exhibit extremal inputs for the two smallest symmetric examples.
- **Outcome** PROVED. FCY1. A two-point Hermite comparison gives sharp bare information and minimum affinity for the noisy tetrahedral and Hesse detectors.
- **Why it stops** Equality may fail for other designs.
- **Reopens if** An alternative design or loss needs a sharp bound.
- **Where** [DESIGNS](../03-research/phase-039-training-cost/DESIGNS.md).

### 039-84 — Recover the hidden endpoint choice

- **Target** What experiment bounds every assisted strategy on these families?
- **Idea** Simulate the channel with endpoint bits. Read the bit with a conditional projector on a maximally entangled input.
- **Outcome** PROVED. FCY2. The assisted noisy design experiment with N independent uses is equivalent to N Bernoulli bits of probability [1+(d−1)θ]/d.
- **Why it stops** Conditional tests on the reference are trusted.
- **Reopens if** A restricted readout or dependent channel is specified.
- **Where** [DESIGNS](../03-research/phase-039-training-cost/DESIGNS.md).

### 039-85 — Price the reference dimension

- **Target** How large must the reference be to recover full information?
- **Idea** Use conditional variance of the binary score. Bound the remaining uncertainty through overlap of conditional blocks and the design moments.
- **Outcome** PROVED. FCY3. Reference dimension d is necessary and sufficient for one-use optimality on a d-dimensional noisy projective two-design in the stated range.
- **Why it stops** The lower bound on the deficit need not be sharp at intermediate ranks.
- **Reopens if** An intermediate-rank optimum is sought.
- **Where** [DESIGNS](../03-research/phase-039-training-cost/DESIGNS.md).

### 039-86 — Resolve incomplete qubit entanglement

- **Target** What is the best tetrahedral information for a fixed Schmidt spectrum?
- **Idea** Solve a two-dimensional conditional regression. Optimize its orientation by the two design moments.
- **Outcome** PROVED. FCY4. At Bloch radius r the pure-input tetrahedral optimum is [1−2r²/(3+θr)]/(1−θ²).
- **Why it stops** Pure joint states and ideal conditional tests are assumed.
- **Reopens if** A mixed-state, higher-dimensional or constrained-control comparison is needed.
- **Where** [DESIGNS](../03-research/phase-039-training-cost/DESIGNS.md).

### 039-87 — Distinguish noisy designs at a fixed count

- **Target** Can the reference meet two error targets forbidden to adaptive bare launches?
- **Idea** Compare exact binomial decisions with tensorized affinity. Use 039-24 for a close pair where the affinity bound is insufficient.
- **Outcome** CONDITIONAL. FCY5. For visibility 1/4 versus 3/4 the assisted Hesse test at 21 uses and tetrahedral test at 32 meet both five percent errors while all adaptive bare strategies fail.
- **Why it stops** These are separate detectors from LF4.
- **Reopens if** The same finite comparison is available for an actual LF4 path or a different target.
- **Where** [DESIGNS](../03-research/phase-039-training-cost/DESIGNS.md).

### 039-88 — Check both finite error tails

- **Target** Can rational bounds certify the selected thresholds?
- **Idea** Sum exact binomial tails and round the affinity downward. Check the integrated Gaussian polynomial and exponential bounds at the close pair.
- **Outcome** NUMERICAL. FCY6. At 12300000 Hesse uses and visibilities .4995 and .5005 the bare error sum exceeds .11353 and the assisted worst error is below .04669.
- **Why it stops** The count is a witness of separation.
- **Reopens if** Tighter counts, altered visibilities or measured deviations need testing.
- **Where** [DESIGNS](../03-research/phase-039-training-cost/DESIGNS.md).

### 039-89 — Constrain the same input in both factors

- **Target** How can the unassisted information be bounded below the extension on a qutrit?
- **Idea** Keep a nonnegative Cauchy deficit with the modulus squared of a complex scalar. Test the resulting quadratic form on the symmetric tensor square.
- **Outcome** PROVED. FCX2. A symmetric-square operator inequality bounds the entire unassisted local information of a full-rank word channel.
- **Why it stops** The symmetric-subspace relaxation can lose sharpness.
- **Reopens if** Higher powers or a product-state certificate close the gap.
- **Where** [WORDS](../03-research/phase-039-training-cost/WORDS.md).

### 039-90 — Test all six directions of the common table

- **Target** What does the transmitted record retain of the FCN edges?
- **Idea** Use exact packet moments, a rational upper witness and explicit input states. Propagate the original cell errors and compare raw records.
- **Outcome** NUMERICAL. FCX3. All six bare word maxima are below .58 while the corresponding raw maxima exceed .99 in the coordinate twice the physical tilt.
- **Why it stops** The six selected changes are only part of the drift class.
- **Reopens if** A different physical path or table is to be evaluated.
- **Where** [WORDS](../03-research/phase-039-training-cost/WORDS.md).

### 039-91 — Retain a qubit on the actual table

- **Target** Can conditional memory improve the fixed word measurement and what is known at finite count?
- **Idea** Transmit the same nine words and retain a two-level reference on edges 2 and 5. Separately use only bare slopes in the weighted transcript test.
- **Outcome** CONDITIONAL. FCX4. A reference gains at least .000077 and .000066 information on edges 2 and 5. The separate bare 47 million exclusion falls short of 039-52.
- **Why it stops** No finite confidence gain for LF4 has been inferred.
- **Reopens if** A finite testing separation or a stronger lower count on this table is available.
- **Where** [WORDS](../03-research/phase-039-training-cost/WORDS.md).

### 039-92 — Keep the loss of the transmitted likelihood

- **Target** How can 039-70 account for every stochastic grouping?
- **Idea** Apply the same label kernel to each isometry column. Scale both comparison parameters in the adaptive overlap test.
- **Outcome** PROVED. FCZ1. A uniform loss of squared projected slope rescales the two comparison parameters while preserving the physical devices and the edge ratio bound.
- **Why it stops** A numerical uniform loss must still be shown.
- **Reopens if** A sharper conditional comparison replaces the one-step projection.
- **Where** [LOSS](../03-research/phase-039-training-cost/LOSS.md).

### 039-93 — Lower-bound the loss for arbitrary probes

- **Target** Can the learner avoid compression by changing input at each history?
- **Idea** Reduce the projected deficit to weighted scalar quantization with a controlled centering term. Drop the first bin of each run and lower-bound the matrix interval costs.
- **Outcome** PROVED. FCZ2. Eight bright scalar centers give a uniform operator bound via an ordered partition recurrence even for randomized encoders.
- **Why it stops** Independent partitions for different directions lose the common encoder constraint.
- **Reopens if** A joint directional price or tighter centering method becomes available.
- **Where** [LOSS](../03-research/phase-039-training-cost/LOSS.md).

### 039-94 — Compute three uniform prices

- **Target** Do the interval costs survive the physical transfer allowances?
- **Idea** Evaluate integer block pivots and propagate disjoint rounding errors. Check the rejection effect separately.
- **Outcome** NUMERICAL. FCZ3. The three projection radius ceilings are .3936, .3940 and .3937 before division by .3958.
- **Why it stops** Conservative bin deletions remain.
- **Reopens if** Finer or continuous interval costs improve a radius or count.
- **Where** [LOSS](../03-research/phase-039-training-cost/LOSS.md).

### 039-95 — Raise the universal lower budget

- **Target** What does the compressed comparison exclude for adaptive training?
- **Idea** Apply the directional likelihood bounds at every history. Average six weighted transcript comparisons against disjoint success regions.
- **Outcome** CONDITIONAL. FCZ4. At least 26300001 launches are necessary for the original stochastic encoders with eight bright words and separate rejection.
- **Why it stops** The minimum is unsettled.
- **Reopens if** A stronger adversary, joint encoder bound or matching schedule is available.
- **Where** [LOSS](../03-research/phase-039-training-cost/LOSS.md).

### 039-96 — Sharpen the frequency event of 039-71

- **Target** Can the dual frequency bounds be tightened uniformly over drift?
- **Idea** Exponentially tilt the independent Bernoulli sum and bound its smoothed density. Preserve the convex shift comparison.
- **Outcome** PROVED. FCE1. For the specified large-variance and tail conditions a factor of one fifth suffices on the full nonnegative shift interval.
- **Why it stops** The guard applies only on the tested variance range.
- **Reopens if** Another tail comparison covers further subsets or a smaller budget.
- **Where** [ENVELOPE](../03-research/phase-039-training-cost/ENVELOPE.md).

### 039-97 — Test an upper ellipsoid on a finite shell

- **Target** Can the energy TV integral improve on covariance alone?
- **Idea** Use a trapezoid majorant for the absolute integrand. Round a dual maximizing direction in the proposed metric and price the projected length.
- **Outcome** PROVED. FCE2. A six-dimensional integral shell test with a controlled chord remainder bounds all real energy directions.
- **Why it stops** The test needs a valid metric and exhaustive arithmetic.
- **Reopens if** A sharper metric or mesh is proposed.
- **Where** [ENVELOPE](../03-research/phase-039-training-cost/ENVELOPE.md).

### 039-98 — Enclose the energy integral

- **Target** Does the chosen metric pass every direction and rounding check?
- **Idea** Generate 1536 weighted rows by fixed-point arithmetic. Check all shell points up to sign with bounded integer products.
- **Outcome** NUMERICAL. FCE3. The energy matrix passes all 6373472 shell tests with a .0014 norm allowance.
- **Why it stops** The finite metric is an outer bound.
- **Reopens if** An improved ellipsoid or multiregion certificate is proposed.
- **Where** [ENVELOPE](../03-research/phase-039-training-cost/ENVELOPE.md).

### 039-99 — Refine both Fourier comparisons

- **Target** Can the transformed quadrature preserve both infinite tails?
- **Idea** Redistribute the weights keeping trace fixed. Use 1536 midpoints per block with separate tail and arithmetic allowances.
- **Outcome** NUMERICAL. FCE4. The two weighted Fourier Gram additions are .00030 and .00082 in transformed squared-norm units.
- **Why it stops** Weight optimization has not been proved.
- **Reopens if** A different weighting or transform improves the count.
- **Where** [ENVELOPE](../03-research/phase-039-training-cost/ENVELOPE.md).

### 039-100 — Share a directional failure event

- **Target** Must time and position consume separate error budgets?
- **Idea** Bound both transformed Grams above by the same matrix. Bound both residual allowances below using the same physical operator.
- **Outcome** PROVED. FCE5. One common quadratic event suffices for the two Fourier axes because their predicted label errors coincide.
- **Why it stops** A common matrix can be conservative.
- **Reopens if** The correlated direction tails can be controlled more tightly.
- **Where** [ENVELOPE](../03-research/phase-039-training-cost/ENVELOPE.md).

### 039-101 — Check all four failure charges

- **Target** Do the combined guards yield a valid lower schedule?
- **Idea** Verify the rounded operator orders and use paired Haar moments at half-order ten. Sum the frequency, dual, energy and combined direction tails.
- **Outcome** NUMERICAL. FCE6. The four upward-rounded failure bounds sum to .046713988 at 395 million mean launches per probe.
- **Why it stops** The smaller 390 million pilot failed this bound.
- **Reopens if** A tighter joint probability calculation changes the budget.
- **Where** [ENVELOPE](../03-research/phase-039-training-cost/ENVELOPE.md).

### 039-102 — Reduce the sufficient training cost

- **Target** Can the 039-75 schedule use fewer incident launches?
- **Idea** Keep the Hesse states and frozen 038 grouping. Use six blocks of 434500000 and three of 316000000 independent launches.
- **Outcome** CONDITIONAL. FCE7. 3555000000 launches suffice for both delayed tasks with uniform strict .00005 marginal TV and confidence above .953286.
- **Why it stops** The exact minimum, sustained stability and equipment rate are open.
- **Reopens if** A smaller certified schedule, matching lower bound or measured response is available.
- **Where** [ENVELOPE](../03-research/phase-039-training-cost/ENVELOPE.md).

### 039-103 — Turn the visibility slope into two finite questions

- **Target** How well can one predict a withheld orbital result or identify a noisy analyzer in a single use?
- **Idea** Compute the trace norm of each conditional spin block. Optimize the paired norms over directions at fixed orbital purity.
- **Outcome** PROVED. FCM7. The two-axis prediction optima are (2 plus square root two)/4 with a bare probe and one with ideal spin entanglement. At visibilities 1/4 and 3/4 the one-use discrimination optima are about .58839 and .625.
- **Why it stops** Only one axis is realized and disclosed on each trial.
- **Reopens if** Different trusted orbital axes or a restricted record are specified.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-104 — Compare the local and finite optimal preparations

- **Target** Does one orientation optimize both scalar losses of 039-103 and the Fisher task of 039-78?
- **Idea** Apply the rank-one binary regression for each opposite axis. Compare the equality conditions at fixed Schmidt spectrum.
- **Outcome** PROVED. FCM8. For nonzero marginal radius and nonzero visibility a local Fisher optimizer is axial while either finite decision requires equal squared components on both axes.
- **Why it stops** This is an ideal two-mode result.
- **Reopens if** A different channel, loss or preparation constraint changes the equality conditions.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-105 — Test prediction with concealed orbital signs

- **Target** How many perfect predictions in one fixed block exclude the separable null at five percent?
- **Idea** Choose the axis fairly after each preparation and seal the sign until a guess is recorded. Bound the conditional success along the entire path.
- **Outcome** CONDITIONAL. FCM9. Under the trusted product effects and isolation assumptions 19 out of 19 correct reject the separable null with probability of false rejection below .04937.
- **Why it stops** This is a control on accessible correlations with low power at reduced contrast and no unique microscopic inference.
- **Reopens if** A physical response and leakage bounds, or a more powerful fixed decision rule, are available.
- **Where** [MEMORY](../03-research/phase-039-training-cost/MEMORY.md).

### 039-106 — A tilted one-call test

- **Target** When can a retained system be dispensed with for a given binary prior?
- **Idea** Optimize the word-dependent reference effect on the two weighted conditional states. Move the only nontrivial decision to the input if all other signs are fixed.
- **Outcome** PROVED. FDB1. If at most one weighted effect difference lacks a sign, the assisted and bare optima coincide.
- **Why it stops** Multiple indefinite differences can require incompatible decisions.
- **Reopens if** A converse or a condition for multiple indefinite words is available.
- **Where** [FEEDBACK](../03-research/phase-039-training-cost/FEEDBACK.md).

### 039-107 — Sub-microlevel coefficient transfer

- **Target** Are the rounded likelihoods accurate enough for a second query?
- **Idea** Reopen the error estimate in 039-90 at the projected inner products of QN2. Transfer absolute products before taking any posterior ratio.
- **Outcome** NUMERICAL. FDB2. Normalized law and slope errors are below 1e-9 and 3.2e-8 and the fair two-use coefficient error is below 1e-7.
- **Why it stops** The bounds concern these two known paths and the specific grouping.
- **Reopens if** A smaller gap or a different approximation requires new transfer.
- **Where** [FEEDBACK](../03-research/phase-039-training-cost/FEEDBACK.md).

### 039-108 — Equal prior and nearby unequal prior

- **Target** Does a qubit improve optimal one-call classification on edges 2 and 5?
- **Idea** Reopen 039-91 under binary loss. Check eight operator signs and enumerate all nine-word bare sign rules against a two-column input.
- **Outcome** CONDITIONAL. FDB3. There is exact equality at equal prior, while the oriented plus prior .500186675 permits a gain above 1.57e-7 on either edge.
- **Why it stops** The orientation reverses on edge 5 and the interval proved is local.
- **Reopens if** A boundary for the entire prior interval can be certified.
- **Where** [FEEDBACK](../03-research/phase-039-training-cost/FEEDBACK.md).

### 039-109 — Posterior recursion without coherent storage

- **Target** What is the exact adaptive bare coefficient with two calls?
- **Idea** Expand the joint probability difference. Take the second optimum at the posterior of each first label.
- **Outcome** PROVED. FDB4. The fair coefficient is the maximum expected one-call profile at the first-word likelihood slope ratios.
- **Why it stops** The remaining first-state optimization is continuous.
- **Reopens if** An additional horizon or a different resource is tested.
- **Where** [FEEDBACK](../03-research/phase-039-training-cost/FEEDBACK.md).

### 039-110 — Nine matrix upper bounds

- **Target** Can the continuous two-call optimum be bounded below the qubit policy on edge 2?
- **Idea** Replace the unsuccessful scalar estimate by 898 knots and nine Hermitian matrices. Check every chord against its matrix and verify the explicit two-column branch.
- **Outcome** NUMERICAL. FDB5. Before transfer the bare coefficient is below .90340190 and the conditional qubit policy exceeds .90340260.
- **Why it stops** The best assisted coefficient is not bounded sharply.
- **Reopens if** An assisted upper certificate or another path is proposed.
- **Where** [FEEDBACK](../03-research/phase-039-training-cost/FEEDBACK.md).

### 039-111 — Strict two-call advantage after a one-call tie

- **Target** Can classical feedback alone emulate the specified second probe on edge 2?
- **Idea** Combine 039-107 and 039-110 after independent resets. Charge one qubit only after the sixth bright word.
- **Outcome** CONDITIONAL. FDB6. With equal priors two calls admit a success gain above 9.825e-11 over every adaptive bare policy, whereas one call gives none.
- **Why it stops** This is a small guaranteed gap for a known pair with trusted controls.
- **Reopens if** A robustness or larger-gap experiment is specified.
- **Where** [FEEDBACK](../03-research/phase-039-training-cost/FEEDBACK.md).

### 039-112 — One fixed readout along both paths

- **Target** Can a single retained-qubit experiment beat every bare input throughout both segments?
- **Idea** Extend 039-91 to both endpoints of each edge. Interpolate convex bare information below an affine variational comparison.
- **Outcome** NUMERICAL. FDO1. The fixed reference improves information per oriented x by at least .00007 throughout either segment.
- **Why it stops** The path and extra readout are specified.
- **Reopens if** A larger collection of paths has a common readout to test.
- **Where** [ORDER](../03-research/phase-039-training-cost/ORDER.md).

### 039-113 — Posterior variance and information

- **Target** How does an affine experiment turn an information gap into risk?
- **Idea** Expand the posterior mean for arbitrary correlated targets. Use the curvature of negative output entropy for the second comparison.
- **Outcome** PROVED. FDO2. Squared risk reduction equals the squared slope scale times squared covariance times information at the prior mean, with a Jensen bound on mutual information.
- **Why it stops** A target can have zero covariance or a constant conditional mean.
- **Reopens if** A nonlinear perturbation or different prediction criterion is specified.
- **Where** [ORDER](../03-research/phase-039-training-cost/ORDER.md).

### 039-114 — Replacing the last adaptive probe

- **Target** Does the finite risk ordering survive feedback?
- **Idea** Switch the last adaptive slot at each step. Condition on the common prefix and independent suffix before using 039-113.
- **Outcome** PROVED. FDO3. A fixed fresh reference strictly improves Bayes squared risk and mutual information about any nonconstant segment coordinate for every positive finite horizon.
- **Why it stops** The suffix ignores the switched slot and no quantum system connects launches.
- **Reopens if** A joint coherent policy or unknown axis is introduced.
- **Where** [ORDER](../03-research/phase-039-training-cost/ORDER.md).

### 039-115 — Finite minimax squared risk

- **Target** Is the risk gap uniform at a useful count and does a minimax gap follow?
- **Idea** Lower bound the mean posterior variance by squared affinity. Differentiate the finite endpoint Bayes risk at its hardest prior.
- **Outcome** CONDITIONAL. FDO4. The endpoint minimax squared risk is strictly lower and the fair squared-risk gain exceeds .00002 at five million queries in normalized units.
- **Why it stops** A different decision can reverse the ranking as in 039-108.
- **Reopens if** A sampler loss or a test with physical systematics replaces squared error.
- **Where** [ORDER](../03-research/phase-039-training-cost/ORDER.md).

### 039-116 — Exponential confidence on actual edges

- **Target** Can a reference improve a nonlinear confidence score at every finite horizon?
- **Idea** Reopen 039-91 with the half log odds rule. Iterate conditional affinity bounds over all bare feedback.
- **Outcome** PROVED. FDF1. A fresh reference strictly lowers exponential Bayes risk at every interior prior and minimax risk for every positive finite count on either edge.
- **Why it stops** Actions are initially unbounded.
- **Reopens if** A different proper score requires a separate affinity inequality.
- **Where** [FINITE](../03-research/phase-039-training-cost/FINITE.md).

### 039-117 — Capped confidence count

- **Target** Does a bounded action retain a separation?
- **Idea** Cap half log odds at magnitude thirteen. Price the added risk and compare with the bare lower bound.
- **Outcome** PROVED. FDF2. For risk at most one half, 16455700 and 16452700 assisted calls suffice while 16457600 and 16454300 bare calls fail on edges 2 and 5 respectively.
- **Why it stops** The threshold scores confidence.
- **Reopens if** A sharper clipping analysis or a different cap is needed.
- **Where** [FINITE](../03-research/phase-039-training-cost/FINITE.md).

### 039-118 — Relative control of a likelihood overlap

- **Target** Can a finite normal comparison resolve exponentially small error?
- **Idea** Refine one score law and independently erase the other to match prescribed second moments. Retain exponential factors in the two-sided Taylor sum from FCO1.
- **Outcome** PROVED. FDF3. The normalized two-sided error has the explicit uniform bound in FDF3 for constant conditional second moment.
- **Why it stops** The terminal smoothing bound can be loose at moderate counts.
- **Reopens if** A tighter terminal inequality is established.
- **Where** [FINITE](../03-research/phase-039-training-cost/FINITE.md).

### 039-119 — A large finite binary test

- **Target** Does ordinary classification separate on both edges at one common count?
- **Idea** Apply 039-118 with two smoothing times. Separate the compact error set to pass to the worst conditional criterion.
- **Outcome** CONDITIONAL. FDF4. At 50 billion calls on either edge the bare scaled fair error exceeds .0112 and a qubit policy has scaled worst error below .0108.
- **Why it stops** The absolute errors are extremely small and the endpoints must be known.
- **Reopens if** A smaller certified common count or identified systematic error model is available.
- **Where** [FINITE](../03-research/phase-039-training-cost/FINITE.md).

### 039-120 — Interpolate scalar likelihood costs

- **Target** Can an ordered block retain the first score bin?
- **Idea** Reopen 039-93 by splitting each score over adjacent nodes with its mean preserved. Charge the interpolation variance and retain rejection separately.
- **Outcome** PROVED. FDJ1. Every node can enter its block at an interpolation price at most one quarter of the squared grid spacing.
- **Why it stops** Separate fits may be inconsistent across directions.
- **Reopens if** A sharper mesh rule improves the directional variance budget.
- **Where** [ANGULAR](../03-research/phase-039-training-cost/ANGULAR.md).

### 039-121 — A common planar placement

- **Target** What does one assignment cost jointly on the three axes?
- **Idea** Project three fitted scores onto the plane of the Cartesian pair. Bound the nearest of eight centers by a positive-part matrix inequality for every location.
- **Outcome** PROVED. FDJ2. One common matrix inequality suffices for a uniform mean information bound over stochastic encoders and all probes.
- **Why it stops** The relaxation does not impose that the output samplers be positive.
- **Reopens if** Additional constraints on the eight locations or response laws are available.
- **Where** [ANGULAR](../03-research/phase-039-training-cost/ANGULAR.md).

### 039-122 — Charge the deficit along the same histories

- **Target** Can a per-history mean deficit improve an adaptive transcript comparison?
- **Idea** Transport sign-paired geometric mean laws to the common center. Use a tangent bound and charge exceptional likelihoods before averaging the nonnegative deficits.
- **Outcome** PROVED. FDJ3. Equation (7) lower bounds the extra overlap by the unused conditional variance on common histories.
- **Why it stops** Only early blocks have a useful lower weight with this estimate.
- **Reopens if** A stronger likelihood control reaches the later blocks.
- **Where** [ANGULAR](../03-research/phase-039-training-cost/ANGULAR.md).

### 039-123 — Certify a common directional radius

- **Target** Does the two-dimensional test improve upon three separate certificates?
- **Idea** Verify a matrix inequality on a 257 by 257 grid by polynomial ranges. Compare with three independent ordered recurrences and include interpolation error.
- **Outcome** NUMERICAL. FDJ4. The common radius .382 improves the mean squared estimate from the separate .3915, .39195 and .3914 radii.
- **Why it stops** Probe-specific penalties without the full matrix did not justify a uniform improvement.
- **Reopens if** A better matrix price or radius is proposed.
- **Where** [ANGULAR](../03-research/phase-039-training-cost/ANGULAR.md).

### 039-124 — Universal exclusion with common labels

- **Target** Does shared compression change the necessary training budget?
- **Idea** Reopen 039-95 with the joint estimate and fifty early blocks. Compare the resulting weighted overlap to the common success ceiling.
- **Outcome** CONDITIONAL. FDJ5. At least 26700001 calibration launches are necessary even for the spectral request with arbitrary allowed encoders and adaptive bare probes.
- **Why it stops** This uses the eight bright labels with dedicated rejection.
- **Reopens if** Positive output laws or another path family gives a stronger separation.
- **Where** [ANGULAR](../03-research/phase-039-training-cost/ANGULAR.md).

### 039-125 — Shift a density before clipping

- **Target** Can positivity be enforced with a correction of known shape?
- **Idea** Use a reference density and lower the signed inversion by its multiple. Solve a scalar mass equation before sampling each conditional law.
- **Outcome** PROVED. FDH1. The continuous positive decoder has a unique nonnegative shift and a zero-mass nominal residual with an explicit TV bound.
- **Why it stops** Exact integration and private sampling remain assumed.
- **Reopens if** A discretization with a certified error budget is specified.
- **Where** [SIGNED](../03-research/phase-039-training-cost/SIGNED.md).

### 039-126 — Control the removed mass

- **Target** How large can the shifts be on the frequency events?
- **Idea** Use the original Fourier exterior allowances and shifted envelope on energy. Test a tighter signed diameter and label charges on the same table.
- **Outcome** NUMERICAL. FDH2. The shifts are bounded by .000030. Weighted corrections are below .000005 on T and X and .0000116 on E.
- **Why it stops** The bounds apply on the selected frequency events.
- **Reopens if** The tolerances, detector table or reference density change.
- **Where** [SIGNED](../03-research/phase-039-training-cost/SIGNED.md).

### 039-127 — Combine the shape and nominal error

- **Target** Must all removed mass contribute linearly to the accuracy budget?
- **Idea** Use the zero integral to cancel a Fourier cross term. Combine the energy shell and covariance bounds to absorb part of the charge.
- **Outcome** PROVED. FDH3. Joint quadratic bounds reduce the clipping allowances to the stated fractional charges on both residuals.
- **Why it stops** A common Fourier lower matrix still relaxes the two axes.
- **Reopens if** A tighter residual comparison is proved.
- **Where** [SIGNED](../03-research/phase-039-training-cost/SIGNED.md).

### 039-128 — Test the physical maximum with a signed argument

- **Target** Can a trace adjustment improve the directional moment inequality?
- **Idea** Subtract .035 times identity only in the Haar proof. Integrate the tangent of a convex scalar polynomial for the extremal functional.
- **Outcome** PROVED. FDH4. The twentieth moment comparison constant exceeds .0018648 for every relevant spectrum.
- **Why it stops** This is an analytic device with the physical inputs unchanged.
- **Reopens if** A different shift or order is tested with its complete moment charge.
- **Where** [SIGNED](../03-research/phase-039-training-cost/SIGNED.md).

### 039-129 — Repair the low-order moment term

- **Target** Can signed interpolation use the earlier pairwise Jensen comparison?
- **Idea** Bound the signed coefficients by a trace functional. Control the missing weight at the first power separately.
- **Outcome** PROVED. FDH5. The total normalized squared weight exceeds one half and is at most one, so doubling the first-power pair term suffices.
- **Why it stops** The uncorrected pilot omitted the reciprocal weight.
- **Reopens if** Another shift violates the weight bound or a sharper correction is established.
- **Where** [SIGNED](../03-research/phase-039-training-cost/SIGNED.md).

### 039-130 — Compare decoders at identical frequencies

- **Target** Does the revised schedule certify the simultaneous accuracy target?
- **Idea** Recompute the integral shell, two residuals and four risk charges. Use the old positive-part normalization as a control on the same schedule.
- **Outcome** NUMERICAL. FDH6. The shifted failure bound is .044670847 versus .079853260 for the control certificate.
- **Why it stops** The control bound does not measure an actual failure rate.
- **Reopens if** A tighter shell, decoder or different allocation changes the certified charges.
- **Where** [SIGNED](../03-research/phase-039-training-cost/SIGNED.md).

### 039-131 — A shorter nine-block schedule

- **Target** Can the sufficient budget fall below 3.555 billion without extra outputs?
- **Idea** Reopen 039-102 with six blocks of 396 million and three of 288 million. Use 039-130 and the original uniform criterion.
- **Outcome** CONDITIONAL. FDH7. 3240000000 launches with matched references suffice at confidence above .955329 for strict .00005 worst marginal TV.
- **Why it stops** The minimum count and a measured sustainable launch rate remain open.
- **Reopens if** A smaller verified schedule or a different physically calibrated throughput becomes available.
- **Where** [SIGNED](../03-research/phase-039-training-cost/SIGNED.md).

### 039-132 — Necessary nominal cuts

- **Target** What nominal contrast must the same encoded labels retain?
- **Idea** Reopen 039-67 by extracting a signed event directly from the positive decoder. Test the transverse spectral perturbation and a trace-adjusted difference of populations on the time and position windows.
- **Outcome** PROVED. FEP1. An admissible assignment must support computed signed responses of .1017 on the spectral cut and .156 on either selected Fourier cut.
- **Why it stops** Each cut is necessary and drops the other probability constraints.
- **Reopens if** An additional event or sharper necessary contrast is identified.
- **Where** [FRONTIER](../03-research/phase-039-training-cost/FRONTIER.md).

### 039-133 — Order the fitted likelihoods

- **Target** How can a positive event price enter the actual calibration likelihood?
- **Idea** Reopen 039-121 by sorting fitted likelihood scores, allowing either endpoint of a signed response. Telescope the payoffs and relax successive suffixes independently.
- **Outcome** PROVED. FEP2. An eight-stage recurrence bounds Fisher information for arbitrary stochastic assignments with a charged binary response and is grid-exact without the charge.
- **Why it stops** Positive prices relax the nesting of suffix fractions.
- **Reopens if** A tractable stronger bound keeps some nesting or multiple events.
- **Where** [FRONTIER](../03-research/phase-039-training-cost/FRONTIER.md).

### 039-134 — Transfer ordered prices to edge zero

- **Target** Can a single probe be evaluated accurately enough before pooling?
- **Idea** Compute the physical laws and slopes in packet coordinates. Use a uniform ratio bound before pooling and exact integer hinge sums on a symmetric grid.
- **Outcome** NUMERICAL. FEP3. The 2689-point calculation has transfer below .000008 per information comparison on the selected path.
- **Why it stops** It is a calculation for the specified input, metric and path.
- **Reopens if** The probe family, orientation or required tolerance changes.
- **Where** [FRONTIER](../03-research/phase-039-training-cost/FRONTIER.md).

### 039-135 — Calibration versus a marginal

- **Target** Does enforcing positive nominal output reduce the calibration optimum?
- **Idea** Compare the certified free assignment with ceilings over all codes able to sample a chosen event. Keep the same input and rejection word in both arms.
- **Outcome** CONDITIONAL. FEP4. Midpoint information losses exceed .001465 for E and .000087 for either T or X on the specified edge-0 probe.
- **Why it stops** The free assignment cannot supply the signal laws and the full input optimization is open.
- **Reopens if** A uniform bound over calibration states or a better feasible counterexample is available.
- **Where** [FRONTIER](../03-research/phase-039-training-cost/FRONTIER.md).

### 039-136 — A common free code throughout the edge

- **Target** Could the information order reverse away from the midpoint?
- **Idea** Repeat the recurrence at both endpoints without changing the free calibration code. Interpolate its supporting line against convex upper chords.
- **Outcome** NUMERICAL. FEP5. Information gaps exceed .00146 for E and .000086 for T or X throughout edge 0 after physical transfer at the fixed probe.
- **Why it stops** Other directions and devices require a different comparison.
- **Reopens if** Other paths are tested with simultaneous certificates.
- **Where** [FRONTIER](../03-research/phase-039-training-cost/FRONTIER.md).

### 039-137 — Posterior cost of an event

- **Target** Does the response penalty survive feedback at finite count?
- **Idea** Use 039-114 to replace the last competing use by the independent free code. Bound affinity and allow a small arbitrary admixture in the competing probes.
- **Outcome** CONDITIONAL. FEP6. Every positive horizon has a strict squared-risk and mutual-information separation on this segment for the specified probe and nonconstant prior. At five million the fair squared-risk gap exceeds .000025.
- **Why it stops** The comparison gives no direct count against unrestricted adaptive probes.
- **Reopens if** An unrestricted probe guarantee or a joint likelihood bound becomes available.
- **Where** [FRONTIER](../03-research/phase-039-training-cost/FRONTIER.md).

### 039-138 — Extend the history comparison

- **Target** How much conditional information loss survives adaptive histories?
- **Idea** Reopen 039-122 by centering the sum of squared conditional scores. Bound the maximum of the three accumulations and pair the opposite likelihoods over a longer range.
- **Outcome** PROVED. FEJ1. Equation (1) gives a common overlap credit from conditional information deficits using a second-moment drift bound.
- **Why it stops** Rare exceptional paths still cost credit.
- **Reopens if** A stronger uniform comparison controls the exceptional paths.
- **Where** [TRANSPORT](../03-research/phase-039-training-cost/TRANSPORT.md).

### 039-139 — Reduce the late Taylor remainder

- **Target** What does success on six disjoint targets imply about late histories?
- **Idea** Apply Cauchy–Schwarz on each final decision region. Factor conditional suffix affinity and weighted overlap to discount spatial derivative errors.
- **Outcome** PROVED. FEJ2. A putatively successful procedure has mean terminal affinity below .315 and the discounted spatial error bound of FEJ2.
- **Why it stops** The time derivative remainder still receives its full charge.
- **Reopens if** A joint bound on the remaining time and spatial terms is available.
- **Where** [TRANSPORT](../03-research/phase-039-training-cost/TRANSPORT.md).

### 039-140 — Independent bright prices

- **Target** Can individual cell prices improve the two-dimensional score test?
- **Idea** Reopen 039-123 by optimizing the price for each retained cell. Check the resulting matrices on the full grid with interpolation and transfer.
- **Outcome** NUMERICAL. FEJ3. The common information radius is at most .377 by the 513 by 513 grid certificate.
- **Why it stops** The selected prices omit the positive sampler constraints.
- **Reopens if** A better feasible matrix price or additional common constraint is found.
- **Where** [TRANSPORT](../03-research/phase-039-training-cost/TRANSPORT.md).

### 039-141 — Price a longer portion of the calibration record

- **Target** Can the universal lower count be increased under feedback?
- **Idea** Reopen 039-124 by combining the three preceding estimates. Compare 320 early blocks and the discounted terminal errors with the same success threshold.
- **Outcome** CONDITIONAL. FEJ4. At least 27270001 calibration launches are necessary even for the spectral request under the original resource constraints.
- **Why it stops** The same numerical comparison falls short at 27275000 and the fixed table has a larger exclusion.
- **Reopens if** A stronger adaptive test or uniform positive sampler charge is proved.
- **Where** [TRANSPORT](../03-research/phase-039-training-cost/TRANSPORT.md).

### 039-142 — Trace-zero inverse correction

- **Target** Is the inverse fitting error smaller on the actual predicted direction?
- **Idea** Use the trace-preserving inverse to restrict the error to traceless operators. Apply the state frequency bound to both signs before estimating the Frobenius norm.
- **Outcome** PROVED. FEH1. The correction is at most .000718 times the indicated coordinate norm plus 1e-11 on the two good events.
- **Why it stops** The bound prices the measured frequency error and known drift jointly.
- **Reopens if** A sharper inverse or direction-sensitive response norm is available.
- **Where** [TRACE](../03-research/phase-039-training-cost/TRACE.md).

### 039-143 — Share the inverse and nominal error

- **Target** Can the inverse correction enter the same quadratic comparison?
- **Idea** Reopen 039-127 by applying a weighted square inequality to the two costs. Retest the positive clipping allowances for the enlarged form.
- **Outcome** PROVED. FEH2. One enlarged form per spectral or common Fourier comparison suffices for ideal error below .000049925 on the required events.
- **Why it stops** This statement needs both frequency and directional events.
- **Reopens if** A better majorant or clipping rule is verified.
- **Where** [TRACE](../03-research/phase-039-training-cost/TRACE.md).

### 039-144 — A fixed likelihood tilt

- **Target** Can the costly dual frequency tails be made smaller?
- **Idea** Fix the tilt at the low threshold and use the smoothed density bound. Account for the residual offset by a linear exponent.
- **Outcome** PROVED. FEH3. The factor one eighth in FEH3 applies on the specified high variance and small tilt branch.
- **Why it stops** The outside branches retain the earlier bounds.
- **Reopens if** A different smoothing envelope applies to more dual rows.
- **Where** [TRACE](../03-research/phase-039-training-cost/TRACE.md).

### 039-145 — Four risk charges at the lower schedule

- **Target** Do the traceless correction and the revised dual bounds fit the error budget?
- **Idea** Adjust the signed Haar moment and its coefficient majorant and retain the first-power correction. Test the residual matrices and exact integral grid.
- **Outcome** NUMERICAL. FEH4. The four simultaneous failure charges sum to .047852778 at 332 million mean launches per setting.
- **Why it stops** Earlier small-multiplier pilots lacked a proof and the same guards fail at one shorter pilot schedule.
- **Reopens if** A justified change to the moments or frequency bounds lowers the certified risk.
- **Where** [TRACE](../03-research/phase-039-training-cost/TRACE.md).

### 039-146 — Finite approximation with continuous draws

- **Target** Can the learner implement a probability law with bounded table error?
- **Idea** Interpolate on three truncated axes and solve the shift on rational cells. Quantize cumulative mixture masses and sample triangular components using continuous uniforms.
- **Outcome** PROVED. FEH5. The table construction adds less than 4.4e-8 TV per conditional marginal, with at most 2^28 components each.
- **Why it stops** Large arrays and ideal continuous random variables remain. No full table was generated.
- **Reopens if** A smaller or experimentally constrained sampler model is specified.
- **Where** [TRACE](../03-research/phase-039-training-cost/TRACE.md).

### 039-147 — A budget below three billion

- **Target** Can the same measurement reach strict .00005 worst marginal TV with fewer probes?
- **Idea** Reopen 039-131 using the four updated charges and the interpolation reserve. Preserve the relative launch allocation and all nine messages.
- **Outcome** CONDITIONAL. FEH6. 2988000000 matched calibration launches suffice at confidence above .952147 in the original model.
- **Why it stops** The exact optimum and hardware rate remain unresolved.
- **Reopens if** An improved schedule or independently calibrated hardware constraint is available.
- **Where** [TRACE](../03-research/phase-039-training-cost/TRACE.md).

### 039-148 — Least favorable calibration prior

- **Target** Which minimax exchange respects the encoder commitment?
- **Idea** Fix S and separate finitely many tree payoffs in the prior space. Use subnormalized posterior measures to recurse on probes.
- **Outcome** PROVED. FEV1. For the strict criterion at fixed S a least favorable device prior exists and the Bayes value admits pure probes at each step.
- **Why it stops** The encoder remains outside the prior minimization.
- **Reopens if** A justified minimax exchange involving S is established.
- **Where** [BRACKET](../03-research/phase-039-training-cost/BRACKET.md).

### 039-149 — Two finite value tests

- **Target** Can the count criterion yield effective upper and lower approximations?
- **Idea** Reopen 039-20 using one closed binned threshold per game. Lift and bin in both directions with compact downward payoff sets.
- **Outcome** PROVED. FEV2. Inner and outer finite values converge respectively to the open and closed optimum for each horizon.
- **Why it stops** The two limiting optima can differ.
- **Reopens if** An LF4 continuity theorem or equality procedure is available.
- **Where** [BRACKET](../03-research/phase-039-training-cost/BRACKET.md).

### 039-150 — Measure the unresolved decision set

- **Target** How often can the sufficient and necessary finite games disagree?
- **Idea** Use monotone envelopes of the two value bounds. Integrate the translated closed values across a square of tolerances and confidences.
- **Outcome** PROVED. FEV3. Up to cap H the unresolved area is at most 5(H+1)r+4H(H+1)ξ, capped at one.
- **Why it stops** An area guarantee does not decide the specified rational thresholds.
- **Reopens if** A local stability estimate controls the requested point.
- **Where** [BRACKET](../03-research/phase-039-training-cost/BRACKET.md).

### 039-151 — A commuting calibration boundary

- **Target** Can strict versus closed error change the first count with positive decoders?
- **Idea** Change to a commuting qutrit segment and tune the endpoint test by continuity. Bound decoder error by its slope and shift.
- **Outcome** PROVED. FEV4. In the control the closed threshold needs zero calls and strict feasibility requires at least the first endpoint testing count n.
- **Why it stops** The example uses another POVM, device subset and target.
- **Reopens if** A corresponding control on the actual LF4 family is resolved.
- **Where** [BRACKET](../03-research/phase-039-training-cost/BRACKET.md).

### 039-152 — Attainment with countable learner support

- **Target** Can a positive learner attain the inclusive floor without any finite support solution?
- **Idea** Make a small random offset after the equalized endpoint decision. Show that finitely many offsets would also test a strictly degraded pair at the same accuracy.
- **Outcome** PROVED. FEV5. In the commuting example n suffices at .95 but no finite-support learner or common tighter threshold works at n.
- **Why it stops** The result refutes a general shortcut and leaves LF4 equality open.
- **Reopens if** An LF4-specific argument bypasses the endpoint obstruction.
- **Where** [BRACKET](../03-research/phase-039-training-cost/BRACKET.md).

### 039-153 — Exponential price of simultaneous drift

- **Target** Can rare large updates evade the common cost in 039-138?
- **Idea** Charge each squared increment against the dilation amplitudes. Bound the exponential of the maximum by the three exponential moments.
- **Outcome** PROVED. FFT1. With the three certified radii the mean maximum drift through j calls is below .981dj+1.1/640.
- **Why it stops** The additive term can hurt at short prefixes.
- **Reopens if** A sharper dependence or small-prefix correction raises the overlap.
- **Where** [SPLIT](../03-research/phase-039-training-cost/SPLIT.md).

### 039-154 — Adjust the comparison variance

- **Target** Can the remainder price and step length change along a policy?
- **Idea** Split the curvature bound by a deterministic fraction depending on the number of remaining observations. Bound suffix affinity by conditional iteration.
- **Outcome** PROVED. FFT2. Variable positive splits below one give the FFT2 steps and remainder constants with the shared credit retained.
- **Why it stops** The Gaussian smoothing and spatial costs remain upper bounds.
- **Reopens if** A history-dependent comparison preserves the telescope or tightens the remainder.
- **Where** [SPLIT](../03-research/phase-039-training-cost/SPLIT.md).

### 039-155 — Test the longer adaptive schedule

- **Target** Can 039-141 exclude more policies with the same physical devices?
- **Idea** Use FFT1 and the verified 22-block FFT2 schedule. Compare controls with the old drift and a constant split.
- **Outcome** CONDITIONAL. FFT3. 27320001 launches are necessary in the frozen model even for the spectral law.
- **Why it stops** The check at 27330000 fell short, as did the two controls.
- **Reopens if** A stronger likelihood comparison or disjoint family passes at a larger count.
- **Where** [SPLIT](../03-research/phase-039-training-cost/SPLIT.md).

### 039-156 — Convex test of a squared norm

- **Target** Can an alternating test improve 039-145?
- **Idea** Integrate the square of a polynomial three times. Complete the covariance and use a monotone quotient before expanding signed powers.
- **Outcome** PROVED. FFP1. The supporting Haar tangent and the paired Gaussian majorant bound two sides of the same polynomial test.
- **Why it stops** A second derivative square alone gives no such quotient certificate.
- **Reopens if** A larger class of tests permits controlled paired moments.
- **Where** [POLYNOMIAL](../03-research/phase-039-training-cost/POLYNOMIAL.md).

### 039-157 — Control signed moment errors

- **Target** How much can the completed random vector differ from a Gaussian?
- **Idea** Expand the scalar logarithmic moment series after projection onto a Gaussian direction. Keep the quadratic part and bound all remaining products absolutely.
- **Outcome** PROVED. FFP2. The absolute non-Gaussian correction is bounded by the finite coefficient sum in FFP2.
- **Why it stops** Higher cumulants can cancel in the true distribution.
- **Reopens if** Signed higher-order bounds hold uniformly over the device ball.
- **Where** [POLYNOMIAL](../03-research/phase-039-training-cost/POLYNOMIAL.md).

### 039-158 — Two verified polynomials

- **Target** Can the tests and a different tilt guard reduce the schedule?
- **Idea** Discard a pilot with wrong sign parity. Check both sides of the Haar weight rounding at the selected integer coefficients.
- **Outcome** NUMERICAL. FFP3. The four upward charges sum to .048521956 at 324 million launches per setting on average.
- **Why it stops** The arithmetic certifies the chosen tests only.
- **Reopens if** A smaller allocation or altered polynomial passes the same margins.
- **Where** [POLYNOMIAL](../03-research/phase-039-training-cost/POLYNOMIAL.md).

### 039-159 — A lower sufficient schedule

- **Target** Does the full stationary guarantee survive below the 039-147 count?
- **Idea** Retain the positive sampler and launch allocation ratios. Compare the previous single powers at the reduced schedule.
- **Outcome** CONDITIONAL. FFP4. 2916000000 signal launches with matched references suffice at confidence at least .951478044.
- **Why it stops** The old proof fails this control and the exact minimum remains open.
- **Reopens if** A different allocation or verified learner requires less.
- **Where** [POLYNOMIAL](../03-research/phase-039-training-cost/POLYNOMIAL.md).

### 039-160 — Size of ordinary measurement effects

- **Target** Which word probabilities must remain available for signal contrast?
- **Idea** Annihilate all but a selected set of effects on a traceless direction. Subtract one free decoding probability and use the trace mass of each sign.
- **Outcome** PROVED. FFA1. Every set of K minus d squared plus one ordinary effects pays total operator norm at least twice the excess contrast divided by the ordinary fraction.
- **Why it stops** The result requires positive conditional probabilities and signal contrast above error.
- **Reopens if** An alternative testing norm or sharper effect bound is obtained.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-161 — Independent spatial contrast

- **Target** Does the eight-event rank test transfer to positive momentum and position?
- **Idea** Use the monotone spectral relabeling. Integrate positive and negative spatial blocks and test all inverse sign corners independently.
- **Outcome** NUMERICAL. FFA2. The two contrast constants each exceed .00439, with squared inverse bounds below 331 for ET and 302 for PX.
- **Why it stops** The conclusion uses the specified packets and visibility.
- **Reopens if** A different signal family or a stronger finite event list is certified.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-162 — Cost of remembering marked replacements

- **Target** Can a preparation hide ordinary traffic while keeping fault scores separate?
- **Idea** Change 039-135 to two marked faults and a faithful ordinary carrier. Use equality for conditional score variance on every used word.
- **Outcome** PROVED. FFA3. Full interior Fisher information and positive signal contrast above tolerance require at least d squared plus two symbols for these distinct scores.
- **Why it stops** Full support and disjoint raw score classes matter.
- **Reopens if** Comparable necessity is demonstrated with overlapping input-dependent marks.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-163 — Arbitrary calibration inputs

- **Target** Can feedback restore lost information on the marked path?
- **Idea** Bound the ordinary mass of the larger effects for any probe. Simulate every nine-symbol procedure by noisy ternary draws.
- **Outcome** PROVED. FFA4. The Fisher ratios in (2) are strictly below one for nine or ten symbols and the nine-symbol simulation is valid under feedback.
- **Why it stops** The ternary simulation concerns this replacement channel.
- **Reopens if** The input-independent decomposition is extended to coherent calibration paths.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-164 — Attain the full-information threshold

- **Target** Can the signal and the full fault record coexist within the LF4 ball?
- **Idea** Move two rare cells to a common ordinary address. Add two symbols for the faults and reuse a single endpoint decoder for the signal.
- **Outcome** CONDITIONAL. FFA5. Signals alone need nine symbols and simultaneous preservation of interior calibration information needs exactly eleven on this path, for either pair or both.
- **Why it stops** Merging the faults removes all need to learn this particular nuisance for signals alone.
- **Reopens if** A nonremovable nuisance or extra restriction on rejected trials is addressed.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-165 — Fewer symbols for binary guessing

- **Target** Does the same number preserve optimal equal-prior endpoint accuracy?
- **Idea** Use one separate mark for a one-sided decision. Lower-bound the competing overlap on histories with both marks present.
- **Outcome** CONDITIONAL. FFA6. Ten symbols are necessary and sufficient for full binary guessing plus the signals for any N at least two, and nine fail the .05 error test at 7200.
- **Why it stops** The one-sided rule has different errors on the two endpoints.
- **Reopens if** A worst-endpoint criterion is required or the fault model changes.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-166 — Calibration under a committed mapping

- **Target** Could the 038 table simply ignore the two marked cells?
- **Idea** Recover a forced event contrast using the printed inverse. Bound endpoint affinity by subtracting common ordinary mass from two effects.
- **Outcome** CONDITIONAL. FFA7. At least 329501 launches are necessary for the two specified devices with the unmodified 038 assignment.
- **Why it stops** Another assignment removes the nuisance and the full-ball comparison is stronger.
- **Reopens if** The quantifier over assignments is resolved for coupled faults.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-167 — A controlled four-bit comparison

- **Target** Can the committed reader and enlarged alphabets be distinguished in the marked model?
- **Idea** Blind each block to its endpoint. Test three assignments using 200 blocks of 7200 trials each.
- **Outcome** CONDITIONAL. FFA8. Under the specified controlled injections the probability of a score crossing the wrong side of 155 successes is below .000015 over the three arms.
- **Why it stops** No hardware, isolation or natural fault rate has been validated.
- **Reopens if** An actual calibrated injection and timing budget are supplied.
- **Where** [TRIAL](../03-research/phase-039-training-cost/TRIAL.md).

### 039-168 — Preserve a binary event explicitly

- **Target** Can a single signal event coexist with a four-group calibration?
- **Idea** Pair the calibration class with one randomized event bit. Decode rejection privately from its conditional event probability.
- **Outcome** PROVED. FFB1. A distinct eight-bright assignment for each chosen event preserves its nominal positive response and the four-group information.
- **Why it stops** The assignment depends on the event.
- **Reopens if** One common code can be certified for a collection of events.
- **Where** [ALTERNATIVE](../03-research/phase-039-training-cost/ALTERNATIVE.md).

### 039-169 — A second state and a clipping repair

- **Target** Does the ordered calculation survive a preparation nearer the strongest probe?
- **Idea** Replace the diagonal mixture and evaluate the two endpoint lines. Correct a failed range test using squared distance to the grid interval.
- **Outcome** NUMERICAL. FFB2. For the .91, .08, .01 mixture the four-group line exceeds .8226 after transfer and the second endpoint clipping cost is below 35 trillionths.
- **Why it stops** An unconstrained pure-state pilot has no global certificate.
- **Reopens if** A verified operator bound covers the remaining probe regions.
- **Where** [ALTERNATIVE](../03-research/phase-039-training-cost/ALTERNATIVE.md).

### 039-170 — Changing the preparation can beat the old ceiling

- **Target** Does the old free ceiling remain an upper bound for event-capable codes after changing the probe?
- **Idea** Compare the explicit product code with FEP4. Compare the free code and the priced ceiling at the changed but matched input.
- **Outcome** CONDITIONAL. FFB3. One-event codes can beat the old free value, while the spectral requirement costs more than .00189 at the second matched input throughout edge 0.
- **Why it stops** Neither comparison optimizes both sides over all input states.
- **Reopens if** A uniform matched-probe comparison or a counterexample on the same coherent edge is verified.
- **Where** [ALTERNATIVE](../03-research/phase-039-training-cost/ALTERNATIVE.md).

### 039-171 — Charge a false indication

- **Target** Can asymmetry in the penalty expose information hidden by optimal equal-prior guessing in 039-165?
- **Idea** Reserve an identity subeffect for false A indications. Compare ordinary histories with an indistinguishable genuine mark at the first such indication.
- **Outcome** PROVED. FFA9. At penalty one for missing B and half for missing A the excess risk is at least the positive difference in (4) when A has positive large-word weight.
- **Why it stops** The construction uses a certified ordinary floor.
- **Reopens if** A bound independent of an injected ordinary floor is derived.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-172 — Disclose the penalty after measurement

- **Target** How many signal-capable words preserve optimal decisions for one early or two late directional costs?
- **Idea** Apply FFA9 in both directions. Charge any concentration of both marks on the same small word against a common one-mark submeasure.
- **Outcome** CONDITIONAL. FFA10. Either fixed directional loss needs ten symbols and both with one common assignment need eleven at every positive finite horizon on the marked path.
- **Why it stops** This comparison keeps the source prior fixed and assumes the specific controlled faults.
- **Reopens if** An analogous sharp count is established without independent marked outcomes.
- **Where** [FLAGS](../03-research/phase-039-training-cost/FLAGS.md).

### 039-173 — Posterior mass outside a successful set

- **Target** Bound the mass a successful decoder misses on a planar disk of nuisance parameters.
- **Idea** Sort a smooth posterior by area. Charge its curvature above a reference and the highest density on the disk boundary.
- **Outcome** PROVED. FGL1. At area .805 the mass missed is at least the exponential fraction in the memo less .18 times the integrated curvature excess and half the boundary maximum.
- **Why it stops** The argument needs planar levels and a strictly log-concave density.
- **Reopens if** A smaller error charge changes a verified decision or the proof covers a larger parameter dimension.
- **Where** [Planar comparison](../03-research/phase-039-training-cost/VOLUME.md).

### 039-174 — Six response masks constrain a continuous disk

- **Target** Can a continuum of admissible perturbations retain a small successful area for every rule?
- **Idea** Bound total variation on a finer angular net. Check the perpendicular response of each fixed mask and enclose the difference set by a circumscribed polygon.
- **Outcome** NUMERICAL. FGL2. The radius 1.365 disk lies in the drift ball and the successful parameter area is below .805.
- **Why it stops** The outer integration disk need not be admissible.
- **Reopens if** A larger certified region or additional masks reduce the area charge for these directions.
- **Where** [Geometry](../03-research/phase-039-training-cost/VOLUME.md), [check](../03-research/phase-039-training-cost/checks/volume.py), [receipt](../03-research/phase-039-training-cost/experiments/volume.txt).

### 039-175 — Price observed curvature conditionally

- **Target** Control rare records with high negative log likelihood curvature under feedback.
- **Idea** Use both components of the score at the same conditional input. Pay for the likelihood denominator from the common quadratic residual and integrate the exponential excess.
- **Outcome** PROVED. FGL3. The moment at exponent eight is at most exp(8(1+.0085r²)M) in the stated family given FEJ3.
- **Why it stops** The information price requires the same eight bright words and dedicated rejection.
- **Reopens if** A sharper moment bound or smaller simultaneous radius is certified.
- **Where** [Curvature](../03-research/phase-039-training-cost/VOLUME.md), [price](../03-research/phase-039-training-cost/TRANSPORT.md).

### 039-176 — Test all shifts in a disk

- **Target** Does the continuous comparison improve the necessary count in 039-155?
- **Idea** Integrate failure at each terminal record against the same Gaussian density, charging inadmissible tails. Compare it to the uniform success condition.
- **Outcome** CONDITIONAL. FGL4. At least 29,500,001 launches are necessary under the frozen training model even for the spectral marginal.
- **Why it stops** The result does not supply a learner or cover a different physical fault ball.
- **Reopens if** A tighter area, information or curvature certificate excludes more calls or a matching schedule exists.
- **Where** [Bound](../03-research/phase-039-training-cost/VOLUME.md), [receipt](../03-research/phase-039-training-cost/experiments/volume.txt).

### 039-177 — Isolate a phase in spin and motion

- **Target** Can a single electron carry a bit invisible in both its spin and orbital marginals?
- **Idea** Place opposite relative phases on a spin and path superposition. Compare the signs of a spin readout and a path interference measurement.
- **Outcome** PROVED. ZE6. The joint success is (1+v)/2 while each marginal alone gives 1/2 for coherence v.
- **Why it stops** This encodes a relative phase on known degrees of freedom.
- **Reopens if** A calibrated physical receiver is specified for this two-mode control.
- **Where** [Derivation](../02-foundations/INTERNAL-RECORDS.md), [interpretation](../03-research/phase-039-training-cost/IDENTIFICATION.md).

### 039-178 — Allow prior entanglement in the dimension test

- **Target** Find a bound with arbitrary initial spin correlations and one local encoding.
- **Idea** Compare the known dimension bound to the sum of four spin rotations. Construct five equally successful encodings by a regular simplex and invert a most likely spin error.
- **Outcome** PROVED. ZE8. With five equiprobable messages the optimal success is four fifths of the largest Pauli error weight, including identity.
- **Why it stops** The encoder must leave the full auxiliary marginal unchanged and the error key is hidden.
- **Reopens if** A channel outside the stated noise class has a matched optimal comparison.
- **Where** [Bound and construction](../02-foundations/INTERNAL-RECORDS.md), [precedent ZE7](../00-references/electron-structure/).

### 039-179 — Test a conventional origin of an excess

- **Target** Can an elementary-electron timing channel exceed the five-message ceiling?
- **Idea** Make the launch time fully informative on a specified fraction of otherwise identical trials. Price the two orthogonal sectors separately.
- **Outcome** PROVED. ZE9. A ten percent time tag raises the ideal achievable accuracy from 80 to 82 percent.
- **Why it stops** The tag is an explicit violation of the encoding assumption.
- **Reopens if** A measured timing channel and overlap replace the hypothetical orthogonal slots.
- **Where** [Example](../02-foundations/INTERNAL-RECORDS.md), [illustration](17-SPIN.html).

### 039-180 — Budget the deviations of the full ensemble

- **Target** What finite observation would reject the single encoding model with one percent joint leakage?
- **Idea** Transfer the guessing bound by trace distance. Bound the one-sided excess using conditional Bernoulli moments.
- **Outcome** CONDITIONAL. ZE10. At least 41000 correct in 50000 trials has null probability at most exp(−10) under the conditional distance assumption.
- **Why it stops** No such leakage calibration has been demonstrated and rejecting the model does not locate a constituent.
- **Reopens if** Independent bounds on the joint leakage are established for a physical encoder.
- **Where** [Test](../02-foundations/INTERNAL-RECORDS.md), [identification limit](../03-research/phase-039-training-cost/IDENTIFICATION.md).

### 039-181 — Bound a box of coherent preparations

- **Target** Can a finite vertex calculation impose a valid response and information test inside a complex input chart?
- **Idea** Subtract a positive residual from a quadratic majorant before interpolating. Charge the diagonal variances against both the residual and the input metric.
- **Outcome** PROVED. FFB4. The corrected vertex maximum bounds the priced information difference everywhere in the specified rectangle.
- **Why it stops** Corrected masses can be negative and a complete cover needs quantitative bounds.
- **Reopens if** A smaller interpolation charge or a partition certifying the whole comparison is available.
- **Where** [Box proof](../03-research/phase-039-training-cost/ALTERNATIVE.md).

### 039-182 — Screen the raw rejection bound on edge zero

- **Target** Can an antisymmetric adjustment on the rejection word localize every competing preparation?
- **Idea** Pilot the two endpoint matrix tests with one adjustment. Try scalar clipping on a near-optimal probe before attempting a complete partition.
- **Outcome** OPEN. FFB5. A proposed diagonal majorant and price are recorded without a transferred certificate or full cover.
- **Why it stops** The sample calculation applies to isolated inputs and the block estimate lacks a certified error margin.
- **Reopens if** A positive block test with error margins or an alternative certified bound on that chart is supplied.
- **Where** [Pilot and proposed test](../03-research/phase-039-training-cost/ALTERNATIVE.md).

### 039-183 — Interpolate with a common omitted set

- **Target** Can the pilot in 039-181 support different prices at each vertex?
- **Idea** Subtract a fixed subset of residuals before interpolation. Optimize the variance correction along each coordinate by its quadratic peak.
- **Outcome** PROVED. FGR1. The expected priced vertex value with the diagonal correction bounds every eligible pure preparation in the box.
- **Why it stops** The bound still requires a complete partition with positive retained masses.
- **Reopens if** An alternative deletion or sharper interpolation is proved to reduce the cover.
- **Where** [REGION](../03-research/phase-039-training-cost/REGION.md).

### 039-184 — Certify the chart and the midpoint code

- **Target** Can the rejection block in 039-182 be made robust to transfer?
- **Idea** Guard the two diagonal blocks and test pivots in packet coordinates. Freeze the eight bright groups chosen at the midpoint and use an affine lower bound.
- **Outcome** NUMERICAL. FGR2. At level .956 a competing probe must satisfy .16 times the first ratio modulus squared plus .0097 times the second below .06. One fixed free probe and code exceeds .958041 throughout edge zero.
- **Why it stops** This witness fails the nominal transverse spectral test and gives no free optimum.
- **Reopens if** Another admissible witness or sharper majorant changes the comparison.
- **Where** [REGION](../03-research/phase-039-training-cost/REGION.md).

### 039-185 — Cover both endpoints with integer transitions

- **Target** Does the joint optimization under the spectral response admit a uniform upper bound?
- **Idea** Use a complete tree of closed boxes and allow any stochastic assignment at every vertex. Bound sorted center transitions by positive parts and gap chords with directed rounding.
- **Outcome** NUMERICAL. FGR3. The endpoint covers close in 4246 and 4501 leaves at .95662 before transfer, giving a physical bound below .95665 on both endpoints.
- **Why it stops** The test uses one necessary spectral response, with no quantum memory.
- **Reopens if** A different constraint, model or smaller gap requires a fresh cover.
- **Where** [REGION](../03-research/phase-039-training-cost/REGION.md).

### 039-186 — Separate optimal calibration and common readout

- **Target** Can optimizing both input and code remove the cost on the original coherent edge?
- **Idea** Combine the covers with the affine witness. Extend by convexity and conditional replacement of one call at a time.
- **Outcome** CONDITIONAL. FGR4. The optimal Fisher information gap exceeds .001391 per launch in x for the spectral requirement on edge zero. The free strategy strictly improves prior mean squared error and mutual information at every positive finite horizon for nondegenerate priors.
- **Why it stops** An information comparison alone does not imply order for all losses.
- **Reopens if** A different request or loss permits a separate operational test.
- **Where** [REGION](../03-research/phase-039-training-cost/REGION.md).

### 039-187 — Control signed third and fourth moments

- **Target** Can adaptive probes trace rare raw cells with uncontrolled midpoint scores?
- **Idea** Majorize each signed positive cube and the fourth power using a quadratically bounded Taylor residual. Check rejection separately and take conditional means after grouping.
- **Outcome** NUMERICAL. FGR5. Both one-sided third moments are below 2.4 and the fourth moment below 105 at the fixed midpoint. Two separated free words have probability above .17 each.
- **Why it stops** These estimates use the midpoint of the specified path.
- **Reopens if** Other midpoints or receiver classes require corresponding bounds.
- **Where** [REGION](../03-research/phase-039-training-cost/REGION.md).

### 039-188 — Test time and position separately

- **Target** Is the midpoint witness also eligible when the spectral event is dropped?
- **Idea** Add a coherence to the earlier population test. Use a second time contrast with nonzero trace as a control.
- **Outcome** NUMERICAL. FGR6. The midpoint code has traceless contrast below .134285 against requirements above .1555 and .1753 for the indicated time and position tests. The two endpoint selections also fail.
- **Why it stops** Only the three specified assignments have been excluded.
- **Reopens if** A uniform cover or a different matching witness is supplied for an individual window.
- **Where** [REGION](../03-research/phase-039-training-cost/REGION.md).

### 039-189 — Preserve a single decision and an event

- **Target** Must a signal condition degrade any one-launch binary decision?
- **Idea** Pair the event bit from FFB1 with the raw likelihood interval. Count the thresholds for three prespecified binary losses.
- **Outcome** PROVED. FGD1. At most eight bright labels plus rejection preserve the nominal event and all three optimal one-call decisions for each fixed probe on the endpoint pair.
- **Why it stops** A long record may need more information than one decision bit per task.
- **Reopens if** The number of simultaneous losses or the record budget changes.
- **Where** [ENDPOINT](../03-research/phase-039-training-cost/ENDPOINT.md).

### 039-190 — Refine to constant conditional variance

- **Target** Can the adaptive converse cover probes of arbitrarily low information?
- **Idea** Split each word symmetrically about its conditional score. Forget the added bit to recover the original strategy.
- **Outcome** PROVED. FGD2. Given the moment bounds, refinement fixes second moment .95665, preserves signed third moment and keeps the fourth below 107 at all histories.
- **Why it stops** This refinement is available to a mathematical converse only.
- **Reopens if** A different moment control or an operational refinement is established.
- **Where** [ENDPOINT](../03-research/phase-039-training-cost/ENDPOINT.md).

### 039-191 — Bound the accumulated heat derivative

- **Target** Can a finite converse retain a strict 95 percent comparison?
- **Idea** Telescope a smoothed likelihood overlap under the refinement. Use a second Gaussian-density estimate for the averaged derivative in the cubic remainder.
- **Outcome** PROVED. FGD3. Under FGR3–5 the twice fair endpoint error is at least .100008645 at 18,298,000 launches for every qualifying adaptive bare strategy.
- **Why it stops** The lower bound on risk gives no minimizing policy.
- **Reopens if** Sharper remainders or a different response change the certified count.
- **Where** [ENDPOINT](../03-research/phase-039-training-cost/ENDPOINT.md).

### 039-192 — Control the free likelihood by two words

- **Target** Can one fixed free strategy attain both endpoint errors below five percent?
- **Idea** Use Fourier inversion with the actual midpoint probabilities. Retain two separated words for a periodic tail bound and separate randomized error pairs by a prior.
- **Outcome** PROVED. FGD4. Given FGR2 and FGR5, twice the minimax endpoint error of the fixed free experiment is below .099996138 at 18,286,500 launches.
- **Why it stops** The bound need not be tight for the chosen probe.
- **Reopens if** A sharper attainable comparison or explicit lower resource count is required.
- **Where** [ENDPOINT](../03-research/phase-039-training-cost/ENDPOINT.md).

### 039-193 — Compare minimum endpoint budgets

- **Target** Does the information cost survive an ordinary finite binary decision?
- **Idea** Compare the lower and upper risks at different budgets. Use padding and integer counts to convert them into a difference of minima.
- **Outcome** CONDITIONAL. FGD5. At 95 percent endpoint accuracy the constrained budget exceeds the free budget by at least 11,501 launches for either equal priors or worst-case error.
- **Why it stops** This is discrimination between two known devices under the fixed record rules.
- **Reopens if** An alternative pair, resource or tighter risk enclosure changes the comparison.
- **Where** [ENDPOINT](../03-research/phase-039-training-cost/ENDPOINT.md).

### 039-194 — Narrow around the certified midpoint

- **Target** Does shrinking the device separation destroy the finite decision comparison?
- **Idea** Divide the half-distance by a positive integer k and multiply both counts by its square. Keep the midpoint, terminal variance and Fourier cutoffs fixed.
- **Outcome** PROVED. FGD6. Under the same hypotheses both risk bounds persist. At half separation 73,192,000 constrained launches fail and 73,146,000 free launches suffice.
- **Why it stops** The control concerns a symmetric subsegment and does not determine exact optimal scaling.
- **Reopens if** An asymmetric or distinct path admits corresponding uniform estimates.
- **Where** [ENDPOINT](../03-research/phase-039-training-cost/ENDPOINT.md).

### 039-195 — Test the nominal spectral response

- **Target** What signal and calibration tolerances could discriminate the mechanisms?
- **Idea** Measure normalized positive and negative parts of the signed mask direction under both assignments. Bound the signed sums simultaneously and couple the endpoint laws separately.
- **Outcome** CONDITIONAL. FGD7. The nominal contrast test at .0545 with 160,000 validation attempts has combined error below .000003 under the stated tolerance. Per-history TV at most 1e-13 suffices for the separate endpoint risk comparison.
- **Why it stops** The control cannot certify the much smaller tolerance for endpoint discrimination.
- **Reopens if** Measured bounds on preparation, assignment, resets and device drift are available.
- **Where** [TRIAL](../03-research/phase-039-training-cost/TRIAL.md).

### 039-196 — Keep the raw drift terms together

- **Target** Can the normalization and the residual terms be controlled before summing absolute cell differences?
- **Idea** Expand the square root only in the nominal probability. Dominate both signs of each remaining affine and quadratic difference by the same positive square.
- **Outcome** PROVED. FGL5. A single matrix upper bound r implies TV at most $hYr/u+2s^2$ for every input at the specified shift.
- **Why it stops** The bound needs a verified cap in every required direction.
- **Reopens if** A more general fault path admits a similar estimate or a tighter cap changes a decision.
- **Where** [Geometry](../03-research/phase-039-training-cost/GEOMETRY.md).

### 039-197 — Increase disk coverage and the number of masks

- **Target** Reopen 039-174 with a larger admissible region and more directional constraints.
- **Idea** Check a circumscribed 48-gon of devices. Use 24 spectral masks and bound their longitudinal and transverse responses.
- **Outcome** NUMERICAL. FGL6. The enlarged coherent disk has radius 1.625 and every successful area is below .785.
- **Why it stops** The construction only covers the two coherent scores.
- **Reopens if** A different physical family improves the area and information comparison.
- **Where** [Geometry](../03-research/phase-039-training-cost/GEOMETRY.md), [check](../03-research/phase-039-training-cost/checks/geometry.py), [receipt](../03-research/phase-039-training-cost/experiments/geometry.txt).

### 039-198 — Reprice the posterior on the larger disk

- **Target** Do the improved region and curvature bounds reopen 039-175 and 039-176?
- **Idea** Increase the moment exponent to twelve with the revised residual. Reduce the Gaussian precision and bound the missing mass with the integrated excess.
- **Outcome** CONDITIONAL. FGL7. At least 33,500,001 launches are necessary under the frozen resource assumptions even for the spectral request.
- **Why it stops** There is no matching strategy or claim about an assisted receiver.
- **Reopens if** A stronger joint observation bound or admissible family changes the verified count.
- **Where** [Geometry](../03-research/phase-039-training-cost/GEOMETRY.md), [receipt](../03-research/phase-039-training-cost/experiments/geometry.txt).

### 039-199 — Charge a change of fitted scores

- **Target** Can a necessary response penalize simultaneous calibration of two coherent directions on one probe?
- **Idea** Compare to the best word at each cell at specified trial scores. Use the gap to the second word to charge a response gain and retain the exact least squares adjustment.
- **Outcome** PROVED. FGL8. The normalized information deficit plus the probability-weighted squared displacement obeys the reassignment inequality.
- **Why it stops** The squared displacement may be large for an alternative code.
- **Reopens if** One can control that term uniformly over feasible assignments or prove a global comparison.
- **Where** [Margin](../03-research/phase-039-training-cost/MARGIN.md).

### 039-200 — Test the imaginary f,T coherence

- **Target** Does a spectral event force either information loss or changed scores near one free code?
- **Idea** Twenty nearest-mean updates suggested low sensitivity to the imaginary f,T contrast. Price the required signed response at the central device probe proportional to Wf.
- **Outcome** CONDITIONAL. FGL9. The scaled trace deficit exceeds .000579 for all nominally capable assignments whose fitted vectors are within .012 probability-weighted distance of the trial vectors.
- **Why it stops** The bound is local in fitted scores and uses one probe. It gives no added universal count.
- **Reopens if** A complete cover or counterexample for free preparation and free fitted scores is established.
- **Where** [Margin](../03-research/phase-039-training-cost/MARGIN.md), [check](../03-research/phase-039-training-cost/checks/margin.py), [receipt](../03-research/phase-039-training-cost/experiments/margin.txt).

### 039-201 — Center the two bright scores together

- **Target** Can the shared information bound in 039-140 retain the rejection loss and distinguish the residuals of different bright cells?
- **Idea** Add a skew matrix on rejection. Translate the bright square by a real and an imaginary term per direction and retain the exact change of constant before applying the common price test.
- **Outcome** PROVED. FGL10. The matrix inequality (1) implies the uniform bound $u^2 c\le r^2$ on the Cartesian mean for mixed as well as pure probes.
- **Why it stops** The inequality is one-sided and requires an independent choice of coefficients.
- **Reopens if** A sharper residual or center comparison changes the certified joint radius.
- **Where** [Centers](../03-research/phase-039-training-cost/CENTERS.md).

### 039-202 — A simultaneous price on 577 by 577 points

- **Target** Improve the radius .377 used in 039-198.
- **Idea** Search the worst probe and center for a direction of improvement in the cell coefficients. Certify the resulting integer witness on a finer square with transfer and interpolation guards.
- **Outcome** NUMERICAL. FGL11. The common radius is at most .3674 for the frozen two scores.
- **Why it stops** Neither sharpness nor a strategy attaining this value has been shown.
- **Reopens if** A smaller radius or a matching feasible code is certified.
- **Where** [Centers](../03-research/phase-039-training-cost/CENTERS.md), [check](../03-research/phase-039-training-cost/checks/centers.py), [witness](../03-research/phase-039-training-cost/checks/centers.txt).

### 039-203 — Charge the curvature at its level

- **Target** Can the excess coefficient in 039-173 be reduced for the affine calibration family?
- **Idea** Retain the boundary value of each superlevel set in the coarea estimate. Use the prior contribution to the Hessian to compare two level areas and integrate in the reverse order.
- **Outcome** PROVED. FGL12. With log density Hessian at most $-bI$ the excess coefficient can be taken as $2\pi/(DAb)$.
- **Why it stops** The area comparison uses a strong concavity bound and two dimensions.
- **Reopens if** A higher dimensional analogue or an improved posterior estimate changes the decision.
- **Where** [Centers](../03-research/phase-039-training-cost/CENTERS.md).

### 039-204 — Optimize the exponent by annulus

- **Target** Reopen 039-198 with the smaller conditional information and curvature costs.
- **Idea** Price the same observed curvature by several exponential moments. Integrate a selected moment over each interval in squared radius, leaving the training experiment unchanged.
- **Outcome** CONDITIONAL. FGL13. At least 35,700,001 calibration launches are necessary even for the spectral marginal under the frozen assignment and adaptive bare-probe constraints.
- **Why it stops** The count does not give a matching procedure or cover a different training alphabet.
- **Reopens if** A stronger converse or a matching schedule is certified at the same tolerances and resources.
- **Where** [Centers](../03-research/phase-039-training-cost/CENTERS.md), [receipt](../03-research/phase-039-training-cost/experiments/centers.txt).

### 039-205 — Price either window with one signed direction

- **Target** Can a common price improve the weak exclusions in 039-188?
- **Idea** Use all nine nominal coefficients including the base. Reverse the event sign for position and bound the two Gram trace corrections separately.
- **Outcome** NUMERICAL. FGW1. The same signed row requires at least .1327 for T or X while the free midpoint assignment has synthetic support below .067299920.
- **Why it stops** A reader meeting that scalar requirement need not reproduce a full event.
- **Reopens if** Another event, signal visibility or sharper common direction changes the feasible response.
- **Where** [WINDOWS](../03-research/phase-039-training-cost/WINDOWS.md).

### 039-206 — Use endpoint clipping and two grids

- **Target** How can the fine center search be narrowed without assuming a contiguous assignment?
- **Idea** Charge the clipping loss at the respective end nodes and use a forward and backward subgrid maximum. Retain every fine center within the derived index bands.
- **Outcome** PROVED. FGW2. The banded recurrence with the coarse cutoff and directed grid costs bounds every continuous fit. Unpriced predecessors are monotone.
- **Why it stops** The priced recurrence can overcharge incompatible changes of sign.
- **Reopens if** A tighter simultaneous suffix condition or finer grid reduces a certified gap.
- **Where** [WINDOWS](../03-research/phase-039-training-cost/WINDOWS.md).

### 039-207 — Exclude an extreme bright score

- **Target** Can near-optimal information hide one large fitted score?
- **Idea** Designate a bright word in either exterior half-line. Preserve its restriction through refitting by projection and use two diagonal localization tests.
- **Outcome** NUMERICAL. FGW3. At information at least .955 every occupied bright word has physical score magnitude below 3.5 on edge zero, even for mixed inputs.
- **Why it stops** A low-information probe may escape this bound.
- **Reopens if** A different threshold, region or resource requires a fresh range comparison.
- **Where** [WINDOWS](../03-research/phase-039-training-cost/WINDOWS.md).

### 039-208 — Cover all inputs for each individual window

- **Target** Can the optimal calibration arm preserve T or X separately at no cost?
- **Idea** Apply the common price to the complete chart at each endpoint. Use the extreme-score exclusion in the transfer term and compare the upper chord with one fixed affine free witness.
- **Outcome** CONDITIONAL. FGW4. The Fisher ceilings in x are .958019 and .958052 at the original endpoints for either window alone, giving a uniform gap above .000022 after optimizing the bare probe and assignment.
- **Why it stops** The optimizing constrained codes and the exact gap remain undetermined.
- **Reopens if** A new receiver, verified closer comparison or different event changes this decision.
- **Where** [WINDOWS](../03-research/phase-039-training-cost/WINDOWS.md).

### 039-209 — Price the third moment on high-information probes

- **Target** Does near-optimality also constrain adaptive skewness?
- **Idea** Use tangents to the two signed cubic perturbations at the midpoint. Split retained grid ratios and test every preparation box.
- **Outcome** NUMERICAL. FGW5. For pure probes with midpoint information u at least .955 the sum of u and .015 times the absolute difference of the third score moment from minus .0418 is below .95818.
- **Why it stops** Low-information histories remain possible in an adaptive experiment.
- **Reopens if** A bound at lower information or a way to charge those histories controls the full converse.
- **Where** [WINDOWS](../03-research/phase-039-training-cost/WINDOWS.md).

### 039-210 — Use both original endpoint ceilings

- **Target** Can the two Fisher bounds control signed skew without a lower bound on information?
- **Idea** Expand the reciprocal to first order at the original midpoint. Split each outcome into a pair with a prescribed conditional mean and larger square.
- **Outcome** PROVED. FGT1. The midpoint variance plus a times absolute deviation of the third moment from the ceiling offset is bounded by U. A refinement preserves the third moment with fourth moment below 107.
- **Why it stops** This alone leaves the sign of the cubic error open.
- **Reopens if** A stronger conditional moment condition reduces the overlap remainder.
- **Where** [TIGHT](../03-research/phase-039-training-cost/TIGHT.md).

### 039-211 — Control the density at every history length

- **Target** Is the Gaussian majorant uniform over adaptive policies?
- **Idea** Telescope the smoothed density and absorb the conditional variance slack. Integrate the shifted kernel bound over the Taylor remainder.
- **Outcome** PROVED. FGT2. The normalized Gaussian density supremum S in FGT2 is at most .49 under the stated moment and horizon hypotheses.
- **Why it stops** The smoothing floor still limits terminal resolution.
- **Reopens if** A sharper density or small-ball estimate improves the finite comparison.
- **Where** [TIGHT](../03-research/phase-039-training-cost/TIGHT.md).

### 039-212 — Charge only helpful skew

- **Target** Where can a third moment offset lower Bayes error?
- **Idea** Combine the sign-dependent term with the extra variance deficit. Integrate the remaining positive part with the shifted density envelope.
- **Outcome** PROVED. FGT3. The twice fair error lower bound in FGT3 has normalized remainder at most 1.00001 times .000149 divided by k squared plus 1.00001 times .0000062 divided by k for nonzero offset.
- **Why it stops** At the full original spacing this bound does not resolve the individual window comparison.
- **Reopens if** Better derivative, moment or terminal controls clear the full-width risk threshold.
- **Where** [TIGHT](../03-research/phase-039-training-cost/TIGHT.md).

### 039-213 — Keep the small Fourier correction under the integral

- **Target** Can the sufficient count decrease without a different free code?
- **Idea** Average the endpoint supports to lower-bound midpoint information. Integrate the central frequency quartic correction against the Gaussian and recheck both tails.
- **Outcome** PROVED. FGT4. Under the verified word conditions 18,284,320 times k squared free launches suffice for both binary errors below .05 at the specified separations.
- **Why it stops** No optimum free allocation is asserted.
- **Reopens if** A tighter likelihood calculation or different feasible code reduces the sufficient count.
- **Where** [TIGHT](../03-research/phase-039-training-cost/TIGHT.md).

### 039-214 — Compare finite costs for three separate requests

- **Target** Do the individual requirements cause a positive launch difference at 95 percent?
- **Idea** Use the E ceilings at the original separation and the T and X ceilings separately at quarter separation. Compare each fair lower bound with the free worst-case risk and pad shorter budgets.
- **Outcome** CONDITIONAL. FGT5. The minimum additional cost is at least 22,181 launches for E at original separation and 481 for either T or X at quarter separation under the same independent reset and assignment rules.
- **Why it stops** No original-separation conclusion follows for T or X and no hardware precision is demonstrated.
- **Reopens if** A full-separation certificate for either remaining window or a tighter risk bound is supplied.
- **Where** [TIGHT](../03-research/phase-039-training-cost/TIGHT.md).

### 039-215 — Measure the support of one signal effect

- **Target** What nominal observable measures the constraint the assignment imposes on a decoder?
- **Idea** Use the positive and negative parts of a Hermitian contrast to define two signal states. Separate the centered decoder range from a norm ball.
- **Outcome** PROVED. FGV1. The weighted absolute contrast is the support function of the centered event range. Its dual deficit gives exactly twice the least uniform absolute event error.
- **Why it stops** Single effects do not enforce consistency among all marginal bins.
- **Reopens if** A simultaneous law or added constraints change the decoder range.
- **Where** [SUPPORT](../03-research/phase-039-training-cost/SUPPORT.md).

### 039-216 — Predict information from two signal laws

- **Target** Can a reader with no prior signal qualification be tested against the same certificate?
- **Idea** Take the nominal maximizing signs on each word. Bound the largest possible negative price across all vertices and divide by the Gram floor.
- **Outcome** CONDITIONAL. FGV2. Equation (1) gives simultaneous upper bounds for every fixed code. Matching the free witness forces window support below .110811 and spectral support below .055567.
- **Why it stops** The assignment, apparatus family and calibration path must be shared in the two comparisons.
- **Reopens if** A different physical model or stronger jointly priced support test changes the ceilings.
- **Where** [SUPPORT](../03-research/phase-039-training-cost/SUPPORT.md).

### 039-217 — Vary the nominal tolerance

- **Target** Does the price survive ten times the original signal error?
- **Idea** Transfer any error increase to a signed-response deficit by trace duality. Charge the largest multiplier once before normalization.
- **Outcome** CONDITIONAL. FGV3. At .0005 nominal error the calibration information gap exceeds .00000283 for either window and .001335 for the spectral event.
- **Why it stops** The affine sensitivity bound does not identify a sharp transition.
- **Reopens if** A matching tolerance construction or sharper profile resolves the transition.
- **Where** [SUPPORT](../03-research/phase-039-training-cost/SUPPORT.md).

### 039-218 — Test the common response using unequal weights

- **Target** Can a signal test check the window assignments independently of calibration?
- **Idea** Normalize the two nonzero parts by their own traces and restore the weights at readout. Bound all signs simultaneously with independent samples including rejection.
- **Outcome** CONDITIONAL. FGV4. Under the stated error model the threshold .100 separates free and qualifying window codes with combined error below one millionth in 400 million matched signal attempts.
- **Why it stops** This cannot certify the endpoint likelihood precision, hidden dynamics or optimality.
- **Reopens if** Independent apparatus data supply tighter drift or sampling guarantees.
- **Where** [TRIAL](../03-research/phase-039-training-cost/TRIAL.md).

### 039-219 — Continue the signed cubic

- **Target** Can 039-209 cover all information levels?
- **Idea** Continue the payoff by its tangent at the inflection point. Cover three complex charts, using the original restricted trees only inside their verified center and input ranges.
- **Outcome** NUMERICAL. FGH1. On coherent edge zero every bare strategy at the midpoint satisfies u plus .015 times the absolute difference of the third moment from minus .0418 below .95818.
- **Why it stops** The bound uses the original eight bright words and rejection.
- **Reopens if** A different code size or a tighter signed limit materially changes the risk.
- **Where** [GLOBAL](../03-research/phase-039-training-cost/GLOBAL.md).

### 039-220 — Cover the raw fourth moment

- **Target** Can the raw fourth bound of 105 in 039-187 be reduced without discarding near-dark cells?
- **Idea** Keep a common subset of cells in every box and optimize independent quartic supports at corrected vertices. Pay for omitted cells with the full matrix bound.
- **Outcome** NUMERICAL. FGH2. The fourth midpoint moment is below 30 for every bare packet input even before grouping.
- **Why it stops** A smaller true maximum might be possible.
- **Reopens if** A stricter risk target requires a smaller certified bound.
- **Where** [GLOBAL](../03-research/phase-039-training-cost/GLOBAL.md).

### 039-221 — Price two ranges of skew

- **Target** How much variance loss can a refined score retain?
- **Idea** Combine 039-210 with the global cubic ceiling. Preserve the third moment while refining every score.
- **Outcome** PROVED. FGH3. The variance loss in score units is a times the first .0099 of absolute skew deviation plus .015 times the remainder and the refined fourth moment is below 31.
- **Why it stops** Only the refinement attains this artificial variance profile.
- **Reopens if** Sharper conditional score bounds justify a different profile.
- **Where** [FULL](../03-research/phase-039-training-cost/FULL.md).

### 039-222 — Estimate small smoothing scales

- **Target** How can the estimate of 039-211 tolerate the larger variance deficit?
- **Idea** Use its known sign on the Gaussian density. Solve a backward inequality allowing different constants at each variance scale.
- **Outcome** PROVED. FGH4. The stated density recursion and absolute derivative transport bound hold under FGH3 for all histories and all scales tested.
- **Why it stops** The estimate concerns smoothed densities.
- **Reopens if** A tighter local probability bound reduces the accumulated remainder.
- **Where** [FULL](../03-research/phase-039-training-cost/FULL.md).

### 039-223 — Cancel the common skew by transport

- **Target** Can a common nonzero third moment be less costly than its absolute value?
- **Idea** Telescope the odd density derivative from the symmetric initial history. Bound the remaining adaptive signs against the two variance charges.
- **Outcome** PROVED. FGH5. The normalized common and variable skew costs are bounded by the sums of C and B in FGH5 including the inner normalization on C.
- **Why it stops** Symmetry at the initial prior matters.
- **Reopens if** An unequal prior or a sharper derivative transport requires a changed bound.
- **Where** [FULL](../03-research/phase-039-training-cost/FULL.md).

### 039-224 — Use the sign of the fourth derivative

- **Target** Can heat smoothing cover terminal histories at the original detector distance?
- **Idea** Move the adverse part of the second Gaussian derivative into a convolution. Bound adaptive shifts by the total variation of the displaced lobes.
- **Outcome** PROVED. FGH6. The normalized variance and fourth remainders are bounded by the A and H sums in FGH6.
- **Why it stops** A finite smoothing width remains.
- **Reopens if** A lower terminal error target tightens the bounds needed.
- **Where** [FULL](../03-research/phase-039-training-cost/FULL.md).

### 039-225 — Recover the original detector separation

- **Target** Does either Fourier requirement impose a strict finite decision cost on the original pair in 039-214?
- **Idea** Use the three-chart bounds and sum the four adaptive costs with rational rounding. Compare against the unchanged free likelihood strategy.
- **Outcome** CONDITIONAL. FGH7. At 95 percent accuracy either nominal window alone costs at least 61 extra launches under FGD1, for either fair or worst error.
- **Why it stops** This compares two known detectors without a retained system.
- **Reopens if** A sharper two-device bound or additional physical resource changes the comparison.
- **Where** [FULL](../03-research/phase-039-training-cost/FULL.md).

### 039-226 — Control missing mass

- **Target** How much mass is lost in the shifted Haar weights?
- **Idea** Expand the rank-one coefficient norm. Bound the residual spectral variance by a quarter of the squared spectral width.
- **Outcome** PROVED. FHT1. Under the specified residual and rounding bounds the weight mass lies in [.998,1].
- **Why it stops** This uses the two guarded residuals.
- **Reopens if** A changed residual, shift or normalization changes the mass bound.
- **Where** [TRIPLET](../03-research/phase-039-training-cost/TRIPLET.md).

### 039-227 — Integrate three independent indices

- **Target** Can three integration indices use the same alternating polynomial?
- **Idea** Pay a reciprocal mass before expanding the nonnegative test. Compute the weights using a four-variable determinant and six signed factors.
- **Outcome** PROVED. FHT2. One inverse .998 factor suffices on the Gaussian sum and the stated lower powers suffice on the absolute remainder.
- **Why it stops** The bound can rise with the third index.
- **Reopens if** A different averaging or exact covariance integration reduces the total.
- **Where** [TRIPLET](../03-research/phase-039-training-cost/TRIPLET.md).

### 039-228 — Change the schedule and the fixed tilt

- **Target** Can the guards be retained under nine unequal block sizes?
- **Idea** Recompute all subset variances using individual factors. Use symmetry of the truncated smoothing variable under a fixed tilt.
- **Outcome** PROVED. FHT3. For the declared allocations the eligible branch admits factor .46 divided by the standardized threshold and the state product is below 290.
- **Why it stops** The tilt requires all stated variance, magnitude and threshold guards.
- **Reopens if** A different schedule or independent tail bound changes the charges.
- **Where** [TRIPLET](../03-research/phase-039-training-cost/TRIPLET.md).

### 039-229 — Weight the energy shell differently

- **Target** Can the energy Gram improve without ignoring the signed clipping cost?
- **Idea** Use the shell for three quarters of the functional. Apply the centered covariance inequality to the remaining quarter and the entire scalar term.
- **Outcome** PROVED. FHT4. The energy Gram uses three quarters shell and one quarter enlarged covariance with scalar charge factor four.
- **Why it stops** The altered tilt must pass the residual guards.
- **Reopens if** A better weight or separate clipping estimate reduces the simultaneous charge.
- **Where** [TRIPLET](../03-research/phase-039-training-cost/TRIPLET.md).

### 039-230 — Test triples against matched pairs

- **Target** Can an unequal schedule improve the previous polynomial guarantee?
- **Idea** Keep the physical learner fixed and use the two analytical estimates with identical inputs. Charge both directional errors together.
- **Outcome** CONDITIONAL. FHT5. At 2,844,000,000 incident attempts the triple certificate gives failure at most .048897646 against .050082181 for the paired control.
- **Why it stops** Only the energy term improves and neither bound gives the actual failure probability.
- **Reopens if** Separate treatment of the components reduces the sufficient count.
- **Where** [TRIPLET](../03-research/phase-039-training-cost/TRIPLET.md).

### 039-231 — Use a different estimate for each event

- **Target** Can selecting the better deterministic bound per event shorten FHT5?
- **Idea** Keep the same rule and use triples for E and pairs for the Fourier event. Test smaller base counts including 315 and 314 million, then 315.2 million.
- **Outcome** CONDITIONAL. FHT6. At 2,836,800,000 incident launches with equal matched references the uniform failure bound is .049845525 for the original strict tolerance.
- **Why it stops** Both componentwise methods alone miss this certificate and the minimum is unresolved.
- **Reopens if** A different estimator, allocation or joint bound certifies a smaller count.
- **Where** [TRIPLET](../03-research/phase-039-training-cost/TRIPLET.md).

### 039-232 — Locate the order and trace precedents

- **Target** Which known relations constrain a two-gate spin test?
- **Idea** Read the Fricke polynomial for the multiplicative commutator. Compare the coherent difference output with the interferometric protocol.
- **Outcome** CITED. ZE11. Goldman preprint v1 (2.2.8) gives the trace polynomial and Procopio et al. preprint v1 (1) gives the two coherent products.
- **Why it stops** These precedents do not demonstrate an electron device.
- **Reopens if** A corrected normalization or incompatible gate assumption is found.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-233 — Predict a held-out spin setting

- **Target** What fourth contrast is forced by three calibrated spin settings?
- **Idea** Keep phase-corrected determinant-one operations fixed across shots. Expand the Pauli products and eliminate the axes.
- **Outcome** PROVED. ZE12. The minus probability for AB against BA is exactly one minus the three squared real calibration contrasts plus twice their product.
- **Why it stops** The identity assumes a fixed doublet model.
- **Reopens if** A controlled relaxation of phase stability or fixed gates yields a robust prediction.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-234 — Attempt to identify the location of the record

- **Target** Does even a maximal breach of ZE12 identify constituents?
- **Idea** Give each shot independent fair rotation signs shared by the two arms. Mix with the fixed perpendicular rotations and compare with a controlled external register.
- **Outcome** PROVED. ZE13. At three vanishing mean calibration contrasts an elementary spin and ordinary control variations realize every minus probability from zero to one.
- **Why it stops** The averages do not fix the actual intervention in each shot.
- **Reopens if** Independent conditioning on the interventions or an additional microscopic observable rules out the constructed alternative.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-235 — Specify a finite order test

- **Target** What discrepancy rejects the fixed spin experiment at a declared uncertainty?
- **Idea** Bound four sign averages with independent incident trials and a separate bias charge. Propagate the simultaneous intervals to the reserved fourth setting.
- **Outcome** CONDITIONAL. ZE14. At 2000 attempts per setting and .01 sign bias the stated empty-intersection rule has false rejection probability below .000364 before calibration failure.
- **Why it stops** Rejection applies to the joint model of operation and readout.
- **Reopens if** Independent phase and loss calibration or actual counts become available.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-236 — Certify one or two output residuals

- **Target** Can a pure reference packet support several perturbations at a small raw cost?
- **Idea** Project the transverse contrasts off the other coordinates and compare packet anchors. Reweight the Cauchy inequality and retest the rounded rational choice on 24 masks.
- **Outcome** NUMERICAL. FGU1. On the specified table the certified one-row and two-row drift factors are .712 and .792 with longitudinal response above .04993.
- **Why it stops** Other anchors and simpler weights were less favorable in preliminary screens.
- **Reopens if** A stronger certified response at equal drift or a different table is provided.
- **Where** [COLUMNS](../03-research/phase-039-training-cost/COLUMNS.md).

### 039-237 — Perturb the input direction

- **Target** Can an arbitrary bare probe query five directions at full strength?
- **Idea** Multiply one or two residual vectors by a variable complex matrix with real first column. Use a scalar correction for positivity and keep the whole score norm at a common history.
- **Outcome** PROVED. FGU2. For m rows and 5m coordinates the weighted squared score sum is at most 4mh² per launch, including raw rejection.
- **Why it stops** Returning coherent probe memory changes the statistical experiment.
- **Reopens if** A different probe resource or a strictly smaller weighted trace bound is proved.
- **Where** [COLUMNS](../03-research/phase-039-training-cost/COLUMNS.md).

### 039-238 — Measure the volume covered by a common decoder

- **Target** Which half-differences can share one event response?
- **Idea** Project off the imaginary null line. Integrate the exact operator norm slices and use self-consistency of the measured contrast.
- **Outcome** PROVED. FGU3. The exact d-dimensional section formula in FGU3 yields equivalent radius at most .782 in the five-dimensional application with FGU1 guards.
- **Why it stops** One event omits constraints from other output laws.
- **Reopens if** A second event or a different shape gives a smaller certified volume.
- **Where** [RADIAL](../03-research/phase-039-training-cost/RADIAL.md).

### 039-239 — Control the trace excess in arbitrary dimension

- **Target** Can the planar likelihood comparison extend to dimension five?
- **Idea** Rearrange by volume and estimate level growth along rays. Integrate against a radial Gaussian tail weight.
- **Outcome** PROVED. FGU4. For strongly log-concave densities vanishing on the boundary the outside mass obeys (1) with charge coefficient J/b.
- **Why it stops** A boundary with positive mass and a density with no strong curvature need separate estimates.
- **Reopens if** A sharper large-excess or nonzero-boundary estimate is needed.
- **Where** [RADIAL](../03-research/phase-039-training-cost/RADIAL.md).

### 039-240 — Cap the posterior charge

- **Target** Can rare scores or the extension boundary invalidate a comparison?
- **Idea** Use the common-history moment bound and a squared cubic cutoff. Charge the integrated trace separately for the likelihood and cutoff.
- **Outcome** PROVED. FGU5. Under the displayed affine score and prior hypotheses the uniform .95 requirement forces the two inequalities (2).
- **Why it stops** This sufficient contradiction test does not determine the minimax risk.
- **Reopens if** A tractable different prior or martingale estimate reduces the two charges.
- **Where** [RADIAL](../03-research/phase-039-training-cost/RADIAL.md).

### 039-241 — Apply the five-direction comparison

- **Target** Can 79 million launches suffice for the original accuracy?
- **Idea** Combine the spectral section with the prior estimate. Check the rounded constants and both failure bounds using rational arithmetic.
- **Outcome** CONDITIONAL. FGU6. At least 79,000,001 launches are necessary under the stationary raw ball, even with uncompressed unassisted training. The failure floor exceeds .064618542 and the allowed mass is below .063847135.
- **Why it stops** An 80 million pilot did not certify a contradiction. The first quadratic coefficient failed the exact test and was corrected.
- **Reopens if** A smaller certified section, an improved trace estimate or another prior gives a larger excluded count.
- **Where** [RADIAL](../03-research/phase-039-training-cost/RADIAL.md).

### 039-242 — Try ten coordinates

- **Target** Does keeping two first-row constraints improve the five-coordinate converse?
- **Idea** Bound the triangular determinant and relax to a product of balls. Check the most favorable mass comparison over the full precision half-line.
- **Outcome** NO-GO. FGU7. The indicated ten-dimensional relaxation has ideal gap below minus .02785 at 60 million and cannot improve FGU6.
- **Why it stops** Discarding the rest of the operator constraint is costly.
- **Reopens if** A full operator section, an anisotropic prior or a tighter trace bound becomes available.
- **Where** [RADIAL](../03-research/phase-039-training-cost/RADIAL.md).

### 039-243 — Price a common finite report

- **Target** What predicts the local weighted Fisher optimum for a pure success branch?
- **Idea** Compress the score map to a centered contraction. Optimize its real part by symmetric factorization and a real projection.
- **Outcome** PROVED. GDT1. Formula (1) gives the weighted local optimum for any positive successful label cap.
- **Why it stops** It uses one differentiable coherent success branch.
- **Reopens if** Multiple unresolved branches or nonsmooth alternatives require another bound.
- **Where** [CROSS-TANGENTS](../02-foundations/CROSS-TANGENTS.md).

### 039-244 — Price delayed disclosure

- **Target** When does a late request lose nothing?
- **Idea** Separate real amplitude and imaginary phase tangents in the common gauge. Compare trace norms of signed forms.
- **Outcome** PROVED. GDT2. The loss is half the trace norm deficit and vanishes exactly under the opposite-sign subspace orthogonality condition in the stated class.
- **Why it stops** The expression assumes sufficient reports.
- **Reopens if** A lower cap or incompatible gauges change the comparison.
- **Where** [CROSS-TANGENTS](../02-foundations/CROSS-TANGENTS.md).

### 039-245 — Quantify residual sensitivity

- **Target** Can a returned system add sensitivity after maximal classical extraction?
- **Idea** Split the first contraction into real and imaginary parts. Preserve its complement coherently and optimize after the direction is disclosed.
- **Outcome** PROVED. GDT3. The exact support (4) gives X plus half the residual L at most X*. At maximum X the extra sensitivity vanishes and d+1 successful labels are necessary on a full real span.
- **Why it stops** First-order directional information does not specify fidelity.
- **Reopens if** A priced quantum return or an undisclosed second task is imposed.
- **Where** [CROSS-TANGENTS](../02-foundations/CROSS-TANGENTS.md).

### 039-246 — Resolve four physical shifts

- **Target** Can the same electron pole give a strict price for one joint record?
- **Idea** Test a band-limited polynomial source after coherent transmission. Integrate exactly and isolate the roots of the signed Gram form.
- **Outcome** NUMERICAL. GDT4. For the specified positive-band electron the incident gain from early disclosure in sum units exceeds .075780065 and is below .075780068.
- **Why it stops** The pulse was selected after exploratory screening.
- **Reopens if** A different pole, response uncertainty or a measured source is fixed.
- **Where** [CROSS-TANGENTS](../02-foundations/CROSS-TANGENTS.md).

### 039-247 — Test separate Gram data

- **Target** Are both separate base and tangent forms sufficient?
- **Idea** Add matched tangent attenuators. Move the two task planes to orthogonal subspaces in one device only.
- **Outcome** NO-GO. GDT5. The devices match the separate forms and flag derivatives yet their late incident optima differ by more than .07578/4000 at the original weights.
- **Why it stops** Coherent mode operations are allowed.
- **Reopens if** Only stationary spectral multipliers are allowed or the mixed entries are supplied.
- **Where** [CROSS-TANGENTS](../02-foundations/CROSS-TANGENTS.md).

### 039-248 — Remove derivative extrapolation

- **Target** Does a finite test have the same support?
- **Idea** Invert the pole on the compact band for eight signed superpositions. Score by polarization and a bounded quadratic reward.
- **Outcome** PROVED. GDT6. The finite reward attains the conditional Fisher contribution times transmission, with scores bounded by two and five bright labels.
- **Why it stops** Signed controls are shaped preparations.
- **Reopens if** A smaller preparation alphabet or a literal finite shift is required.
- **Where** [CROSS-TANGENTS](../02-foundations/CROSS-TANGENTS.md).

### 039-249 — Price gate and sampling errors

- **Target** Can a finite collection discriminate common and early readout?
- **Idea** Control the temporal tail by a derivative Gram. Bound reward bias and independent group means.
- **Outcome** CONDITIONAL. GDT7. With the specified gate and .0001 TV allowance the threshold 2.515 has one-sided error below .0011 in twenty million attempts per protocol.
- **Why it stops** Physical access to the five coherent modes and independent calibration are assumed.
- **Reopens if** Instrument data or a constructive sorter with error bars are available.
- **Where** [CROSS-TANGENTS](../02-foundations/CROSS-TANGENTS.md).

### 039-250 — Recover line and rotor restrictions

- **Target** When do preparation spreads predict local sensitivity?
- **Idea** Integrate the real translation and phase tangents by parts. Retain the derivative of the log transmission.
- **Outcome** PROVED. GDT8. The normalized overlap gives the exact conditional sum in the real sector, reducing to reciprocal twice the line spread product at flat transmission and the sine bound on the rotor.
- **Why it stops** Separate reductions omit mixed terms.
- **Reopens if** Non-real source profiles or other boundary conditions are specified.
- **Where** [CROSS-TANGENTS](../02-foundations/CROSS-TANGENTS.md).

### 039-251 — Check polynomial predecessors

- **Target** Is the doublet identity and projection method already known?
- **Idea** Check bond dimension witnesses and resetting protocols. Compare their normalization to a prepared six-path register.
- **Outcome** CITED. ZE15. The matrix identity and coherent polynomial projections are in Navascués and Vértesi and Navascués at the cited locations.
- **Why it stops** These precedents block priority for the underlying method.
- **Reopens if** never
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-252 — Replace pooled calibration by a null per incident

- **Target** Can a qubit prediction survive gates changing between shots?
- **Idea** Prepare six coherent gate products and project onto a signed port. Factor the coefficient polynomial after diagonal substitutions.
- **Outcome** PROVED. ZE16. The port is dark for all common qubit unitaries within each shot and length five is minimal in the stated two-letter model.
- **Why it stops** Arbitrary path-dependent changes between repeated gates need not cancel.
- **Reopens if** Gate resources or coherent controls change.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-253 — Find the largest bright alternative

- **Target** What is the sharp maximum for one such output in arbitrary dimension?
- **Idea** Bound three differences by a triangle perimeter. Use the three-level clock and shift for equality.
- **Outcome** PROVED. ZE17. The sharp port probability at length at most five is 3/4 in the stated qubit-null single-port class.
- **Why it stops** Several monitored outputs cost different resources.
- **Reopens if** Longer words, target interventions or extra ports are priced.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-254 — Ask if a bright result identifies structure

- **Target** Does this discrepancy require constituents?
- **Idea** Embed the three levels in spin and an ordinary memory. Compare with a path sign error and passive spectators.
- **Outcome** NO-GO. ZE18. A conventional external memory attains 3/4 and a path error can reach one outside the common-control model. Neither locates a constituent.
- **Why it stops** An inaccessible factor can also remain dark.
- **Reopens if** A microscopic coupling gives a separate discriminating observable.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-255 — Count noisy null outputs

- **Target** What finite excess rejects the calibrated null?
- **Idea** Telescope five gate errors and bound the final amplitude. Iterate a conditional moment for port clicks.
- **Outcome** CONDITIONAL. ZE19. Under the declared error budgets the probability of at least 30 clicks in 1000 attempts is below 10⁻⁷ plus calibration failure.
- **Why it stops** The error budgets require independent measurements.
- **Reopens if** A calibrated repetition bound and actual counts are supplied.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-256 — Test the reference return

- **Target** Can a common path error be separated from the specified external memory?
- **Idea** Switch off both gates and project onto the uniform input. Compare the two orthogonal projections with matched incoming path statistics.
- **Outcome** PROVED. ZE20. For a closed qubit with matched control inputs the test and return probabilities sum to at most one. The active memory model gives perfect return at any test probability through .75.
- **Why it stops** Switch-dependent path changes evade this control and location remains unidentified.
- **Reopens if** Independent switching-error bounds or further conditional data are supplied.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-257 — Combine the test and reference outcomes

- **Target** Can a finite decision use the two settings in ZE20 without knowing the phase error?
- **Idea** Randomize the active and control branches after the common preparation. Couple the hits to two binomial laws using uniform bounds conditional on history.
- **Outcome** CONDITIONAL. ZE21. With .01 conditional error, 140 hits in 200 incidents rejects the matched null with false rejection below 3.693 times ten to the minus eight, excluding calibration failure.
- **Why it stops** The power guarantee uses the maximum bright example and independent calibration.
- **Reopens if** The setting-dependent errors or a lower brightness target are specified.
- **Where** [INTERNAL-RECORDS](../02-foundations/INTERNAL-RECORDS.md).

### 039-258 — Bound the two-row sections

- **Target** Do all 24 angular tests tighten the two-mask estimate?
- **Idea** Take half-differences first in all variables and then within each transverse slice. Use a singular direction for the combined real matrix.
- **Outcome** PROVED. FHL1. The 24 masks give an outer volume bound V10 times 1.04 to the tenth for the numerical response guards.
- **Why it stops** Only a first-row consequence is used in the upper bound.
- **Reopens if** Additional constraints couple the responses across masks.
- **Where** [ALL-ANGLES](../03-research/phase-039-training-cost/ALL-ANGLES.md).

### 039-259 — Check every operator row at once

- **Target** Could the full operator cuts alone improve FGU6?
- **Idea** Take aligned, freely centered responses on every real axis. Integrate an inner matrix ball and compare it with the ideal prior tail.
- **Outcome** NO-GO. FHL2. Even all continuum operator cuts with free offsets admit a radius above .9065, giving ideal gap below minus .01738 at 79 million for the FGU7 Frobenius radius.
- **Why it stops** This is a relaxed comparison without a physical decoder construction.
- **Reopens if** A stronger prior, enlarged domain or joint decoder constraint is available.
- **Where** [ALL-ANGLES](../03-research/phase-039-training-cost/ALL-ANGLES.md).

### 039-260 — Revisit one residual with a real form

- **Target** Can the stationary family be certified beyond the FGU3 ball?
- **Idea** Align the global phase of the input with the variable bra. Apply weighted Cauchy and arithmetic-geometric mean to its real overlaps.
- **Outcome** PROVED. FHL3. A union of directional ellipsoids is admissible under the real matrix guards and the original TV promise.
- **Why it stops** It uses one real quadrature after aligning the phase.
- **Reopens if** An improved majorant or simultaneous multirow phase estimate is certified.
- **Where** [ELLIPSOID](../03-research/phase-039-training-cost/ELLIPSOID.md).

### 039-261 — Certify the direction costs

- **Target** What are the packet eigenvalue and event response bounds?
- **Idea** Use principal restrictions and the Gram floor on the raw table. Reestimate the successful contrast through its action on the reference vector.
- **Outcome** NUMERICAL. FHL4. The three real spectral caps .519, .227 and .132 and the action bound on Hf give success radius .781 and residual norm squared below .9972.
- **Why it stops** The constants use the phase 035 table.
- **Reopens if** The raw kernel or the chosen residual changes.
- **Where** [ELLIPSOID](../03-research/phase-039-training-cost/ELLIPSOID.md).

### 039-262 — Test the anisotropic union at 91 million

- **Target** Does a physical stationary calibration require over 91 million trials?
- **Idea** Count only the escape from the union of five ellipsoids. Average by spherical slices and apply the radial posterior theorem with the unchanged raw score bound.
- **Outcome** CONDITIONAL. FHL5. At least 91,000,001 launches are necessary even with raw unassisted training. The lower failure exceeds .060191562 against an allowed value below .058816720.
- **Why it stops** The constructive bound is larger and the 92 million pilots did not supply this certificate.
- **Reopens if** A different information or prior bound improves the certified count.
- **Where** [ELLIPSOID](../03-research/phase-039-training-cost/ELLIPSOID.md).

### 039-263 — Attempt a better scalar trace price

- **Target** Can the uniform raw information trace be made much smaller?
- **Idea** Query the reference packet at the center and bound second and fourth raw moments. Compare the single-direction Fisher value with the trace ceiling.
- **Outcome** NUMERICAL. FHL6. The raw center trace for f exceeds .996 times 4h squared, close to the .9972 ceiling of this family.
- **Why it stops** This is axial and assigns no information to transverse directions.
- **Reopens if** A simultaneous directional tradeoff replaces the uniform raw bound.
- **Where** [ELLIPSOID](../03-research/phase-039-training-cost/ELLIPSOID.md).

### 039-264 — Find the optimizer at minimum alphabet

- **Target** What is forced by a saturated displacement reward?
- **Idea** Factor the complex symmetric product of the weighted tangents. Use the singular-value gap to control a real polar completion of the score map.
- **Outcome** PROVED. GMR1. For an invertible symmetric product at the minimum report count the pulled-back optimum is projective in its real form with all base masses positive.
- **Why it stops** It fixes a basis class and allows internal refinements.
- **Reopens if** The symmetric product is singular or the label rule changes.
- **Where** [RECOVERY](../02-foundations/RECOVERY.md).

### 039-265 — Recover the two discovered bases

- **Target** Can one correction serve two unknown analyzers?
- **Idea** Use the transpose channel for the entire code. Control its basis errors through the square-root measurement inequality.
- **Outcome** PROVED. GMR2. The same transpose recovery gives summed off-diagonal Kraus cost at most eight times the score deficit divided by the signed gap for each test.
- **Why it stops** It is an existence and error bound for a fixed finite-output channel.
- **Reopens if** Implementation constraints price the reversal.
- **Where** [RECOVERY](../02-foundations/RECOVERY.md).

### 039-266 — Determine when two scores imply reversibility

- **Target** Which geometric condition suffices and is necessary for a guarantee over all channels?
- **Idea** Compare the real forms using their common base. Apply the two diagonal estimates to both Hermitian parts of the corrected Kraus maps.
- **Outcome** PROVED. GMR3. At minimal alphabet exact simultaneous attainability forces reversibility for every channel exactly when the real tangent forms intersect trivially. Equation (1) quantifies stability.
- **Why it stops** Near saturation needs a mass guard and well-conditioned forms.
- **Reopens if** An explicit implementation or other test family gives stronger error control.
- **Where** [RECOVERY](../02-foundations/RECOVERY.md).

### 039-267 — Test the actual four electron shifts

- **Target** Are the positive and negative quadratures of GDT4 separated enough to meet the criterion?
- **Idea** Use complementary weights ten and one on the same four directions. Isolate roots and interpolate spectral projectors in the true tangent metric.
- **Outcome** NUMERICAL. GMR4. Real-plane separation exceeds .70. Two conditional optimum scores sum to more than 40.438773083 against a classical ceiling below 29.120881768.
- **Why it stops** The first spectral gap is small and the weights were selected after inspection.
- **Reopens if** A different pulse improves conditioning or finite observations exist.
- **Where** [RECOVERY](../02-foundations/RECOVERY.md).

### 039-268 — Try a sixth informative label

- **Target** Can a channel preserve both finite optima while destroying quantum information?
- **Idea** Use a flagged contraction of the base amplitude alone. Rotate each simplex in the four-dimensional real tangent coordinates to respect the score bound.
- **Outcome** NO-GO. GMR5. With six transmitted labels both scores are preserved while an orthogonal-state distance drops to .9.
- **Why it stops** The extra flag uses a report inside the transmitted branch.
- **Reopens if** The label count, outcome masses or observables are constrained further.
- **Where** [RECOVERY](../02-foundations/RECOVERY.md).

### 039-269 — Score pole failures

- **Target** Does blank scoring matter for the GDT comparison?
- **Idea** Retain the inaccessible arm and optimize the vacuum score separately. Combine with the transmitted optimum.
- **Outcome** PROVED. GCP1. Scoring every label adds a common bonus between .036711474 and .036711475, putting the common optimum above the old 2.515 cut.
- **Why it stops** It is a different decision rule from fixed zero rejection.
- **Reopens if** A different accessible loss port or score is declared.
- **Where** [POLE](../02-foundations/POLE.md).

### 039-270 — Price the causal signal pole

- **Target** Can the GDT response be realized in the filled-rail model?
- **Idea** Use a two-port cavity with identical filled rails. Compare a ramped finite start to the stationary input embeddings on the observed interval.
- **Outcome** PROVED. GCP2. The stationary transfer is the claimed pole. Finite start costs at most exp of minus twenty in event probability.
- **Why it stops** The other arm and stored cavity are inaccessible.
- **Reopens if** The spectral band, rails or permitted readout change.
- **Where** [POLE](../02-foundations/POLE.md).

### 039-271 — Equalize the gated modes

- **Target** Can one obtain a single transfer coefficient for the whole code?
- **Idea** Taper the five output modes and invert the compressed taper Gram. Bound the integrated capture covariance by a second Gram.
- **Outcome** PROVED. GCP3. Scalar power transfer .998 on the code is consistent with the strict contraction bound.
- **Why it stops** The aperture and the code are fixed.
- **Reopens if** A shorter window or a different pulse is priced.
- **Where** [POLE](../02-foundations/POLE.md).

### 039-272 — Price the passive controls

- **Target** What finite drive suffices for the five-level transfer?
- **Idea** Apply the earlier causal inverse and a backwards derivative cone. Convert the resulting commands using the declared drive pole.
- **Outcome** PROVED. GCP4. For the stated dimensionless reader the joint drive norm lies above square root of 31 and below 7.30, with coupling peak below 1.85.
- **Why it stops** Separate signal couplers and switching costs remain.
- **Reopens if** Physical coupling data or a lower joint price are supplied.
- **Where** [POLE](../02-foundations/POLE.md).

### 039-273 — Test sea leakage with simultaneous counters

- **Target** Do occupied states spoil the singleton reporting rule?
- **Idea** Bound cross-edge Hilbert–Schmidt mass by the fourth derivative of the taper. Use two-occupation factorial moments and the startup estimate.
- **Outcome** PROVED. GCP5. On the specified sharp sea, finite-start and leakage TV together are below 4.2 times ten to the minus nine.
- **Why it stops** Ideal number-conserving capture and complete occupation readout are required.
- **Reopens if** Temperature, interactions or charge readout change.
- **Where** [POLE](../02-foundations/POLE.md).

### 039-274 — Check the old command cost

- **Target** Can a storage-only early reader of joint drive norm two attain the new score?
- **Idea** Use the defect determinant to identify a common input-independent fraction of the POVM. Optimize even that fraction and bound the remainder by the full waveform.
- **Outcome** PROVED. GCP6. Under the drive cap and stated comparisons any such early storage-only score is below 2.547.
- **Why it stops** There is no through-field access or loaded initial ancillary signal.
- **Reopens if** Through-field access, control cap or initialization changes.
- **Where** [POLE](../02-foundations/POLE.md).

### 039-275 — Choose matched decision cuts

- **Target** What survives unrestricted vacuum scoring?
- **Idea** Retain every blank and multiple occupation. Bound score bias and independent group means.
- **Outcome** CONDITIONAL. GCP7. The specified early receiver exceeds 2.587 before added bias. The cuts 2.553 and 2.567 distinguish the two comparators at twenty and sixty million incidents respectively.
- **Why it stops** Per-group discrepancy and independence need calibration.
- **Reopens if** Data or an independent source of response bounds become available.
- **Where** [POLE](../02-foundations/POLE.md).

### 039-276 — Price the example in physical units

- **Target** Which time constants and other resources does the separate five-mode implementation use?
- **Idea** Fix the carrier scale by 100 ps. Account for the two signal couplers and five complex storage controls separately.
- **Outcome** CONDITIONAL. GCP8. The model uses a 20 GHz signal pole, 112 GHz drive poles and a collection plus ramp interval below 796 ns.
- **Why it stops** This is a sufficient construction for different sources from Paper 02.
- **Reopens if** A shorter duration, a constrained switch or calibrated laboratory hardware is specified.
- **Where** [POLE](../02-foundations/POLE.md).

### 039-277 — Provide a warm input without double occupation

- **Target** Can a five-mode set of swapped inputs be compared uniformly with a cold active code?
- **Idea** Replace a selected thermal orbital from a fresh occupied register. Project only the ten or fewer active input modes onto their joint vacuum for comparison.
- **Outcome** CONDITIONAL. GCP9. Both charged thermal settings give comparator TV at most 2.021 times ten to the minus seven, including startup.
- **Why it stops** A controlled swap and equal rail distributions are assumed.
- **Reopens if** A different physical source or accessible discarded mode is modeled.
- **Where** [THERMAL](../02-foundations/THERMAL.md).

### 039-278 — Retest capture with thermal tails

- **Target** Do the stated score cuts survive either warm setting?
- **Idea** Bound the background above and below a detuning-dependent spectral cut. Carry both TV bounds into the finite test.
- **Outcome** CONDITIONAL. GCP10. Both GCP7 decisions survive at 143 microkelvin or at 14.3 millikelvin with the additional static offset and all stated constraints.
- **Why it stops** No temperature or coherence time was measured.
- **Reopens if** Source and thermal calibration or a sharper maximum-temperature comparison is supplied.
- **Where** [THERMAL](../02-foundations/THERMAL.md).

### 039-279 — Strengthen the conditioning with new probes

- **Target** Do two bounded simplex tests on the same space constrain quantum memory dimension?
- **Idea** Switch to real and imaginary orthonormal tangent controls. Calculate the overlap matrix and the two projection norms for a common transpose recovery.
- **Outcome** PROVED. GMR6. Fidelity is at least one minus the sum of the two deficits. A sum above 7.8 excludes every model factoring through at most four quantum dimensions plus classical information.
- **Why it stops** It uses additional preparations and identifies no constituent.
- **Reopens if** A smaller probe alphabet or the sharp lower-dimensional optimum is sought.
- **Where** [RECOVERY](../02-foundations/RECOVERY.md).

### 039-280 — Load the memory before choosing the setting

- **Target** Can the memory decision use one fixed capture setting?
- **Idea** Store the same span before disclosure and rotate it by a separately priced Hamiltonian. Score all incidents, with calibrated vacuum means and independent groups.
- **Outcome** CONDITIONAL. GMR7. At 7.90 the matched comparison has one-sided error below .000068 with four million signal incidents plus matched references under the stated .0001 law errors.
- **Why it stops** It requires isolated storage and calibrated post-capture rotations.
- **Reopens if** The blank rule, setting latency or Hamiltonian constraint changes.
- **Where** [RECOVERY](../02-foundations/RECOVERY.md).

### 039-281 — Cancel an unknown blank response

- **Target** Can an unrestricted fixed vacuum score be allowed?
- **Idea** Add two concealed source-off groups. Subtract the signed reciprocal-transmission difference by scoring their labels.
- **Outcome** CONDITIONAL. GMR8. The 7.90 cut retains error below .000074 with 500,000 extra source-off trials for an arbitrary fixed vacuum law per setting.
- **Why it stops** The source-off trials must represent the actual loss state.
- **Reopens if** Source-off mismatch is bounded differently or loss-arm data are permitted.
- **Where** [RECOVERY](../02-foundations/RECOVERY.md).

### 039-282 — Bound a single memory branch

- **Target** Can general POVMs exploit an oversized outcome set?
- **Idea** Apply a rank-one inequality to effects acting on the branch base vector. Use the simplex identity to bound both total and transverse squared lengths.
- **Outcome** PROVED. GMD1. The weighted squared norm of the two combined score vectors is at most C_k on every branch.
- **Why it stops** The bound uses the fixed real simplex and two conjugate choices.
- **Reopens if** Different score geometry is specified.
- **Where** [DIMENSION](../02-foundations/DIMENSION.md).

### 039-283 — Match the entire weighted score frontier

- **Target** Is 7.8 the exact four-dimensional ceiling in 039-279?
- **Idea** Refine each storage branch and bound all tangents together. Construct a complete instrument using subsets of simplex vertices.
- **Outcome** PROVED. GMD2. For n=d+1 and nonnegative weights the support is twice the square root of d C_k minus d times the sum of weights. At k=4 in GMR6 the maximum is 2√62−8.
- **Why it stops** The model grants unlimited classical flags and arbitrary instruments.
- **Reopens if** A flag or physical implementation restriction changes the attainable set.
- **Where** [DIMENSION](../02-foundations/DIMENSION.md).

### 039-284 — Count the necessary flags

- **Target** Which classical records can support saturation?
- **Idea** Use equality in the branchwise estimate to identify the active projective outcomes. Enforce balanced inclusion of vertices and pairs by completeness.
- **Outcome** PROVED. GMD3. The minimum flag counts at strictly positive weights for dimensions one through five are 5, 10, 10, 5 and 1.
- **Why it stops** The optimal value below the required flag count is unresolved.
- **Reopens if** The classical register is explicitly capped.
- **Where** [DIMENSION](../02-foundations/DIMENSION.md).

### 039-285 — Verify the support values

- **Target** What scalar capture efficiency beats all four-dimensional strategies?
- **Idea** Check the trace-preserving construction in rational redundant coordinates. Enclose square roots by integer comparisons.
- **Outcome** NUMERICAL. GMD4. The four-dimensional ceiling lies between 7.748015748 and 7.748015749 and the ideal critical transfer is the square root of 31/32.
- **Why it stops** The transfer comparison uses the fixed score and ideal blank rule.
- **Reopens if** The available transfer or error model changes.
- **Where** [DIMENSION](../02-foundations/DIMENSION.md).

### 039-286 — Retest the unknown blank protocol

- **Target** Can the stronger ceiling reduce the GMR8 trial budget?
- **Idea** Keep the 16 signed groups and two source-off controls. Optimize the cut after theoretical inspection and recompute the finite tail.
- **Outcome** CONDITIONAL. GMD5. At the 7.858 cut and the specified law errors, 1,620,000 trials plus matched references give one-sided error below .000066.
- **Why it stops** This is a sufficient comparison with independently calibrated responses.
- **Reopens if** A sharper risk estimate or a different blank law is established.
- **Where** [DIMENSION](../02-foundations/DIMENSION.md).

### 039-287 — Bound passive storage

- **Target** What can a common contraction retain?
- **Idea** Split the two rewards along the transmitted base. Bound the perpendicular terms by GMD1.
- **Outcome** PROVED. GMP1. The passive simplex score is bounded by the GMP1 scalar maximum.
- **Why it stops** No early record is available.
- **Reopens if** An additional output path is observed.
- **Where** [PASSIVE](../02-foundations/PASSIVE.md).

### 039-288 — Attain the ceiling

- **Target** Can vacuum reports improve perfect base capture?
- **Idea** Use an omitted label for loss. Align the extra tangent with the base output.
- **Outcome** PROVED. GMP2. The sharp four-mode score is 6.895547 rounded versus 5.416408 at perfect base capture.
- **Why it stops** The unitary has no timing constraint.
- **Reopens if** A causal control family is specified.
- **Where** [PASSIVE](../02-foundations/PASSIVE.md).

### 039-289 — Allow filled backgrounds

- **Target** Can independent quasifree filling raise the ceiling?
- **Idea** Factor the covariance through empty storage. Pull back the final channel.
- **Outcome** PROVED. GMP3. A fixed independent gauge-invariant quasifree background cannot raise the passive ceiling.
- **Why it stops** The factorization uses Wick determinants.
- **Reopens if** A correlated background model is provided.
- **Where** [PASSIVE](../02-foundations/PASSIVE.md).

### 039-290 — Reject only passive storage

- **Target** How many matched attempts suffice under GMR8?
- **Idea** Keep the source-off groups. Move the cut to 7.43.
- **Outcome** CONDITIONAL. GMP4. Under GMP4 errors 64,800 attempts plus references and calibration suffice for either one-sided risk below .00005.
- **Why it stops** Flagged instruments can cross the cut.
- **Reopens if** A different error budget or comparison class is fixed.
- **Where** [PASSIVE](../02-foundations/PASSIVE.md).

### 039-291 — Price delayed signs

- **Target** Which memory matches early disclosure?
- **Idea** Change 039-287 to binary questions. Optimize the vacuum assignments and retained support.
- **Outcome** PROVED. GMS1. The minimum empty mode count equals the minimum rank of the weighted selected positive parts.
- **Why it stops** No extra recorded path is allowed.
- **Reopens if** The memory instrument changes.
- **Where** [SIGN-STORAGE](../02-foundations/SIGN-STORAGE.md).

### 039-292 — Test finite canonical shifts

- **Target** Can two modes suffice for four independent inputs?
- **Idea** Displace the Gaussian along two axes. Square the signed Gram product.
- **Outcome** PROVED. GMS2. Two modes suffice and one loses strictly at the stated step.
- **Why it stops** Phase access is ideal.
- **Reopens if** A finite reference is imposed.
- **Where** [SIGN-STORAGE](../02-foundations/SIGN-STORAGE.md).

### 039-293 — Retain one temporal output

- **Target** How much survives on C?
- **Idea** Discard one rotated output. Optimize the occupied bit by spectral signs.
- **Outcome** PROVED. GMS3. The single-output contrast is A plus the Pauli length in GMS3.
- **Why it stops** This fixes the incident plane.
- **Reopens if** The capture plane can vary.
- **Where** [SIGN-STORAGE](../02-foundations/SIGN-STORAGE.md).

### 039-294 — Evaluate two physical contrasts

- **Target** How large are the two gaps?
- **Idea** Bracket the exponential and temporal eigenvalue. Compare DT4.
- **Outcome** NUMERICAL. GMS4. Spatial success rises from 69.962651 to 89.999930 percent and temporal from 60.764462 to 65.770570 percent.
- **Why it stops** The resource conventions differ.
- **Reopens if** Calibrated parameters change.
- **Where** [SIGN-STORAGE](../02-foundations/SIGN-STORAGE.md).

### 039-295 — Test retained mode count

- **Target** Can the C predictions be separated?
- **Idea** Set a fixed cut. Include the switching error.
- **Outcome** CONDITIONAL. GMS5. At .003 bias 12000 launches per arm suffice for one-sided error below .000026.
- **Why it stops** Switching requires calibration.
- **Reopens if** A measured error envelope is available.
- **Where** [SIGN-STORAGE](../02-foundations/SIGN-STORAGE.md).

### 039-296 — Control arbitrary early readout

- **Target** Can early POVMs close the C gap?
- **Idea** Change 024 by allowing late quantum readout. Cancel the linear terms in the DT5 dual.
- **Outcome** PROVED. GMS6. Every early classical report on fixed C scores below .622 at equal priors.
- **Why it stops** The upper bound may be loose.
- **Reopens if** A sharper dual or a changed plane is supplied.
- **Where** [SIGN-STORAGE](../02-foundations/SIGN-STORAGE.md).

### 039-297 — Control the timing alone

- **Target** How can timing be isolated?
- **Idea** Keep both modes. Test the unrestricted early ceiling against late readout.
- **Outcome** CONDITIONAL. GMS7. At .003 bias 35000 launches per arm suffice for one-sided error below .000018.
- **Why it stops** Assumes trusted timing.
- **Reopens if** A leakage model is supplied.
- **Where** [SIGN-STORAGE](../02-foundations/SIGN-STORAGE.md).

### 039-298 — Solve the unrestricted early dual

- **Target** How high can early success reach on fixed C?
- **Idea** Reopen 039-296 by saturating three dual constraints. Reject the first triangle by its negative fourth slack and construct the other POVM.
- **Outcome** PROVED. GMV1. With DT4 inputs the early optimum lies between .62021215999 and .62021216001.
- **Why it stops** Fixed C and equal weights.
- **Reopens if** The calibrated plane or priors change.
- **Where** [VISIBILITY](../02-foundations/VISIBILITY.md).

### 039-299 — Optimize the coherence axis

- **Target** What visibility beats every early report?
- **Idea** Price the waiting interval by pure dephasing. Replace an oscillatory iteration by a matching eigenvalue bound.
- **Outcome** PROVED. GMV2. With DT4 inputs the optimal crossover lies between .16485533 and .16485535.
- **Why it stops** No relaxation or auxiliary storage.
- **Reopens if** A measured noise channel replaces phase damping.
- **Where** [VISIBILITY](../02-foundations/VISIBILITY.md).

### 039-300 — Separate capture and waiting

- **Target** Can the advantage be tested at visibility .8?
- **Idea** Fix a rotation and independent timing controls. Bound both error tails.
- **Outcome** CONDITIONAL. GMV3. Under exponential phase damping the critical wait is between 1.80268 and 1.80270 coherence times and the stated .8 protocol uses 70000 launches per arm.
- **Why it stops** Switching and bias are assumptions.
- **Reopens if** A calibrated timing envelope is supplied.
- **Where** [VISIBILITY](../02-foundations/VISIBILITY.md).

### 039-301 — Remove the spatial compression cap

- **Target** Does the GMS2 step force a timing advantage?
- **Idea** Change 039-292 by allowing arbitrary early POVMs. Embed the even and odd states into four decision cells.
- **Outcome** PROVED. GMV4. At the GMS2 step an early compatible report attains both separate optima.
- **Why it stops** This grants access before compression.
- **Reopens if** Cross overlaps vary with the step.
- **Where** [VISIBILITY](../02-foundations/VISIBILITY.md).

### 039-302 — Characterize pure sign compatibility

- **Target** When can both pure binary optima be achieved early?
- **Idea** Generalize 039-301 to arbitrary pure pairs. Factor the absolute cross overlaps over the decision cells.
- **Outcome** PROVED. GMV5. Early equality holds exactly when the operator norm of the entrywise absolute Helstrom cross matrix is at most one.
- **Why it stops** Applies to two informative pure pairs.
- **Reopens if** Mixed states or extra settings are introduced.
- **Where** [VISIBILITY](../02-foundations/VISIBILITY.md).

### 039-303 — Vary the Gaussian step

- **Target** Which displacements require quantum waiting?
- **Idea** Reopen 039-301 with variable step. Reduce the overlap norm to circular and hyperbolic ratios.
- **Outcome** PROVED. GMV6. At positive Gaussian steps a strict early deficit occurs exactly below a threshold between 1.22789194 and 1.22789196.
- **Why it stops** Ideal external phase and unconfined transverse motion.
- **Reopens if** The reference or confinement changes.
- **Where** [VISIBILITY](../02-foundations/VISIBILITY.md).

### 039-304 — Test the four sign spaces

- **Target** Does GMV5 extend to mixed pairs?
- **Idea** Reopen 039-302 with subspaces. Split the Gram into four positive cells and reduce a dual obstruction to one unitary.
- **Outcome** PROVED. GMW1. Early equality holds exactly when every single-phase cross block matrix is contractive.
- **Why it stops** The block graph has one cycle.
- **Reopens if** More settings or signs introduce extra cycles.
- **Where** [MIXED-SIGNS](../02-foundations/MIXED-SIGNS.md).

### 039-305 — Bound near equality

- **Target** Can finite spectral subspaces witness an early loss?
- **Idea** Restrict the sign spaces above a positive cutoff. Control the errors of projecting dilated vectors onto correct cells.
- **Outcome** PROVED. GMW2. For fair questions the deficit is at least transmission times cutoff times squared positive norm excess divided by eight.
- **Why it stops** The bound can be loose.
- **Reopens if** A sharper estimate retains the full spectra.
- **Where** [MIXED-SIGNS](../02-foundations/MIXED-SIGNS.md).

### 039-306 — Discard internal directions

- **Target** Can the four individual block norms decide equality?
- **Idea** Prepare uniform mixtures at fixed bit values. Compare reading the basis to using only largest overlaps.
- **Outcome** NO-GO. GMW3. A commuting two-bit example has scalar norm two and exact early equality.
- **Why it stops** This rules out necessity of the scalar test.
- **Reopens if** never
- **Where** [MIXED-SIGNS](../02-foundations/MIXED-SIGNS.md).

### 039-307 — Apply the phase test to C

- **Target** Does the mixed criterion recover the temporal gap?
- **Idea** Split number sectors. Evaluate the two Pauli rays on the single-particle sector.
- **Outcome** PROVED. GMW4. Under DT4 inputs the phase norm exceeds one and predicts a strict early loss.
- **Why it stops** The norm alone loses the gain scale.
- **Reopens if** A law using spectral weights is proposed.
- **Where** [MIXED-SIGNS](../02-foundations/MIXED-SIGNS.md).

### 039-308 — Hide the spatial axis switch

- **Target** Is early equality stable under weak mixing?
- **Idea** Change the Gaussian source in 039-303 by an unobserved axis exchange. Compute the polar rotations.
- **Outcome** PROVED. GMW5. At h equal to the square root of pi every switch probability strictly between zero and one half forces an early loss and four passive modes for exact late optimality.
- **Why it stops** The intended axis is disclosed.
- **Reopens if** Actual switch information becomes available.
- **Where** [MIXED-SIGNS](../02-foundations/MIXED-SIGNS.md).

### 039-309 — Price the switch

- **Target** How large is the mixed sign loss?
- **Idea** Average the dual over exchange and parity. Optimize the remaining ratio and scale.
- **Outcome** PROVED. GMW6. GMW6 gives both exact success curves with a constant early branch for squared contrast at most t over s.
- **Why it stops** Full access to the four input modes is assumed.
- **Reopens if** Memory is limited or noisy.
- **Where** [MIXED-SIGNS](../02-foundations/MIXED-SIGNS.md).

### 039-310 — Test spatial mixing

- **Target** Can a device distinguish the two mixed optima?
- **Idea** At switch probability one eighth compare the summed sign with late diagonalization. Correct the clean control after rational verification.
- **Outcome** CONDITIONAL. GMW7. At .8 transmission and .0005 bias the specified 1100000 trials per arm give one-sided error below .00001.
- **Why it stops** Preparation and storage tolerances are unverified.
- **Reopens if** An independent calibration or a different noise model is available.
- **Where** [MIXED-SIGNS](../02-foundations/MIXED-SIGNS.md).

### 039-311 — Bound the endpoint ranks

- **Target** Can two passive modes beat all early decisions?
- **Idea** Reopen 039-309 under a storage cap. Compare ranks one and two of the two compressed decisions.
- **Outcome** PROVED. GMY1. At switch probability 1/8 one mode reaches 73.93206 percent rounded and two exactly match the best early report.
- **Why it stops** The rank comparison uses the stated mixture.
- **Reopens if** The switch probability changes.
- **Where** [THREE-MODES](../02-foundations/THREE-MODES.md).

### 039-312 — Resolve the three-mode comparison

- **Target** Is there an intermediate advantage before full recovery?
- **Idea** Store a common line and two residual rays. Upper-bound the shared-line loss by shifted spectral penalties for both sign assignments.
- **Outcome** PROVED. GMY2. Optimal three-mode success lies strictly between .89358225 and .894373, above the early ceiling and below full recovery.
- **Why it stops** The two certificates do not meet.
- **Reopens if** A tighter global enclosure is evaluated.
- **Where** [THREE-MODES](../02-foundations/THREE-MODES.md).

### 039-313 — Reduce the common line optimization

- **Target** Can the intermediate optimum be approximated with certified error?
- **Idea** Grid two residual eigenvalue thresholds. Lift the line to a trace-one matrix and prove rank-one attainment.
- **Outcome** PROVED. GMY3. Exact grid optima miss at most twice the eigenvalue spacing in the normalized score.
- **Why it stops** The grid bound assumes exact inner programs.
- **Reopens if** Verified inner dual and primal certificates are available.
- **Where** [THREE-MODES](../02-foundations/THREE-MODES.md).

### 039-314 — Test the three-mode advantage

- **Target** How much additional uniform loss can be tolerated?
- **Idea** Scale the delayed contrast by survival. Price an independent test with total bias fixed separately.
- **Outcome** CONDITIONAL. GMY4. Survival .9899 suffices and .9878 fails in the uniform model. At total bias .0005 the specified 3000000 launches per arm suffice.
- **Why it stops** The calibration and no-side-path requirements are assumptions.
- **Reopens if** Storage and readout tolerances are measured.
- **Where** [THREE-MODES](../02-foundations/THREE-MODES.md).

### 039-315 — Test the strict threshold

- **Target** Which passive ranks can beat an unrestricted early POVM?
- **Idea** Change 039-311 to general binary contrasts. Separate common and free decision rays and rule out nested pairs.
- **Outcome** PROVED. GMZ1. Two modes suffice exactly when the two weighted operator norms sum to more than the early score in GMZ1 units.
- **Why it stops** The early score still requires the measurement problem.
- **Reopens if** The available storage operations change.
- **Where** [MODE-LAW](../02-foundations/MODE-LAW.md).

### 039-316 — Price a mixed auxiliary state

- **Target** Can mixing across input channels improve passive storage?
- **Idea** Use one fixed decomposition of both decision projections. Combine bounds over all leading spectral subspaces of the auxiliary state.
- **Outcome** PROVED. GMZ2. With common auxiliary factor and qubit contrasts the k largest entries among Cw and (T minus C)w give the exact score.
- **Why it stops** A common factor is required by this proof.
- **Reopens if** The signal contrasts vary between channels.
- **Where** [MODE-LAW](../02-foundations/MODE-LAW.md).

### 039-317 — Vary multiplicity

- **Target** Does fixed sign geometry fix memory demand?
- **Idea** Replicate the same qubit in equally probable orthogonal channels. Compare strict gain and full recovery to free label removal.
- **Outcome** PROVED. GMZ3. For incompatible qubit directions and n uniform labels the first advantage requires n plus one passive modes and full recovery requires twice n.
- **Why it stops** An unrestricted reset of the label changes the resource.
- **Reopens if** A priced label-erasing channel is allowed.
- **Where** [MODE-LAW](../02-foundations/MODE-LAW.md).

### 039-318 — Change path populations

- **Target** Can a fixed orbital marginal cross a two-mode threshold?
- **Idea** Use two transverse Hermite modes or the ideal full-line DT1 rails. Vary only the independent path distribution.
- **Outcome** PROVED. GMZ4. For fair orthogonal Pauli questions two passive modes beat early disclosure-free reporting exactly above dominant probability one over square root of two.
- **Why it stops** Finite-window filled capture is outside this factorization.
- **Reopens if** A calibrated background channel is supplied.
- **Where** [MODE-LAW](../02-foundations/MODE-LAW.md).

### 039-319 — Test passive memory with path bias

- **Target** Can the two-mode change be experimentally resolved?
- **Idea** Fix a balanced and skewed preparation with identical orbital marginal. Compare both to the early benchmark under independent calibration.
- **Outcome** CONDITIONAL. GMZ5. With GMZ5 assumptions 26000 launches per arm bound the combined three-arm error by .000027.
- **Why it stops** Requires controlled preparation and isolation.
- **Reopens if** Measured errors or dependence change the count.
- **Where** [MODE-LAW](../02-foundations/MODE-LAW.md).

### 039-320 — Drop one mode across paths

- **Target** Can mixing arbitrary qubit paths recover the last missing dimension?
- **Idea** Change 039-316 to path-dependent traceless contrasts. Price the paired decision planes by their overlap with each path.
- **Outcome** PROVED. GNA1. With one mode missing the optimal score loses exactly the smallest individual path gain.
- **Why it stops** The upper bound uses only the paired-plane count.
- **Reopens if** Additional dimensions are missing or contrasts have scalar parts.
- **Where** [PATH-CONTRASTS](../02-foundations/PATH-CONTRASTS.md).

### 039-321 — Determine the first advantage for two paths

- **Target** Can mixing paths reduce the minimum mode count?
- **Idea** Combine the two-ray criterion with the penultimate score. Check active commuting lines for aligned replies.
- **Outcome** PROVED. GNA2. For two qubit paths mixing cannot reduce the strict threshold. Two modes suffice exactly when one full path exceeds the early score.
- **Why it stops** An intermediate score with conflicting vacuum replies may require more information.
- **Reopens if** A general unequal-sign allocation formula is available.
- **Where** [PATH-CONTRASTS](../02-foundations/PATH-CONTRASTS.md).

### 039-322 — Check the cost of vacuum ambiguity

- **Target** Can independent one-path gains always be sorted?
- **Idea** Reverse one answer convention on a commuting path. Charge the same vacuum to both paths.
- **Outcome** NO-GO. GNA3. Two modes give score 3/4 versus the naive one in the four-state example.
- **Why it stops** This refutes an allocation with independent blank decisions.
- **Reopens if** never
- **Where** [PATH-CONTRASTS](../02-foundations/PATH-CONTRASTS.md).

### 039-323 — Match both marginals and endpoint scores

- **Target** Do these four inputs determine the first strict dimension?
- **Idea** Hold the sum of two distances constant while varying the path contrasts. Compare the exact two-mode curve and the unrestricted scores.
- **Outcome** PROVED. GNA4. The matched separable family changes from three modes to two above x equal to square root of 13 divided by five minus one half.
- **Why it stops** The physical inputs differ in their joint correlations.
- **Reopens if** The full joint spectrum is also fixed.
- **Where** [PATH-CONTRASTS](../02-foundations/PATH-CONTRASTS.md).

### 039-324 — Compare path correlations electronically

- **Target** Can a fixed marginal test resolve the change?
- **Idea** Use noisy sign mixtures on two paths. Check early and two-mode readouts at both settings.
- **Outcome** CONDITIONAL. GNA5. Under GNA5 assumptions 1200000 launches per arm give a four-arm error bound of .000024.
- **Why it stops** Requires trusted path-resolved preparation and storage.
- **Reopens if** Calibration or switch leakage measurements become available.
- **Where** [PATH-CONTRASTS](../02-foundations/PATH-CONTRASTS.md).

### 039-325 — Price a separate register with one blank

- **Target** What is the best allocation when the paths stay separate?
- **Idea** Reopen 039-316 for heterogeneous contrasts. Enumerate the zero-, one- and two-mode scores with the same blank on all paths.
- **Outcome** PROVED. GNB1. Three separate modes achieve raw reward 1 plus 3b on the stated three paths.
- **Why it stops** The retained support is a direct sum.
- **Reopens if** A mixed support is admitted.
- **Where** [PATH-MIXING](../02-foundations/PATH-MIXING.md).

### 039-326 — Mix the second path into the first

- **Target** Can a passive mixed ray outperform separate storage?
- **Idea** Reopen 039-325 with one mixed ray. Split the rank cases and majorize all nested line rewards.
- **Outcome** PROVED. GNB2. The exact three-mode optimum exceeds the separate reward by 11/950 in raw units.
- **Why it stops** The witness commutes and cannot beat every early measurement.
- **Reopens if** A noncommuting decision is also needed.
- **Where** [PATH-MIXING](../02-foundations/PATH-MIXING.md).

### 039-327 — Change the first strict dimension

- **Target** Can path mixing reduce the minimum mode count for strict advantage?
- **Idea** Extend 039-326 with a fourth incompatible qubit. Compare the spectral rank ceiling and all separate assignments with the five-mode witness.
- **Outcome** PROVED. GNB3. Five modes suffice and are necessary with mixing. Six are necessary and sufficient without mixing in the stated family.
- **Why it stops** This does not determine the maximum five-mode score.
- **Reopens if** A sharper ceiling or a more robust witness is derived.
- **Where** [PATH-MIXING](../02-foundations/PATH-MIXING.md).

### 039-328 — Test the mode saving

- **Target** How precise must the four-path electronic comparison be?
- **Idea** Use the exact corrected weight normalization. Price three independent arms around the midpoint cut.
- **Outcome** CONDITIONAL. GNB4. Under .00007 absolute bias and the stated controls 70000000 launches per arm give joint error below .000012.
- **Why it stops** The small gain requires unverified calibration accuracy.
- **Reopens if** A measured error model or larger gain is available.
- **Where** [PATH-MIXING](../02-foundations/PATH-MIXING.md).

### 039-329 — Bound the original fifth mode

- **Target** Does the original rank split determine the five-mode optimum?
- **Idea** Reopen 039-327 by bounding the remaining noncommuting plane. Compare an exploratory iteration with the certified witness.
- **Outcome** PROVED. GNC1. The original optimum is at most E plus the larger of the two individual path gains in GNC1.
- **Why it stops** The upper and lower certificates do not meet.
- **Reopens if** A sharper joint constraint is found.
- **Where** [MARGIN](../02-foundations/MARGIN.md).

### 039-330 — Match the two comparators

- **Target** Can a sign-dependent path distribution preserve the same comparator ceiling?
- **Idea** Offset two H blocks with opposite traces. Use the qubit dual and all four blank decisions to bound early and separate arms.
- **Outcome** PROVED. GNC2. The GNC2 family has common raw ceiling 1 plus m plus 3b plus 2u for early and five separate modes.
- **Why it stops** The input ensemble changes and can leak sign through the path.
- **Reopens if** The path law or permitted preparation changes.
- **Where** [MARGIN](../02-foundations/MARGIN.md).

### 039-331 — Optimize the guaranteed margin

- **Target** How large is the witness gap within the chosen family?
- **Idea** Complete the square in the stored ray. Optimize both source offsets and contrast parameters and check an independent-path control.
- **Outcome** PROVED. GNC3. The family optimum is about .19751 percentage points at .8 transmission. At the same b and u the zero-offset control gives .08175 points.
- **Why it stops** Only the prescribed witness family is optimized.
- **Reopens if** A different receiver or source family is certified.
- **Where** [MARGIN](../02-foundations/MARGIN.md).

### 039-332 — Price survival and mixing errors

- **Target** Can the revised comparison tolerate storage loss?
- **Idea** Reopen 039-328 for the optimized source. Bound the rotation amplitude penalty and uniform survival before adding residual bias.
- **Outcome** CONDITIONAL. GNC4. Under GNC4 assumptions 15000000 launches per arm give joint error below .000012.
- **Why it stops** Calibration accuracy and survival require independent verification.
- **Reopens if** A measured transfer or independent error budget is available.
- **Where** [MARGIN](../02-foundations/MARGIN.md).

### 039-333 — Separate the three lines and one plane

- **Target** Can a shifted trace majorant control the noncommuting plane?
- **Idea** Reopen 039-329 with separate charges on the two decision ranks. Sum three line inequalities and the shifted positive-part inequality on the remaining plane.
- **Outcome** PROVED. GND1. GND1 bounds a rank-four and rank-three pair spanning five dimensions by the trace charge in (2).
- **Why it stops** The decomposition uses the specified rank pair.
- **Reopens if** New ranks or more than one noncommuting plane are required.
- **Where** [FIVE-OPTIMUM](../02-foundations/FIVE-OPTIMUM.md).

### 039-334 — Close the original optimum

- **Target** Can any five-mode passive register improve the original mixed witness?
- **Idea** Test the two relative signs with different matrix majorants. Check each residual on all four paths.
- **Outcome** PROVED. GND2. The original optimum is exactly 4/5 plus 11/14820 in success at transmission .8.
- **Why it stops** The sign-dependent GNC source is outside this certificate.
- **Reopens if** The source or the allowed memory instrument changes.
- **Where** [FIVE-OPTIMUM](../02-foundations/FIVE-OPTIMUM.md).

### 039-335 — Locate the exact switch

- **Target** Where does mixing save one mode?
- **Idea** Vary C on [1.6,1.8]. Use shifted spectral sums to exclude four modes and compare both exact envelopes.
- **Outcome** PROVED. GND3. Five instead of six modes are necessary and sufficient precisely on the half-open interval from 3 minus v to 3 minus v plus 11/950.
- **Why it stops** The contrast family fixes the other three paths.
- **Reopens if** Other path contrasts or a retention channel vary.
- **Where** [FIVE-OPTIMUM](../02-foundations/FIVE-OPTIMUM.md).

### 039-336 — Recover the necessary rays

- **Target** What must an optimum preserve?
- **Idea** Trace the slack on the paired plane. Resolve the line kernels and use orthogonality on the retained input span.
- **Outcome** PROVED. GND4. Below the crossing the optimal reduced realization keeps the whole fourth path and the GNB2 rays up to the indicated symmetries.
- **Why it stops** This does not identify unique hardware.
- **Reopens if** A quantitative tolerance for the remaining rays is required.
- **Where** [FIVE-OPTIMUM](../02-foundations/FIVE-OPTIMUM.md).

### 039-337 — Keep both plane decisions

- **Target** Can the shared angle tighten the scalar certificate?
- **Idea** Reopen 039-333 with separate shifts and a tensor inequality. Reduce the rank-one angle to a quadratic determinant.
- **Outcome** PROVED. GNE1. The GNE1 trace charge bounds every complex realization of the stated ranks when the block tests hold.
- **Why it stops** The determinant test assumes a single positive shifted eigenvalue.
- **Reopens if** More than one residual plane or positive direction is required.
- **Where** [OFFSET-OPTIMUM](../02-foundations/OFFSET-OPTIMUM.md).

### 039-338 — Certify the changed preparation

- **Target** Is the GNC3 receiver globally optimal at its specified input?
- **Idea** Reopen 039-334 for the offset source. Certify four signed branches with the shared-plane inequality.
- **Outcome** PROVED. GNE2. The maximum passive five-mode success at this fixed source lies between .7802359266 and .7802359267 and has the exact GNE2 expression.
- **Why it stops** Other sources require separate certificates.
- **Reopens if** A bound uniform over preparations is obtained.
- **Where** [OFFSET-OPTIMUM](../02-foundations/OFFSET-OPTIMUM.md).

### 039-339 — Price alignment

- **Target** What coefficient range retains a strict advantage?
- **Idea** Resolve the equality kernels. Reoptimize the readout after changing the mixing amplitude and adding independent survival.
- **Outcome** PROVED. GNE3. GNE3 gives an exact quadratic alignment criterion and a global survival threshold between .99295216 and .99295217.
- **Why it stops** Nonuniform noise can change the optimal register.
- **Reopens if** A calibrated nonuniform transfer is supplied.
- **Where** [OFFSET-OPTIMUM](../02-foundations/OFFSET-OPTIMUM.md).

### 039-340 — Damp the fourth path

- **Target** How does visibility trade against survival?
- **Idea** Keep the fourth path isolated during the wait. Optimize its protected axis and test the exact score against the two controls.
- **Outcome** CONDITIONAL. GNE4. With exponential visibility and .999 survival the critical wait lies between .05676 and .05678 coherence times at optimal alignment.
- **Why it stops** This assumes phase damping on path four alone.
- **Reopens if** An encoder across paths or measured noise changes the admissible model.
- **Where** [OFFSET-OPTIMUM](../02-foundations/OFFSET-OPTIMUM.md).

### 039-341 — Price ideal recovery after noise

- **Target** Which effects must survive a five-mode wait?
- **Idea** Reopen 039-340 with an encoder across slots. Use equality in both binary optimizations and positivity of the contraction loss.
- **Outcome** PROVED. GNF1. Exact retention forces isometric capture and two specific sharp logical projections.
- **Why it stops** The conclusion uses the invertible compressed differences of the fixed GNE source.
- **Reopens if** Other inputs have null spaces or only approximate recovery is demanded.
- **Where** [PROTECTED-PAIR](../02-foundations/PROTECTED-PAIR.md).

### 039-342 — Count output dimensions

- **Target** Which five-output channels recover both decisions?
- **Idea** Use the sharp-effect commutant criterion. Count dimensions of the qubit images and two distinguishable reply classes.
- **Outcome** PROVED. GNF2. The Kraus products must lie in the GNF2 block algebra in some common basis, and the logical qubit must propagate isometrically.
- **Why it stops** The dimension argument uses exactly five surviving output modes.
- **Reopens if** A larger output or an accessible environment is allowed.
- **Where** [PROTECTED-PAIR](../02-foundations/PROTECTED-PAIR.md).

### 039-343 — Route the required pair

- **Target** When does phase noise permit ideal success?
- **Idea** Characterize the diagonal Kraus products. Place the qubit on a protected pair and store the classical replies as populations.
- **Outcome** PROVED. GNF3. With population preservation full conditional performance is possible exactly when some pair has unit visibility.
- **Why it stops** At intermediate visibility the quantitative bounds may differ.
- **Reopens if** A tight noisy optimization or a different noise channel is supplied.
- **Where** [PROTECTED-PAIR](../02-foundations/PROTECTED-PAIR.md).

### 039-344 — Test identifiability of the hold

- **Target** Does the earlier fourth-path visibility determine the benefit of rerouting?
- **Idea** Construct two physical completions of the same old reports. Compare the protected construction and the dephasing upper bound.
- **Outcome** PROVED. GNF4. At .999 survival and .1 old visibility the two completions give opposite decisions about possible advantage.
- **Why it stops** The models differ on unmeasured coherences.
- **Reopens if** Additional channel calibrations are available.
- **Where** [PROTECTED-PAIR](../02-foundations/PROTECTED-PAIR.md).

### 039-345 — Compare routing on one device

- **Target** How can a protected route be tested?
- **Idea** Calibrate ten pairs and account for loss during switching. Compare the old placement, the rerouted witness and the early bound.
- **Outcome** CONDITIONAL. GNF5. Under GNF5 calibration 16000000 trials per arm give joint conditional error below .000012.
- **Why it stops** No measured five-mode transfer is available.
- **Reopens if** Measured errors and phase transfer become available.
- **Where** [PROTECTED-PAIR](../02-foundations/PROTECTED-PAIR.md).

### 039-346 — Filtering

- **Target** Can a dedicated pair improve via partial capture?
- **Idea** Append a perfect path to bound the other three. Use singular values to bound the filtered qubit.
- **Outcome** PROVED. GNG1. The exact dedicated benchmark is 16+z+2M even with filtering.
- **Why it stops** No intergroup mixing.
- **Reopens if** A shared physical slot is allowed.
- **Where** [DISTRIBUTED](../02-foundations/DISTRIBUTED.md).

### 039-347 — Sharing

- **Target** Does a distributed encoding beat every dedicated pair?
- **Idea** Mix x with a tilted qubit ray. Bound the gain analytically.
- **Outcome** PROVED. GNG2. The three-slot rotation beats 039-346 throughout uniform partial dephasing at positive survival.
- **Why it stops** Only a lower bound on the unrestricted score.
- **Reopens if** An upper certificate or better encoder is available.
- **Where** [DISTRIBUTED](../02-foundations/DISTRIBUTED.md).

### 039-348 — Early crossing

- **Target** Can sharing change the early decision comparison?
- **Idea** Test two points near the crossover. Enclose both scores by rational intervals.
- **Outcome** PROVED. GNG3. The scores straddle the early benchmark at both specified settings.
- **Why it stops** Visibility is a channel parameter.
- **Reopens if** A delay law is calibrated.
- **Where** [DISTRIBUTED](../02-foundations/DISTRIBUTED.md).

### 039-349 — Resolution

- **Target** How much sampling suffices in the second case?
- **Idea** Budget absolute biases separately. Apply one-sided Hoeffding bounds.
- **Outcome** CONDITIONAL. GNG4. Under independent trials and two parts per million bias, 1.1 trillion trials per arm suffice for the stated test.
- **Why it stops** No calibration data.
- **Reopens if** Measured errors or a different statistical test become available.
- **Where** [DISTRIBUTED](../02-foundations/DISTRIBUTED.md).

### 039-350 — Classical branch

- **Target** What does dephasing cost at fixed replies?
- **Idea** Price the four possible reports jointly. Charge only five eigenvalues.
- **Outcome** PROVED. GNH1. The two positive-product reply cases cost at most 31 and 31.5 after dephasing.
- **Why it stops** Majorants need not be tight.
- **Reopens if** A sharper slot price becomes available.
- **Where** [Visibility converse](../02-foundations/VISIBILITY-CONVERSE.md).

### 039-351 — Alternate signs

- **Target** Can the alternate ideal rows be tightened?
- **Idea** Alter the plane charge. Test the polynomial over all angles.
- **Outcome** PROVED. GNH2. The minus/plus ideal row costs at most 32.122 and negative products at most 32.
- **Why it stops** No saturation for the first bound established.
- **Reopens if** A sharper plane certificate is available.
- **Where** [Visibility converse](../02-foundations/VISIBILITY-CONVERSE.md).

### 039-352 — Necessary visibility

- **Target** Can arbitrary encoders beat the early score at low visibility?
- **Idea** Use the same blank replies across branches. Combine 039-350 and 039-351 with GNG.
- **Outcome** PROVED. GNH3. For uniform damping and .999 survival the critical visibility lies between .8410117 and .9445.
- **Why it stops** The branch decoders were relaxed independently.
- **Reopens if** A common decoder constraint or stronger witness narrows the gap.
- **Where** [Visibility converse](../02-foundations/VISIBILITY-CONVERSE.md).

### 039-353 — Hold bracket

- **Target** What delays can be ruled out?
- **Idea** Calibrate exponential decay. Apply 039-352 with conservative rounding.
- **Outcome** CONDITIONAL. GNH4. Under exponential visibility and fixed .999 survival, .05709 T2 suffices and .17315 T2 fails.
- **Why it stops** No decay measurement.
- **Reopens if** Calibration or a tighter visibility interval is available.
- **Where** [Visibility converse](../02-foundations/VISIBILITY-CONVERSE.md).

### 039-354 — Slot prices

- **Target** Can the classical branch be priced more tightly?
- **Idea** Charge five rows plus a positive input excess. Retain a credit for zero replies.
- **Outcome** PROVED. GNI1. For positive product signs the two classical ceilings are at most 30.533676 and 30.9.
- **Why it stops** Ignores decoder sharing.
- **Reopens if** A coupled bound is available.
- **Where** [Common decoder](../02-foundations/COMMON-DECODER.md).

### 039-355 — Two deficits

- **Target** How does a single decoder constrain both branches?
- **Idea** Couple diagonal replies to realize simultaneous zeroes. Rotate one ray to commute and charge the loss by a square root.
- **Outcome** PROVED. GNI2. For positive signs above 32 the two deficits obey (1) of the common decoder memo.
- **Why it stops** Uses the full spectral width.
- **Reopens if** The compressed plane spectrum or diagonal overlap is controlled more tightly.
- **Where** [Common decoder](../02-foundations/COMMON-DECODER.md).

### 039-356 — Global threshold

- **Target** What visibility does the shared decoder require?
- **Idea** Combine 039-354 and 039-355 by completing a square. Compare all signs.
- **Outcome** PROVED. GNI3. The critical visibility at .999 survival lies in [ .8928995, .9445 ).
- **Why it stops** Tightness of the two deficits together is unknown.
- **Reopens if** A stronger linked price or encoder narrows the interval.
- **Where** [Common decoder](../02-foundations/COMMON-DECODER.md).

### 039-357 — Excluded wait

- **Target** Can the 173.15 ps exclusion be improved?
- **Idea** Use the GNH4 exponential model. Enclose the exponential at the new endpoint.
- **Outcome** CONDITIONAL. GNI4. With 1 ns coherence time and .999 survival, holds of 113.29 ps or longer cannot beat early readout.
- **Why it stops** Assumes calibrated uniform dephasing.
- **Reopens if** Calibration or a sharper bound is available.
- **Where** [Common decoder](../02-foundations/COMMON-DECODER.md).

### 039-358 — Joint plane widths

- **Target** Can the one-ray rotation bound saturate above 32?
- **Idea** Center the first compressed contrast after extending the contraction. Rotate both decisions to an orthogonal pair.
- **Outcome** PROVED. GNJ1. The widths sum to at most 24 and the two-ray price strictly improves the interior rotation bound.
- **Why it stops** No allocation cost for the other three slots.
- **Reopens if** The other slots constrain the same widths.
- **Where** [Two rays](../02-foundations/TWO-RAYS.md).

### 039-359 — Fractional vertex

- **Target** Can diagonal replies simultaneously saturate the old deficit?
- **Idea** Charge a fractional vertex in addition to the corners. Separate one exceptional slot from the rest.
- **Outcome** PROVED. GNJ2. The diagonal loss has a stronger two-weight eigenvalue bound and simultaneous GNI2 saturation is excluded.
- **Why it stops** The slope 3 fails on two paths.
- **Reopens if** A sharper fractional price or an orientation constraint is available.
- **Where** [Two rays](../02-foundations/TWO-RAYS.md).

### 039-360 — Angle elimination

- **Target** How far does the joint constraint move the threshold?
- **Idea** Eliminate the angle and use a concave chord. Compare all signed rows.
- **Outcome** PROVED. GNJ3. At .999 extra survival the critical visibility is at least .9029634 and below .9445.
- **Why it stops** The support and width budgets are relaxed separately.
- **Reopens if** A joint certificate or stronger encoder is available.
- **Where** [Two rays](../02-foundations/TWO-RAYS.md).

### 039-361 — Revised exclusion

- **Target** Is a hold of 105 ps still undecided under the 1 ns example?
- **Idea** Apply the new threshold to the same exponential model. Check conservative rounding.
- **Outcome** CONDITIONAL. GNJ4. At .999 survival and 1 ns coherence time the exponential model excludes 102.08 ps and longer.
- **Why it stops** Calibration remains hypothetical.
- **Reopens if** A calibrated decay or sharper threshold is available.
- **Where** [Two rays](../02-foundations/TWO-RAYS.md).

### 039-362 — Width and lines

- **Target** What plane width is compatible with the score of the three remaining modes?
- **Idea** Price the width alongside the ideal score. Charge the same input matrix to all five rows.
- **Outcome** PROVED. GNK1. In the positive row above 32 the plane width is at most 20 plus 25 times the ideal deficit.
- **Why it stops** Weight .05 fails for these prices.
- **Reopens if** A different joint price sharpens the width tradeoff.
- **Where** [Plane price](../02-foundations/PLANE-PRICE.md).

### 039-363 — Angle certificates

- **Target** Can the physical angle remain in the ideal score bound?
- **Idea** Subtract two affine prices. Verify each quartic by Bernstein subdivision.
- **Outcome** PROVED. GNK2. Two angle deductions bound the ideal score for every contraction in the active positive row.
- **Why it stops** No assertion of saturation.
- **Reopens if** A tighter angular certificate is found.
- **Where** [Plane price](../02-foundations/PLANE-PRICE.md).

### 039-364 — Visibility exclusion

- **Target** Does the angular price narrow the interval?
- **Idea** Keep the nonlinear diagonal loss. Complete the square and check the other signs.
- **Outcome** PROVED. GNK3. The .999 critical visibility is at least .9077231 and below .9445.
- **Why it stops** The two branch bounds may still be incompatible.
- **Reopens if** A joint branch certificate or improved witness is available.
- **Where** [Plane price](../02-foundations/PLANE-PRICE.md).

### 039-365 — Conditional geometry

- **Target** What must any successful projective reader at .908 visibility and .999 survival satisfy?
- **Idea** Intersect the two angular bounds. Bound the commutator and plane widths.
- **Outcome** PROVED. GNK4. Success requires squared plane overlap between .319 and .35 and summed widths between 15.8 and 20.102.
- **Why it stops** Feasibility remains open.
- **Reopens if** A compatible encoder or further necessary condition is found.
- **Where** [Plane price](../02-foundations/PLANE-PRICE.md).

### 039-366 — 100 ps hold

- **Target** Can the exponential example beat early readout at a 100 ps hold?
- **Idea** Apply the revised visibility bound. Check the exponential rounding.
- **Outcome** CONDITIONAL. GNK5. With .999 survival and 1 ns coherence time the uniform exponential model excludes holds of 96.82 ps and above.
- **Why it stops** The hold begins after capture.
- **Reopens if** A calibrated model or improved threshold is available.
- **Where** [Plane price](../02-foundations/PLANE-PRICE.md).

### 039-367 — Companion slots

- **Target** How much does the exceptional diagonal response cost on the four other slots?
- **Idea** Sum their deficits using concavity. Bound the exceptional overlap on a certified rectangle partition.
- **Outcome** PROVED. GNL1. The five-row dephased score obeys (1) for positive signs above 32.
- **Why it stops** The minimizing input directions may not coexist.
- **Reopens if** A joint row constraint is available.
- **Where** [Companion slots](../02-foundations/SLOT-BALANCE.md).

### 039-368 — Excluding .908

- **Target** Can any passive five-mode scheme win at .908 visibility and .999 survival?
- **Idea** Combine the companion price with two angular deductions. Check all alternate signs.
- **Outcome** PROVED. GNL2. At .999 survival all visibilities up to .92525 fail, including .908.
- **Why it stops** Sufficiency starts at .9445 in the current record.
- **Reopens if** A tighter bound or better encoder is available.
- **Where** [Companion slots](../02-foundations/SLOT-BALANCE.md).

### 039-369 — 80 ps hold

- **Target** Is an 80 ps wait excluded in the exponential example?
- **Idea** Apply the revised visibility threshold. Bound the exponential by rational sums.
- **Outcome** CONDITIONAL. GNL3. The uniform exponential model with .999 survival and 1 ns coherence time excludes 77.70 ps and longer.
- **Why it stops** Parameters are hypothetical.
- **Reopens if** A tighter bracket or calibrated response is available.
- **Where** [Companion slots](../02-foundations/SLOT-BALANCE.md).

### 039-370 — Directional penalties

- **Target** Can the ideal bound retain input orientation?
- **Idea** Reserve two no-ray penalties. Verify the plane and line residuals.
- **Outcome** PROVED. GNM1. GNM1 retains the first path and the positive fourth-path A ray in the ideal deficit.
- **Why it stops** Other directions are relaxed.
- **Reopens if** A tighter matrix penalty is available.
- **Where** [Shared capture](../02-foundations/SHARED-CAPTURE.md).

### 039-371 — Joint trace

- **Target** How can the same input map constrain the diagonal loss?
- **Idea** Combine unused traces before taking signs. Transfer two costs to the exceptional slot.
- **Outcome** PROVED. GNM2. The weighted input price is positive at .9303 and the transfer costs at most lp.
- **Why it stops** Separate diagonal trace truncation failed.
- **Reopens if** Further shared constraints can be imposed.
- **Where** [Shared capture](../02-foundations/SHARED-CAPTURE.md).

### 039-372 — Excluding .93

- **Target** Can an arbitrary passive reader win at .93 with .999 extra survival?
- **Idea** Certify rectangles with common credits. Check all signs.
- **Outcome** PROVED. GNM3. All visibilities through .9303 fail at .999 survival.
- **Why it stops** The known sufficient point is .9445.
- **Reopens if** A stronger witness or shared certificate is found.
- **Where** [Shared capture](../02-foundations/SHARED-CAPTURE.md).

### 039-373 — 75 ps hold

- **Target** Is the exponential example decided at 75 ps?
- **Idea** Apply the .9303 exclusion. Enclose the exponential by a series.
- **Outcome** CONDITIONAL. GNM4. At 1 ns coherence and .999 survival the uniform exponential model excludes holds of 72.25 ps and longer.
- **Why it stops** No measured decay.
- **Reopens if** Calibration or a tighter bracket is available.
- **Where** [Shared capture](../02-foundations/SHARED-CAPTURE.md).

### 039-374 — Support search

- **Target** Can a real frame beat early at .94?
- **Idea** Vary the support and physical frame by polar iteration. Use the positive spectral readers.
- **Outcome** NUMERICAL. GNN1. The 24-start real search missed .94 and suggested asymmetric coordinates.
- **Why it stops** No convergence guarantee.
- **Reopens if** A different basin or parametrization is tested.
- **Where** [Asymmetric capture](../02-foundations/ASYMMETRIC-CAPTURE.md).

### 039-375 — Balanced reduction

- **Target** What is the exact score for an arbitrary aligned tilt?
- **Idea** Undo the balanced splitter. Separate the classical and qubit spectral sums.
- **Outcome** PROVED. GNN2. Equation (1) gives the optimized aligned score in the active range.
- **Why it stops** The input rays have equal first amplitudes.
- **Reopens if** The two input rays vary independently.
- **Where** [Asymmetric capture](../02-foundations/ASYMMETRIC-CAPTURE.md).

### 039-376 — Optimized alignment

- **Target** Can any aligned member win at .94?
- **Idea** Use two square-root tangents and a disk multiplier. Certify the quartic and test a matching ray.
- **Outcome** PROVED. GNN3. The aligned critical visibility is in [.94415987,.94415988).
- **Why it stops** Other encoders remain possible.
- **Reopens if** The family changes or higher precision is required.
- **Where** [Asymmetric capture](../02-foundations/ASYMMETRIC-CAPTURE.md).

### 039-377 — Asymmetric witness

- **Target** Can a different capture beat the whole aligned family?
- **Idea** Orthogonalize integer seeds. Evaluate each noisy positive trace with interval arithmetic.
- **Outcome** PROVED. GNN4. At .944115 the asymmetric witness wins while all aligned members fail.
- **Why it stops** The fixed witness fails at .94.
- **Reopens if** A stronger frame or exclusion is available.
- **Where** [Asymmetric capture](../02-foundations/ASYMMETRIC-CAPTURE.md).

### 039-378 — Updated hold

- **Target** What hold does the witness permit?
- **Idea** Combine the achievable point with GNM. Test the calibrated exponential crossing.
- **Outcome** CONDITIONAL. GNN5. At constant .999 survival and 1 ns exponential coherence 57.50 ps suffices in expectation.
- **Why it stops** No experimental validation.
- **Reopens if** Calibration or a stronger witness becomes available.
- **Where** [Asymmetric capture](../02-foundations/ASYMMETRIC-CAPTURE.md).

### 039-379 — Arbitrary triple

- **Target** Can an asymmetric balanced reader win at .94?
- **Idea** Pull both effects through the channel. Bound the qubit terms on the Bloch disk.
- **Outcome** PROVED. GNO1. One balanced splitter with the fourth path intact fails at .94 even with arbitrary six-input contraction.
- **Why it stops** Only one balanced mixing.
- **Reopens if** The placement changes.
- **Where** [Balanced bound](../02-foundations/BALANCED-BOUND.md).

### 039-380 — Two-ray reduction

- **Target** Can arbitrary third-slot coherences be covered?
- **Idea** Decompose the complement into two complex rays. Charge both using the same Schur test.
- **Outcome** PROVED. GNO2. Two planar tests suffice for the triple price with effective squared visibility V²/.97.
- **Why it stops** The relaxation separates the two contractions.
- **Reopens if** Joint pricing tightens the threshold.
- **Where** [Balanced bound](../02-foundations/BALANCED-BOUND.md).

### 039-381 — Continuous exclusion

- **Target** Does the bound hold between the sampled settings?
- **Idea** Use endpoint quadratics and a curvature term. Verify the remaining quartic.
- **Outcome** PROVED. GNO3. The enlarged balanced critical visibility lies in [.94,.944115) at .999 survival.
- **Why it stops** The unrestricted threshold remains open.
- **Reopens if** An unequal splitter or more general placement is analyzed.
- **Where** [Balanced bound](../02-foundations/BALANCED-BOUND.md).

### 039-382 — Interior coherence

- **Target** How does a general two-slot mixer change the two contrasts?
- **Idea** Rotate the dephased populations back. Bound the extra positive trace by the qubit gap.
- **Outcome** PROVED. GNP1. The cross magnitude is d times the diagonal difference magnitude times the square root of t(1−t).
- **Why it stops** One cross direction.
- **Reopens if** A higher rank cross term is present.
- **Where** [Unequal splitter](../02-foundations/UNEQUAL-SPLITTER.md).

### 039-383 — Directional improvement

- **Target** Can the first gap price be reduced?
- **Idea** Use the sign of the first qubit diagonal. Bound the sole negative eigenvalue by a Schur complement.
- **Outcome** PROVED. GNP2. For nonnegative first qubit diagonal the first price factor is at most .51 over the gap.
- **Why it stops** Requires positivity of the triple.
- **Reopens if** The same comparison has multiple negative directions.
- **Where** [Unequal splitter](../02-foundations/UNEQUAL-SPLITTER.md).

### 039-384 — Endpoint margins

- **Target** Can the balanced ceiling absorb the interior penalty?
- **Idea** Keep distinct diagonal curvatures. Restrict the qubit yes probability for negative axial input.
- **Outcome** PROVED. GNP3. The balanced ceilings at .94 are 32.0284 generally and 32.008 for negative first qubit diagonal.
- **Why it stops** Only the balanced endpoint.
- **Reopens if** A stronger endpoint price becomes available.
- **Where** [Unequal splitter](../02-foundations/UNEQUAL-SPLITTER.md).

### 039-385 — Any splitter

- **Target** Can an unequal splitter win at .94?
- **Idea** Combine 039-382 through 039-384 by a quadratic maximum. Interpolate in visibility.
- **Outcome** PROVED. GNP4. One arbitrary two-slot mixer with intact fourth path fails through .94056 at .999 survival.
- **Why it stops** The general passive bracket remains open.
- **Reopens if** More slots or filtering of the fourth path are allowed.
- **Where** [Unequal splitter](../02-foundations/UNEQUAL-SPLITTER.md).

### 039-386 — Filter removal

- **Target** Can a separate fourth filter create a win?
- **Idea** Normalize the largest singular value. Bound the remaining diagonal reward using near saturation.
- **Outcome** PROVED. GNQ1. A winning separate capture permits isometric replacement on path four under any common placement.
- **Why it stops** Separate input images required.
- **Reopens if** A joint capture shares output directions.
- **Where** [Two mixers](../02-foundations/TWO-MIXERS.md).

### 039-387 — Balanced pair corners

- **Target** How large can the double balanced score be for positive sign product?
- **Idea** Pull decisions back to both groups. Charge the first path by Schur complementation.
- **Outcome** PROVED. GNQ2. The double balanced raw score is at most 31.934 at .94 for positive sign product.
- **Why it stops** Only the balanced corner.
- **Reopens if** The storage channel changes.
- **Where** [Two mixers](../02-foundations/TWO-MIXERS.md).

### 039-388 — Cross terms

- **Target** What pays for two cross terms?
- **Idea** Use both diagonal effect deficits. Complete the square with the absolute triple block.
- **Outcome** PROVED. GNQ3. The two correction coefficients are bounded by .024 and .065 for potential winners at .94.
- **Why it stops** Disjoint supports used for the coefficients.
- **Reopens if** Overlapping pairs induce cross products.
- **Where** [Two mixers](../02-foundations/TWO-MIXERS.md).

### 039-389 — Two disjoint mixers

- **Target** Can two independent splitters win at .94?
- **Idea** Interpolate the four corners. Check all boundary maxima and extend in visibility.
- **Outcome** PROVED. GNQ4. Separate capture and two disjoint mixers cannot win through .94072 at .999 survival.
- **Why it stops** General placement unresolved.
- **Reopens if** Allow a general five-slot unitary.
- **Where** [Two mixers](../02-foundations/TWO-MIXERS.md).

### 039-390 — Environment at saturation

- **Target** What remains real with extra labels?
- **Idea** Project each analyzer amplitude onto its real base row. Pull environmental contractions back through this approximation.
- **Outcome** PROVED. GNR1. The distance to the real symmetric subspace is at most twice the square root of twice the deficit divided by the Takagi gap.
- **Why it stops** Small gaps weaken finite tolerances.
- **Reopens if** A sharper norm estimate or singular test is supplied.
- **Where** [Third analyzer](../02-foundations/THIRD-ANALYZER.md).

### 039-391 — Common real observables

- **Target** When do optimum tests force full recovery?
- **Idea** Apply the environmental restriction to Kraus products. Conversely use a weak flagged filter from a nonscalar common real matrix.
- **Outcome** PROVED. GNR2. With strict score slack and arbitrary finite labels the guarantee is equivalent to a scalar common real Hermitian space. Two tests never suffice for dimension above one.
- **Why it stops** Binding score caps may change necessity.
- **Reopens if** Fix tight scores or constrain the report count.
- **Where** [Third analyzer](../02-foundations/THIRD-ANALYZER.md).

### 039-392 — Electron product spectrum

- **Target** Are the five phase eigenvalues distinct?
- **Idea** Use traces of two projector products. Enclose both principal cosines by rational arithmetic.
- **Outcome** NUMERICAL. GNR3. The two displacement conjugations give a product with minimum eigenvalue separation above .70.
- **Why it stops** The pulse and pole are fixed.
- **Reopens if** Change the pulse or transfer function.
- **Where** [Third analyzer](../02-foundations/THIRD-ANALYZER.md).

### 039-393 — Changed reference

- **Target** Can one additional test certify whole-code recovery?
- **Idea** Use Fourier conjugation in the product eigenbasis. Bound off-diagonal and diagonal leakage separately.
- **Outcome** PROVED. GNR4. For the given simple spectrum one changed-base test suffices at exact saturation for every finite label count.
- **Why it stops** Finite leakage bounds can be vacuous.
- **Reopens if** A quantitative recovery target or revised controls are specified.
- **Where** [Third analyzer](../02-foundations/THIRD-ANALYZER.md).

### 039-394 — Flag comparison

- **Target** Can the extra test separate the .9 filter from scalar capture?
- **Idea** Price the imaginary component on its flag. Compare all eight incident signed means without discarding blanks.
- **Outcome** CONDITIONAL. GNR5. The .9 filter gives less than 3.863 against 3.984 at .998 scalar capture with 1600000 signal attempts sufficient under the specified errors.
- **Why it stops** Only the given alternatives are separated.
- **Reopens if** A composite null or a calibrated device response is supplied.
- **Where** [Third analyzer](../02-foundations/THIRD-ANALYZER.md).

### 039-395 — From test errors to entanglement fidelity

- **Target** Does an all-channel linear estimate survive arbitrary label counts and small environmental eigenvalues?
- **Idea** Weight odd blocks by the symmetric inverse of the environmental state. Compare the resulting distance to a product purification and test order against erasure.
- **Outcome** PROVED. GNR6 gives a linear deficit bound with constant eight times code dimension minus eight divided by the common frame gap. Erasure attains linear order.
- **Why it stops** The coefficient can be large.
- **Reopens if** An admissible noise level requires sharper constants.
- **Where** [Fidelity](../02-foundations/THIRD-ANALYZER.md).

### 039-396 — Price the displacement fidelity test

- **Target** Does this estimate exclude a four-dimensional memory at .998?
- **Idea** Lower bound the frame gap by the product spectrum. Compare the resulting threshold to the third deficit alone.
- **Outcome** CONDITIONAL. GNR7 forces fidelity above .8 at normalized sum below .00012 but the .998 benchmark misses this certificate.
- **Why it stops** The sufficient condition leaves actual high-noise performance unresolved.
- **Reopens if** A direct dimension test or better conditioned controls are available.
- **Where** [Fidelity](../02-foundations/THIRD-ANALYZER.md).

### 039-397 — Price the square roots of the branch effects

- **Target** Can a memory dimension exclusion survive uncontrolled report counts?
- **Idea** Bound each imaginary amplitude cost by the odd part of a positive square root. Average over two sets of five conjugations with orthogonal traceless diagonals.
- **Outcome** PROVED. GNR8. Ten auxiliary real frames limit any four-dimensional bottleneck with classical storage to 3.875 with any finite number of reports.
- **Why it stops** Auxiliary frames change the probe menu and the cap is not proven sharp.
- **Reopens if** A sharp rank-four optimum or a smaller control family is needed.
- **Where** [Dimension bound](../02-foundations/THIRD-ANALYZER.md).

### 039-398 — Ten-frame incident comparison

- **Target** Does the .998 capture example exceed the rank-four bound at finite trial count?
- **Idea** Fix length-two score vectors and hide signed calibration labels. Use independent bounded group means with the common pole.
- **Outcome** CONDITIONAL. GNR9. At .998 scalar capture the ten-frame control predicts 3.984 and four million signal attempts suffice at the specified errors.
- **Why it stops** This is a dimension test with separate trusted calibration.
- **Reopens if** A calibrated source violates the scalar or stationarity assumptions.
- **Where** [Incident comparison](../02-foundations/THIRD-ANALYZER.md).

### 039-399 — Deletion price

- **Target** What does resetting one real tangent to the base cost?
- **Idea** Pull both ideal scores through the reset. Bound all corrected Kraus traces on its four-dimensional range.
- **Outcome** PROVED. GNS1. The lost score is the quadratic price B and optimal reset fidelity is .64.
- **Why it stops** One real ray and unchanged base.
- **Reopens if** Multiple losses or complex rays are required.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-400 — Physical price crossing

- **Target** Do the two relative prices reverse order at low cost?
- **Idea** Use raw Gram coordinates. Bound the two endpoint prices and a positive quadratic segment.
- **Outcome** NUMERICAL. GNS2. Two directions reverse the price order with each normalized-ray price below .046 throughout the segment.
- **Why it stops** Fixed GDT pole and pulse.
- **Reopens if** Change the band or the weights.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-401 — Two-score mimicry

- **Target** Can four dimensions reproduce both .998 displacement scores?
- **Idea** Use the common relative price at a crossing. Dephase the base before the analyzer is disclosed.
- **Outcome** PROVED. GNS3. Given GNS2 both aggregate scores are reproduced exactly with recovery fidelity at most .64.
- **Why it stops** No equality of all signed word laws follows.
- **Reopens if** Individual probabilities or independently monitored losses are tested.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-402 — Reuse physical analyzers

- **Target** Can extra preparations certify corrected fidelity without changing settings?
- **Idea** Use a common transpose recovery. Rotate within optimal real frames to control the traceless diagonal overlap.
- **Outcome** PROVED. GNS4. The mean basis accuracy C bounds corrected infidelity by four times one minus C divided by the overlap gap.
- **Why it stops** Extra trusted input rays are needed.
- **Reopens if** The accessible source frame changes.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-403 — Two harmonic overlap

- **Target** How well separated are these optimal analyzers?
- **Idea** Split the two principal planes into opposite phases. Expand squared overlaps in cyclic harmonics.
- **Outcome** NUMERICAL. GNS5. The traceless overlap norm is below .32 at the chosen signs.
- **Why it stops** No optimization over all settings.
- **Reopens if** Tighter fidelity or transfer to another guide is required.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-404 — Ten basis inputs

- **Target** What incident cost separates fidelity at most .95 from the scalar response?
- **Idea** Normalize correct guesses with the known pole transmission. Retain all attempts and bound the mean under calibrated law error.
- **Outcome** CONDITIONAL. GNS6. At 500000 signal attempts the .995 cut gives either one-sided error below .0012 under GNS6.
- **Why it stops** Separate source and pole calibrations required.
- **Reopens if** Individual original probe probabilities can replace added inputs.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-405 — Fixed pure base

- **Target** What do the two signed word arrays identify with trusted analyzers?
- **Idea** Invert their stacked real projection on each displacement. Use a polar correction and a matching defect reset to bound the remaining freedom.
- **Outcome** PROVED. GNS7. For a fixed pure base the differences determine L and the sharp guaranteed corrected fidelity is the square of one plus its trace norm divided by 25.
- **Why it stops** Exact base preservation required.
- **Reopens if** Allow independently bounded leakage.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-406 — Dual pulse prices

- **Target** How much do the physical pulses amplify errors?
- **Idea** Solve the real inverse for each dual column. Propagate projector residuals through the physical norm.
- **Outcome** NUMERICAL. GNS8. Total incident range bound for the linear trace statistic is below 337.
- **Why it stops** Physical guide and pole fixed.
- **Reopens if** Other probes or weightings are admitted.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-407 — Original signed groups

- **Target** Can the original pulse shapes alone certify fidelity above .95?
- **Idea** Allocate launches in proportion to range bounds. Compare the real trace to the scalar reset benchmark.
- **Outcome** CONDITIONAL. GNS9. With trusted analyzers and fixed pure base at most 500000016 attempts suffice at .0001 incident error with each one-sided risk below .0041.
- **Why it stops** Trust assumptions are additional resources.
- **Reopens if** Base leakage or uncontrolled readers must be priced.
- **Where** [Weak direction](../02-foundations/WEAK-DIRECTION.md).

### 039-408 — Isolate the transfer

- **Target** Can an arbitrary channel be tested without a fixed pure base?
- **Idea** Cycle both sides of storage with matched phases. Separate all three coherence orders by averaging.
- **Outcome** PROVED. GNT1. Three phases isolate L in the signed differences and are minimal for simultaneous cancellation of both Fourier moments.
- **Why it stops** Phase locking and an unchanged common channel are needed.
- **Reopens if** The phase distribution or implementation changes.
- **Where** [Phase cycle](../02-foundations/PHASE-CYCLE.md).

### 039-409 — Complete the missing Choi blocks

- **Target** What is the minimum corrected entanglement fidelity for a specified L?
- **Idea** Price the channel and its positive dual slack using their base columns. Complete the diagonal blocks and fill the remaining row capacities.
- **Outcome** PROVED. GNT2. Equation (1) gives the sharp guarantee in any finite code from the trace norm and largest singular value, with matching channels.
- **Why it stops** Only the transfer block is prescribed.
- **Reopens if** Population or device constraints restrict the completion.
- **Where** [Phase cycle](../02-foundations/PHASE-CYCLE.md).

### 039-410 — Cycle the displacement probes

- **Target** Does the earlier sixteen-group comparison survive moving references?
- **Idea** Correct each phase preparation for pole transmission. Retain all trials and the dual-column weights.
- **Outcome** CONDITIONAL. GNT3. The .95 corrected fidelity comparison survives with 500000016 attempts at the stated independent phase and incident error controls.
- **Why it stops** Three physical phase variants are required.
- **Reopens if** Phase errors must be bounded separately.
- **Where** [Phase cycle](../02-foundations/PHASE-CYCLE.md).

### 039-411 — Uncycled leakage

- **Target** What contaminates the trace without phase control?
- **Idea** Split the output of the base into two components. Combine all signed input vectors at each port before pricing the residual.
- **Outcome** CONDITIONAL. GNT4. The additional bias is bounded linearly in the square root of the reference leakage with a setting-dependent coefficient.
- **Why it stops** Trusted code and analyzer projections are required.
- **Reopens if** A direct measured leakage value becomes available.
- **Where** [Phase cycle](../02-foundations/PHASE-CYCLE.md).

### 039-412 — Leakage coefficient

- **Target** What coefficient applies to the quadratic guide?
- **Idea** Contract the Gram matrix with the projected dual vectors. Carry the two projector errors through the stacked norm.
- **Outcome** NUMERICAL. GNT5. The two root bounds are 10.2 and 10.9, giving a combined coefficient below 21.1.
- **Why it stops** Specific pulse and transfer function.
- **Reopens if** A different pole or band is used.
- **Where** [Phase cycle](../02-foundations/PHASE-CYCLE.md).

### 039-413 — Monitor the reference

- **Target** Can independent leakage flags replace perfect preservation?
- **Idea** Interleave base trials and predeclare a zero-flag acceptance rule. Price monitor and statistical errors separately.
- **Outcome** CONDITIONAL. GNT6. At leakage at most one part per million a 3.944 cut suffices under the specified controls with an independent ten-million-attempt guard.
- **Why it stops** The required false flag rate is unverified.
- **Reopens if** Calibrated monitor errors are available.
- **Where** [Phase cycle](../02-foundations/PHASE-CYCLE.md).

### 039-414 — Balanced pair contrasts

- **Target** Can one balanced analyzer with output phases measure H efficiently?
- **Idea** Maximize centered squared norm at fixed range. Sum the centered two-port indicators and prove equality forces equal pair weights.
- **Outcome** PROVED. GNT7. Ten signed directions are necessary and sufficient at the minimum range charge for the stated linear design in five modes.
- **Why it stops** This does not minimize all trial counts.
- **Reopens if** General analyzers or nonlinear estimates are admitted.
- **Where** [Phase cycle](../02-foundations/PHASE-CYCLE.md).

### 039-415 — Phase controlled incident count

- **Target** Can five-level calibration distinguish .998 scalar capture from corrected fidelity at most .95?
- **Idea** Sample the ten pairs with both signs and hidden matched phases. Charge every launch and apply the bounded range comparison.
- **Outcome** CONDITIONAL. GNT8. At 100000 signal attempts the cut 3.933 gives either one-sided risk below .0017 under the specified calibration assumptions.
- **Why it stops** Extra shaped inputs, calibrated phase and blank controls are required.
- **Reopens if** Control errors depend on the secret phase or the cell response.
- **Where** [Phase cycle](../02-foundations/PHASE-CYCLE.md).

### 039-416 — Early phase disclosure

- **Target** Can a classical memory reproduce all GNT7 probabilities?
- **Idea** Read the announced analysis basis immediately. Reprepare a port and mix uniform reports on failure.
- **Outcome** NO-GO. GNU1. With early phase disclosure an entanglement-breaking channel can reproduce every GNT7 port law.
- **Why it stops** The phase must reach the channel.
- **Reopens if** Restrict disclosure or change the timing.
- **Where** [Late sign](../02-foundations/LATE-SIGN.md).

### 039-417 — Fresh output bit

- **Target** What survives a sign chosen after storage?
- **Idea** Subtract the parity-rotated output with a fresh fair sign. Price forward and reversed coherences through Kraus block norms.
- **Outcome** PROVED. GNU2. The balanced pair statistic measures the real trace of L plus M and satisfies the global null bound (1).
- **Why it stops** Reversed coherence remains.
- **Reopens if** Other probe frames or phase distributions are used.
- **Where** [Late sign](../02-foundations/LATE-SIGN.md).

### 039-418 — Near-tight fidelity null

- **Target** How high can the balanced score rise below .95 corrected fidelity?
- **Idea** Upper bound both square roots by rational supporting planes. Check a five-Kraus channel against a matching recovery dual.
- **Outcome** NUMERICAL. GNU3. The five-mode optimum at corrected fidelity at most .95 lies between 3.91227 and 3.91229.
- **Why it stops** The interval has nonzero width.
- **Reopens if** A tighter comparison needs its exact value.
- **Where** [Late sign](../02-foundations/LATE-SIGN.md).

### 039-419 — Partial disclosure and phase error

- **Target** What error budget survives the late comparison?
- **Idea** Bound the common response by output rotation and contaminated branches by the complete POVM ceiling. Center the incident range before signing.
- **Outcome** CONDITIONAL. GNU4. At .10 radian phase error and up to .10 independent disclosure fraction, 400000 signals suffice for the stated .95 comparison with each risk below .0016.
- **Why it stops** Requires stationary common clean trials and an independent phase law.
- **Reopens if** Disclosure is correlated with input or drift.
- **Where** [Late sign](../02-foundations/LATE-SIGN.md).

### 039-420 — Oblique pulse counterexample

- **Target** Can physical pulses replace the real frame in the same witness?
- **Idea** Form the conjugate involution in raw coordinates. Excite its largest direction with a two-Kraus channel.
- **Outcome** NO-GO. GNU5. A channel with optimal corrected fidelity below .91 can give the unweighted physical late trace 3.992.
- **Why it stops** Only one aggregate is matched.
- **Reopens if** Use the full response or change the weighting.
- **Where** [Late sign](../02-foundations/LATE-SIGN.md).

### 039-421 — Weighted transfer

- **Target** How can the conjugate response be controlled?
- **Idea** Penalize tangent columns in the directions amplified by the involution. Bound each reverse correction by the weighted forward deficit.
- **Outcome** PROVED. GNU6. Under the stated matrix inequalities the .95 fidelity null costs at least .87 times .126 in the weighted trace.
- **Why it stops** Requires common storage and trusted settings.
- **Reopens if** A measurement changes the probe span.
- **Where** [Late sign](../02-foundations/LATE-SIGN.md).

### 039-422 — Weighted Gram certificate

- **Target** Do the physical directions satisfy both matrix prices?
- **Idea** Work in the raw Gram metric. Test positive leading minors and propagate projection errors through both inverses.
- **Outcome** NUMERICAL. GNU7. The weight trace lies in (11.2606,11.2607) and the incident range sum is below 375.
- **Why it stops** Bound uses this guide and clock.
- **Reopens if** Calibration changes the tangent Gram.
- **Where** [Late sign](../02-foundations/LATE-SIGN.md).

### 039-423 — Physical late signal cost

- **Target** Can the original physical inputs exclude low fidelity with only late parity?
- **Idea** Allocate by conditional score range. Correct the threshold and charge independent launches with bounded TV error.
- **Outcome** CONDITIONAL. GNU8. At most 12000000016 signals suffice at the stated .0001 error under trusted physical settings, each risk below .0022.
- **Why it stops** The sufficient count is large and excludes separate calibrations.
- **Reopens if** Resolve the minimax count or use individual word data.
- **Where** [Late sign](../02-foundations/LATE-SIGN.md).

### 039-424 — Minimum maximal exposure

- **Target** How little can the original preparations see of one mode?
- **Idea** Invert the four dephased tangent columns. Match the absolute sum of inverse Gram entries by alternating signs.
- **Outcome** PROVED. GNV1. For the certified inverse sign pattern the inverse absolute sum gives the exact least maximum squared tangent exposure.
- **Why it stops** The pulse and probe family are fixed.
- **Reopens if** Admit another source direction or band.
- **Where** [Probe cost](../02-foundations/PROBE-COST.md).

### 039-425 — Hard channel pair

- **Target** Can one low-fidelity channel remain close on every probe?
- **Idea** Attenuate the weak ray and reset its defect to the base. Bound all corrections and compare purifications across arbitrary readers.
- **Outcome** PROVED. GNV2. At .878 weak amplitude and .998 common capture the null has optimal fidelity below .95 and the stated uniform affinity bound.
- **Why it stops** Only one family of rival channels is tested.
- **Reopens if** Another feasible null gives a tighter bound.
- **Where** [Probe cost](../02-foundations/PROBE-COST.md).

### 039-426 — Physical count exclusion

- **Target** How many attempts are unavoidable even with adaptive classical control?
- **Idea** Telescope the uniform affinity. Perturb the output laws symmetrically under the TV budget.
- **Outcome** NUMERICAL. GNV3. Excluded caps are 2800000 clean and 4000000 at .0001 TV per action for the eight original signed preparations at .0022 risk.
- **Why it stops** No coherent extensions or cross-shot quantum access.
- **Reopens if** A different resource class or stronger channel witness is available.
- **Where** [Probe cost](../02-foundations/PROBE-COST.md).

### 039-427 — Reprice the physical trace

- **Target** Can the certified trace gap be improved relative to its range?
- **Idea** Search a symmetric raw weight in Cholesky coordinates. Verify both matrix prices by strict leading minors.
- **Outcome** NUMERICAL. GNV4. The revised weight has trace between 12.9030 and 12.9032 with a .1265 null deficit.
- **Why it stops** The search need not be optimal.
- **Reopens if** A full-table certificate improves the tradeoff.
- **Where** [Probe cost](../02-foundations/PROBE-COST.md).

### 039-428 — Orient port contrasts

- **Target** How much range is saved by choosing the real port frames?
- **Idea** Align within-pair differences on fixed centered columns. Calculate the signed inverse pole means and projection guards.
- **Outcome** NUMERICAL. GNV5. The total range bound drops below 252 with the same two optimal real frames and changed port orientations.
- **Why it stops** Reorientation requires calibrated real rotations.
- **Reopens if** The analyzer basis is fixed externally or a better orientation is certified.
- **Where** [Probe cost](../02-foundations/PROBE-COST.md).

### 039-429 — Revised physical count

- **Target** What sufficient cap survives all incident errors?
- **Idea** Allocate by revised ranges. Compare at the fixed cut with every incident retained.
- **Outcome** CONDITIONAL. GNV6. 320000016 signal launches suffice with cut 12.827 and .0001 TV under the GNV6 assumptions.
- **Why it stops** Calibration overhead and exact minimum are unresolved.
- **Reopens if** A smaller robust risk certificate is found.
- **Where** [Probe cost](../02-foundations/PROBE-COST.md).

### 039-430 — Adaptive and static full tables

- **Target** Can one convex quantity constrain both adaptive and static counts?
- **Idea** Maximize the worst-action affinity with one common channel per hypothesis. Use minimax and a least-favorable likelihood ratio.
- **Outcome** PROVED. GNV7. The continuous necessary and sufficient counts using the same optimized affinity differ by less than 2.59 at .0022 error.
- **Why it stops** The affinity optimum is not tightly evaluated.
- **Reopens if** Matching primal and dual witnesses are found.
- **Where** [Probe cost](../02-foundations/PROBE-COST.md).

### 039-431 — Fixed-menu hard pair

- **Target** Can one shared channel mimic every action?
- **Idea** Fit one channel with a recovery price. Check all perturbed probabilities and positive matrices by intervals.
- **Outcome** NUMERICAL. GNW1. One admissible pair has affinity loss below 7.605e-8 per action and absolute half log ratios below .00115.
- **Why it stops** Only the fixed menu is covered.
- **Reopens if** An additional action or tighter fitted pair is available.
- **Where** [Full table](../02-foundations/FULL-TABLE.md).

### 039-432 — Separating score

- **Target** How tightly can the affinity loss be bounded below?
- **Idea** Price all port probabilities by a positive score and its reciprocal. Check the recovery dual and row perturbations.
- **Outcome** NUMERICAL. GNW2. The fixed-menu minimax affinity loss lies between 7.600e-8 and 7.605e-8.
- **Why it stops** This leaves a finite gap.
- **Reopens if** Sharper prices or other analyzers are available.
- **Where** [Full table](../02-foundations/FULL-TABLE.md).

### 039-433 — Adaptive comparison

- **Target** Can adaptive choices evade a small-increment converse?
- **Idea** Equalize affinity by adding a binary observation. Replace tilted increments backwards with controlled Taylor remainders.
- **Outcome** PROVED. GNW3. The smoothed normal lower comparison holds for every classical adaptive policy under the stated increment and affinity bounds.
- **Why it stops** The experiment is enlarged for the converse.
- **Reopens if** A sharper comparison removes the oracle cost.
- **Where** [Full table](../02-foundations/FULL-TABLE.md).

### 039-434 — Excluded cap

- **Target** Are 52.5 million launches enough?
- **Idea** Insert the common pair in the adaptive comparison. Bound the tails with directed arithmetic.
- **Outcome** NUMERICAL. GNW4. At 52,500,000 launches equal-prior error exceeds .00223 for the hard pair.
- **Why it stops** Larger counts may suffice.
- **Reopens if** A stronger lower certificate is available.
- **Where** [Full table](../02-foundations/FULL-TABLE.md).

### 039-435 — Stationary guard

- **Target** Can the separating test control low variance channels?
- **Idea** Require empirical score energy for acceptance. Bound the tilted density after Gaussian smoothing.
- **Outcome** PROVED. GNW5. The guarded likelihood test satisfies the finite stationary error bound under the specified score moments.
- **Why it stops** The density argument needs independent identically distributed samples.
- **Reopens if** A dependent-sample analogue is proved.
- **Where** [Full table](../02-foundations/FULL-TABLE.md).

### 039-436 — Sufficient cap

- **Target** What count suffices with fixed analyzers?
- **Idea** Sample actions independently with the certified weights. Apply the two score thresholds.
- **Outcome** CONDITIONAL. GNW6. With stationary independent trials and the specified conditional TV budget, 56,000,000 launches suffice for each error below .0021.
- **Why it stops** Calibration costs are separate.
- **Reopens if** A smaller sufficient cap or changed apparatus is certified.
- **Where** [Full table](../02-foundations/FULL-TABLE.md).

### 039-437 — Two losses on the same reference

- **Target** What controls delayed binary decisions and local sensitivity?
- **Idea** Factor scores through a contraction. Center them and realize a polar isometry.
- **Outcome** PROVED. GNX1. For pure common-reference pairs one Gram functional gives optimal local root Fisher sensitivity over correlations and optimal binary bias over sign correlations.
- **Why it stops** Finite superpositions have prescribed coherences.
- **Reopens if** The state family or allowed report count changes.
- **Where** [Sign law](../02-foundations/SIGN-LAW.md).

### 039-438 — Dimension-free conversion

- **Target** Is there a uniform conversion factor?
- **Idea** Round by Gaussian signs. Approximate uniform real spheres by finite partitions.
- **Outcome** PROVED. GNX2. The best universal lower ratio of delayed sign bias to local root sensitivity is sqrt(2/pi) across finite common-reference games.
- **Why it stops** The sharp sequence uses increasing dimensions.
- **Reopens if** A dimension or source restriction is imposed.
- **Where** [Sign law](../02-foundations/SIGN-LAW.md).

### 039-439 — Real trine

- **Target** Does full local sensitivity guarantee perfect decisions?
- **Idea** Use three real unit directions at 120 degrees. Bound the trace and attain it by isotropic mixing.
- **Outcome** NO-GO. GNX3. Three coplanar directions attain unit local sensitivity but delayed sign bias only 2 sqrt(2)/3.
- **Why it stops** The obstruction concerns three real directions.
- **Reopens if** never
- **Where** [Sign law](../02-foundations/SIGN-LAW.md).

### 039-440 — Two real and two imaginary directions

- **Target** Does the sign restriction cost anything for these directions?
- **Idea** Average with conjugation. Realize both remaining correlation blocks by independent sign pairs.
- **Outcome** PROVED. GNX4. Optimal delayed bias equals optimal mean root sensitivity for at most two real and two imaginary directions in a shared basis.
- **Why it stops** General complex directions need a different symmetry.
- **Reopens if** A broader sign representation is available.
- **Where** [Sign law](../02-foundations/SIGN-LAW.md).

### 039-441 — Balanced electron scores

- **Target** How much does prior pair knowledge buy?
- **Idea** Use the pole Gram and fair answer replacement. Bound both optima with rational matrix comparisons.
- **Outcome** NUMERICAL. GNX5. For the four GDT directions prior pair knowledge gains .4964187 to .4964253 percentage points of balanced sign accuracy.
- **Why it stops** Raw transmission is unequal.
- **Reopens if** A rule for the unbalanced incident laws is derived.
- **Where** [Sign law](../02-foundations/SIGN-LAW.md).

### 039-442 — Two electronic protocols

- **Target** Can the balanced score difference be resolved?
- **Idea** Compress the sorter to a finite gate. Apply the TV budget and a bounded trial estimate.
- **Outcome** CONDITIONAL. GNX6. With GNX6 controls and 800,000 independent launches per protocol, .8277 separates the predicted balanced scores with each wrong crossing below .001.
- **Why it stops** Source and analyzer calibration remain assumptions.
- **Reopens if** Physical response measurements or tighter controls are supplied.
- **Where** [Sign law](../02-foundations/SIGN-LAW.md).

### 039-443 — Delayed guessing on arbitrary ensembles

- **Target** What Gram optimization allows unequal masses and mixed states?
- **Idea** Group decisions into answer strings. Optimize the output isometry against a matrix supported on correct positions.
- **Outcome** PROVED. GNY1. The sharp delayed success is squared root fidelity of the weighted Gram maximized over mixtures supported on answer strings.
- **Why it stops** Unrestricted finite dimensional output access is assumed.
- **Reopens if** A smaller coherent sorter budget is imposed.
- **Where** [Raw decisions](../02-foundations/RAW-SIGN.md).

### 039-444 — Unequal transmission and optimal blanks

- **Target** Does the GNX gap survive raw counting?
- **Idea** Compute signed transmissions and price the blank separately. Enclose every bright decision with positive matrix witnesses.
- **Outcome** NUMERICAL. GNY2. Prior pair disclosure improves raw sign accuracy by .5782610 to .5783114 percentage points on the eight GDT6 signals.
- **Why it stops** The signals are coherent superpositions.
- **Reopens if** True finite displacements or measured laws replace the shaped inputs.
- **Where** [Raw decisions](../02-foundations/RAW-SIGN.md).

### 039-445 — Raw electronic comparison

- **Target** Can the raw gap survive finite collection?
- **Idea** Bound window errors against the best blank answer. Allow extra TV and test the resulting margins.
- **Outcome** CONDITIONAL. GNY3. Under GNY3 assumptions 500,000 independent launches per protocol suffice at .8889 threshold and each crossing error below .001.
- **Why it stops** Coherent control and calibration remain untested.
- **Reopens if** Physical calibration or tighter controls become available.
- **Where** [Raw decisions](../02-foundations/RAW-SIGN.md).

### 039-446 — Transfer through a channel

- **Target** What fraction of local sensitivity must survive as sign bias?
- **Idea** Bound all half-scores by an operator order constant K. Dephase a sign isometry with a rare informative block.
- **Outcome** PROVED. GNY4. For finite positive K the lower bound L squared over K is sharp even simultaneously on orthonormal directions. No positive universal factor survives arbitrary channels.
- **Why it stops** The order bound can diverge.
- **Reopens if** A response model controls rare events independently of the maximal score.
- **Where** [Raw decisions](../02-foundations/RAW-SIGN.md).

### 039-447 — Actual translated packets

- **Target** Can literal shifts be priced without a local approximation?
- **Idea** Translate a single pulse in its two normalized representations. Compress the decision to the eight transmitted columns and one loss flag.
- **Outcome** PROVED. GNZ1. The weighted finite Gram and blank probabilities determine the exact delayed sign game on the positive quadratic guide.
- **Why it stops** The law assumes coherent access after the pole.
- **Reopens if** Additional inaccessible degrees of freedom are specified.
- **Where** [Finite shifts](../02-foundations/SHIFT-GAMES.md).

### 039-448 — Pair disclosure for finite translations

- **Target** Does the prior pair advantage survive for both preselected scales?
- **Idea** Integrate shifted overlaps with controlled panel errors. Compare rounded feasible readers and prices covering every answer string.
- **Outcome** NUMERICAL. GNZ2. Prior pair disclosure gains .0317520 to .0333683 percentage points for matched shifts and 1.6273367 to 1.6289531 for crossed shifts.
- **Why it stops** Only the two fixed scales are priced.
- **Reopens if** The shift family or access model changes.
- **Where** [Finite shifts](../02-foundations/SHIFT-GAMES.md).

### 039-449 — Gated translated inputs

- **Target** Does the original time gate preserve both gaps?
- **Idea** Bound second weak derivatives under the changed measure. Compare windowed early receivers with unrestricted common readers.
- **Outcome** CONDITIONAL. GNZ3. With GNZ3 controls, 80,000 launches per arm for crossed shifts and 1.2 billion for matched shifts suffice for each crossing error below .001.
- **Why it stops** The sample counts exclude calibration and rely on coherent mode sorting.
- **Reopens if** An explicit sorter or measured response law is supplied.
- **Where** [Finite shifts](../02-foundations/SHIFT-GAMES.md).

### 039-450 — Classical endpoint

- **Target** Is there a basis-independent necessary visibility?
- **Idea** Pinch into path populations. Bound the early score by the chord between complete damping and coherent access.
- **Outcome** PROVED. GOA1. Uniform partial dephasing requires visibility at least one half to retain half a positive clean gain above the ideal common benchmark.
- **Why it stops** The endpoint can depend on the basis.
- **Reopens if** A sharper orientation-independent bound is supplied.
- **Where** [Path storage](../02-foundations/PATH-NOISE.md).

### 039-451 — Two path bases

- **Target** Is visibility alone enough for the crossed translations?
- **Idea** Place storage before disclosure. Test two conjugate channels against the same clean benchmarks.
- **Outcome** NUMERICAL. GOA2. Half-gain thresholds lie in (.9405,.9409) for direct storage and (.8887,.8893) for mixed storage.
- **Why it stops** Only two orientations were priced.
- **Reopens if** A broader encoding class is optimized.
- **Where** [Path storage](../02-foundations/PATH-NOISE.md).

### 039-452 — Entire visibility interval

- **Target** Can either tested orientation increase the same-noise disclosure gap?
- **Idea** Use affine readers against early chords. Repair failed zero-endpoint bounds with an intermediate reader and price an extrapolated objective near one.
- **Outcome** NUMERICAL. GOA3. For both GNZ storage bases every imperfect visibility gives strictly less same-noise gap than clean access.
- **Why it stops** No pairwise monotonicity between interior points follows.
- **Reopens if** An interior ordering or different orientation is tested.
- **Where** [Path storage](../02-foundations/PATH-NOISE.md).

### 039-453 — Three-level obstruction

- **Target** Does the clean gap always dominate after damping?
- **Idea** Use two orthogonal preparations against complementary mixtures. Test commutation of the unique optimal sign projections at half visibility.
- **Outcome** NO-GO. GOA4. A ternary system has zero gap at both endpoints and positive gap at half visibility.
- **Why it stops** The example uses a different ensemble.
- **Reopens if** never
- **Where** [Path storage](../02-foundations/PATH-NOISE.md).

### 039-454 — Matched visibility test

- **Target** Can the orientation effect survive finite collection?
- **Idea** Apply the crossed aperture bounds to the noisy reader. Leave all input laws unconditioned and allow a calibrated TV tolerance.
- **Outcome** CONDITIONAL. GOA5. At .92 visibility one million launches per orientation suffice for each wrong crossing below .001 under GOA5 assumptions.
- **Why it stops** Mode calibration and storage remain untested.
- **Reopens if** A measured channel or a different physical realization is supplied.
- **Where** [Path storage](../02-foundations/PATH-NOISE.md).

### 039-455 — Weak path tag

- **Target** Can a common reader exploit both endpoints of one fixed policy?
- **Idea** Simulate one early decision coherently and the other from a weak path estimate. Average the two role assignments before disclosure.
- **Outcome** PROVED. GOB1. The two-request common optimum bounds both endpoint scores by the quadratic constraint in GOB1.
- **Why it stops** The path tag is a particular common simulation.
- **Reopens if** A more informative common simulation is constructed.
- **Where** [Eight paths](../02-foundations/EIGHT-PATHS.md).

### 039-456 — Strict half obstruction

- **Target** Can the half-gain threshold equal one half in finite dimension?
- **Idea** Trade dephased score against clean gain with the tag bound. Use polar grids to characterize convergence.
- **Outcome** PROVED. GOB2. Every finite path count with positive clean gap in this two-request model has a uniform half-gain threshold strictly above .5.
- **Why it stops** The grid construction is costly.
- **Reopens if** A lower-dimensional relaxation replaces the grids.
- **Where** [Eight paths](../02-foundations/EIGHT-PATHS.md).

### 039-457 — Eight-mode certificate

- **Target** What can be guaranteed for the crossed pulse?
- **Idea** Search all three isometries on their manifolds. Recheck the rounded construction by exact squared amplitudes.
- **Outcome** NUMERICAL. GOB3. The full-access half-gain threshold exceeds .50461 and is at most .643 for the fixed eight-mode uniform dephasing problem.
- **Why it stops** The exact optimal orientation remains unknown.
- **Reopens if** A sharper joint endpoint constraint or better triple is available.
- **Where** [Eight paths](../02-foundations/EIGHT-PATHS.md).

### 039-458 — Frozen encoder test

- **Target** Can the same triple retain half the gain with collection costs?
- **Idea** Use .75 visibility with all eight inputs and the original gate. Price the extra TV and test against a fixed cut.
- **Outcome** CONDITIONAL. GOB4. At .75 visibility six million launches suffice for either crossing error below .001 under GOB4 assumptions.
- **Why it stops** Source and coherent sorter access remain assumptions.
- **Reopens if** A calibrated implementation or tighter sampling test is supplied.
- **Where** [Eight paths](../02-foundations/EIGHT-PATHS.md).

### 039-459 — Two coherent outputs

- **Target** Can a common reader improve the weak-tag bound?
- **Idea** Simulate the two readers on symmetric approximate outputs. Charge dephasing and uniform replacement separately.
- **Outcome** PROVED. GOC1. The two-request endpoint inequality halves the GOB1 quadratic right side at the same blind floor.
- **Why it stops** The simulator does not use the task-specific effect structure.
- **Reopens if** A tailored simulator improves the bound.
- **Where** [Two outputs](../02-foundations/TWO-OUTPUTS.md).

### 039-460 — Population cost

- **Target** Is a better channel possible at the same average population cost?
- **Idea** Price the Choi matrix by two intersecting cliques per tag. Check the entire top eigenspace bound against the isometry.
- **Outcome** PROVED. GOC2. GOC2 gives the exact coherence support for nonnegative path error prices across two-output channels.
- **Why it stops** It does not optimize arbitrary common POVMs.
- **Reopens if** A different cost or input restriction is given.
- **Where** [Two outputs](../02-foundations/TWO-OUTPUTS.md).

### 039-461 — Quadratic onset

- **Target** How quickly can the excess over clean common success grow?
- **Idea** Eliminate the clean policy coefficient. Solve the two orthogonal qubit questions to test sharpness.
- **Outcome** PROVED. GOC3. At fixed path count the excess is at most n times the blind deficit times squared visibility divided by four, with sharp leading coefficient for two paths.
- **Why it stops** The coefficient for eight paths is unresolved.
- **Reopens if** A sharper dimension-dependent theorem or an attaining experiment is found.
- **Where** [Two outputs](../02-foundations/TWO-OUTPUTS.md).

### 039-462 — Half-gain obstruction

- **Target** Can a population charge raise the minimum visibility?
- **Idea** Retain the clean score bound. Optimize the simulator parameter over the allowed interval.
- **Outcome** PROVED. GOC4. Under the GOC4 root and sign conditions the half-gain threshold is at least one half times one plus the smaller root.
- **Why it stops** The supporting line need not be attained.
- **Reopens if** A stronger joint constraint is found.
- **Where** [Two outputs](../02-foundations/TWO-OUTPUTS.md).

### 039-463 — Crossed common ceiling

- **Target** What does the two-output bound imply for the electron?
- **Idea** Use outward bounds on the blind deficit and the clean gap. Check both roots by rational bisection.
- **Outcome** NUMERICAL. GOC5. The eight-mode half-gain threshold exceeds .50931364 and at visibility .02 the excess over clean common success is below .00009332.
- **Why it stops** Positive excess near zero remains undecided.
- **Reopens if** A matching construction or a specific small-visibility exclusion is found.
- **Where** [Two outputs](../02-foundations/TWO-OUTPUTS.md).

### 039-464 — Path cost of the clean benchmark

- **Target** When does complete damping permit the optimal common record?
- **Idea** Refine the effects spectrally. Reverse the construction by grouping deterministic path answers.
- **Outcome** PROVED. GOE1. At zero visibility the minimal path count equals the least sum of ranks among optimal common readers and is at most 32 here.
- **Why it stops** Rank alone need not ensure a strict gain at positive visibility.
- **Reopens if** A directional certificate or sharper rank bound becomes available.
- **Where** [Storage onset](../02-foundations/ONSET.md).

### 039-465 — Eight-word exclusion

- **Target** Can eight classical paths achieve the crossed optimum?
- **Idea** Price each omission from an eight-string set. Bound the remaining case allowing only that set and control Gram error by the spectral floor.
- **Outcome** NUMERICAL. GOE2. Eight words lose more than 4.8e-10 in success compared with the unrestricted common optimum.
- **Why it stops** At least nine paths are necessary but the exact cost is unknown.
- **Reopens if** A higher rank or support exclusion is certified.
- **Where** [Storage onset](../02-foundations/ONSET.md).

### 039-466 — Strict onset

- **Target** Does any nonzero visibility suffice in eight paths?
- **Idea** Combine the endpoint deficit with joint simulation. Rotate the two readouts of an explicit encoder and test raw probabilities.
- **Outcome** NUMERICAL. GOE3. The eight-path onset is at least .000022 and strictly below .000225 under ideal access.
- **Why it stops** The positive witness has a margin far below the gate tolerance.
- **Reopens if** Sharper certificates or a calibrated alternative are available.
- **Where** [Storage onset](../02-foundations/ONSET.md).

### 039-467 — Uniform directional price

- **Target** Does an optimum permit a coherent improvement after adding paths?
- **Idea** Choose a skew generator from a pilot residual. Price a negatively perturbed score for all common measurements.
- **Outcome** NUMERICAL. GOE4. Every crossed common optimum has first-request derivative above .024 in the specified direction.
- **Why it stops** The generator uses the calibrated signal coordinates.
- **Reopens if** A different ensemble or a sharper response bound is tested.
- **Where** [Storage onset](../02-foundations/ONSET.md).

### 039-468 — Dimension transition

- **Target** Does the zero-visibility path cost decide onset on the crossed ensemble?
- **Idea** Dilate an optimal common measurement by its rank cost. Rotate only the first reader and control the second derivative.
- **Outcome** PROVED. GOE5. At or above the minimal path count the ideal crossed advantage is bounded below by .000144 times visibility squared, using GOE4.
- **Why it stops** The threshold dimension remains between nine and 32.
- **Reopens if** Exact optimal ranks or explicit calibrated dilations are available.
- **Where** [Storage onset](../02-foundations/ONSET.md).

### 039-469 — Global uniqueness from a local root

- **Target** What suffices to determine the rank cost without trusting a solver rank?
- **Idea** Pass to signal Gram coordinates. Use a nonsingular gauged root to exclude linear dependence of optimal rays.
- **Outcome** PROVED. GOF1. Simple active kernels, strict inactive slacks and the GOF1 root conditions determine the unique grouped common POVM.
- **Why it stops** The criterion assumes a verified active set.
- **Reopens if** Higher-rank or degenerate active kernels are required.
- **Where** [Critical dimension](../02-foundations/CRITICAL.md).

### 039-470 — Exactly ten paths

- **Target** What is the critical path count of the crossed pulse?
- **Idea** Reintegrate the pulse and verify a contraction for 214 real equations. Check every inactive slack and every active compression by integers.
- **Outcome** NUMERICAL. GOF2. Exactly ten paths are necessary and sufficient for arbitrarily small positive visibility to give strict ideal gain on the crossed ensemble.
- **Why it stops** The rank stability neighborhood is tiny and assumes an ideal interface.
- **Reopens if** A changed dispersion, ensemble or perturbation model is supplied.
- **Where** [Critical dimension](../02-foundations/CRITICAL.md).

### 039-471 — Sharp small-visibility response

- **Target** What is the leading gain at each fixed path count above onset?
- **Idea** Bound changing encoders and vanishing paths with the common dual. Match the remaining pairwise costs by coherent rotations and optimize split weights.
- **Outcome** PROVED. GOF3. Under the GOF3 hypotheses the optimal excess has a quadratic leading term given by a finite maximization over multiplicities.
- **Why it stops** The remainder is asymptotic at fixed path count.
- **Reopens if** A uniform finite-visibility estimate is established.
- **Where** [Critical dimension](../02-foundations/CRITICAL.md).

### 039-472 — First extra path

- **Target** Which row should receive an eleventh path?
- **Idea** Enclose all single-bit gaps and pair contributions over the full root box. Test all ten splits and the conjugation symmetry.
- **Outcome** NUMERICAL. GOF4. The ten-path coefficient lies in (.017590482,.017590483) and the eleven-path coefficient in (.020945932,.020945933), attained by splitting 12 or 15.
- **Why it stops** The relative increase concerns only the leading excess.
- **Reopens if** A finite visibility or different resource allocation is considered.
- **Where** [Critical dimension](../02-foundations/CRITICAL.md).

### 039-473 — Equal path dominance

- **Target** Is equal splitting justified at finite visibility?
- **Idea** Resolve the symmetric and orthogonal blocks. Prepare a residual density on each complementary report.
- **Outcome** PROVED. GOG1. At fixed row multiplicities an equal split simulates every unequal split at every visibility.
- **Why it stops** This optimizes refinements of a fixed record.
- **Reopens if** A different path noise law is imposed.
- **Where** [Path replication](../02-foundations/SPLIT.md).

### 039-474 — Eleventh path at finite visibility

- **Target** Does the best leading-order allocation remain optimal?
- **Idea** Enclose every inequivalent balanced split and the baseline. Optimize all final POVMs with primal and dual certificates.
- **Outcome** NUMERICAL. GOG2. For fallback-preserving encoders at .5 and .75 an equal split of 12 or 15 is optimal at eleven paths and gains between .033 and .034 percentage points.
- **Why it stops** This compares two specified settings.
- **Reopens if** Further visibilities or allocations are checked.
- **Where** [Path replication](../02-foundations/SPLIT.md).

### 039-475 — Fallback price

- **Target** Are the protected encoders globally optimal at finite visibility?
- **Idea** Compare the certified GOB encoder and pad with unused paths. Use the same crossed inputs and visibility.
- **Outcome** NO-GO. GOG3. At .75 the eight-path GOB strategy beats every fallback-preserving eleven-path strategy.
- **Why it stops** The unrestricted ten versus eleven comparison is open.
- **Reopens if** A nonzero allowed classical deficit is specified.
- **Where** [Path replication](../02-foundations/SPLIT.md).

### 039-476 — Adjacent path test

- **Target** Can the one-path advantage survive finite collection?
- **Idea** Bound the momentum tail with weighted derivatives. Test the two protected arms at .75.
- **Outcome** CONDITIONAL. GOG4. At .75 the cut .6329 permits each wrong crossing below .001 with 1.3 billion launches per arm under GOG4.
- **Why it stops** The specified TV is demanding over this many launches.
- **Reopens if** A stronger contrast or calibrated apparatus is supplied.
- **Where** [Path replication](../02-foundations/SPLIT.md).

### 039-477 — Growing memory limit

- **Target** How many paths recover a fixed fraction of the linear envelope?
- **Idea** Split all optimal rows into equal groups. Combine exact block reduction with GOC3.
- **Outcome** PROVED. GOG5. For a fixed two-request game of positive gap, retaining a fixed fraction of visibility times the gap needs and admits path count of order inverse visibility.
- **Why it stops** The optimal constant is unknown.
- **Reopens if** A stronger many-path converse or construction is found.
- **Where** [Path replication](../02-foundations/SPLIT.md).

### 039-478 — Crossed replication bound

- **Target** What suffices for half the visibility-scaled gain?
- **Idea** Evaluate the lower bound at the crossed pulse. Transfer the ten-row reader at .5 using convexity.
- **Outcome** NUMERICAL. GOG6. For half the scaled gain n exceeds .263 divided by v and ten times the larger of one and ceiling of (1-v)/v suffices.
- **Why it stops** This is not half the absolute gain.
- **Reopens if** Better uniform constants are certified.
- **Where** [Path replication](../02-foundations/SPLIT.md).

### 039-479 — Thirty paths

- **Target** Can higher storage reduce the sufficient test size?
- **Idea** Reopen 039-476 with tripled logical rows. Compare against eleven protected paths at .5 with the same gate.
- **Outcome** CONDITIONAL. GOG7. Eight million launches per arm suffice for each wrong crossing below .001 at cut .62884 under GOG7.
- **Why it stops** The thirty-path visibility requires calibration.
- **Reopens if** Measured path-dependent noise or calibrated detection is available.
- **Where** [Path replication](../02-foundations/SPLIT.md).

### 039-480 — Simulating a general path environment

- **Target** Does environment path distinguishability constrain two-request binary gain?
- **Idea** Embed the tag measurement amplitudes in a symmetric two-output isometry. Flip guesses in its classical noise branch.
- **Outcome** PROVED. GOH1. Excess over clean common success is at most twice the clean bias above one half times the minimax environment path error.
- **Why it stops** This supplies a converse for Schur noise only.
- **Reopens if** A different output model or stronger game-specific bound is available.
- **Where** [Spatial correlations](../02-foundations/SPATIAL-NOISE.md).

### 039-481 — Row coherence

- **Target** Can the environment ceiling be read from the path Gram?
- **Idea** Use the matrix square root as an amplitude array. Compare the leading constant to the orthogonal qubit game.
- **Outcome** PROVED. GOH2. The maximum squared off-diagonal row norm divided by one plus the square root of the spectral floor squared bounds tag error, with sharp leading gain constant on two paths.
- **Why it stops** The bound can be loose on larger arrays.
- **Reopens if** An ensemble-sensitive row estimate is available.
- **Where** [Spatial correlations](../02-foundations/SPATIAL-NOISE.md).

### 039-482 — Extent of correlations

- **Target** Can total storage compensate for spatially short coherence?
- **Idea** Reopen 039-478 with independent groups and random bond cuts. Compare the largest row with uniform replication on a contiguous subarray.
- **Outcome** PROVED. GOH3. For a fixed fraction of the scaled gain the largest group or the exponential decay length must grow at least as inverse visibility, and that order suffices with enough paths.
- **Why it stops** The sufficient constants require the stated profile.
- **Reopens if** A different correlation class is specified.
- **Where** [Spatial correlations](../02-foundations/SPATIAL-NOISE.md).

### 039-483 — Matched maximum and neighbors

- **Target** Can identical nearest and maximum visibilities give opposite half-scaled decisions?
- **Idea** Compare a .05 uniform channel with an exponential ratio .1. Replicate each logical row 57 times.
- **Outcome** NUMERICAL. GOH4. The exponential ceiling is .62380801 for all path counts and the uniform witness exceeds .62409451 at 570 paths.
- **Why it stops** The separation is small.
- **Reopens if** A more compact matched-maximum design is found.
- **Where** [Spatial correlations](../02-foundations/SPATIAL-NOISE.md).

### 039-484 — Spatial tests

- **Target** Can physical controls detect the correlation effect?
- **Idea** Charge the gate and TV in each arm. Recenter the failed alternating-group cut using theoretical margins.
- **Outcome** CONDITIONAL. GOH5. Under GOH5 the matched-maximum and alternating-neighbor comparisons suffice at four billion and 200,000 launches per arm respectively.
- **Why it stops** The smaller test changes maximum visibility.
- **Reopens if** Calibration data or improved controls are available.
- **Where** [Spatial correlations](../02-foundations/SPATIAL-NOISE.md).

### 039-485 — Conjugate tags

- **Target** Do all classical path tests suffice for fixed binary inputs?
- **Idea** Conjugate three tags. Compare spectra for a fixed complex pair.
- **Outcome** PROVED. GOI1. Identical attainable path statistics allow distinct optimal scores on fixed inputs.
- **Why it stops** Free conjugation can remove the contrast.
- **Reopens if** A crossed pulse encoder fixes the phase reference.
- **Where** [Cycles](../02-foundations/CYCLES.md).

### 039-486 — Binary classification

- **Target** What determines all fixed binary scores?
- **Idea** Recover spectra by varying priors. Probe oriented cycles and match tree phases.
- **Outcome** PROVED. GOI2. Moduli and fundamental cycle products classify finite Schur storage for all fixed binary ensembles.
- **Why it stops** This uses unrestricted probe ensembles.
- **Reopens if** Available preparations are restricted to a specified code.
- **Where** [Cycles](../02-foundations/CYCLES.md).

### 039-487 — Reversed phase masks

- **Target** Does GOI transfer to literal shifts?
- **Idea** Fix a complex mixer and reverse a random phase mask. Price both readers on the same crossed inputs.
- **Outcome** NUMERICAL. GOJ1. Both fixed-encoder scores favor plus but the early gain favors minus.
- **Why it stops** No optimization over mixers.
- **Reopens if** A different control class is specified.
- **Where** [Mask](../02-foundations/PHASE-MASK.md).

### 039-488 — Free routing

- **Target** Does the contrast survive free encoding?
- **Idea** Reverse paths for the mask. Conjugate the entire design for general conjugate noise.
- **Outcome** PROVED. GOJ2. Conjugate Schur noise has identical freely encoded GNZ score regions at full aperture.
- **Why it stops** The transformation needs an admissible encoder.
- **Reopens if** Controls break conjugation symmetry or the channels are inequivalent.
- **Where** [Mask](../02-foundations/PHASE-MASK.md).

### 039-489 — Mask contrast test

- **Target** Can the gain contrast survive calibrated errors?
- **Idea** Charge four gate and TV allowances. Bound the four sample means simultaneously.
- **Outcome** CONDITIONAL. GOJ3. Under GOJ3 the gain contrast exceeds .00078 and 400 million trials per cell suffice for its sign.
- **Why it stops** The very small early contrast alone needs more precision.
- **Reopens if** Calibrated data or stronger controls become available.
- **Where** [Mask](../02-foundations/PHASE-MASK.md).

### 039-490 — Binary tag tests

- **Target** What does the full binary testing region determine?
- **Idea** Expose the eigenvalue-one crossing. Reconstruct the determinant one weight at a time.
- **Outcome** PROVED. GOK1. Binary pure tag tables agree exactly when all labelled principal minors agree.
- **Why it stops** Cycle orientations can be ambiguous.
- **Reopens if** One additional outcome is available.
- **Where** [Three reports](../02-foundations/THREE-REPORTS.md).

### 039-491 — Three-report rigidity

- **Target** Can a third outcome recover all classical decisions?
- **Idea** Expose a rank-one reference. Propagate orientation along shortest paths using the compressed minors.
- **Outcome** PROVED. GOK2. Three outcomes classify finite labelled pure experiments up to phases and conjugation per component.
- **Why it stops** Exact region equality is required.
- **Reopens if** Only approximate tables or mixed tags are available.
- **Where** [Three reports](../02-foundations/THREE-REPORTS.md).

### 039-492 — Five-path separation

- **Target** Are two reports sufficient in general?
- **Idea** Reverse one of two triangle phases. Compute projected determinants on the optimal face.
- **Outcome** PROVED. GOK3. All binary tables agree in the five-tag example but a projected minor differs by −4/215125.
- **Why it stops** Uses fixed labels and a face optimum.
- **Reopens if** A robust single payoff is required.
- **Where** [Three reports](../02-foundations/THREE-REPORTS.md).

### 039-493 — Connected free optimum

- **Target** Can equivalent connected pure tag experiments separate free crossed scores?
- **Idea** Absorb phases into the reader. Use the conjugation symmetry of the input ensemble.
- **Outcome** PROVED. GOK4. Connected equal three-report regions imply identical free full-aperture GNZ score regions.
- **Why it stops** Different components may need different conjugations.
- **Reopens if** Two non-real orthogonal sectors are present.
- **Where** [Three reports](../02-foundations/THREE-REPORTS.md).

### 039-494 — Two disjoint triangles

- **Target** Can one reverse just one non-real sector?
- **Idea** Use two positive three-path masks. Conjugate the second tag measurement independently.
- **Outcome** PROVED. GOL1. Opposite and equal orientations agree on every bare classical tag experiment.
- **Why it stops** This leaves coherent encoding unresolved.
- **Reopens if** A shared encoder couples the two sectors.
- **Where** [Sectors](../02-foundations/SECTORS.md).

### 039-495 — Free cubic response

- **Target** Can moving encoders erase a relative orientation?
- **Idea** Certify local projective readers by positive dual slacks. Use the reduced encoder Hessian to control the full envelope.
- **Outcome** PROVED. GOL2. Given GOF and GOL3 the free crossed optimum favors opposite orientations by a positive cubic term for sufficiently small v.
- **Why it stops** The analytic neighborhood is unquantified.
- **Reopens if** Finite visibility or different encoder resources are imposed.
- **Where** [Sectors](../02-foundations/SECTORS.md).

### 039-496 — Triangle assignments

- **Target** Which assignments survive through cubic order?
- **Idea** Enclose every ordered placement. Evaluate the two leading triples by nested commutators.
- **Outcome** NUMERICAL. GOL3. Only the two block orders of (12,3,4) and (15,0,7) lead and their positive-orientation cubic coefficients have opposite signs.
- **Why it stops** Only the chosen weights and pulse are certified.
- **Reopens if** A different graph or calibrated source is specified.
- **Where** [Sectors](../02-foundations/SECTORS.md).

### 039-497 — Trusted qubit reference

- **Target** What auxiliary dimension recovers the relative orientation?
- **Idea** Compare two binary regions. Resolve chordless loop products with one trusted qubit list.
- **Outcome** PROVED. GOL4. A qubit suffices and dimension one fails in general for the stated product diagnostic of pure tags.
- **Why it stops** Whole testing regions and tag access are assumed.
- **Reopens if** Finite error or a restricted experimental interface is specified.
- **Where** [Sectors](../02-foundations/SECTORS.md).

### 039-498 — Seven settings

- **Target** Can simple phase randomness realize both masks?
- **Idea** Match three moments with seven unit phase pairs. Erase intersector coherence with random signs.
- **Outcome** PROVED. GOM1. The seven-setting mixture realizes each triangle at v=1/4.
- **Why it stops** An actual circuit must keep the setting hidden.
- **Reopens if** Hardware data are available.
- **Where** [Finite sectors](../02-foundations/FINITE-SECTORS.md).

### 039-499 — Protected finite triangles

- **Target** Does the finite protected optimum split?
- **Idea** Price every ordered triple. Maximize over disjoint pairs with the second orientation transported.
- **Outcome** NUMERICAL. GOM2. The opposite-orientation protected ten-path optimum exceeds the equal one by between 361 and 608 parts per trillion.
- **Why it stops** The free encoder may sacrifice the fallback.
- **Reopens if** The fallback requirement changes.
- **Where** [Finite sectors](../02-foundations/FINITE-SECTORS.md).

### 039-500 — Protected resolution

- **Target** Does the protected contrast survive .0001 TV?
- **Idea** Compare binary mean uncertainty sets. Allow independent adverse shifts.
- **Outcome** NO-GO. GOM3. At .0001 TV the two protected success means cannot be guaranteed distinguishable.
- **Why it stops** Only success means are used.
- **Reopens if** Calibration is sharpened or observables change.
- **Where** [Finite sectors](../02-foundations/FINITE-SECTORS.md).

### 039-501 — Paired routing

- **Target** Can a paired mixer increase resolution?
- **Idea** Mix conjugate triples. Optimize all final readers and both allowed routings.
- **Outcome** NUMERICAL. GOM4. The selected paired mixer separates the two menu optima by more than .00070692.
- **Why it stops** A restricted menu is used.
- **Reopens if** The allowed mixers change.
- **Where** [Finite sectors](../02-foundations/FINITE-SECTORS.md).

### 039-502 — Electronic mask test

- **Target** Can the calibrated protocol resolve the contrast?
- **Idea** Charge gate and calibration. Test the stated threshold on independent trials.
- **Outcome** CONDITIONAL. GOM5. Under GOM5 the .625266 threshold needs at most 61 million independent launches per arm for .001 error per crossing.
- **Why it stops** Calibration is additional.
- **Reopens if** Measured laws or error bounds are available.
- **Where** [Finite sectors](../02-foundations/FINITE-SECTORS.md).

### 039-503 — Population penalty

- **Target** Can a smaller penalty retain resolution?
- **Idea** Compute the population loss. Search conjugate triples with a penalty limit.
- **Outcome** NUMERICAL. GOM6. The second mixer loses less than .001 in population score but gives only .00010568 to .00010570 contrast.
- **Why it stops** The search is not exhaustive.
- **Reopens if** Other controls are admitted or an upper bound is available.
- **Where** [Finite sectors](../02-foundations/FINITE-SECTORS.md).

### 039-504 — Alternative budget

- **Target** What calibration suffices for the second control?
- **Idea** Use .00002 TV plus the same gate. Test a midpoint cut.
- **Outcome** CONDITIONAL. GOM7. At GOM7 accuracy 7.3 billion trials per arm suffice for the alternative mixer.
- **Why it stops** Improved calibration is hypothetical.
- **Reopens if** Calibration evidence changes.
- **Where** [Finite sectors](../02-foundations/FINITE-SECTORS.md).

### 039-505 — Refinement

- **Target** What can one bit add at fixed coarse effects?
- **Idea** Factor each subeffect through the answer square root. Optimize its projector on the compressed difference.
- **Outcome** PROVED. GON1. Half the sum of the compressed trace norms equals the optimal pre-axis event contrast.
- **Why it stops** Finer effects must be physically accessible.
- **Reopens if** Only restricted refinements are allowed.
- **Where** [Joint sensing](../02-foundations/JOINT-SENSING.md).

### 039-506 — Joint support

- **Target** How can all possible readers be bounded?
- **Idea** Price two-arm success with a least favorable prior. Screen triples by their event cap.
- **Outcome** PROVED. GON2. The support problem reduces to weighted prices per protected layout. A dephasing mixture also bounds unrestricted success below .638712 for the specified pulse.
- **Why it stops** The free ceiling is loose.
- **Reopens if** A stronger encoder bound is available.
- **Where** [Joint sensing](../02-foundations/JOINT-SENSING.md).

### 039-507 — Protected sensing

- **Target** What sign accuracy survives sensing?
- **Idea** Enumerate all protected assignments. Certify five support values with primal effects and dual prices.
- **Outcome** NUMERICAL. GON3. A .006946 contrast costs at most 1.53e−10 in worst sign success relative to the best fixed protected reader.
- **Why it stops** The orientation is unknown and the fallback exact.
- **Reopens if** Different encoder resources are available.
- **Where** [Joint sensing](../02-foundations/JOINT-SENSING.md).

### 039-508 — One-bit prediction

- **Target** How many incident trials identify one fixed mask?
- **Idea** Center the event frequency between the two predictions. Charge both gate and TV.
- **Outcome** CONDITIONAL. GON4. The .03 design requires at most 72,842 independent trials for .001 error under GON4.
- **Why it stops** Calibrating the bit is required.
- **Reopens if** Calibrated counts or drift bounds are available.
- **Where** [Joint sensing](../02-foundations/JOINT-SENSING.md).

### 039-509 — Informative actions

- **Target** Can both specialized readers still reveal the environment?
- **Idea** Optimize at endpoint priors with a small event reward. Check both actions against both oracles.
- **Outcome** NUMERICAL. GON5. Each matched action loses below 3e−10 and each mismatch below 1e−5 against the respective ideal protected oracle.
- **Why it stops** Orientation must persist for feedback.
- **Reopens if** Other mask hypotheses are specified.
- **Where** [Joint sensing](../02-foundations/JOINT-SENSING.md).

### 039-510 — Learning during operation

- **Target** Can past flags control cumulative sign loss?
- **Idea** Choose the reader by centered past events. Sum conditional exponential tail bounds.
- **Outcome** CONDITIONAL. GON6. GON6 gives nominal expected shortfall below .46 plus 3e−10 per launch and calibrated matched-action regret below 11.
- **Why it stops** Needs uniform conditional reliability and fixed orientation.
- **Reopens if** A nonstationary or finite-control model is specified.
- **Where** [Joint sensing](../02-foundations/JOINT-SENSING.md).

### 039-511 — Both spectral signs

- **Target** When can a refinement add target information?
- **Idea** Subtract classical event contrast from the GON1 optimum. Test the four-word occupation PVM.
- **Outcome** PROVED. GOO1. Strict improvement requires and suffices that one compressed difference contains both signs. Complete two-mode occupation words admit none.
- **Why it stops** The output space is fixed.
- **Reopens if** A larger accessible system is specified.
- **Where** [Exact refinement](../02-foundations/EXACT-REFINEMENT.md).

### 039-512 — Exact optimal face

- **Target** Can every sign-optimal protected reader gain mask contrast?
- **Idea** Bound leakage by weighted dual slacks. Split one answer using a common test direction.
- **Outcome** NUMERICAL. GOO2. Every protected optimum has sector-resolved coarse contrast below .0004 and admits a sign-preserving split above .00666.
- **Why it stops** The instrument must permit redesign.
- **Reopens if** Actual analyzer effects or control limits are specified.
- **Where** [Exact refinement](../02-foundations/EXACT-REFINEMENT.md).

### 039-513 — Orbital bit

- **Target** Can the fixed Z2 coarse effects gain weakest-direction information?
- **Idea** Apply KF to cyclic orthogonal splits. Compare with the z score of the complete Zak parent.
- **Outcome** PROVED. GOO3. One quantum bit attains eta/3 while every classical Zak processing is capped by eta times a squared for the fixed orbitals.
- **Why it stops** This changes the physical analyzer.
- **Reopens if** The analyzer is constrained by a device model.
- **Where** [Exact refinement](../02-foundations/EXACT-REFINEMENT.md).

### 039-514 — Classical simulation distance

- **Target** How close can the old raw record come on the two basis states?
- **Idea** Bound a linear score by posterior bias. Clip that bias for a matching simulator.
- **Outcome** PROVED. GOO4. The sharp worst-input TV of simulating the proposed bit from the Zak parent on the two basis states is eta times h divided by four.
- **Why it stops** Two inputs only.
- **Reopens if** The full state ball is required.
- **Where** [Exact refinement](../02-foundations/EXACT-REFINEMENT.md).

### 039-515 — Orbital test

- **Target** Can the two-state simulation bound be tested?
- **Idea** Use independent hidden preparations. Score both labels including erasure after unblinding.
- **Outcome** CONDITIONAL. GOO5. Under GOO5, 4600 independent launches suffice per tested model for error below .001.
- **Why it stops** The analyzer and its calibration remain hypothetical.
- **Reopens if** An electronic realization or calibration record is available.
- **Where** [Exact refinement](../02-foundations/EXACT-REFINEMENT.md).

### 039-516 — Orbital cone

- **Target** What is the sharp information floor with bounded rail rotation?
- **Idea** Price the axial entry and transverse trace. Use two azimuths per bin or one on the plateau.
- **Outcome** PROVED. GOP1. The floor is eta times squared attained transverse radius divided by two under GOP1. Three settings suffice on the plateau.
- **Why it stops** Requires the specified rail interface.
- **Reopens if** A different interface or noise law is imposed.
- **Where** [Orbital action](../02-foundations/ORBITAL-ACTION.md).

### 039-517 — Reset pulse

- **Target** How long must a bounded line take?
- **Idea** Intersect forward growth with the backward endpoint bound. Saturate by reversing the command.
- **Outcome** PROVED. GOP2. The maximum area is twice the pole time times peak command times log cosh of the half-duration in pole units.
- **Why it stops** Signed commands and zero endpoint fields are assumed.
- **Reopens if** Command slew or a unipolar constraint is added.
- **Where** [Orbital action](../02-foundations/ORBITAL-ACTION.md).

### 039-518 — Orbital clock

- **Target** Can the extra bit reach the plateau within 100 ps?
- **Idea** Bracket both designs and two imperfect controls. Account for unresolved envelope overlap.
- **Outcome** NUMERICAL. GOP3. The ideal three-setting threshold is 89.8821 ps versus 120.8362 ps for the original full labels at the chosen controls.
- **Why it stops** Only mixing is timed.
- **Reopens if** A measured command envelope or transfer model is available.
- **Where** [Orbital action](../02-foundations/ORBITAL-ACTION.md).

### 039-519 — Continuous dephasing

- **Target** Does a fixed visibility capture dephasing during rotation?
- **Idea** Bound accumulated radial loss by polar travel. Support the squared response curve at isotropy.
- **Outcome** PROVED. GOP4. The resonant isotropic crossing gives the sharp instantaneous-drive threshold under pure dephasing.
- **Why it stops** Finite-pole equality is unproved.
- **Reopens if** An active finite pole is imposed.
- **Where** [Orbital action](../02-foundations/ORBITAL-ACTION.md).

### 039-520 — Damped clock

- **Target** What can finite response still guarantee?
- **Idea** Tune the amplitude continuously. Compare a norm floor with the instantaneous ceiling.
- **Outcome** NUMERICAL. GOP5. At 100 ps with 1 ns coherence and the GOP5 drive the fractional gain is above .07098 and below .25686.
- **Why it stops** Bounds do not coincide.
- **Reopens if** A sharper waveform or matching converse is supplied.
- **Where** [Orbital action](../02-foundations/ORBITAL-ACTION.md).

### 039-521 — Full orbital simulation

- **Target** How close can the original parent come on arbitrary orbital states?
- **Idea** Test z signs. Simulate the retained sign with the old bins and relabel.
- **Outcome** PROVED. GOP6. For the plateau bit the exact worst-state distance is eta times the axial response difference divided by two.
- **Why it stops** Allows simulators to change merged effects.
- **Reopens if** Exact coarse preservation by the simulator is required.
- **Where** [Orbital action](../02-foundations/ORBITAL-ACTION.md).

### 039-522 — Blind sign crossing

- **Target** How many incidents can reveal the plateau record?
- **Idea** Blind the preparation label and retain every miss. Charge a uniform calibration allowance.
- **Outcome** CONDITIONAL. GOP7. Under GOP7, 17000 ideal or 52000 specified noisy launches suffice for the sign crossing.
- **Why it stops** These counts exclude calibration.
- **Reopens if** A device or different validated tolerance is supplied.
- **Where** [Orbital action](../02-foundations/ORBITAL-ACTION.md).

### 039-523 — Polar comparison

- **Target** What bounds all axes with finite drive response?
- **Idea** Order backward polar histories. Prove concavity in squared components by differentiating both columns of the prefix propagator.
- **Outcome** PROVED. GOQ1. Each reachable axis lies radially inside the prefix curve with positive supporting weights in the stated range.
- **Why it stops** The outer curve permits delayed backward departure.
- **Reopens if** A different line response or dissipation law is imposed.
- **Where** [Damped pole](../02-foundations/DAMPED-POLE.md).

### 039-524 — Supremum and reset

- **Target** Can all randomized settings attain the supporting value?
- **Idea** Use the supporting line to bound the Fisher floor. Approximate the delayed segment by detuning and test equality at the junction.
- **Outcome** PROVED. GOQ2. The interior supremum is sharp without a common detuning cap and is not attained by bounded waveforms. The endpoint bound is attained.
- **Why it stops** No common detuning bound was imposed.
- **Reopens if** Detuning or switching resources are explicitly bounded.
- **Where** [Damped pole](../02-foundations/DAMPED-POLE.md).

### 039-525 — Resonant witness

- **Target** How close is a fully reset finite resonant pulse?
- **Idea** Bracket the prefix and shorter-pulse crossings. Use contraction to transfer a radius bound.
- **Outcome** NUMERICAL. GOQ3. The feasible 92.46485 ps pulse lies within .0001 percentage points of the 100 ps supremum at 1 ns coherence.
- **Why it stops** Uses the specified Markov model and interface.
- **Reopens if** The drive, registration or dephasing model changes.
- **Where** [Damped pole](../02-foundations/DAMPED-POLE.md).

### 039-526 — Critical coherence

- **Target** When can the six effects still be produced?
- **Idea** Compare full envelopes at ordered durations and rates. Test the transverse endpoint with interval integration.
- **Outcome** NUMERICAL. GOQ4. At 100 ps the coherence threshold lies in (240.43129,240.43132) ps. With 1 ns coherence the duration threshold lies in (80.738336,80.738337) ps.
- **Why it stops** Only the mixing clock is included.
- **Reopens if** Measured control and noise bounds are available.
- **Where** [Damped pole](../02-foundations/DAMPED-POLE.md).

### 039-527 — Damped sign prediction

- **Target** Can the resonant design distinguish classical Zak processing?
- **Idea** Retain the sign before independent relabelling. Bound the midpoint crossing with the calibration charge.
- **Outcome** CONDITIONAL. GOQ5. Under GOQ5 assumptions 27000 launches suffice for below .001 wrong crossing per hypothesis.
- **Why it stops** No hardware or calibration validation.
- **Reopens if** A calibrated interface or a different report-law tolerance is specified.
- **Where** [Damped pole](../02-foundations/DAMPED-POLE.md).

### 040-1 — Archive comparison for M1 and M4
- **Target** Does the archive preempt the difference-support equivalence or its witness?
- **Idea** Screen all snapshot titles and abstracts with positive controls. Compare selected TeX sources by their hypotheses and quantifiers.
- **Outcome** OPEN. No equivalent found in the inspected passages of the first screen.
- **Why it stops** The snapshot ends in December and the source index in November 2026. The screen is lexical.
- **Reopens if** A citation search, alternative terminology or later records provide further coverage.
- **Where** [Archive screen](../03-research/phase-040-publication-audit/bibliography/)

### 040-2 — Recovery certificate
- **Target** Does optimized counter gain control worst-case two-state recovery error under M1?
- **Idea** Bound the rotation gain by the off-block squared norm. Append the common marginal and apply the mixed-state perturbation bound.
- **Outcome** PROVED. PA1 bounds recovery error between half the full gain and the square root of 32 times counter gain divided by efficiency and contrast.
- **Why it stops** Constants need not be optimal. The initial smaller prefactor lacked justification.
- **Reopens if** A sharper perturbation estimate or an adversarial counterexample becomes available.
- **Where** [Proof](../03-research/phase-040-publication-audit/RECOVERY.md)

### 040-3 — Adversarial test of the recovery certificate
- **Target** Can the fixed append-channel bound in 040-2 have coefficient one, and does its proof require an optimized receiver?
- **Idea** Reopen 040-2 using a three-mode counterexample supplied by independent review. Evaluate the witness at the larger residual and its exact maximizing angle.
- **Outcome** PROVED. Any uniform append coefficient is at least 1.5 and one covariance-designed pair suffices for the certificate.
- **Why it stops** The append channel need not minimize recovery error. Designing the modes assumes calibration.
- **Reopens if** A tighter universal bound or a calibrated error model becomes available.
- **Where** [PA2 and PA3](../03-research/phase-040-publication-audit/RECOVERY.md)

### 040-4 — Citation update and Dirac comparison
- **Target** Does the updated citation graph in 040-1 supply an exact two-mode retention theorem?
- **Idea** Compare the four-seed union with the archived titles and DOIs. Trace the closest local discrimination result back to its covariance bound and screen the Nature experiments by task.
- **Outcome** OPEN. Six unmatched records among 101, with an asymptotic occupation witness in Lin and no exact equivalence identified in the inspected material.
- **Why it stops** Abstract and title coverage is incomplete evidence for absence of an equivalent theorem.
- **Reopens if** A later citation or full-text overlap identifies a comparable finite-error or exact retention claim.
- **Where** [Comparison](../03-research/phase-040-publication-audit/bibliography/)

### 041-1 — Fixed detector and fixed average
- **Target** Are the unconditional state and accessible detector sufficient for binary recovery?
- **Idea** Rotate the signed contrast at fixed spectrum and average. Optimize every decoder and check the joint frontier for two orthogonal requests.
- **Outcome** PROVED. One direction is invisible while another has normalized advantage one over the square root of two. The two-request region is the positive quarter disk.
- **Why it stops** A normalized trace on two-dimensional effects does not directly supply the infinite-system construction.
- **Reopens if** A replacement normalization gives an analogous representation for the infinite experiment.
- **Where** [SG1 and SG2](../03-research/phase-041-signal-geometry/FINAL-MEMO.md)

### 042-1 — Average-state positive splitting
- **Target** Does a trace-free positive split characterize delayed binary scores?
- **Idea** Replace the trace normalization in 041-1 by the cyclic vector of the common average. Represent contrasts in the commutant and require the split to extend over the full access commutant.
- **Outcome** PROVED. CG1, CG2 and CG4 give the exact closed region, preparation determinant, qubit disk and binary restriction test.
- **Why it stops** The CAR equality calculation still uses a specialized rotation witness.
- **Reopens if** A quantitative extension obstruction predicts a second-request penalty.
- **Where** [Proof](../03-research/phase-042-conditional-gram/FINAL-MEMO.md)

### 042-2 — Discarding extension constraints
- **Target** Can the contrast Gram inequality and conditional Pauli norm test replace the full split?
- **Idea** Keep the two Pauli tasks of 042-1. Limit the physical detector to scalar effects while retaining the same contrast moments.
- **Outcome** NO-GO. CG3 permits fictitious disk-boundary moments although actual scores vanish.
- **Why it stops** The vector state on the enlarged commutant admits only proportional positive parts.
- **Reopens if** Additional constraints enforce positive extension to the access commutant.
- **Where** [Counterexample](../03-research/phase-042-conditional-gram/FINAL-MEMO.md)

### 043-1 — Tangent for delayed transverse requests
- **Target** What secondary gain per primary loss can one obtain on a fixed captured pair?
- **Idea** Resolve the access split of 042-1 by charge and use the Gram disk on the remaining sector. Majorize the gain pointwise and balance a rare outcome by perturbing the poles.
- **Outcome** PROVED. CS1 gives the sharp finite slope for nonzero secondary bias below contrast and exhibits a divergent unbiased case.
- **Why it stops** Transverse axes and fixed capture are essential to the calculation.
- **Reopens if** A nonorthogonal or higher-sector comparison becomes necessary.
- **Where** [Derivation](../03-research/phase-043-counter-slope/FINAL-MEMO.md)

### 043-2 — Matched basis control and electron slope
- **Target** Does randomizing passive bases exhaust the tangent in 043-1?
- **Idea** Impose antipodal effects and evaluate the two branches. Choose the second incident axis by the trace of the tilted transfer.
- **Outcome** PROVED. CS2 gives a strictly smaller basis slope in the stated regime. CS3–4 specialize the comparison under the receiver assumptions.
- **Why it stops** The dilation calls for a third output and the electron values are numerical.
- **Reopens if** A different receiver budget or calibration interval is supplied.
- **Where** [Prediction](../03-research/phase-043-counter-slope/FINAL-MEMO.md)

### 044-1 — Finite separation under calibration bounds
- **Target** Does a three-effect receiver beat every basis mixture at finite primary loss?
- **Idea** Reopen 043-2 on a fixed parameter box and weight ratio eight. Tune rational directions on the model and certify the frozen setting by vertex bounds.
- **Outcome** PROVED. The weighted success gap exceeds 0.0001117 throughout the stated box at fixed capture.
- **Why it stops** The required calibration has not been observed and the comparator keeps the third rail idle.
- **Reopens if** Calibration data or an expanded comparator changes the test.
- **Where** [Proof and protocol](../03-research/phase-044-finite-witness/FINAL-MEMO.md)

### 045-1 — Residual Gram test on enlargement
- **Target** Can a coarse optimal decision detect the two off-block columns through its residual forms?
- **Idea** Apply a positive sandwich perturbation to a finite decision. Use the zero row of the residual on the idle outcome to select two physical transfers and compare opposite angles.
- **Outcome** PROVED. PW1–4 give exact optimality, the two-mode criterion without invoking M1 and a signed angular response identity.
- **Why it stops** The universal preparation embedding alone restates positivity. An assessment of additional coupled content remains open.
- **Reopens if** A quantitative bound ties residual curvature to competing requests beyond known optimality conditions.
- **Where** [Derivation](../03-research/phase-045-positive-witness/FINAL-MEMO.md)

### 046-1 — Residual price of a late request
- **Target** Is the marginal secondary gain per primary loss fixed by residual positivity?
- **Idea** Reopen 045-1 by combining two payoff lists at their lexicographic endpoint. Test the singular diagonal of the resulting positive forms and bound the off-diagonal by effect positivity.
- **Outcome** PROVED. RS1–3 give an exact order formula, the two biased slopes and a sharp square-root law at the tie.
- **Why it stops** The price formula assumes an attained endpoint and the asymptotic coefficient uses a two-dimensional sector.
- **Reopens if** A larger-sector model yields a different singular coefficient.
- **Where** [Proof](../03-research/phase-046-residual-slope/FINAL-MEMO.md)

### 046-2 — Rotating the secondary source
- **Target** Can the tie of 046-1 yield a finite response change at the electron receiver?
- **Idea** Rotate one rail axis while holding the capture fixed. Compare the finite-loss projective lower bound with the original all-POVM upper bound.
- **Outcome** CONDITIONAL. Under RS6 calibration the success increments differ by more than 0.000995 at primary advantage loss 0.00001.
- **Why it stops** The two tasks have different encoded axes. Calibration and experimental uncertainty remain unverified.
- **Reopens if** A measured calibration set or a finite statistical error model is available.
- **Where** [Protocol](../03-research/phase-046-residual-slope/FINAL-MEMO.md)

### 047-1 — Scaled sector effects
- **Target** Which secondary couplings give singular gains for invertible finite primary contrasts?
- **Idea** Reopen 046-1 on arbitrary finite sign spaces. Rescale the opposite diagonal and cross blocks of each positive effect, then normalize the limiting construction.
- **Outcome** PROVED. ST1–2 determine the coefficient and show that a finite price is equivalent to cross coupling only between equal strict secondary signs.
- **Why it stops** The compactness estimate uses a primary spectral gap and finite dimension.
- **Reopens if** A gapless example or uniform limit replaces that estimate.
- **Where** [Proof](../03-research/phase-047-sector-transition/FINAL-MEMO.md)

### 047-2 — Supporting line at a qubit tie
- **Target** Is the RS3 lower curve exact near zero loss?
- **Idea** Use the projective pair identified in independent review. Test both unused decisions by two determinants.
- **Outcome** PROVED. ST3 attains the exact frontier under its displayed price condition.
- **Why it stops** A nonzero diagonal mistuning can break this support test.
- **Reopens if** A calibrated detuning range is supplied for the exact support question.
- **Where** [Proof](../03-research/phase-047-sector-transition/FINAL-MEMO.md)

### 048-1 — Weakly encoded finite-energy sectors
- **Target** Can a gapless primary contrast yield sharp exponents beyond the finite-dimensional classification?
- **Idea** Reopen 047-1 using paired orthogonal flags with polynomial masses. Optimize each block at a fixed price and transform the tail sum back to a regret frontier.
- **Outcome** PROVED. Every exponent strictly between zero and one occurs at fixed average state and finite second energy moment.
- **Why it stops** The detector can resolve arbitrarily many sectors and the encoding profile varies between exponents.
- **Reopens if** A specified resolution constraint or different encoding restricts the attainable tails.
- **Where** [Proof](../03-research/phase-048-spectral-tail/FINAL-MEMO.md)

### 049-1 — Joint transfer and variance certificate
- **Target** Can a common spectator turn two angular tests into a lower bound on full information loss?
- **Idea** Apply the Gram bound to both normalized Jordan parts and combine the transfers in one corner. Check the same bound by constructing compatible effects.
- **Outcome** PROVED. TVB1–3 bound full loss and recovery error using a phase-sensitive two-column term.
- **Why it stops** The full joint effect can require three-mode access. Priority is unverified.
- **Reopens if** A sharper corner optimization or a constrained realization is available.
- **Where** [Proof](../03-research/phase-049-transfer-bound/FINAL-MEMO.md)

### 050-1 — Charge-conditioned addition
- **Target** Can two tilted tests share a spectator and add both gains exactly?
- **Idea** Reopen 049-1 by resolving the three-mode corner into disjoint charge sectors. Rotate each sector separately and test whether one passive basis suffices.
- **Outcome** PROVED. CT1–2 add fixed-decoder gains and compute the exact three-mode corner.
- **Why it stops** Charge control exceeds a generic passive basis. CT4 requires calibrated preparations.
- **Reopens if** A receiver with limited charge control imposes a different comparison.
- **Where** [Proof](../03-research/phase-050-charge-transfer/FINAL-MEMO.md)

### 050-2 — Exhaustion by one spectator
- **Target** Is optimizing the CT2 corner over a single spectator exhaustive?
- **Idea** Factor two four-mode hypotheses into even pairs. Compare the exact row norms with the best common mode.
- **Outcome** NO-GO. CT3 gives a strictly larger full corner norm.
- **Why it stops** The two independent spectator directions cannot both be resolved by the same three-mode restriction.
- **Reopens if** A rank restriction on the coupling or extra readout modes are imposed.
- **Where** [Counterexample](../03-research/phase-050-charge-transfer/FINAL-MEMO.md)

### 051-1 — Restricted Gram partitions
- **Target** Can the actual preparation Gram kernel also describe compatible decisions and their access restrictions?
- **Idea** Partition the form on a dense vector family and retain commutant identities. Evaluate the sharp support for two fluctuation signs and apply the supporting test to the CAR pair.
- **Outcome** PROVED. AK1–4 give a common feasibility theorem, the canonical support function and the restricted retention test.
- **Why it stops** Full coherent access is needed for unrestricted attainability. Branciard and GNX1 already control the two-sign arc.
- **Reopens if** Another access restriction or a non-equivalent prediction changes the comparison.
- **Where** [Proof](../03-research/phase-051-access-kernel/FINAL-MEMO.md)

### 051-2 — Energy distribution control
- **Target** Can the two coherent tests in 051-1 be compared at identical kinetic energy laws?
- **Idea** Adjust the spatial width to hold momentum scale fixed. Compare the odd interference terms on energy shells and construct the common bisector reader.
- **Outcome** PROVED. AK5 preserves every kinetic energy probability while changing the accessible sign score at a common width ceiling. AK6 is conditional.
- **Why it stops** Spatial widths and relative signal angles differ and laboratory calibration is absent.
- **Reopens if** A calibrated preparation fixes a stronger resource constraint.
- **Where** [Control and rejection rule](../03-research/phase-051-access-kernel/FINAL-MEMO.md)
