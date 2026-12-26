# Displacement inference and the limits of marginal calibration

12 December 2026. Priority assessment OPEN. The [catalogue](../../../00-references/displacement-inference/README.md) gives authors, titles, versions and page locators. Numbers below refer to its reading order. ArXiv locators refer to the indicated preprints, including when a journal edition exists.

## Record check

Read the [protocol](../DESIGN.md), [route index](../../../05-meta-and-planning/ROUTES-INDEX.md), [inherited brief](../../../01-context/RESEARCH-BRIEF.md) and [previous decision](../../phase-007-finite-reference/FINAL-MEMO.md). Searched the project and context for Husimi, Wehrl, Fisher, heterodyne, displacement, phase-space observables, covariance, Weyl systems, Pauli partners, quadratures and calibration. The [existing S13 entry](../../../00-references/observables/README.md) already covers position and momentum ambiguity. Phase 007 retains preparation tags in one experiment. Here a hidden mixture decomposition cannot be used to estimate the displacement. Below, $J$ denotes a Fisher matrix. The [canonical model](../CANONICAL.md) fixes the scale, probe and click law. The [finite-list argument](../FINITE-CALIBRATION.md) specifies the strengthened target.

**OPEN.** The priority question concerns *different optimal risks* for two admissible seeds with the same calibration data. A proof of multiple compatible states answers a weaker question. A separation for an estimator chosen in advance is also weaker. Check separately whether each precedent fixes the probe, uses the same loss and prior, includes every readout, and compares optimized estimators with the calibration side information held fixed.

## Baseline displaced packet and heterodyne optimum

**CITED · KNOWN.** [1, pp. 209, 214–215](../../../00-references/displacement-inference/belavkin-grishanin-1973.pdf) formulates quadratic estimation on an enlarged space and gives the Gaussian linear combination with an independent auxiliary cancelling the commutator in (4.1)–(4.5). [5, p. 4, (22)–(24)](../../../00-references/displacement-inference/2102.05276v4.pdf) explicitly writes the covariant effect with the complex-conjugated auxiliary and a translation likelihood using the two states. With a coherent probe this is the reflected seed Husimi law up to the declared axis convention.

**CITED · KNOWN.** [2, p. 5, (35), (38)](../../../00-references/displacement-inference/1206.4867v3.pdf) gives the coherent benchmark $2\Delta^2/(1+\Delta^2)$ and shrinkage $\Delta^2/(1+\Delta^2)$. [4, pp. 6–7, (15)–(23)](../../../00-references/displacement-inference/2009.03709v2.pdf) gives the Gaussian heterodyne posterior including the squeezed case. For the unsqueezed packet use $s=\Delta^2=2\sigma_0^2$, since 4 takes the variance of each Cartesian component of the complex amplitude.

**CITED · KNOWN.** [3, pp. 2–4, (4)–(6), (16)–(19), (21)–(22)](../../../00-references/displacement-inference/1704.05299v1.pdf) already bounds the product of the two mean-square errors of a POVM and its estimates on the coherent ensemble. Set its target gain $G=1$, imbalance $R=0$ and prior precision $\lambda=1/s$. Then $V_XV_P\ge s^2/(1+s)^2$. Its gain parameter $\eta$ in (19) is set to one, distinct from this phase's erasure efficiency.

**PROVED · DERIVED.** The last inequality implies a sum at least $2s/(1+s)$ by the arithmetic–geometric mean inequality with equality precisely at $V_X=V_P=s/(1+s)$. The balanced apparatus of (19) attains that pair. The corollary writes an outcome sum. For a continuum of estimates with finite risk, clip both coordinates to a box and round to a finite grid. The resulting finite POVMs converge in risk as the box grows and the grid shrinks, by square integrability of the estimates and targets. Infinite total risk cannot improve the bound. Multiplying the optimum by the click probability and adding the null-branch prior error gives $(1-\eta)2s+\eta\,2s/(1+s)=6/5$ at $s=1$, $\eta=4/5$. The null outcome is independent of the displacement, so zero is its optimal estimate. Priority for the unrestricted coherent-probe optimum is excluded. This comparison alone does not classify all optimal apparatuses.

