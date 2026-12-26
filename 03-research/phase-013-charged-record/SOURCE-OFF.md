# How much background is unavoidable?

## Record check

12 December 2026. Follow-up to the high rate in [CM3](MIXED.md) and [CF4](INDEPENDENT-FLAG.md). Read [the design amendment](DESIGN.md), [CO1–CO2](ORDER.md), [ID14](../phase-009-information-disturbance/SECTORS.md), [the prior review](../phase-003-fermionic-readout/bibliography/PRIORITY.md) and [device comparisons](bibliography/PHYSICAL-REVIEW.md). Searched the project and original context for rank-one updates, trace distance, extra electrons, source-off controls and the Fermi projection. The source-on versus source-off decision is different from the equal-prior sign test.

**CITED CB0.** Bittel, Mele, Eisert and Leone, [preprint v3, p. 3, Theorem 1, (9)](../../00-references/fermionic-readout/2409.17953v3.pdf) bound the trace norm difference for mixed fermionic Gaussian states by half the trace norm of the Majorana covariance difference. A one-mode change of occupation by p changes one two-dimensional Majorana block by $2p$ times an antisymmetric orthogonal matrix. Thus the corresponding trace distance is at most p. An occupation measurement of the affected mode attains it. The elementary proof below also identifies the unchanged factor directly. Priority for this trace-distance observation is not claimed.

## CB1 · PROVED · a floor before optimizing any gates

Assume a finite passive memory with a fixed quasifree filled input, fixed initial vacuum losses, the one aperture of [JT1](../phase-012-joint-register/JOINT-TARGET.md) and no extra measurement port. For a pure incoming spinor c the stored covariance is $K+hh^*$, compared with K in its absence, where $h=Tc$. Let $p=\|h\|^2$. Rotate the stored modes so that h is supported on the first one. The change in the output density matrix in fermionic mode order is
$$
 p\big(|1\rangle\langle1|-|0\rangle\langle0|\big)\otimes\rho_{\rm rest}.
$$
Here $\rho_{\rm rest}$ is the restriction of the source-off state to all other modes. No independence between the first mode and the remainder is assumed. Indeed the expectations of normal-ordered monomials are the corresponding minors by the quasifree rule, zero at unequal creation and annihilation degree. They are unchanged unless index one occurs on both sides. In that case moving the first index to the front of each ordered set gives the matching cofactor sign. The change is p times the complementary minor, exactly as for the displayed operator. The signs follow also by testing the first occupation times an even monomial on the other modes. These monomials span the finite matrix algebra by expanding the vacuum projection in occupations. The difference has trace norm $2p$, including p equal to zero. Thus **every** final measurement and classical decoder on that memory changes any event probability by at most p. The optimal measurement for this particular comparison can depend on c. The bound holds for the common untuned receiver as well.

Assume the capture map on the aperture has operator norm at most $\sqrt\eta$, $\eta=4/5$. This follows from orthogonal modes of transmissions at most $\eta$, with any finite mode count. For the two-orbital aperture restriction J,
$$
 T^*T\preceq\eta J^*J=mI+d\cdot\sigma .
$$
Take the pure input of the smaller eigenvalue, $r=-d/\|d\|$ when $d\ne0$. Then $p\le m-\|d\|$. The target probability of any reported label on that preparation is $q(m-v\|d\|)$. Subtracting proves
$$
 \boxed{p_{\rm off}\ge \max\{0,\ q(m-v\|d\|)-(m-\|d\|)\}.} \tag{1}
$$
Equivalently maximize the difference of the two affine bounds over the Bloch ball. This gives the same expression since $qv\le1$. The needed weak input belongs to the **full promised code**. Testing only the two covariance signs does not justify this converse. The bound uses no empty veto or pole assumption. It even allows arbitrary final measurements on the fixed captured memory. It does not cover auxiliary information about emission, changing the input or the aperture, or an additional observed output with greater collection norm. Equality in the trace-distance step for a given input is possible. Saturation of the entire reported-law bound is open.

**NUMERICAL CB2.** The [outward calculation](experiments/mixed.txt) gives $\|d\|=0.3302941667591\ldots$, weak collection at most $0.1175203180266$ and
$$
 p_{\rm off}>0.28636504\qquad(q=1,\ v=0.133).
$$
In particular a proposed one-percent source-off requirement would force $q\le(0.01+m-\|d\|)/(m-0.133\|d\|)<0.316$. This example is a consequence of the full input law. One cannot repair a high off rate at full yield merely by adding passive counters.

## CB3 · PROVED · fixed-receiver dual certificate

For the actual MIXED receiver retain all seven charged words. Let $k_i$ now denote the integrated probability of any nonfailure label given word i. At the requested law $\sum k_i e_i=q(m,v d_x,v d_z,v d_y)$ and $0\le k_i\le1$. Every row vector $\ell$ therefore gives
$$
 p_{\rm off}\ge q\,\ell\cdot(m,v d_x,v d_z,v d_y)
    +\sum_{i\ne000}\min(0,s_i-\ell\cdot e_i).
