# Permanent research rules

Work in English in the record and in Spanish in discussion. Keep the scientific reasons, formulas, evidence, errors and decisions needed by an independent reader. Omit dialogue, process roles and personal history. The [original brief](01-context/RESEARCH-BRIEF.md) fixes the scope. Its assertions are inputs for testing. The program remains OPEN while any required condition is missing. A historical intuition can motivate an invariant. It cannot establish one.

## 1. Resume and maintain the record

Read [the entry point](README.md), these rules, [status](05-meta-and-planning/02-STATUS.md), [backward plan](05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes](05-meta-and-planning/ROUTES-INDEX.md) and the active phase, or the latest final memo if none is active. Check the [ledger](05-meta-and-planning/CLAIMS.md) and choose the first actionable dependency. Preserve existing work, numbers and source packages. Update indices as each change occurs. No external release or transmission without explicit authorization.

Every owned folder at any depth has a README describing purpose, contents, provenance and reading order. Keep original package interiors intact. Use short lowercase English slugs with hyphens and local relative links.

| Location | Admission rule |
|---|---|
| [00-references](00-references/) | Unmodified external works by topic, with source manifests. Only external prose examples in papers-nuevos. |
| [01-context](01-context/) | Immutable inherited material, provenance, version, replacement history. Corrections go in separate notes. |
| [02-foundations](02-foundations/) | Shared reconstructions, definitions and reusable resources. Specialized work stays with its phase. |
| [03-research](03-research/) | README and numbered phase directories only. Descriptive uppercase Markdown memos, bibliography for searches, checks for reproducible programs, experiments for exploratory work and outputs. |
| [04-papers](04-papers/) | Paper register, editorial rules and eligible manuscripts. |
| [05-meta-and-planning](05-meta-and-planning/) | Dependencies, status, routes, claims, checksums and verification. |

## 2. Before proposing a route

1. Read the entire route register. Search the project and 01-context for the statement, equivalent methods, synonyms, exceptions and failed versions. Check original definitions. Each construction memo, including its design, has a **Record check** section with search scope, matches and consequences.
2. Search primary texts, specialist bibliographies, reviews, preprints, journal versions and contrary evidence. Log exact terms or grouped queries, date, databases, reading depth, versions, locators, equivalent results, conflicts, missing access and remaining work. Distinguish a search snippet from verification. No invented priority or citations.
3. For every candidate theorem cover (1) exact statement, (2) operator equivalences, (3) geometric equivalences, (4) information formulations, (5) synonyms, (6) historical results, (7) arXiv, (8) journals, (9) cited work, (10) citing papers, (11) adjacent fields and (12) patents for hardware. Record why a category is inapplicable. Include phase and number, Weyl systems, modular variables, Zak transforms, GKP codes, covariant POVMs, joint measurability, Arthurs–Kelly, Husimi Q, quantum reference frames, symplectic capacities and quantum blobs, Toeplitz and Wiener–Hopf operators, Hardy spaces, Naimark dilation, time operators, arrival-time POVMs, quantum clocks and electron quantum optics as relevant. Document any deferred comparison.
4. Fix the question, hypotheses, control and decision rule in writing before analysis. Seek unfamiliar mechanisms alongside standard ones. For each give a plausible rival, an attempted counterexample and a separating prediction. Distinguish a changed coordinate from a changed experiment. Check Gaussian dependence, cost, energy, support, domains, prior no-go results, POVM validity and device feasibility.
5. Append **every** attempt, including failures, to the single route register. Use headings like `### 001-1 — Short title` and exactly six ordered bullets with bold keys. **Target** gives the precise claim. **Idea** gives two or three sentences. **Outcome** starts with one evidence label and the exact result. **Why it stops** identifies the mathematical or physical limit. **Reopens if** gives a concrete test or “never”. **Where** links the files. Before revisiting, show that the trigger occurred. For a materially different method or hypotheses explain the change and link the old route.

## 3. Evidence, priority and physics

