# What determines a measurement up to classical processing?

12 December 2026. The [source catalogue](../../../00-references/measurement-equivalence/README.md) numbers the references below, gives permanent links and distinguishes the archived versions from the journal records. Page numbers here refer to those PDFs unless identified as journal pagination.

## Record check

Read the [protocol](../DESIGN.md), [research rules](../../../GUIDELINES.md), [status](../../../05-meta-and-planning/02-STATUS.md), [plan](../../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../../05-meta-and-planning/05-GOAL.md), [register](../../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../../05-meta-and-planning/CLAIMS.md) and [previous decision](../../phase-008-canonical-noise/FINAL-MEMO.md). Project and [brief](../../../01-context/RESEARCH-BRIEF.md) searches included Blackwell, zonoid, postprocessing, normalized effects, faithful state, instrument, Fisher information and posterior. Earlier matches include the [binary posterior law in phase 007](../../phase-007-finite-reference/bibliography/PRIORITY.md), [contrast transfer in phase 006](../../phase-006-modular-reconstruction/TRANSFER-TEST.md) and [smoothed risk in phase 008](../../phase-008-canonical-noise/RISK.md). The scope here is the calibrated classical output across input preparations. Instrument fidelity and the fermionic control problem have separate tests.

**OPEN.** The priority test asks which earlier statements identify the whole experiment up to mutual stochastic processing. The quantifiers matter. Fix the receiver, or specify the allowable choice of receiver. Fix the set of states. Specify whether one tests equality or dominance, binary hypotheses or binary actions, one prior or all priors, and one local Fisher matrix or the dependence on the preparation.

## Normalized effects and the faithful reference

**CITED · KNOWN.** [1, Proposition 2.1, (5), pp. 3–5](../../../00-references/measurement-equivalence/1309.6003v3.pdf) already assigns to a POVM $M$ on a $d$-dimensional code a unique probability law $\mu$ on density matrices with barycentre $I/d$ such that
$$
 \|\Delta\|_M=d\int|\operatorname{tr}(\Delta R)|\,d\mu(R)
 \quad\text{for every Hermitian }\Delta .
$$
The proof takes the trace as the dominating scalar measure and uses the normalized positive density $R$. A discrete nonzero effect $E$ contributes mass $\operatorname{tr}E/d$ at $E/\operatorname{tr}E$. Proposition 2.3 and the paragraph after Proposition 2.5 supply the uniqueness argument. This includes continuous records in finite Hilbert dimension.

**PROVED · DERIVED.** The optimal correct probability for states $\rho,\sigma$ with prior $p,1-p$ is $(1+\|p\rho-(1-p)\sigma\|_M)/2$, by integrating the larger of the two weighted densities. Every indefinite Hermitian $\Delta$ has positive and negative parts of traces $a,b>0$. Divide by $a+b$ to obtain the binary contrast with prior $a/(a+b)$ and states proportional to those two parts. Semidefinite arguments have known norm $|\operatorname{tr}\Delta|$. Thus the full biased profile in finite dimension is covered by 1. Equal priors only probe traceless directions. The missing scalar shift corresponds exactly to the intercept in a lift zonoid.

**CITED · KNOWN.** [18, printed p. 2002, Theorem 2.1](../../../00-references/measurement-equivalence/koshevoy-mosler-1997.pdf) and [19, printed pp. 385–386, Theorems 3.4–3.5](../../../00-references/measurement-equivalence/koshevoy-mosler-1998.pdf) give the support function, one-dimensional reductions and uniqueness for lift zonoids. For a probability law with finite first moment the support is the mean positive part of an affine test. Here the signed mean is known from the barycentre, so absolute values give positive parts via $u_+=(u+|u|)/2$. [6, p. 3, Theorem 1(c)](../../../00-references/measurement-equivalence/1211.2927v1.pdf) gives a cylinder-measure version in a separable reflexive Banach space. Its ambient-space assumptions do not directly cover infinite-dimensional trace class with trace norm.

