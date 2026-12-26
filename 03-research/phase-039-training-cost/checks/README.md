# Counting checks

Read the [design](../DESIGN.md) and the [literature comparison](../bibliography/) first. This folder tests calibration budgets derived from the common encoder and previously certified response. Compare [the receipts](../experiments/).

From the phase directory, using Python 3.9 or later and the standard library, run

    python3 -I -S -B -W error checks/attacks.py
    python3 -I -S -B -W error checks/learn.py

1. [attacks.py](attacks.py) reuses the reviewed 035 [synthesis](../../phase-035-alphabet/checks/table.py) and [polynomial](../../phase-035-alphabet/checks/spectra.py) modules by hash. It checks the cross event, projected isometry constants and both conjugate windows. The independent rotation test was extended from time to position after checking the spatial normalization.
2. [learn.py](learn.py) checks the dual order, Gram transfer inputs, determinant products and training tails. Inputs are the hashed [QM3 covariance](../../phase-032-three-packets/experiments/marginals.txt) and [JXA2 response](../../phase-038-common-accuracy/experiments/common.txt). All certificate calculations are rational or integer. There are no stochastic seeds.

The [offline audit](../../../05-meta-and-planning/verify.py) copies only approved dependencies into each clean directory. The procedures compute finite-sample bounds without simulating or storing billions of launches.

## Refined finite-count checks

    python3 -I -S -B -W error checks/price.py
    python3 -I -S -B -W error checks/tighter.py

3. [price.py](price.py) uses the two 035 modules above and the [038 response](../../phase-038-common-accuracy/experiments/common.txt). It computes the spectral mask moments, weighted eight-center distortion, five simultaneous-rule obstructions and finite overlap bounds. The proof is in [OVERLAP](../OVERLAP.md) and [PRICE](../PRICE.md).
4. [tighter.py](tighter.py) takes the same two data inputs as the earlier learner and the 035 spectra module. It verifies panel interpolation, the two Fourier quadratic forms, all three covariance determinant tests and the total probability and TV margins in [CONCENTRATION](../CONCENTRATION.md).

The two additional drivers use Python 3.9 or higher, standard library only, rational and integer arithmetic. They accept only the pinned inputs and use no random sampling. Read the [receipt notes](../experiments/) for the tuning history.

## Simultaneous rules and the refined brackets

    python3 -I -S -B -W error checks/share.py
    python3 -I -S -B -W error checks/packing.py
    python3 -I -S -B -W error checks/angles.py

5. [share.py](share.py) uses both reviewed 035 modules and the [037 energy and time rows](../../phase-037-marginal-error/experiments/eight.txt). Read [SHARING](../SHARING.md) for the rejection residual, the change of response basis and the word variance experiment.
6. [packing.py](packing.py) uses the 035 modules, six directional masks defined by their midpoint signs, the numerical inputs from FCS5 and rational estimates of weighted testing error. Read [PACKING](../PACKING.md).
7. [angles.py](angles.py) uses the inputs of [tighter.py](tighter.py) with different quadrature weights, dual bounds and moments. It checks both the Haar tangent and all terms of the finite training risk from [DIRECTIONS](../DIRECTIONS.md).

All three drivers use the same Python 3.9 standard library conventions. No random seeds, runtime downloads or measured data enter the checked outputs. The printed lower and upper bounds are directional, with rounding specified beside each value. The [validation protocol](../SHARING.md) requires a separate sample.

## Probability consistency control

    python3 -I -S -B -W error checks/consistency.py

8. [consistency.py](consistency.py) reuses the same pinned sources as share.py. It checks the incidence inequalities on the six masks, the stable signs of the response inverse, the two packet mixtures and the certified displacement from the signed optimum. Use the same Python and isolation settings. Read [CONSISTENCY](../CONSISTENCY.md) before the [output](../experiments/consistency.txt).