$$
This linear lower bound only uses the totals. To search, set the y multiplier to zero by reflection. Enumerate three independent rows among 111, 110, the two reflected pairs averaged, and 001. Solve for equality in their costs and compare the resulting bounds. The triple 111, the 100/010 pair and 001 suggested the rounded rational vector $(944852,127188,-951423,0)/10^6$. The inequality requires no optimality of the search.

**NUMERICAL CB4.** At $q=1,v=0.133$, substitution into all seven raw intervals gives [a lower bound](experiments/mixed.txt) above 0.3781432. The simple grouped decoder gives an upper bound below 0.3813865 on the minimum for this receiver. Both numbers concern exact simulation before rounding. Consequently the chosen postprocessing wastes less than 0.00325 in absolute source-off probability relative to any admissible decoder at the same operating point. The weaker lower bound 0.28636504 in CB2 applies more broadly. Neither value measures the fraction of false labels among source-on reports.

## CB5 · CONDITIONAL · a finite electronic rejection test

Program [MIXED](MIXED.md) with 100 ps, a 112 GHz pole, transmission 0.8 on each original level and 0.497556 on the third. Require the same phase convention, independent trials, fresh empty levels, a sharp sea and negligible interactions, with separate charge readout and reset after the aperture. The common pole time is about 1.421 ps and its step rise about 3.12 ps. The highest sine is 105 GHz before the nonlinear drive transformation and finite window. No hard spectral cutoff, electrode calibration, measured charge confusion, device yield or laboratory observation is available.

Keep all raw counts and prepare, in blinded random order, the two original signs (positive preparation has negative covariance) and the same channel without the excess electron. At $q=1,v=0.133$ use [event A](../phase-012-joint-register/ELECTRON-TEST.md), covering the upper semicircle at 5.5 GHz and the lower semicircle at 15.5 GHz in energy divided by h. Include every mixing weight. Evaluate the target effect by JR15. Apply the four inverse forms of CY1 to its constant and v-scaled vector, then do the same for the integrated nonfailure effect. This gives the two sets of row probabilities. For each trial draw one uniform integer from zero to $2^{20}-1$. Below the first cutoff report A, between that and the second report another label category, otherwise report failure.

| Raw word | A cutoff | Any report cutoff |
|---|---:|---:|
| 111 or 110 | 395941 | 860959 |
| 100 | 358653 | 620355 |
| 010 | 228970 | 620355 |
| 001 | 391630 | 1046268 |
| 101, 011 or 000 | 0 | 0 |

[The interval calculation](checks/mixed.py) uniquely rounds each cutoff to nearest, so the digital discrepancy on each tested event is bounded by $2^{-21}$ per trial. The resulting [probabilities](experiments/mixed.txt) are

| Input | A | Any report |
|---|---:|---:|
| Positive preparation | 0.20869516 | 0.44781431 |
| Negative preparation | 0.19463351 | 0.44781431 |
| Source off | 0.16905417 | 0.38138629 |

A deliberately stringent specification is an independently bounded absolute bias of 0.00025 per displayed digital probability, including the source, nuisance electronics, charge misclassification and randomness. Take one million independent trials of each kind. Reject if any of the six frequencies differs from the digital prediction by more than 0.00226, or if any recorded 000 is assigned a label. The union bound on sampling excursions above 0.002 is $12e^{-8}<0.0041$ using the [earlier Bernoulli inequality](../phase-011-temporal-aperture/ELECTRON-TEST.md). This assumes the bias and independence conditions. Shared drift can invalidate the bound. Include the new pure direction of CB1 as a separate calibration control for the full-code claim and record its two occupation marginals and third charge, all coincidences and the raw empty word.

The predicted A contrast is about 0.014062. The test can separate it from zero. The contrast increment over a visibility of 0.1325 on this event is only about $5.29\times10^{-5}$ before digital rounding. This finite protocol cannot resolve that increment, and even perfect testing of a single binary event would not certify uniform simulation. To test the strict gap, calibrate the oriented raw effects on a spanning set of trusted inputs with simultaneous error regions, then recheck **all** row conditions over those regions. The inferred device and the mathematical certificates must be distinguished.

## CB6 · CONDITIONAL · a sufficient full-code calibration precision

This separate bound was added after inspection of the coarse event and its inadequate resolution. Keep the trusted incident code, stationary affine response and hard veto on recorded 000. Calibrate the four groups of CM3. The inverse taking $(1,v a)$ to the four coefficients at $v=0.133$ has maximum absolute row sum below 32 by the [certified rows](experiments/mixed.txt). Every nominal coefficient is between 0.0076 and 6 by its constant part plus or minus v times its gradient length. The integrated maximum is below 0.9978.