**CITED · KNOWN.** [2, p. 8, (24)](../../../00-references/measurement-equivalence/1103.2615v3.pdf) already has weights $\operatorname{tr}(\tau E)$ and dual states $\tau^{1/2}E\tau^{1/2}/\operatorname{tr}(\tau E)$. [3, pp. 11–12, Proposition 3, (39)–(43)](../../../00-references/measurement-equivalence/1908.03038v6.pdf) gives a continuous and infinite-dimensional duality under a pointwise bounded operator density assumption. [Kiukas et al., pp. 2–4, (2), (8)](../../../00-references/canonical-measurement/1704.05734v2.pdf) discuss the general weighted measurement assemblage and the Radon–Nikodym property of trace class, including a sharp position example. Transposition depends on the purification convention. A dual ensemble alone does not specify a physical state after measurement.

**CITED · KNOWN.** [4, p. 12, (6) and Theorem 4](../../../00-references/measurement-equivalence/1506.07288v2.pdf) constructs a countable likelihood-ratio statistic. The [2016 erratum abstract](https://kyushu-u.elsevierpure.com/ja/publications/erratum-minimal-sufficient-positive-operator-valued-measure-on-a-/) identifies corrections to both assertions and the proof of its **Theorem 5**. For the later formulation use [5, pp. 20–22, (9), Lemmas 4–5 and Theorem 4](../../../00-references/measurement-equivalence/1701.03394v2.pdf). Theorem 4 identifies kernel and channel minimality. Its identification with relabeling minimality assumes a separable predual and standard Borel outcomes. No unrestricted uniqueness claim from the uncorrected text is needed.

**PROVED · DERIVED.** To compare the two normalizations, take the positive trace-class measure $N(B)=\tau^{1/2}M(B)\tau^{1/2}$ and write $dN=R\,d\nu$ with $\nu(B)=\operatorname{tr}N(B)$. Each bounded positive $A$ of $\operatorname{tr}(\tau A)=1$ corresponds to the state $\tau^{1/2}A\tau^{1/2}$. Its outcome density relative to $\nu$ is $\operatorname{tr}(AR)$ by cyclicity. In an eigenbasis of faithful $\tau$, states on a finite initial span have bounded such $A$ by inversion on that span. The finite spans approximate every normal state in trace norm by compression and renormalization. Hence one can test finite matrix coordinates without applying an unbounded inverse to the entire space. The matrix-coordinate maps separate trace-class states. For the Borel issue, compressions converge in trace norm for each state by finite-rank approximation, so the identity map is a pointwise limit of measurable finite matrix reconstructions.

## Equality and order

**CITED · KNOWN.** [7, p. 8, Theorem 2.8](../../../00-references/measurement-equivalence/quant-ph-0606213v2.pdf) records equality of canonical measures for equivalent classical experiments with finite parameter set. [8, pp. 12–14, Propositions 1–2](../../../00-references/measurement-equivalence/1701.04467v2.pdf) states realizability and mutual degradation in terms of the Blackwell measure of a discrete memoryless channel. The law used there weights each posterior by the corresponding outcome probability under uniform input. The posterior uses probabilities of preparations. A normalized effect uses the full operator on the code. Their identification requires a separating input model.

**CITED · KNOWN.** [9, pp. 5–8, Lemmas 7–8, Propositions 9, 15 and Example 18](../../../00-references/measurement-equivalence/1401.3146v1.pdf) distinguishes equality of zonotopes from containment. Equality gives mutual degradation. Containment characterizes two-action comparisons and can fail to give a common postprocessor with three inputs. The example compares a half-erased identity with three columns obtained by permuting $(1/2,1/2,0)$. Each column can be reproduced separately. The unique nonnegative coefficient representations together violate row normalization.

**PROVED · DERIVED.** Making each column a diagonal effect transports the example to a three-level system. Every state induces a classical mixture through its diagonal populations. Conversely each pure basis state realizes one row. A common stochastic map of diagonal effects would therefore give the missing stochastic map on rows.

**CITED.** Preprint [10, supplementary Appendix G, PDF pp. 52–54, Propositions 7–9](../../../00-references/measurement-equivalence/2502.06530v19.pdf) relates linear Blackwell order to weighted dichotomies of the states. For finite outputs with linearly independent likelihood columns in the dominating experiment it recovers the ordinary order. Proposition 9 states equality of the equivalence classes via the lift-zonoid result of 18. The main setting on pp. 9–10 has finitely many states and density models. No independent use is made of wider extensions in the preprint.

**CITED · KNOWN.** [11, pp. 8–10, Theorems 5–6](../../../00-references/measurement-equivalence/1110.4792v2.pdf) compares binary *quantum state experiments*. The universal equivalence between two-action and general comparisons there depends on commutativity. In a fixed receiver comparison the output experiments are classical even for noncommuting inputs. Optimizing the measurement on the original quantum system changes that question.

## A receiver versus a family

**CITED.** Preprint [12, pp. 20–22, Theorems 1–2 and pp. 34, 37–38, Definition 7, Proposition 20 and Theorem 9](../../../00-references/measurement-equivalence/2002.03504v2.pdf) characterizes postprocessing by guessing probabilities for **all finite labelled ensembles**. For a set of measurements the bound by the supremum over the set, for every such ensemble, characterizes membership in its simulation set. That set permits postprocessing after taking a weakly closed convex hull. Strong simulation uses the convex hull without taking closure. In eq. (23) the best setting can depend on the ensemble. The theorem therefore does not select a single setting attaining the envelope. Its compact convex formulation also does not assign physical costs to settings or access to a randomizer label.

**CITED.** Preprint [13, pp. 10–13, Definition 4, Remark 2, Proposition 3.1 and Definitions 6–7](../../../00-references/measurement-equivalence/2609.29348v1.pdf) explicitly separates a greatest induced experiment in a measurement class from classical sufficiency for one measurement and recovery of the original quantum experiment. The first condition compares all admissible receivers on a prescribed state model. Retaining the calibration law of each fixed setting and keeping the cost and label-access conventions separate is consistent with these distinctions.

## Fisher data

**CITED.** [14, pp. 3, 9–10, (2)–(5) and Methods](../../../00-references/measurement-equivalence/1406.6898v2.pdf) treats the POVM Fisher matrix and monotonicity under coarse graining. [15, p. 4, Lemma 2, (19)](../../../00-references/measurement-equivalence/2305.14110v1.pdf) identifies equivalent forms of *equality of Fisher matrices at a state*. This is different from proving equivalence of the measurements. The projective sharpness theorem on p. 5 concerns a restricted equality case.

**CITED · KNOWN.** [16, pp. 7, 9, 14–15, Theorem 1, Fig. 2, (35), Proposition 8](../../../00-references/measurement-equivalence/1609.06877v3.pdf) identifies the less-noisy order for finite classical channels with the matrix comparison, at every interior input law $p$, of
$$
 W\,\operatorname{diag}(pW)^{-1}W^\top .
$$
Zero output columns are omitted. Their proof uses the Hessian of the difference of two mutual information functions. Their Fig. 2 exhibits less-noisy domination beyond degradation. This is a direct challenge to identifying **order** of Fisher metrics with simulation.

**PROVED · DERIVED.** For finite calibrated preparations and finite outcomes, the output along a row tangent $u$ with zero sum is $(p+t u)W$. The squared directional score at zero is $\sum_y (uW)_y^2/(pW)_y$, exactly the form above. Moreover the displayed matrix sends $p^\top$ to the all-ones column, so its difference between channels annihilates $p^\top$. Restriction to the tangent space thus retains the entire difference. Equality of the metric for every interior $p$ makes the mutual information difference affine by the Hessian calculation of 16. It vanishes at every vertex and hence everywhere. This comparison does not require invertibility of the metric.

**CITED.** Preprint [17, pp. 7–8, Proposition 2.1, (2.5)–(2.9)](../../../00-references/measurement-equivalence/2610.03706v1.pdf) relates optimized binary squared-loss gain to measured chi-squared divergence and records the local Fisher form. The fixed-outcome posterior estimate also appears on p. 7. The measured divergence involves a measurement optimization. A priori a fixed detector need not attain it.

**OPEN.** No inspected source explicitly stated the entire converse from a varying local Fisher metric to mutual classical processing for all the calibrated POVMs of the protocol. A dedicated follow-up should compare recovery of all projected moments from a neighborhood of one preparation with Stieltjes-transform uniqueness, equality in the less-noisy and more-capable preorders, canonical Hellinger transforms, and log-score comparisons of experiments. This gap in the screen gives no evidence of originality. The normalized-effect law, affine binary profile, general postprocessing criterion and optimization over simulation sets already have strong precedents.

## Search coverage and limitations

The queries below were run on 12 December 2026. Counts describe searches, not distinct papers or verified claims. ArXiv literature search and the web index returned overlapping titles, superseded descriptions and several empty or irrelevant result sets. The catalogue states which passages were inspected. Subsequent bibliographic checks by author and exact title for 12, 13 and 15 returned the arXiv records. These three metadata checks are outside the search counts. Historical and cross-field checks include 10 citing 18, the proof of the lift-zonoid assertion in 19, 5 explicitly citing the correction to 4, and 9 invoking Blackwell's theorem. [Blackwell's 1953 journal page](https://doi.org/10.1214/aoms/1177729032) exposed an iframe without the text in this search. The full text of the [2016 erratum](https://doi.org/10.1063/1.4961516) was also inaccessible. Journal links attached to arXiv copies are bibliographic cross-references unless separately identified. No claim relies on a search snippet alone.

The screen included quantum statistics, convex geometry, information theory, economic comparisons of experiments, estimation theory and selected Nature results. It was not an exhaustive forward-citation search, review of all journal revisions or non-English survey. No patent claim or hardware design is advanced in this comparison. It does not establish priority for a proposed disturbance frontier or for electron tomography.

## Search log

<details>
<summary>arXiv full-text searches (30)</summary>

1. `POVM post-processing equivalence probability distributions normalized effects quantum minimal sufficient measurements operator Radon Nikodym statistic posterior`
2. `zonoids POVMs equivalence postprocessing measurement norm distinguishability unique POVM trace normalized effects Lancien Aubrun`
3. `POVM equality Fisher information matrix all states equivalent measurements Fisher information preorders quantum equivalent qubit Zhu Heinosaari postprocessing`
4. `Blackwell equivalent statistical experiments classical equivalence polar less noisy Fisher information order equal mutual information all priors statistical experiments ordering binary decision tests Le Cam`
5. `minimum sufficient POVM faithfulness operator disintegration quantum statistical experiments comparison theorem equivalence postprocessing observables Kuramochi`
6. `statistical comparison classical experiments Blackwell equivalence zonotope inclusion binary decision problems postprocessing guessing probability measures sufficiency trace norm`
7. `Blackwell Shannon ordering equally less noisy channels mutually less noisy equivalent degradation equivalent equal mutual information for all input distributions KL divergence`
8. `equivalence of classical channels mutual information function determines channel equivalence output label permutation all input distributions less noisy posterior Jeffreys divergence`
9. `Fisher information matrices all states monotonic Fisher order operators equivalent POVM reverse implication incompatibility coarse graining Fisher information criteria quantum measurements complete order`
10. `statistical experiments complete invariant all states Fisher information functions simplex factorization less noisy ordering chi squared divergence relative entropy ordering channels equivalence`
11. `zonoid equivalence binary experiments Fisher information complete invariant binary priors mutual information posterior law canonical channel log likelihood ratio equivalent experiment order`
12. `ensemble faithful state infinite dimensional POVM ensemble one to one correspondence Holevo duality measurement density operator barycenter purification conditional state posterior pure states POVM`
13. `infinite dimensional steering assemblages faithful state measurement observables quantum ensembles state channel duality POVMs Kiukas HJW theorem`
14. `lift zonoid distribution determines measure Banach spaces Gaussian vector expectation positive part random financial mathematical tomography lift zonoid Koshevoy Mosler`
15. `quantum measurements postprocessing ordering positive operator valued measures faithful normal state ensembles Blackwell measurement space Choquet order Kuramochi`
16. `ordered vector spaces general probabilistic measurement spaces postprocessing statistical experiments barycentric measures POVM Choquet order complete partial order Kuramochi outcomes`
17. `Blackwell equivalence mutual information Shannon channel equivalent curves binary statistical experiments phi divergence curve Stieltjes transform prior weighted Jensen Shannon divergence posterior Blackwell probability measures`
18. `less noisy mutual degradation equivalence binary classical channels equal capacity curves identical mutual information Blackwell equivalence probabilities posterior log odds`
19. `Fisher-Rao information binary experiment likelihood ratio uniquely determines ROC posterior divergence Stieltjes transform skew relative entropy mutual information equal channel log score Fisher functions Blackwell equivalence`
20. `states postprocessing equivalent POVMs measurement Fisher information metric state dependent frame Gram operators equivalent instruments sufficiency invariant reconstruction`
21. `minimum sufficient ensemble assemblage dual POVM quantum channels Radon Nikodym convex order posterior experiments quantum theory normalized effects Kuramochi maximal measurements state space`
22. `equality of divergence functions statistical experiments families Blackwell equivalent likelihood mixtures Kullback Leibler divergence all mixtures determine experiment Fisher information Hellinger transform uniqueness theorem canonical experiment Torgersen`
23. `channels same mutual information function equivalent channel isomorphism more capable equivalence mutual information divided difference analytic posterior statistical experiment Blackwell`
24. `POVM infinite ensemble observable duality general ensemble Holevo duality arbitrary prior state outcome density Radon Nikodym accessible information continuous dimensions`
25. `Fisher metric Fisher information completeness Markov equivalence statistical experiment affine statistical model mixture one-dimensional all inputs sufficiency likelihood ratio comparison theorem`
26. `Blackwell binary experiment representation likelihood ratio Bayes risk curve derivatives prior posterior generalized entropy Reid Williamson f divergences statistical experiments predictability receiver operating characteristic`
27. `Blackwell order posterior variance every prior second moments quadratic costs mixture prior information economics ranking experiments reciprocal likelihood transform less noisy statistical order`
28. `linear Blackwell order Hessian of entropy Fisher information ranking experiments Shannon information cost posterior monotone statistical experiments mixture`
29. `Fisher information complete order equivalence experiments posterior variance hypothetical prior less noisy Shannon capacity mutual information derivatives Stieltjes transform binary likelihood ratios`
30. `Less-noisy ordering contraction coefficients chi-square divergence operator convex preorder classical channels less noisy condition BEC BSC mutually equivalent Blackwell degradable chi-square divergence`

</details>

<details>
<summary>Web and journal searches (43)</summary>

1. `"Fisher information" "post-processing equivalent" POVMs Fisher order measurement less noisy quantum Zhu`
2. `"Fisher information" "postprocessing" "Blackwell" equivalence statistical experiments channels Hessian mutual information equivalence`
3. `"POVM" "zonoid" post processing equivalent distinguishability seminorm uniqueness POVMs comparison Aubrun Lancien`
4. `quantum statistical comparison "binary" all priors operational tests postprocessing POVM equivalence finite statistical experiment sufficiency`
5. `"minimal sufficient" POVM "post-processing" normalized effects trace faithful probability measure equivalent standard Borel`
6. `"Blackwell" "zonotope" channel ordering equivalent experiments all binary decisions posterior likelihood ratio proportionate columns`
7. `"mutually less noisy" "equivalent" channels equivalent degradation mutual information Blackwell equivalent less noisy`
8. `"mutually less noisy" channels Blackwell equivalent mutual degradation statistical comparison mutual information`
9. `"Blackwell equivalent" channels "mutual information" "less noisy" equality equivalence Shannon all input function`
10. `"Fisher information" "coarse graining" equivalent POVM measurement order Zhu Fisher distinguish inequivalent measures`
11. `"Fisher information" "POVM" "equivalent" all states equivalent measurements order relation positive operators POVMs determine each other`
12. `"Minimal sufficient positive" correction erratum 2016 Kuramochi minimal sufficiency`
13. `"POVM" "Choquet" "post-processing" equivalence faithful state normalized POVM measures quantum probabilities barycenter dual Kuramochi`
14. `"post-processing" "zonoid" equivalence POVM statistical experiment minimal representation trace normalized effects distinguishability body`
15. `"lift zonoid" distribution determines probability law Banach spaces random elements theorem arxiv`
16. `site:arxiv.org "post-processing" "measurement space" Kuramochi Choquet measure probability convex order base general probabilities`
17. `"Erratum" "Minimal sufficient positive-operator valued measure" Kuramochi 2016 Article corrections DOI standard borel measurement erratum theorem`
18. `site:pubs.aip.org kuramochi "Erratum" minimal sufficient positive operator valued measure 2016 "separable" quantum`
19. `arxiv Kuramochi "minimal sufficient" equivalence kernel corrections standard Borel maximal regular sigma bijection`
20. `"mutually" "less noisy" equivalent channels mutual information symmetrized divergence logarithmic scores Hessian equivalent channels Blackwell equivalence Markov order degradable more capable`
21. `"equivalent" "more capable" "mutually degraded" channels less noisy equality for every input distribution characterization stochastic matrix`
22. `"equality" "Blackwell" mutual information any input distribution iff statistical channel equivalence more capable less noisy equal channels f divergence simplex logarithmic posterior score`
23. `"Blackwell" "Fisher information" "equivalent experiments" mixture Fisher information functions uniquely equivalent experiments Hellinger transform density statistical comparison`
24. `"Hellinger transform" "equivalent" two experiments Le Cam likelihood process canonical measure prior theorem`
25. `"same mutual information" channels "for every input distribution" equivalent output post processing less noisy order`
26. `"same mutual information" channels "for all input distributions" equivalent degradation Blackwell channel equivalent theorem`
27. `"Fisher information" "posterior" general experiment comparison binary equivalent Bayes risk curves log score discrimination power statistic moments experiment equivalent`
28. `site:arxiv.org continuous ensemble duality observables Holevo statistical measurement dual faithful states square root standard Borel operators`
29. `"Fisher information" "Blackwell order" "equivalence" relation experiments binary parameter mixture cost informativeness mixture channel Bayesian persuasion`
30. `binary "Blackwell order" "posterior variance" all priors comparison experiments variance posterior distributions linear convex order second moment quadratic loss monotonicity equivalent`
31. `"relative entropy" "Blackwell equivalent" experiments all priors mutual information equilibrium information criterion costly signals Shannon cost divergence experiments`
32. `"mutual information" determines channel "input distribution" equivalence Shannon mutual information functions channels Blackwell measures all priors binary isomorphism statistical decision theory`
33. `binary experiments "posterior variance" all priors information ranking risk less noisy channels chi-squared transform Athey Levin monotone experiments`
34. `"Fisher information" equivalence induced measurements "Blackwell" sufficiency information quantum posterior statistical experiments 2026`
35. `"lift zonoids" "Koshevoy" "Mosler" 1997 Theorem 2.1 lift zonoids random vectors probability determines distribution PDF`
36. `"Equivalent comparisons of experiments" Blackwell 1953 paper pdf binary conditions theorem Theorem 1 randomization`
37. `"A relative entropy characterization of less noisy channels" classical channels equivalence chi squared characterization Fisher information BEC BSC counterexample`
38. `site:nature.com POVM equivalence Fisher information measurement monotonicity postprocessing measurement Zhu information complementarity Nature`
39. `"Zonoids and sparsification" POVM postprocessing citing equivalence normalized effects distinguishability norm states`
40. `"Zonoid trimming for multivariate distributions" theorem 2.1 pdf site:uni-koeln.de 1997 Koshevoy`
41. `"Zonoid trimming for multivariate distributions" "2.1" pdf Mosler lift zonoid`
42. `"Fisher information" "Blackwell equivalence" two channels experiment measures less noisy more capable equivalence every prior POVMs`
43. `"equivalent" "less noisy preorder" mutual information equality all inputs ordering stochastic matrices matrix Hessian divergence dominant less noisy relative entropy projective POVM characterization statistical experiment`

</details>