## Joint bounds after 039-61

    python3 -I -S -B -W error checks/laws.py
    python3 -I -S -B -W error checks/coherent.py
    python3 -I -S -B -W error checks/paired.py

9. [laws.py](laws.py) reads the same pinned inputs as consistency.py plus packing.py for the final symmetric likelihood test. See [LAWS](../LAWS.md) for per-cell lower sums and transfer to independently chosen directions.
10. [coherent.py](coherent.py) uses the two 035 sources and packing.py. It checks the coherent state, the centered noise matrices, the six spectral masks and the adaptive lower test of [COHERENT](../COHERENT.md).
11. [paired.py](paired.py) uses the same sources and receipts as angles.py. See [PAIRED](../PAIRED.md) for the unequal schedule, clipping, signs of the exterior terms, determinant coefficients and failure ceilings.

Run from phase 039. Each is deterministic standard-library Python 3.9 with integer and rational arithmetic. Dependencies are local with exact digests. For isolated copies and the additional comparisons use the [project verifier](../../../05-meta-and-planning/verify.py).

## What a calibration word reveals

13 December 2026. After the preceding eleven checks, run these from phase 039.

    python3 -I -S -B -W error checks/auxiliary.py
    python3 -I -S -B -W error checks/words.py
    python3 -I -S -B -W error checks/loss.py
    python3 -I -S -B -W error checks/envelope.py

12. [auxiliary.py](auxiliary.py) uses exact rational arithmetic and integer roots to bound adaptive errors in the [control measurements](../DESIGNS.md). No external inputs.
13. [words.py](words.py) uses the pinned coherent and packing modules, the 035 table generator and an authenticated literal from the 038 [common table](../../phase-038-common-accuracy/checks/common.py). The generated matrices are checked against rational pure-state, symmetric-power and retained-reference witnesses in [WORDS](../WORDS.md).
14. [loss.py](loss.py) uses the same inputs except for the grouping. It computes matrix interval prices for [arbitrary encoders](../LOSS.md). Its counters and pivots are Python integers.
15. [envelope.py](envelope.py) uses the inputs of paired.py including spectra.py and both receipts. The reviewed [C kernel](gridcheck.c) takes a generated integer array over standard input and checks the full shell by exact comparisons. Its digest is verified by the caller and the [offline verifier](../../../05-meta-and-planning/verify.py). This check needs /usr/bin/cc with C11 and signed 128-bit integer support. The executable is built from the authenticated bytes in a private temporary directory, then removed. Read [the proof](../ENVELOPE.md) for all scales, arithmetic envelopes and exterior tails.

All four certificates are deterministic, using standard-library Python 3.9.6 and the indicated C compiler. The [receipts](../experiments/) are finite inequalities. The programs never generate fictitious electron data.

## Known pairs and simultaneous training costs

13 December 2026. Run from the phase directory in the following order. The four certificates use the Python 3.9.6 standard library, no random seeds, and no downloaded code. Pilot tuning and failures are recorded in the respective memos.

    python3 -I -S -B -W error checks/payoffs.py
    python3 -I -S -B -W error checks/finite.py
    python3 -I -S -B -W error checks/angular.py
    python3 -I -S -B -W error checks/signed.py

16. [payoffs.py](payoffs.py) loads the authenticated words.py and its pinned dependencies listed in item 13. It reads the common table as a literal. It verifies the 512 signs per knot, secant bounds, prices, joint inputs and endpoint information comparisons. See [FDB2–5](../FEEDBACK.md) for packet transfer and [FDO1](../ORDER.md) for the fixed measurement.
17. [finite.py](finite.py) uses rational powers, series and the endpoint constants already certified by words.py. No input files. See [FDF2–4](../FINITE.md).
18. [angular.py](angular.py) loads the authenticated loss.py, its pinned dependencies and the 035 table generator. Integer range updates check the full grid, and rational upper and lower bounds check the comparison in [FDJ4–5](../ANGULAR.md).
19. [signed.py](signed.py) uses the same two archived receipts, spectra.py and digest-checked C11 helper as item 15. It requires the same compiler and integer support. The two decoder calculations share the same shell and schedule. See [FDH1–7](../SIGNED.md) and [receipts](../experiments/).

