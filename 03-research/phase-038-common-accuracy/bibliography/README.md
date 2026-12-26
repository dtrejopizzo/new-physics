# Common encoders and approximate simulation

Read the [question](../DESIGN.md), then [the 035 complexity review](../../phase-035-alphabet/bibliography/), [036 timing review](../../phase-036-early-request/bibliography/) and [037 error review](../../phase-037-marginal-error/bibliography/). The question adds the late choice to the approximate two-pair problem. New searches and their limitations are recorded here.

## Record check

13 December 2026. Searched arXiv, journal pages, indexed full texts and the local archive for approximate joint measurements, error for three observables, compatible assemblage distance, POVM simulation, classical postprocessing, parent cardinality, bounded memory, prepare-and-measure rank, shared randomness, comparison of experiments, Blackwell lattice, Le Cam deficiency, Dobrushin contraction, Huber contamination, minimax TV lower bounds, Bernstein integration and polynomial range certificates. Checked [these four preprints](../../../00-references/common-accuracy/) at the indicated pages. The full-text request for the [Bernstein reference](https://www-home.fh-konstanz.de/~garloff/JCAM2021.pdf) failed. No estimate relies on it. The relevant polynomial identity is derived in the [certificate](../CERTIFICATE.md).

**CITED JXP0.** De Vicente allows sender access to a preparation label. Qin and Fei aggregate three qubit errors at one state. Das et al. vary processing by target. Chen et al. give the contamination setting for robust inference. Compare the following preprints.

- Nils Bertschinger and Johannes Rauh, *The Blackwell relation defines no lattice*, 2014, [1401.3146v1](https://arxiv.org/pdf/1401.3146v1), pp. 8–9, Proposition 16 and Theorem 19. The two-input lattice property does not extend automatically to arbitrary input alphabets.
- Lucas Tendick, Martin Kliesch, Hermann Kampermann and Dagmar Bruß, *Distance-based resource quantification for sets of quantum measurements*, 2023 revision, [2205.08546v2](https://arxiv.org/pdf/2205.08546v2), pp. 6 and 8, (14)–(15) and (23)–(24). Setting-weighted diamond losses with free parent effects allow different resources.
- Leonardo Guerini, Jessica Bavaresco, Marcelo Terra Cunha and Antonio Acín, *Operational framework for quantum measurement simulability*, 2017, [1705.06343v2](https://arxiv.org/pdf/1705.06343v2), p. 6, (9)–(11) and Lemma 1. A refinement eliminating stochastic postprocessing can cost extra parent outcomes.
- Ester Mariucci, *Le cam theory on the comparison of statistical models*, 2016, [1605.03301v1](https://arxiv.org/pdf/1605.03301v1), pp. 3–4, Definitions 2.1–2.6, p. 6, Properties 3.3–3.4. A randomization comparison uses kernels. Product bounds need product experiments. Two conditionally independent draws from the same message generally have dependent unconditional laws.

**OPEN.** No priority decision follows from these comparisons. We have not traced all forward or backward citations, all journal revisions, universal decoders in compound-channel theory, or exact geometric equivalents of the lower bound. Hardware is unchanged. There is no patent or experimental priority claim.