**CITED · KNOWN.** [5, pp. 2–5, (7)–(8), §III, (17), (21), Fig. 3](../../../00-references/displacement-inference/2102.05276v4.pdf) is a strong adverse comparison. Its $v=2s$ makes (17) the same benchmark. The proof there restricts the operations to Gaussian ones and cites 2 as [24] for the earlier bound. The Fock and grid examples in Fig. 3 change both the probe and the auxiliary. The curves conditioned on the origin also change the loss accounting. The unconditioned single-photon comparison still changes the probe. Equations (36)–(37) of 2 use two-mode resources. None is a counterexample under this phase's fixed signal and independent auxiliary.

## Which parts of the risk formula have prior derivations?

**CITED · KNOWN.** Let $Z$ be the displacement noise including the probe, $\Theta$ the independent Gaussian signal, $Y=Z+\Theta$ and $p_s$ its marginal density given a click. Write $J$ for the matrix of classical location Fisher information. [6, p. 11, Proposition 6, (28)–(29)](../../../00-references/displacement-inference/0704.1751v2.pdf) already gives the exact mean error covariance
$$
 \mathbb E\,\mathrm{Cov}(\Theta\mid Y)=sI-s^2J(p_s).
$$
Use Rioul's $X=Z$ and his Gaussian $Z=\Theta$. The two residuals have opposite signs since their sum is observed. This observation is explicit in his proof. The covariance is averaged over $Y$. The formula does not assert that all outcomes share a common posterior variance.

**PROVED · DERIVED.** Differentiating the Gaussian factor in the convolution gives $\nabla p_s(y)=-p_s(y)\mathbb E[\Theta\mid Y=y]/s$. The first derivative of a Gaussian is bounded for each $s>0$ and $Z$ has a probability law. Thus the conditional mean of the signal is $-s\nabla\log p_s$, whereas $y+s\nabla\log p_s$ estimates the noise. The per-incident quadratic risk is $2s-\eta s^2\operatorname{tr}J(p_s)$. Agreement of the two-axis *marginal* scores does not provide the joint score used here.

**CITED · KNOWN.** [7, pp. 4–5, Lemma 1, (7)–(9)](../../../00-references/displacement-inference/1211.4852v1.pdf) gives $J(p_s)\succeq B^{-1}$ at given positive covariance $B$. The difference is a score residual covariance. Here $B=V+(s+1/2)I$ for seed covariance $V$. This is a location-information inequality. The separate worst additive noise result for mutual information is unnecessary.

**PROVED · DERIVED.** At fixed $B$ and positive efficiency, equality of the risk with the Gaussian upper endpoint forces the positive semidefinite residual to have zero trace. Its vanishing gives $\nabla\log p_s(y)=-B^{-1}y$ almost everywhere for centred data. Positivity and smoothness imply this everywhere, and integration gives the Gaussian density. The Gaussian factors in [CN1](../CANONICAL.md) and in the prior have no Fourier zeros. Removing them fixes the full Gaussian seed characteristic function, with injectivity as in [CN4](../RISK.md). Thus Gaussian worst risk at fixed covariance has a short derivation from known score identities. No priority inference follows for a sharp *opposite* endpoint under an exact excitation constraint.

**CITED · KNOWN.** [9, pp. 17–18, (36)–(39)](../../../00-references/displacement-inference/quant-ph-0309091v4.pdf) bounds the Fisher trace of the unsmoothed Husimi density by 4 in Cartesian complex-amplitude coordinates. Equality for every pure state follows from the two equalities in (38) and the sum just above (39). [10, p. 5, (8)–(9)](../../../00-references/displacement-inference/2505.09613v1.pdf) explicitly states this using one quarter of the trace. Coordinates $(q,p)=\sqrt2(\Re\alpha,\Im\alpha)$ divide the trace by two. In this phase the bound is therefore 2. Equality here does not decide equality after adding a Gaussian prior.

**CITED · KNOWN.** [6, pp. 8, 12–13, (17c), (31)–(35)](../../../00-references/displacement-inference/0704.1751v2.pdf) gives the Fisher convolution inequality and the matched Gaussian equality condition for normalized independent summands. [8, p. 2, Lemma 1 and (1)](../../../00-references/displacement-inference/1801.06968v2.pdf) gives the corresponding heat-flow derivatives. For $j(s)=\operatorname{tr}J(p_s)$ in dimension two they give $j'(s)=-\int p_s\|\nabla^2\log p_s\|_F^2\le-j(s)^2/2$. This compares noise laws smoothed by the prior. An assertion about arbitrary initial zeros requires attention at $s=0$.

