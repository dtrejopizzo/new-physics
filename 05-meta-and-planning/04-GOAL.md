# Second research milestone

**Milestone status** MET on 2026-12-12 · [Phase 004](../03-research/phase-004-global-modes/FINAL-MEMO.md) · Full program OPEN

The application goal was activated and confirmed complete on 2026-12-12. This record separates the scientific criteria from the live state of the application. The [full program](../README.md) has its own closing conditions.

## Question

Does a globally optimal pair of freely chosen measurement modes exist, and can it reveal strictly more information than the best pair retaining one individually optimal mode?

Use the frozen [Paper 01](../04-papers/01-two-mode-discrimination/main.pdf), especially equations (2), (10), (11) and (14), [phase 003](../03-research/phase-003-fermionic-readout/FINAL-MEMO.md) and the [current plan](01-PLAN-quantum-uncertainty.md#order-of-work). Read the root, [rules](../GUIDELINES.md), [assessment](02-STATUS.md), [routes](ROUTES-INDEX.md), [ledger](CLAIMS.md) and the last phase before selecting a method.

## Fixed comparison

Use one preparation per trial, equal priors, the two promised excess orbitals in (14), the same finite window, ideal zero-temperature chiral sea, time reference and two empty capture levels with identical efficiency $\eta=4/5$. Retain all four words. Vary both gates freely over orthonormal pairs in $L^2(I)$ and optimize the classical decision. The task concerns inference of the covariance sign. Keep the resource class fixed and distinguish any further hardware restrictions.

For the resulting word laws define
$$
 V_2=\sup_{\|g_1\|=\|g_2\|=1,\ \langle g_1,g_2\rangle=0}
 \frac12\sum_{b\in\{0,1\}^2}
 |p_+(b\mid g_1,g_2)-p_-(b\mid g_1,g_2)|.
$$
Compare $V_2$ with $V_{\rm keep}$ from Corollary 3 of the paper, optimizing over both choices of the first gate. Convert scores to success by $(1+V)/2$. The gain in Figure 1 is relative to the signal-space benchmark. Surpassing the plotted curve alone leaves this milestone OPEN.

## Completion tests

1. Give an exact global value or a rigorous computable characterization with converging lower and upper bounds and controlled error on the infinite complement. Prove attainment and characterize at least one optimal pair, or prove nonattainment and give a maximizing sequence.
2. Resolve strict improvement over the constrained optimum or prove equality. Local optimality, a single trial pair or an uncontrolled finite projection cannot settle the question.
3. Specify a quantitative electronic consequence, a rival explanation, validity limits and implementation costs at matched resources. Explain what is invariant and which broader conclusions remain unsupported.
4. Open phase 004 under the usual rules before analysis. Document the literature and equivalences, design, counterexamples, failed methods, proofs, independent checks and priority in English. Update indices, routes, plan, assessment and ledger. Run [verification](verify.py) and report in Spanish. Preserve the reference manuscript. No release or external communication.

## Disposition on 2026-12-12

1. [G1–G3](../03-research/phase-004-global-modes/GLOBAL-THEOREM.md) prove existence and prescribe the pair. [G4–G5](../03-research/phase-004-global-modes/GLOBAL-BOUNDS.md) give converging bounds and a global residual certificate.
2. G2 excludes both retained signs. [G7–G8](../03-research/phase-004-global-modes/SPECTRAL-CHECK.md) enclose the free and retained scores and establish uniqueness per orientation. Success gains about 0.386535 percentage points in the model.
3. [G10–G14](../03-research/phase-004-global-modes/ELECTRONIC-TEST.md) give invariant data, bounded controls, count tables, the product rival and a conditional test. Experimental validation, implementation budgets and universal claims remain open.
4. [Design](../03-research/phase-004-global-modes/DESIGN.md), [literature](../03-research/phase-004-global-modes/bibliography/), [failures and outputs](../03-research/phase-004-global-modes/experiments/), [ledger](CLAIMS.md), [routes](ROUTES-INDEX.md) and [offline audit](README.md) document the decision. No changes to Paper 01. No submission or external distribution.