## Response constraints and the shorter calibration schedule

Run from the phase directory with Python 3.9.6 and the standard library. The compiled checks use the compiler and signed 128-bit integer support described above. All four are deterministic. Read the throughputs and limitations in the [design](../DESIGN.md) before interpreting the [receipts](../experiments/).

    python3 -I -S -B -W error checks/frontier.py
    python3 -I -S -B -W error checks/segment.py
    python3 -I -S -B -W error checks/transport.py
    python3 -I -S -B -W error checks/trace.py

20. [frontier.py](frontier.py) reuses the pinned words.py chain including coherent.py, packing.py and the [035 table](../../phase-035-alphabet/checks/table.py). It compiles the reviewed and digest-checked [suffix.c](suffix.c) in a temporary directory using /usr/bin/cc in C11 mode. Allow about 87 MB for the triangular transition table alone at 2689 points. See [FEP1–4](../FRONTIER.md).
21. [segment.py](segment.py) authenticates frontier.py, uses the same dependencies and evaluates the endpoint and tangent comparisons in [FEP5–6](../FRONTIER.md).
22. [transport.py](transport.py) uses angular.py, its loss.py chain and the 035 table. The 8625 integers in [prices.txt](prices.txt) are fitted costs in millionths in bright cell order. They are inputs to the exact comparison in [FEJ3–4](../TRANSPORT.md). No observed frequencies are required.
23. [trace.py](trace.py) uses the two fixed receipts and spectra.py as in item 19, and authenticates [gridcheck.c](gridcheck.c) before compiling. [FEH1–6](../TRACE.md) gives the schedule, shifts, tail bounds and finite sampler argument. The check certifies bounds without allocating the sampler tables.

## Common drift, polynomial bounds, markers and different probes

Run these four deterministic Python 3.9.6 checks in the phase directory. They archive exact model calculations in [experiments](../experiments/). See [the design](../DESIGN.md) for the separate pilot searches.

    python3 -I -S -B -W error checks/split.py
    python3 -I -S -B -W error checks/polynomial.py
    python3 -I -S -B -W error checks/flags.py
    python3 -I -S -B -W error checks/alternative.py

24. [split.py](split.py) checks [FFT1–3](../SPLIT.md) with the radii already certified by angular.py and transport.py. No input files or compiler.
25. [polynomial.py](polynomial.py) reads the same pinned receipts, spectra.py and C11 helper as trace.py. The test of the smallest eigenvalue uses a lower bound of 43. The polynomial coefficients are fixed integers. See [FFP1–4](../POLYNOMIAL.md).
26. [flags.py](flags.py) reads the hashed 037 eight and 038 common receipts and the literal grouping in common.py, then uses the pinned 035 table.py and spectra.py routines. It evaluates the two event matrices, empty-cell construction, fixed table and finite testing inequalities in [FFA1–7](../FLAGS.md). Standard library only.
27. [alternative.py](alternative.py) reuses the same reviewed dependency chain as segment.py, including suffix.c. It resets the mixture weights in a private instance of frontier.py. The two endpoint certificates include the clipping correction in [FFB2](../ALTERNATIVE.md).
28. [volume.py](volume.py) checks the six transverse contrasts, a 36-angle drift certificate and the posterior bound in [FGL1–4](../VOLUME.md). Run `python3 -I -S -B -W error checks/volume.py` from the phase. The inputs are the same table and spectra as in coherent.py and the pinned packing and coherent routines. No random samples or compiler.