**PROVED · DERIVED.** Apply (17c) with weights $1/\sqrt{1+s}$ and $\sqrt{s/(1+s)}$ to $Z$ and $\Theta/\sqrt s$. The normalized sum is $Y/\sqrt{1+s}$, so $(1+s)j(s)\le(2+2s)/(1+s)=2$. The equality criterion under the regularity hypotheses of 6 requires both summands Gaussian with common covariance $I$. This route to the known coherent threshold uses only location information. [CN5](../RISK.md) uses a separate direct argument, avoiding regularity assumptions for unsmoothed scores. The unrestricted decision bound above is independent of this convolution step.

**CITED · KNOWN.** [11, p. 2, Theorem 1](../../../00-references/displacement-inference/2307.14089v3.pdf) controls distance to the coherent projectors through a Wehrl entropy deficit. In [10, p. 6, Proposition 3](../../../00-references/displacement-inference/2505.09613v1.pdf) the complexity product has equality for displaced thermal states. [16, p. 2, (4) and p. 12, reference 22](https://arxiv.org/pdf/2510.12878v1) extends that quantity to channels. These equality cases differ from the set saturating the unsmoothed Fisher trace. [17, p. 7, Theorem 2, (10)](https://arxiv.org/pdf/2610.38671v2) bounds the fraction of local quantum Fisher information captured by a fixed Gaussian apparatus at a Gaussian reference. Its comparison permits arbitrary directions of state change. Here the signal is integrated over a prior and the apparatus itself can have a non-Gaussian seed.

## Equal quadratures and unequal optimized losses

**CITED · KNOWN.** [12, p. 2, (3)–(4)](../../../00-references/displacement-inference/1211.4967v1.pdf) writes the angular factors of the Hermite density-matrix expansion. [13, p. 6, Proposition 3](../../../00-references/displacement-inference/1411.6874v1.pdf) constructs indistinguishable pure pairs on rationally separated directions using $h_0\pm i h_k$. For both canonical axes $k=4$ works. [A later preprint already archived](../../../00-references/mode-optimization/2612.01046v1.pdf) addresses arbitrary finite sets. Its broader tomography claim is a separate comparison. No validation of that entire proof is assumed here.

**PROVED · DERIVED.** For the normalized $k=4$ pair, all matrix elements between levels 0 and 4 of polynomials in $Q,P$ of degree at most two vanish, since each factor changes the number by at most one. The number laws coincide and both spectra are pure. Yet the two wave functions are conjugates. The two noisy output densities and posteriors are related by momentum reflection. The same reflection transports every estimator and preserves the prior and squared loss. The infima therefore coincide for every $s>0$. This explicit failure of the simplest candidate also tests the symmetry used in [CN6](../FINITE-CALIBRATION.md).

**OPEN.** The closest gap found here is the *combination* of invisible perturbations, identical spectral and energy data, full prescribed one-dimensional laws and a strict difference of optimal risks at the same resources. The two-axis experiment reverses only one of two coherences. The stronger [CN7](../FINITE-CALIBRATION.md) also requires a single pair for every positive prior variance, arbitrary finite directions and moment order, and arbitrarily small positive mean budgets. The search did not identify that combination in a checked source. The same applies to the specific clipped-estimator approximation sequence of [CN5](../RISK.md) at fixed nonminimal isotropic covariance. Neither observation establishes priority. Keep independent derivations as DERIVED pending a dedicated external comparison.

## Coverage and limits

The searches below used arXiv literature search and ordinary web search including restricted arXiv and Nature queries. Results were ranked leads. Several returned no relevant document. Counts refer to queries issued, never to distinct papers screened. Local checks used the numbered passages, with version stamps verified on the downloaded first pages. Forward and backward links checked include 2 cited by 5 at [24], 14 and 15 cited by 10 at [76]–[77], 14 cited by 11 at [3], and 10 cited by 16 at [22]. The historical translation was inspected at printed pages 209, 214 and 215. The original Russian edition was not reviewed.

The complete proofs of Carlen 1991 and Luo 2001 were unavailable in this screen. The Luo abstract alone cannot establish a constant trace for arbitrary mixed states. The [Nature Physics Fock-state lead](https://www.nature.com/articles/s41567-024-02619-5) surfaced by search but its primary page failed to open, so no inference is drawn from its snippet. This was a targeted comparison, with no exhaustive citation graph, full journal comparison, dissertation or non-English sweep. Search engines may omit recent titles or synonyms. Open follow-up includes approximate sufficiency under matched Radon data, output Fisher information after convolution in non-Gaussian mixture models, and optimization with exact moment or hard support constraints. The protocol specifies an abstract measurement, with no claim of priority to hardware. Patent review is deferred until a concrete apparatus claim is made.

## Query log

<details>
<summary>arXiv literature queries (31)</summary>

1. `Husimi density Fisher information trace constant all pure states Wehrl entropy integrated score coherent states`
2. `Husimi Q function Fisher information constant pure state gaussian quantum optics heterodyne measurement Fisher information Fisher Wehrl complexity`
3. `Gaussian coherent probe displacement estimation optimal POVM gaussian prior Bayes risk minimum MSE covariant phase space measurement non Gaussian seed`
4. `heterodyne Fisher information Husimi Q density phase space pure states Fisher trace identities bounded Hessian coherent Gaussian score inequality`
5. `quantum parameter estimation phase-space displacement Gaussian prior heterodyne non-Gaussian measurements probe coherent states joint quadratures posterior Bayesian estimation Banaszek`
6. `Pauli partners Husimi Q same marginals covariance quadrature moments same position momentum distributions quantum tomography non-Gaussian states Fisher information`
7. `Wehrl Fisher complexity density Fisher pure Husimi entropy Wigner function phase space displacement zeroes pure states Bargmann representation`
8. `Namiki uncertainty relation joint measurements conjugate variable Gaussian prior coherent states Bayesian mean squared deviation estimator gains phase insensitive channel heterodyne universal POVM`
9. `Bayesian simultaneous estimation coherent states pair quadrature unknown Gaussian amplitudes heterodyne estimation Holevo Yuen Helstrom Personick Bayesian criterion quadratic cost all measurements`
10. `mutual information coherent Gaussian prior estimation optimal heterodyne POVM accessible information bayesian quantum state discrimination square loss coherent displacement quantum estimation`
11. `Bayesian mean square optimal measurement Gaussian estimation heterodyne coherent amplitudes Belavkin quantum filtering Yuen coherent fields prior Bayes risk conditional densities`
12. `Carlen identity gradient square root Husimi coherent state transform Fisher information equality mixed states Bargmann Lieb Wehrl entropy Gaussian heat flow`
13. `Fisher information heat flow under gaussian convolution Stam inequality equality Gaussian convolution Bayes risk Brown identity worst additive noise arbitrary covariance least favorable Gaussian noise estimation MMSE`
14. `Husimi Fisher information Pauli partners Wigner distribution same position momentum wavefunctions phase retrieval covariance Hermite polynomials distinguish heterodyne derivative`
15. `equal position momentum densities same covariance Husimi Q Wigner phase retrieval non pure mixed states Hermite indistinguishable homodyne tomography Fisher`
16. `Pauli pairs same covariances variance Pauli problem Hermite functions quadratures identical covariance symmetric correlations mixed states homodyne distributions`
17. `Fisher information Pauli partners same marginals Wigner Husimi entropic uncertainty phase retrieval phase space localization equal variance nonGaussian same covariance phase space quantum states`
18. `same covariance with Gaussian non Gaussian Cramer Rao trace Fisher information shift measurement optimizing energy single-mode quantum displacement heterodyne arbitrary`
19. `quantum displacement sensing joint displacement Gaussian states priors bound exact extremal states fixed covariance traces Q function heterodyne Fisher optimal seed arbitrary non-Gaussian classical`
20. `heat equation multivariate Gaussian smoothing derivative of Fisher information integral Hilbert Schmidt Hessian equals negative score Hessian regularity heat flow Gaussian convolution de Bruijn chaos`
21. `Stam inequality Fisher information joint density equality Gaussian matrix Fisher information conditional expectation Brown identity variance under gaussian convolution quantitative identity proof`
22. `worst noise additive vector Gaussian signal estimation mean square error gaussian noise fixed second moments covariance uniqueness Fisher matrix linear estimator optimal zero means`
23. `minimum Fisher information location known covariance matrix inequality Cramer Rao matrix equality only Gaussian fixed covariance Guo Gaussian noise covariance MMSE inequality estimation`
24. `classical heat flow Gaussian convolution Fisher information matrix second derivatives Kullback divergence Gaussian posterior covariance Brown Tweedie identity derivatives score estimator vector MMSE Gaussian noise`
25. `estimation displacement optimal heterodyne measurement Pauli partners same homodyne marginal position momentum unequal Bayes risk Fisher information heat flow`
26. `Husimi Q additive Gaussian smoothing heat flow loss channel Fisher information thermal state covariance fixed energy arbitrary seed extremal states Wehrl entropy`
27. `non-Gaussian states equal covariance photon number distributions indistinguishable quadrature marginals Hermite polynomials Fock low levels quantum phase retrievial heterodyne tomography`
28. `Fock space hidden relative phases off diagonal coherences same photon number distribution same quadrature marginals fixed angle non-Gaussian two-mode correlations Wigner phase-space covariance`
29. `classical moments isotropic Gaussian noise location Fisher information integral vector Hermite expansion convergence rates central limit theorem Fisher information de Bruijn entropy smoothing Orthogonality Hermite gradient estimates comparison same moments`
30. `arbitrary number finite quadrature marginals no state tomography projection measurements fixed spectrum isospectral pair matched number distributions arbitrary directions Pauli partners instability Husimi characterization counterexample`
31. `quantum displacement estimation heterodyne fixed probe small Gaussian prior optimal two axes Bayesian prior Bayes risk matched moments Fisher Hall measurements equal spectrum Gaussian smoothing`

</details>

<details>
<summary>Web queries (51)</summary>

1. `"Fisher information matrix of Husimi distribution" Luo 2001 pdf trace exact theorem all states`
2. `"Some integral identities and inequalities for entire functions" Carlen 1991 pdf coherent state transform L2 Fisher norm gradient`
3. `"Fisher Information" "Husimi" "pure states" displacement trace matrix covariance oscillator equality entropy references Wherl entropy`
4. `"Optimal estimation of joint parameters in phase space" Bayesian prior coherent probe displacement Genoni arxiv RLD`
5. `coherent displacement Gaussian prior minimum Bayes risk arbitrary POVM phase space covariant CS model Holevo Yuen universal bound Bayesian heterodyne optimal`
6. `"Bayesian" optimal simultaneous displacement coherent state Gaussian prior "heterodyne" Holevo covariant transition dual measurement arbitrary POVM displacement phase space`
7. `"Gaussian prior" Bayesian displacement estimation "heterodyne" optimal coherent state arbitrary measurements quantum state estimation optimum quadratic cost Gaussian channel operator`
8. `worst additive noise for Gaussian input mean squared estimation error Gaussian estimation noise fixed covariance Fisher matrix MMSE additive Gaussian arbitrary noise covariance`
9. `site:arxiv.org "worst additive noise" estimation "MMSE" Gaussian noise minimizes Fisher information matrix covariance conditional mean`
10. `site:arxiv.org "Brown’s identity" "matrix" Fisher information MMSE Gaussian noise Tweedie score vector posterior means covariance relation output fisher`
11. `site:arxiv.org "Fisher information" "matrix" equality Gaussian convolution Cramer Rao bound covariance Stam inequality complementary MMSE proof`
12. `site:arxiv.org displacement "Fisher information" classical Husimi distribution "covariance" non-Gaussian optimal fixed covariance Gaussian least Fisher`
13. `site:arxiv.org covariance displacement Fisher Wehrl Fisher fixed mean energy Husimi distribution classical "trace" Gaussian entropy displacement translation`
14. `site:arxiv.org "Fisher information" "Wehrl" entropy Husimi Gaussian heat flow Fisher inequality equality trace zero pure coherent phase-space matrix marginal`
15. `site:arxiv.org Hermite functions "quadratures" Pauli problem phased superposition rotated position quadrature Carmeli Heinosaari informationally complete quadratures`
16. `site:arxiv.org "Pauli partners" covariance Husimi same second moment Wigner function heterodyne states energy Hermite Fisher information`
17. `site:arxiv.org "same" non-Gaussian quantum state "Gaussian marginals" position momentum Hermite non-Gaussian Pauli problem both quadrature distributions thermal`
18. `site:arxiv.org "thermal state" "same quadrature" phase retrieval mixed states Pauli pair Gaussian marginals quadratures tomography off-diagonal density matrix nonGaussian states`
19. `site:arxiv.org "Pauli problem" Hermite functions "covariance" covariance matrix real imaginary superposition distributions quadrature two wavefunctions`
20. `site:arxiv.org "Pauli partners" Wigner "Husimi" Fisher information entropic partner coherent measurements covariance phase retrieval same marginals`
21. `site:arxiv.org non-complete tomography homodyne quadrature finite Fock measurement measurement operator Hermite functions rotated vacuum phase N representations`
22. `"three" quadrature observables Carmeli Schultz "pure states"  informational completeness position distributions arxiv`
23. `"Pauli partners" "Hermite functions" phase retrieval position momentum superposition both probability wavefunctions pure Hermite |0> |4>`
24. `"Pauli problem" "non-Gaussian" position momentum "Gaussian distributions" Husimi Wigner phase space state covariance`
25. `"Pauli partners" covariance matrix "position" and "momentum" identical angle Hermite states Pauli ambiguity covariance zero`
26. `"quadratures" "Gaussian marginals" quantum Wigner non-gaussian states same covariance Gaussian distribution homodyne tomography`
27. `Fisher information optimal homodyne "marginals" Husimi covariance optical state displacement thermal reference same position probability`
28. `Shunlong Luo "Fisher Information Matrix of Husimi Distribution" J Stat Phys DOI 1417 102 2001 trace one pure states`
29. `site:link.springer.com "Fisher information matrix of Husimi distribution" Luo Fisher trace theorem`
30. `Carlen 1991 "Some integral identities" full text filetype:pdf coherent state transform norm gradient theorem Wehrl integral gradient`
31. `site:arxiv.org "gradient" "Carlen" Husimi Wehrl equality integral gradient modulus coherent state transform inequality identity`
32. `site:arxiv.org "Dirichlet integral" "Carlen" Bargmann Wehrl identity gradient modulus Husimi pure trace`
33. `site:arxiv.org "Husimi" "Trace" "Luo" Fisher information optimal phase quantum density entropy 2026`
34. `"Carlen" "some integral identities and inequalities for entire functions" derivative norm analytic Fock space coherent state isometry Lp norm equality gradient modulus norm 1991 pdf`
35. `Shunlong Luo "Fisher Information Matrix" Q function Fisher Husimi bound 2001 trace mixed state Fisher information trace equation proof`
36. `"Husimi" "Fisher information" matrix trace upper bound 4 pure states entropy fisher information I=1 oscillator ground 2026`
37. `"Fisher information" "Bargmann" Gaussian analytic functions gradient probability transform density uncertainty coherent states mixed Luo Carlen 2001 equality`
38. `Bayesian risk coherent states gaussian prior heterodyne Bayes estimators Belavkin Stratonovich Holevo optimum quadratic Gaussian signal 1973 statistics`
39. `Gaussian distribution displacements risk classical signal coherent Gaussian prior Holevo measurement operator "Bayes" stochastic classical equidistant displaced quantum field Gaussian state joint unbiased estimator`
40. `site:nature.com Bayesian displacement estimation non-Gaussian generalized heterodyne prior coherent states Gaussian random displacement Fock probe Hanamura`
41. `site:nature.com "Pauli partners" heterodyne measurement phase retrieval quadratures Wigner quantum tomography`
42. `"Estimation of Gaussian random displacement using non-Gaussian states" heterodyne detection measurement estimator covariant Gaussian coherent states 2026`
43. `"Bayesian uncertainty relation for a joint measurement of canonical variables" 2018 2026 Namiki cloning Bayesian risk`
44. `"Quantifying complexity of continuous-variable quantum states" Fisher Wehrl 2026 Fisher information distribution heat flow`
45. `"Fisher" "Husimi" smoothing heterodyne performance "fixed energy" covariance non-Gaussian extremal states 2026 quantum`
46. `"fixed covariance" Gaussian "Husimi" distribution Fisher information Bayes risk minimization score optical measurements optimal states`
47. `orthogonal "Hermite" "Fisher information" asymptotic central limit theorem score expansion Gaussian noise "moments" higher order heat flow Fisher densities`
48. `"fixed energy" "Husimi" "Fisher information" optimization displacement thermal variance pure mixed Fisher maximum`
49. `"same quadrature" "photon number distribution" "heterodyne" informational completeness relative phases Fock qubit isospectral probability Hermite`
50. `quantum homodyne "phase retrieval" "Fisher information" indistinguishable quantum states homometric moments risk same marginals same covariance Husimi Wigner function Fisher trace Gaussian convolution`
51. `"Fisher information" "Pauli partners" phase-space Marginals Weyl distributions position momentum same Husimi mixed states "Fisher information"`

</details>