If each grouped probability differs by at most $\epsilon=4\times10^{-6}$ uniformly in state, each effect coordinate differs by at most $\epsilon$ by using the centre and antipodes. The error on the matrix **with effects as columns** is at most $4\epsilon$ in the maximum absolute row sum. Its product with the nominal inverse has norm at most $128\epsilon$. By the Neumann series the new inverse exists and all decoded coefficients change by at most
$$
 \frac{6\cdot128\epsilon}{1-128\epsilon}<0.0031.
$$
Positivity and integrated capacities survive because $m<0.448$ and $0.9978+0.448(0.0031)<1$. Thus a calibrated, reprogrammable detector in that region still admits the full law above the two-counter bound. The exact ideal inverse is an existence statement for each physical detector. Using a single fitted inverse introduces additional prediction uncertainty.

Four pure tetrahedral inputs suffice in the trusted affine model. For a state r the affine coefficients $(1+3r\cdot n_j)/4$ have absolute sum at most two by Cauchy–Schwarz and the tetrahedral second moment. An absolute error of $2\times10^{-6}$ everywhere on these four inputs gives the required uniform bound. One very conservative scheme requires each empirical group frequency within $0.5\times10^{-6}$ of nominal, independently certified systematic errors below $0.5\times10^{-6}$ per group, and a sampling allowance $10^{-6}$. With $5\times10^{12}$ independent trials **per probe**, the union bound on all sixteen sampling errors is $32e^{-10}<0.00146$. This is a sufficient cost, without an optimality claim or a repetition-rate estimate. The two-counter upper comparison still assumes its exact model and independently verified resource limits. The enormous gap between the two sample budgets is a practical reason to seek a more discriminating protocol.

## CB7 · PROVED · the finite drive forbids saturation

This closing check strengthens (1) for the prescribed hardware. Use the [endpoint conventions](../phase-005-detector-response/ENDPOINT.md), [JT4 Gram](../phase-012-joint-register/experiments/target.txt) and [CD3](DRIVE.md). Keep at least the original two transmissions of 4/5, all others at most 4/5, $U\le2$ and $\theta=5/(112\pi)$. Let $F:L^2(0,1)\to\mathbb C^n$ be the capture operator with kernel R and $T=FJ$. Denote by $\psi=Jc$ the restricted weak eigenvector used in CB1. Put $A=F^*F/\eta$ and $z=A\psi$. We have $0\preceq A\preceq I$, $z\in H^1_0$ and
$$
 \eta\|\psi\|^2-\|F\psi\|^2
 =\eta\langle\psi,(I-A)\psi\rangle\ \ge\ \eta\|\psi-z\|^2 .
$$
The inequality follows from $(I-A)^2\preceq I-A$. The aim is uniformity over all gate choices, including arbitrarily weak additional gates.

Write $m_b$ for integrated coupling power, to distinguish it from nonfailure mass. CD3 gives
$$
 B_R=\int\|R'\|^2\le (1+m_b^2/\pi^2)(4-m_b)/\theta^2 < 8000.
$$
Indeed $m_b\ge2\log 5$ and the product decreases there by differentiation, giving less than 7930 at the left end using CD6's constants. The weak eigenvalue gives $\|\psi\|^2=(m-\|d\|)/\eta<0.147$. By Cauchy–Schwarz on the derivative of the finite synthesis,
$\|z'\|\le\sqrt{B_R}\|F\psi\|/\eta\le \sqrt{B_R/\eta}\|\psi\|<39$.
The full-line normalized incident mode has dimensionless spectral support in $[1/20,41/20]$, so $\|\psi'\|\le2\pi(41/20)<13$ by Plancherel. This differentiates the original mode before restriction, with no zero extension of its nonvanishing endpoints.

In the real logical basis the weak spinor is proportional to $(a,1)$ with $0<a<0.056$ by the negative off-diagonal Gram entry and $a=|G_{12}|/(G_{11}-\lambda_{\min}(G))$ for $G=J^*J$. At both aperture edges the two orbital values have the same phase and magnitudes $4/(3\pi)$ and $12/(5\pi)$, from the sinc expressions of JT1. Thus $|\psi|>0.76$ at each endpoint. For $w=\psi-z$, integration of the derivative of $(2s-1)|w|^2$ gives
$$
 2(0.76)^2<|w(0)|^2+|w(1)|^2
 \le 2\|w\|^2+2\|w\|\|w'\|,\qquad \|w'\|<52 .
$$
At $\|w\|=0.011$ the upper expression with 52 is smaller than the left side. Hence collection loses strictly more than $0.8(0.011)^2=0.0000968$ beyond the ideal aperture floor. The argument controls the entire complement without truncating the gates. The constants are conservative.

At $q=1,v=0.133$ this proves $p_{\rm off}>0.28646$ for the specified finite drive. The price-independent floor cannot be attained in this class. The sharp infimum, which is attained as a minimum over the closed three-level optimization by CO3, remains undetermined.