29. [region.py](region.py) and [cover.c](cover.c) implement the [packet and assignment cover](../REGION.md). Run `python3 -I -S -B -W error checks/region.py` from the phase. Inputs include coherent.py, packing.py and the pinned table.py and spectra.py used in 035. The driver builds the reviewed C11 source in a temporary directory with /usr/bin/cc, requires signed 128-bit arithmetic and sends integer data on standard input. No network or random draws.
30. [endpoint.py](endpoint.py) checks the scalar consequences of the region moment and word bounds for [FGD3–5](../ENDPOINT.md). Run `python3 -I -S -B -W error checks/endpoint.py`. It takes the bounds as constants. Verify the region receipt separately.
31. [geometry.py](geometry.py) checks [FGL5–7](../GEOMETRY.md) with volume.py and the pinned table dependencies above. Run `python3 -I -S -B -W error checks/geometry.py`.
32. [margin.py](margin.py) checks [FGL8–9](../MARGIN.md) with the same dependency chain. Run `python3 -I -S -B -W error checks/margin.py`. The last three checks use only Python and the listed local files.

33. [centers.py](centers.py) uses the [fixed integer witness](centers.txt) with geometry.py and the dependencies of item 31. Run `python3 -I -S -B -W error checks/centers.py` from the phase. Each line of the witness specifies six integers for one bright cell in the original order. Read [FGL11](../CENTERS.md) for scales, optimization used for discovery and the exact check. Do not replace the witness with the output file of the same name in experiments.
34. [windows.py](windows.py) and [windows.c](windows.c) verify the two sign conventions, two extreme-score covers, two individual-window covers and two midpoint moment covers of [FGW1–5](../WINDOWS.md). Run `python3 -I -S -B -W error checks/windows.py`. Use the reviewed region.py and its pinned Python sources. The C11 helper requires signed 128-bit integers and is compiled in a temporary folder. Up to four independent processes compute the trees using integer arithmetic.
35. [tighten.py](tighten.py) checks the [finite decision constants](../TIGHT.md) using the window and region hypotheses. Run `python3 -I -S -B -W error checks/tighten.py`. This scalar check uses the standard library and no simulations. The last line is a hypothetical test only.

36. The last six trees of [windows.py](windows.py) now also cover all three packet charts at both signs, with the same dependencies and command as item 34. [quartic.py](quartic.py) and [quartic.c](quartic.c) cover fourth moments at the midpoint. Run `python3 -I -S -B -W error checks/quartic.py` with the same packet sources, signed 128-bit integers, overflow traps and three worker processes. See [FGH1–2](../GLOBAL.md).
37. Run `python3 -I -S -B -W error checks/full.py` for the [rational risk sums](full.py). This uses the original endpoint and free bounds as inputs. See [FGH3–7](../FULL.md).
38. Run `python3 -I -S -B -W error checks/triplet.py` for [two schedules and the paired control](triplet.py) in [FHT1–6](../TRIPLET.md). Same pinned 032 marginal and 038 common receipts, 035 spectra and [C grid](gridcheck.c) as polynomial.py. No external packages, network access or sampling. The separate [spin example](../../../02-foundations/INTERNAL-RECORDS.md) has rational checks inside the project verifier.

39. Run `python3 -I -S -B -W error checks/columns.py` for the [raw rows and spectral masks](columns.py) in [FGU1](../COLUMNS.md). Same pinned inputs as [volume.py](volume.py). No new tables.
40. Run `python3 -I -S -B -W error checks/radial.py` for the [prior comparison and two-row control](radial.py) in [FGU6–7](../RADIAL.md). Standard library only. Both checks use exact arithmetic. The separate [cross-task program](../../../02-foundations/cross.py) belongs to the shared definitions.

41. Run `python3 -I -S -B -W error checks/capped.py` for the [two-row comparison](capped.py) in [FHL1–2](../ALL-ANGLES.md). Standard library only.
42. Run `python3 -I -S -B -W error checks/ellipsoid.py` for [the real drift matrix](ellipsoid.py) in [FHL3–6](../ELLIPSOID.md). Uses the reviewed phase 035 table and exact arithmetic. Cross-task programs are listed in [foundations](../../../02-foundations/).
