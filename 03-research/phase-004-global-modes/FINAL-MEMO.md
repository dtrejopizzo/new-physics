# Phase 004 decision — CLOSED

2026-12-12 · [Question and criterion](README.md) · [Second milestone](../../05-meta-and-planning/04-GOAL.md)

## Record check

Reviewed the [design](DESIGN.md), [routes 004-1 through 004-10](../../05-meta-and-planning/ROUTES-INDEX.md), [claim ledger](../../05-meta-and-planning/CLAIMS.md), [source screen](bibliography/), [accepted and rejected calculations](experiments/) and the [reference manuscript](../../04-papers/01-two-mode-discrimination/main.pdf). This memo collects the results already derived for the admitted resource class. The manuscript and phase 003 remain unchanged.

## Answer

**PROVED G1–G5.** Yes. The optimum is attained. It strictly beats the best strategy that keeps either individually optimal occupation. For the particular matched pair in (14) of Paper 01, let $V_2$ denote the optimal total variation of the two four-word laws over all orthonormal pairs in the window. Let $V_{\rm keep}$ denote the constrained value of (10) there. At common transmission $4/5$ and equal priors, the [global theorem](GLOBAL-THEOREM.md) and [bounds](GLOBAL-BOUNDS.md) yield
$$
 V_2=\eta d f_* > \eta d f_0=V_{\rm keep}.
$$
The two roots are defined by G3 and G2. Equations (5)–(7) give a finite parameter search and a converging error bound, including modes outside any truncation. The direct residual inequality (8) certifies a trial against every pair. The exact answer has no uncontrolled spectral cutoff.

**NUMERICAL G7.** [Outward enclosures](SPECTRAL-CHECK.md) put $V_2$ between 0.3374684247372617998 and 0.3374684247372617999. Retention gives 0.3297377233610763468 to 0.3297377233610763469. Success rises from about 66.486886% to 66.873421%, a gain of about **0.386535 percentage points**. The earlier illustrative gain of about 0.142 points was measured against the signal plane. Mixing these benchmarks would misstate the improvement.

**PROVED G8 using G7.** For the orientation that guesses + only on 10 there is one maximizing plane. To construct it, solve (6) at the optimal root, or refine (10) in [the spectral construction](SPECTRAL-CHECK.md) using the positive residual test. The given rational trial is within $1.8410\cdot10^{-12}$ in graph Hilbert–Schmidt norm. Normalize the listed generalized eigenvectors in the graph Gram metric. The second plane is obtained by conjugate reflection with exchanged labels. Keep phases and permutations physically equivalent. Both counters move.

## What determines the gain?

**PROVED G10.** Under these assumptions the matrix spectral measure of the sea on the two ordered signal lines, the difference amplitude d and loss suffice. Its first two moments expose the couplings to the complementary modes. Changing one missing graph column near the constrained optimum gains linearly through those couplings while paying a quadratic penalty. Both the signal alone and the separate time and energy densities miss that dependence. Simultaneous unitary changes of coordinates preserve it. A vacuum or admissible scalar background removes the gain. This addresses a specified binary decision with one electron added to a filled channel. It establishes neither a universal invariant of uncertainty nor joint sharp values or unrestricted state tomography.

## Controls and limitations

- **NUMERICAL G9.** [Independent checks](checks/) confirmed the rates on two grids, including all four outcomes, a flat null, label exchange, complex rotations and finite storage. Route 004-7 failed twice. A loose cap could not select the branch and a missing beta factor violated nesting. Both defects were corrected and [preserved](experiments/).
- **PROVED G11.** Bounded profiles are admissible in the stipulated passive channel. Phase winding at the window edges can demand arbitrarily rapid control. **CONDITIONAL G12 and G14.** The [prediction](ELECTRONIC-TEST.md) requires a calibrated source, time reference, reset, switching, charge detection, quasifree statistics and matched loss. It is prospective. No experiment was performed.
- **NO-GO G13.** The independent-count rival reproduces success. Connected counts discriminate that rival, subject to cross-talk calibration. They cannot rule out every correlated classical model.
- **OPEN.** Priority beyond the [screened works](bibliography/), external proof review, tolerance to departures from the ideal sea and performance with finite control resources. The central optimization remains DERIVED in the ledger.

## Next dependency

What minimum common switching budget lets a finite-speed receiver exceed even the unrestricted retained benchmark? A possible comparison uses orthonormal gates in $H^1_0(I)$ with dimensionless budget $T^2\sum_i\|g_i'\|_2^2\le B$. G11 implies some finite B suffices by approximation. It does not give the critical budget, an optimal tradeoff or a conversion to a measured control bandwidth. Fix the resource model and loss before starting that distinct question. The independent D1 position–momentum branch and full uncertainty program remain OPEN.
