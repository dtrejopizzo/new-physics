# What joint noise geometry can predict

CLOSED · 12 December 2026 · [Phase 008](README.md) · [Active objective](../../05-meta-and-planning/05-GOAL.md)

## Record check

Rechecked the [design and dated extensions](DESIGN.md), [routes 008-1 to 008-14](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [inference comparison](bibliography/INFERENCE-REVIEW.md), [marginal and tomography review](bibliography/CALIBRATION-REVIEW.md) and [electronic comparison](bibliography/MEASUREMENT-REVIEW.md). This is a one-electron Bayesian displacement problem on the line. The shift is a classical parameter of the preparation. The instrument is a gain-calibrated covariant measurement with a fresh auxiliary and no label disclosing its preparation.

## Decision

**PROVED CN1–CN2.** In one canonical mode the covariance ellipse with quadratic radius squared two has physical area $2\pi\sqrt{\det V_{\rm phys}}$. The [Gaussian compatibility threshold](CANONICAL.md) is $\pi\hbar$ with unit gain and the stated correlation convention. **NO-GO CN2a.** Prescribed marginal noise shapes can prevent compatibility above this threshold.

**PROVED CN3–CN5.** For a displaced ground packet with isotropic Gaussian prior variance s per scaled coordinate, independent click probability $\eta$ and optimal joint estimate, the [exact per-incident squared risk](RISK.md) is
$$
 R_\sigma(s)=2s-\eta s^2\int|\nabla\log m_s|^2m_s,
$$
where $m_s$ is the joint click density averaged over that prior. It is computable from the probe and seed before observations. The Gaussian seed maximizes the optimal error at fixed covariance. The centred vacuum seed uniquely attains the global minimum among these receivers. At a fixed positive isotropic mean excitation that minimum is a limiting infimum if the maximum level is unrestricted.

**PROVED CN7.** No function of the covariance ellipse, even supplemented by **any finite prescribed set of complete quadrature laws**, moments through any fixed finite order, spectrum and full oscillator populations, can predict the error on this class. [The same matched pair](FINITE-CALIBRATION.md) separates at all positive prior variances and any positive click efficiency. The finite matrices are constructed below any positive mean excitation cap, with a maximum level growing with the calibration list. **NO-GO CN6.** Reflection of the entire seed alone preserves the risk. The construction flips a disjoint part of the coherence.

**PROVED CN8 and CN14.** With highest level D, D+1 directions identify the full seed. Without a hard cutoff a [uniform approximation guarantee](APPROXIMATION.md) still follows with a mean-energy ceiling and independent sharp calibration samples. The strict obstruction is to exact inference from those data. It does not imply a large residual error for dense sampling.

**PROVED CN9–CN10 and CN12.** An [explicit four-level pair](PAIRED-SEEDS.md) supported at 0, 1, 4 and 5 has identical complete position and momentum noise, hence identical corresponding marginal observables on every input. At every positive prior variance one joint receiver strictly outperforms the other. The advantage persists when recording [eight angular sectors](INDEPENDENT.md) with any positive outer radius and a grouped overflow. **NO-GO CN12a.** Grouping them into two signs loses the posterior direction.

**NUMERICAL CN11 and CN13.** At unit scaled prior variance and efficiency 4/5 the [certified difference](experiments/enclose8.txt) of continuous risks lies between 0.0176684136221 and 0.0176684136223. [Independent posterior quadrature](experiments/direct.txt) gives 1.60900895416 versus 1.62667736778. A thermal seed at this covariance gives 1.644444… and the unrestricted vacuum benchmark gives 1.2. The radius-four sector risks are about 1.884134 and 1.886827. None of these numbers is a probability of guessing a binary sign.

**CONDITIONAL CN15–CN16.** The [electron test](ELECTRONIC-TEST.md) maps a second transverse degree to the auxiliary under paraxial assumptions. On centred calibration packets the nominal signed mask averages differ by 0.26713. Resolving the small error difference directly requires a much stricter separate protocol. No calibrated device or experimental validation is claimed. The added control calculation prices a preparation with equal pulse norms and time-resolved populations, conditional on the required selective transitions.

## Limits and next dependency

**CITED CN0, CN3a, CN6a, CN7a and CN8a.** Dilation, Gaussian compatibility, coherent estimation, score identities, projection ambiguities and hard-cutoff tomography have strong precedents. Priority of the matched optimal risks remains OPEN. The comparison does not demonstrate simultaneous sharp position and momentum or a more fundamental law of quantum mechanics.

**OPEN.** The smoothed score answers one inference problem. The [time–energy sign experiment](../phase-004-global-modes/FINAL-MEMO.md) uses a different decision and a [finite-speed control map](../phase-005-detector-response/FINAL-MEMO.md). The [modular code](../phase-006-modular-reconstruction/FINAL-MEMO.md) and [recorded phase reference](../phase-007-finite-reference/FINAL-MEMO.md) depend on other contrasts. Test a single object defined from the calibrated effects and allowed preparations before choosing a loss. Require a matched prediction for these tasks, an operational equivalence test, and a separate challenge from two instruments with identical effects but different disturbance. A list of the answers or a change of notation is insufficient.
