# What a finite reference adds to an electron measurement

CLOSED · 12 December 2026 · [Phase record](README.md) · [Long-term objective](../../05-meta-and-planning/05-GOAL.md)

## Record check

Read the [scope and extensions](DESIGN.md), [theory audit](bibliography/PRIORITY.md), [electronic review](bibliography/ELECTRON-REVIEW.md), [claim ledger](../../05-meta-and-planning/CLAIMS.md) and [routes 007-1 to 007-12](../../05-meta-and-planning/ROUTES-INDEX.md). The results refer to two experiments using the same design of a reference consumed anew per incident particle. The temporal receiver sees four occupation words. The spatial one sees two modular pixels and three angular bins or a miss. The upstream operation resolves total charge coherently, corrects a known phase and can retain the sector. It leaves an additional population record. This distinguishes the experiment from a classical noisy clock.

## Decision

**PROVED FQ1–FQ6.** Compute from the prepared ladder and the record channel each branch's central probability w, population imbalance x and aligned coherence v. [Binary success](INSTRUMENT.md) is $1/2+V(p_0-1/2)$ with $V=\sum wv$, for every common downstream budget. [Optimal reconstruction](REFERENCE-PROFILE.md) uses two measures $\sum w\delta_x$ and $\sum wv^2\delta_x$. They determine the optimized least Fisher eigenvalue at the mixed centre in Bloch coordinates. This is an experimentally specified sufficient description. Minimality for arbitrary receivers is open.

**NO-GO FQ2a, FQ6a and FQ10–FQ11.** Averaging a one-electron covariance inside a determinant can give false double occupancy. Phase variance alone fails. Even matching the full canonical phase law, charge law and spectrum of the reference can leave identical temporal success and [twofold different spatial optima](COUNTEREXAMPLES.md). Another pair defeats separate histograms of coherence and imbalance. How much coherence is present *at a particular imbalance* matters.

**PROVED FQ7–FQ9.** At a support cap pure references dominate. With full labels at efficiency 4/5 the two maximizing references separate for every dimension at least three. If all tags are deleted after phase correction, the same sine state maximizes both. For a minimum required binary visibility $s<1$, all finite ladders together give the [full-record supremum](FRONTIER.md)
$$
 \sup_{V\ge s}\Lambda=
 \frac{c}{1+c}[\eta+(1-\eta)\min\{\eta c/(1+\eta c),1-s^2\}],
 \qquad c=\frac{27}{8\pi^2}.
$$
The high-visibility branch is a limit with growing support. Each fixed dimension has its own computable bound.

**PROVED FQ12.** For independently flagged retention r, including missed particles, the [exact partial-record envelope](PARTIAL-RECORD.md) beats the aligned untagged benchmark at some finite dimension iff $r>\eta/[1+(1-\eta)c]$. If no tags on misses survive, the gain over that benchmark is impossible. This particular improvement comes from an extra measurement record. It does not come from a change in the canonical commutator.

**NUMERICAL FQ13, FQ14 and FQ16.** [Outward intervals](ELECTRONIC-TEST.md) require at least 14 or 20 levels to beat the original retained benchmark or reach the half-gain target, respectively, with unrestricted finite pole speed. Pulse C at 112 GHz and 100 ps needs 17 or 31. A 161-level witness meets both the temporal midpoint and the spatial benchmark with 80 percent retention on hits and misses. [Independent integration](INDEPENDENT.md) exercises mixed references, erasures and all the outcomes. No finite quadrature replaces a converse.

**CONDITIONAL FQ15.** With calibrated conversion, a five-level pair predicts a selected sector contrast about 0.0441 versus 0.0221, with equal contrasts upon summing all sectors. A [matched control test](ELECTRONIC-TEST.md) bounds allowable errors. The reference preparation, pulse line, clock and record are separately supplied. No microscopic conversion speed, measured Fisher improvement or experimental confirmation has been established.

## Limits and next dependency

**CITED FQ0 and FQ7a.** Sine optimization, the block structure, adjacent harmonic averages and classical affinity inequalities have precedents. Priority of the constrained joint laws remains OPEN. The project has no demonstrated universal law. One binary decision on a single electron and tomography on independent copies are different statistical tasks.

**OPEN.** Test a continuous canonical pair next. For a covariant position–momentum observation, can a symplectic invariant of calibrated added noise predict the best displacement inference, first for Gaussian noise and then at fixed covariance outside that class? Demand a reduction to the known compatibility criterion, a matched non-Gaussian rival, and a physical reference and measurement cost. Distinguish state discrimination, measurement error and disturbance throughout. A sharp failure would identify missing information before any broader structural claim.