Use one [evidence label](README.md#evidence) per scientific assertion. Retain dated retractions, corrections, counterexamples, failed approaches and changed criteria. State assumptions beside CONDITIONAL. Cite a known result at its source even when reconstructing its proof. Finite examples do not settle an infinite statement. A negative theorem limits exactly its stated class.

Maintain the independent [claim ledger](05-meta-and-planning/CLAIMS.md). Use KNOWN for previous publications, DERIVED for independent calculations with priority absent or uncertain, NOVEL CANDIDATE only after a dedicated documented search finds no equivalent, and KILLED for a false, trivial or preempted claim. Kill a priority claim separately from the theorem it concerns. An undecided question has evidence OPEN and stays on the question list until a substantive claim exists. Never infer originality from derivation alone. Preserve dates and reasons for changes.

- Distinguish definitions, lemmas, propositions, theorems, corollaries, conjectures, numerical evidence, physical hypotheses and experimental predictions. Separate assumed parameters, deductions, measurements, fits and simulations. No hypothesis supplies its own evidence.
- Specify spaces, topology, units, inner-product and Fourier signs, domains of every self-adjoint operator and common domains or forms of unbounded commutators. Check traces and extensions, tensor products, positivity, normalization, equality conditions and limit topology with error control. State all quantifiers and parameter dependencies. Distinguish exact formulas from perturbation theory.
- Separate preparation spread, measurement noise, disturbance, estimation, tomography and compatibility. Distinguish commuting sharp observables from jointly measurable POVMs. State frame resources and correlations, ancilla initialization, instrument, loss, number of settings, copies, postselection, controls and comparison class. Name the meaning of time, boundary identification, energy zero, dispersion, occupied sea, temperature, detector response, dark counts and inaccessible outcomes where used.
- Require matched resources and falsifiable observables for an operational advantage. Audit spectral tails, hidden infinities and non-Gaussian alternatives. A classical Fourier effect alone cannot identify a specifically fermionic law. Derive the coupling to a platform before extrapolating to device performance.
- Record inputs, versions, units, seeds or deterministic status, arithmetic, errors, uncertainty, commands and retained outputs. Inspect any external program before execution. Replay only explicitly reviewed local calculations in isolation. Protect indispensable data and hashes. Do not run imported source packages as part of verification.

## 4. Checklists

### Open a phase

- [ ] Record the explicit decision and dependency. Continue an unchanged question in its original phase.
- [ ] Read routes, search records and check relevant literature before choosing a construction.
- [ ] Create `phase-NNN-topic/` with Question, Closing criterion (positive, negative and inconclusive), Starting point and Status OPEN before analysis. Add its Phase, Question, Status, Outcome row in the same change.
- [ ] Create DESIGN.md with rival hypotheses, method, data, controls, criteria and limitations. Date all choices made after seeing any results. Create the three indexed subfolders.
- [ ] Update status, plan and root. Keep findings labelled and provide reading order, links to related phases and reciprocal paper links.

### Close a phase

- [ ] Recheck the exact criterion, all routes and claims, counterexamples, assumptions, sources, independent controls and limitations. A negative outcome receives the same audit.
- [ ] Write FINAL-MEMO.md with answer, scope, evidence, failures, limitations and next dependency. Mark CLOSED with a one-sentence outcome.
- [ ] Synchronize phase index, root, status, plan, ledger and any article links. Run [verification](05-meta-and-planning/verify.py). A phase closure cannot by itself settle the program.
- [ ] If repeated attempts stall on the same missing input, write an impasse audit naming repetitions, absent evidence and concrete conditions for progress. Do not manufacture a phase or a result to avoid a gap.

### Add a source

- [ ] Preserve the original and exact version in a subject folder. Index authors, title, year, version, DOI or stable URL, page and equation or theorem, utility and read depth. Label preprints. Document inaccessible items separately.
- [ ] Record SHA-256 for each archived file. For large data include license, provenance, recovery command, version, integrity test and any transformations. Ignore only regenerable payloads. Check the catalog and phase bibliography.

### Add a foundation

- [ ] Name at least two uses, sources and exact locations. Reconcile hypotheses, notation, conventions and domains. Identify reconstruction versus addition, verify the derivation and update the index and ledger.

### Add or revise a paper

- [ ] Central claims are PROVED or CITED, with priority search complete. Follow [editorial section 7](04-papers/guidelines.md#7-prepublication-verification).
- [ ] Include main.tex, PDF and README with results, provenance, page count and review status. Update both indices, phases and reciprocal links on every revision. No filler and no release by default.

## Physics literature access

Each round, search the project's GS arXiv Physics index first, including relevant adjacent categories. Use the GS source archive for arXiv texts, without visiting arxiv.org. Read the full relevant TeX including inputs and appendices when checking a result. Record versions, coverage, cached versus live access and any missing sources. Metadata matches alone cannot settle priority.
