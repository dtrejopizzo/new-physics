# Common priors and switching dead time

## Record check

Reopen 737-4 by mixing sign experiments independently of the private frequency, and 737-3 with three paid changes. [Previous certificate](FOUR.md), [metadata limits](bibliography/README.md), [standalone check](checks/mix.py), [receipt](experiments/mix.txt). Prior candidates, weights, supports, quadrature refinement and overhead values were selected during exploration. These are sufficient comparisons. Priority OPEN.

## FBR7 · PROVED · Two separated windows

Keep the full FBR4 disk, known transfer, unknown stationary calibration and 100000 rested trials. The competitor draws one detuning independently of the parameter before any observations. All four pulse shapes can be chosen adaptively. Let B_i(I) denote the FBR5 lower certificate for the i-th decimal line in the check on interval I, counting from one. Use zero if the small-shift test fails.

Draw the first four-state prior with probability .203 and the second with probability .797. This distribution is independent of the seed. Revealing the component to the estimator can only reduce loss. Conditional on the seed the Bayes risk is therefore at least

    .203 B₁(I) + .797 B₂(I)

whenever the selected frequency lies in I. The weight is fixed before taking the minimum over intervals. Revealing other signs separately for the two component losses remains valid by FBR5. The mixture exceeds .01716 on each of the 30 cells of width .0001 covering [−.001,.001] and [9.999,10]. Thus the worst risk exceeds .01716 for any initial distribution on this disconnected set. Either endpoint 0 or 10 alone has mixture bound above .01718. Separately, the penultimate prior has bound above .01802 throughout [8,10] by 200 cells of width .01. These two statements use different priors. They cannot be combined by taking the union of their supports.

For arbitrary distributions with mass m on either set the corresponding lower bound scales by m by nonnegativity outside. In particular even 96% mass on [8,10] forces risk above .01729. This does not require restricting the remaining 4% of frequencies.

## FBR8 · PROVED · Time lost between setting blocks

Use the same four-setting affine estimator as FBR4 with updated click fractions. Recompute the nominal rows on 24000 aligned cells. The FDB1 midpoint proof gives overlap errors ≤21/24000², raw sea transform errors ≤7/24000² and load error ≤1/24000². For products multiply each transform error by at most 2.001, then multiply sea power error by at most 10/(2π). Including half the load error and the unchanged Taylor allowance leaves each coefficient error below 4·10⁻⁷. For the decimal moment step the smallest denominator is now 1/48000. Even 24000 additions with 10⁻³⁸ absolute error per bounded step and the larger division leave moment errors below 10⁻²⁷ (each weighted summand contains 1/24000). The FDB1 absolute amplification 4 exp(30) still leaves arithmetic error below 10⁻¹⁰. The FBR4 polygon and FBR5 comparison margins exceed 10⁻⁷. The refined no-delay risk is below .017022.

Define a slot as one full rested trial including ordinary reset. Charge b extra lost slots for each of three changes. The first setting is available at launch. No samples are taken during changes. Assume the same transfer after settling, without residual drift. Give the rival all 100000 slots. If counts n_i become m_i≤n_i in block order then variance trace grows at most by R=max n_i/m_i, and bias is unchanged. The FBR4 upper certificate before projection thus scales by at most R including the root-error allowance since R≥1. The checked integer schedules are

| Lost per change | Counts in FBR4 order | Upper risk | Rival lower bound |
|---:|---|---:|---:|
|200|28457, 33826, 29204, 7913|.01713|.01716 on the two windows|
|1300|27512, 32703, 28235, 7650|.01773|.01779 on any preset .02 interval by FBR5|
|1500|27341, 32499, 28058, 7602|.01790|.01802 on [8,10]|

All totals including delays equal 100000. These do not bound the maximum tolerable delay or give a switching time in seconds. No thermal, calibration drift or hardware feasibility inference follows.

## FBR9 · NO-GO · Convex averaging of this certificate bank

At the admissible point frequency 2 the largest of the 17 scalar FBR5 certificates returned by the check is below .00339. Hence no convex average of these particular lower certificates has uniform floor above .00339. This kills the proposed averaging proof over the whole band even at zero cost. It does not upper-bound actual Bayes risk, including that of the same priors without the oracle disclosures. A different common score or prior family is required. A second high-band proposal starting at 7.5 also failed to certify the target during exploration. FBR6 remains OPEN.
