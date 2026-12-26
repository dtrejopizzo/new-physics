# Finite response design

12 December 2026. Opening specification before analysis.

## Record check

Read the [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [brief](../../01-context/RESEARCH-BRIEF.md), [Paper 01](../../04-papers/01-two-mode-discrimination/main.tex), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [priority review](../phase-004-global-modes/bibliography/PAPER-02-PRIORITY.md) and [goal](../../05-meta-and-planning/05-GOAL.md). Searched the project and context for finite response, derivative budget, Dirichlet, Sobolev, amplitude ceiling, slew, first-order filter, bandwidth and response time. The earlier bounded transfer, sensitivity and spectral tail results supply inputs. They lack a cost for variation. [Opening screen](bibliography/) separates device calibration, orbital width, white-noise models and temporal selection.

## Frozen comparison

Use Paper 02 (20)–(23), a single species, one incident added electron, linear zero-temperature channel, time measured in the fixed edge-frequency frame, aperture of length T, equal label prior, two orthonormal complex gates, two empty storage levels, transmission $\eta=4/5$, optimal decisions on all four charge words. No other probes, adjustable carrier, feedback from the sample or repeated trials per decision. Distinguish the abstract receiver from a dot and from a laboratory calibration. The benchmark is the ideal optimum retaining either best line, irrespective of physical feasibility. Measure success above that value and at least halfway to the unconstrained global value using [the original enclosures](../phase-004-global-modes/experiments/certificate.txt). Compare with a feasible receiver on the same controls as well.

Use dimensionless time $s=t/T+1/2\in(0,1)$, dimensionless gates $\sqrt T\,g_i(t)$ and Dirichlet traces at both ends. The reference cost is their summed squared derivative norm, B. Report a two-sided continuum characterization including equality and possible plateaus. Price all complex quadratures relative to the same clock.

## Calibratable hypothesis

Take the passive input–output model of Paper 02 §9.2. Use zero storage Hamiltonian in this frame, no instantaneous internal rotations during capture, one complex coupling column $b(s)=\sqrt T B_d(t)$, and a stable unit-DC-gain first-order line
$$
 \theta b'+b=u,\qquad \theta=\tau/T>0,\quad b(0)=b(1)=0.
$$
Drive and coupling vanish outside the aperture. Both quadratures of both channels have the same response. Specify the input amplitude by its joint RMS ceiling $\|u\|_2\le 2$ over unit duration. This is a chosen normalized test resource, with no free impulse. It is not an experimental specification. Price any peaks, derive a coupling amplitude bound, and distinguish integrated from hard peak limits. A hardware claim needs a peak-compatible witness or explicit qualifications. Use a separate preparation/reset interval. Any offline inverse design must induce a causal response and pay the entire drive cost, including phase. Sweep the budget analytically where possible and challenge identification by changing line calibration. Give results conditional on this model at $T=100$ ps. Keep a transfer pole, a step rise time, RMS gate bandwidth, and charge readout duration distinct.

## Hypotheses, rivals and tests

1. A large gate derivative norm alone determines the circuit response. Test by holding the same realized gate while changing drive resources or transfer functions. A model-independent response requires uniqueness under all allowed calibrations.
2. The paper's advantage persists above a finite budget. Test finite constructive settings, the minimum-cost plane, the flat-sea and absent-signal nulls. Compare with an independently specified restricted receiver. Check the zero-trace boundary condition on any alleged retained mode.
3. A small truncation predicts the transition. Challenge it by complement bounds, orthogonality, loss of feasibility after projection and independent evaluation of all words. Prove convergence or a separate exact threshold characterization. Distinguish an infimum under strict gain from a minimizing pair at a weak threshold.
4. The same spectral data determine finite-resource performance. Test an unchanged ideal score with altered generator or clock. A counterexample must exhibit distinct achievable risks in the declared class.

## Evaluation order

First derive the causal map and continuum comparison. Record numerical algorithms, grid, precision, residuals and acceptance thresholds before their first runs. Require controlled bounds and at least one strict physical operating point with all resources costed, if attainable. Reject an unqualified electronics speed from uncalibrated gates. Preserve failed attempts. Specify systematic and independent shot margins, state the effect of model errors, and review priority before closure. External device data are comparators only. No experiment or fitted inputs.

## Evaluation protocol added before first pulse search

Use the first 64 normalized Dirichlet sines, fixed phase reference. Integrate the sea by the sine integral and the two aperture profiles by their degree 70 Taylor representations. Use interval integers at scale $10^{220}$ for the matrices, sine integral stopping after the first alternating remainder below $10^{-55}$ on the descending branch. Price the exact inverse capture conservatively by an analytic multiple of B. Test both time orientations. A binary64 deterministic projected gradient search, initialized from the restricted signal, uses penalties on B from $0$ through $10^{-3}$ against the 10-word probability difference, including scaled decades and optional refinement. Use the first two sines as an independently fixed comparator, optimizing the readout basis. No random seeds. Retain the grid and outcomes. Fit no physical data.

For acceptance round trial components to a fixed decimal grid, orthonormalize the exact result, propagate intervals through the four probabilities and derivative cost, require correct normalization, residual widths below $10^{-12}$ and a lower success endpoint above the required original upper benchmark. Test the flat sea by a score bound and the absent electron by equal words. A failed cutoff is inconclusive. Any subsequent sharpening of price, grid or precision must be identified as such. Treat a computed feasible point as an upper bound on threshold cost only. Test the continuum lower bound separately.

## Post-inspection change 1

The [64-mode run](experiments/pulses.txt) crossed the strict target but its highest witness missed the halfway target. No exclusion follows for that cutoff. Increase to 160 harmonics, scale $10^{340}$, 270 Machin terms, 1400 sine-integral terms available. Use 80 iterations per penalty and a narrower sweep in the vicinity of the observed loss, $0,1,2,3,4,5,8,10,15,20$ in units $10^{-6}$. Retain the rational pulse components for independent replay. Test 0.6675 as an additional margin, keeping both original targets unchanged. Bound physical pricing first by $4B$, then sharpen by enclosing the weighted derivative on each of 1024 uniform cells with the exact integrated density and derivative matrix. Monotonicity of the inverse cumulative storage matrix controls the first integral and a norm bound on each cell controls the cubic subtraction. Test both time orientations. Use conservative outward endpoints for engineering numbers.

## Post-inspection change 2

After obtaining [finite prices](experiments/price.txt), sharpen the practically evaluated lower bounds separately from the convergent net. Use the G5 quadratic majorant at the first two verified 160-sine frames and a tangent minorant to B. Keep the omitted derivative contribution above harmonic 160. Test multipliers equal to the search penalties times the graph determinant divided by $\eta d$. Take a slightly relaxed normalized threshold rounded down from G7. Enclose the full residual by its 160 coefficients and integration by parts on the omitted band, using the same integer precision as the wide search. Require positive curvature and an outward lower bound beating the two-sine floor. A failed test only rejects that certificate. Any change of cutoff or weighting will be recorded.

## Post-inspection change 3

The first dual run stopped at the first target on a nonpositive curvature test. Diagnostics gave $a,b,c$ about $0.26639,0.07128,0.15666$ so $ab-c^2<0$. With a factor-two Young bound separating the two columns the second target passed curvature, but the one-step band estimate lost 0.08485 and returned a useless B floor of about −3996. Neither attempt supplied an accepted bound. Keep the same raw test planes. Minorize the squared exterior product at a fraction of the original bivector, seeing 1 as the previous test. Cancel the residual above 160 with a derivative dual field and price its Gram by Parseval, computing coefficients 161 through 1280 and retaining the integration-by-parts remainder beyond. Use interval precision of at least $10^{30}$ on that additional band. Try dual fractions between 0.50 and 1 and price factors between 0.5 and 1.5. Test positive definiteness and useful improvement over $5\pi^2$.

## Post-inspection change 4

The first extended dual run reported provisional floors B = 344.40088 and 854.35900. Rejected before acceptance on proof review. The low residual used an extra signal projection after the high field had already canceled the omitted band. This would leave a term above the cutoff. Keep the full zY increment instead (finite support) and recompute with all other parameters unchanged. Supersede the corresponding C and frequency numbers as well. This change concerns only the converse.
