# Can an internal record identify a constituent of the electron?

## Record check

12 December 2026. Read the [rules](../GUIDELINES.md), [brief](../01-context/RESEARCH-BRIEF.md), [prior routes](../05-meta-and-planning/ROUTES-INDEX.md) including 024-16, 025-1 and 025-8, [composite motion](COMPOSITE-MOTION.md), [memory comparison](../03-research/phase-025-coherent-record/MEMORY.md), [spin controls](../03-research/phase-025-coherent-record/TEST.md) and [shared reference design](../03-research/phase-026-shared-standard/DESIGN.md). Local and context searches covered compositeness, constituent, hidden dimension, spin, memory and substructure. See the [particle sources and search limits](../00-references/electron-structure/), [earlier catalog](../00-references/composite-motion/) and [spin–motion proposals](../00-references/coherent-record/). This addresses both phase 025 and phase 026, and provides an interpretation rule for later D and F tests. The question here is identification from data. The center-of-mass commutator in DC1 is a separate issue.

## ZE1 · CITED · What spin and magnetic measurements establish

In the [Standard Model classification](https://home.cern/science/physics/standard-model/) the electron is an elementary lepton. A two-component spin label can be part of an elementary one-electron model. For example [Massini et al., preprint, pp. 1–2, (5)](../00-references/coherent-record/quant-ph-0105131v1.pdf) propose entangling the spin and cyclotron motion of one trapped electron. The external oscillator levels are states of the trapped motion. Spin up and down along one chosen axis are two alternatives of the spin degree of freedom. Neither assignment requires postulating smaller constituents. That proposal does not supply the neutral-spin controls assumed in 025.

[Fan et al., preprint, p. 1](../00-references/electron-structure/2209.13084v2.pdf) explain how additional particles and electron substructure could each shift the magnetic moment. The comparison must include the predicted radiative terms and uncertainties in its inputs. A difference from the bare Dirac value alone cannot isolate substructure. [CMS, preprint, abstract and summary](../00-references/electron-structure/2001.04521v2.pdf) report no significant excess in a specified search for excited leptons decaying via contact interactions. The production and decay assumptions matter. See also [PDG discussion and limits](../00-references/composite-motion/). An excited **electron species** in such a search differs from exciting a known electron into the next orbital of a trap.

## ZE2 · PROVED · An exact observational equivalence

Suppose the elementary description uses a two-component spin S, motion and explicitly priced apparatus. Let a second description have an internal space K with an isometry $J:S\to K$. Write $V=I\otimes J$ on the total accessible space with identity on everything else, rearranging the factors as needed. Assume equal resources and the following on the tested settings.

1. Every tested preparation is carried from $\rho$ to $V\rho V^\dagger$.
2. Each chosen conditional operation, including displacement, losses, measurement updates and subsequent controls, has an intertwining version on the encoded subspace. For each outcome y it satisfies
$$
 \widetilde{\mathcal I}_y(V A V^\dagger)=V\mathcal I_y(A)V^\dagger
$$
for the trace-class inputs encountered. For terminal effects it is enough that $V^\dagger\widetilde E_y V=E_y$.
3. The representation of each charged control on the code is the same under V. Arbitrary additional states outside the code are never populated in this test.

Then every finite adaptive record has identical probability in the two descriptions. The unnormalized conditional state at the initial node is related by V. Given this identity at a node, the same history selects the same operation and the displayed equality carries the identity to each child. Taking a trace gives the probability of every path by isometry. Coarse graining, classical calibration and arbitrary decisions based on those paths preserve equality. The likelihood ratio is one on the common support for any number of independent runs.

**Counterexample to identification.** Take $K=S\otimes B$ for a hidden two-level system, $J\psi=\psi\otimes|0\rangle_B$, and all accessible operations acting as identity on B. One may equally conjugate the whole construction by a fixed internal unitary encoding the doublet in correlated states. The hidden factor could be an unobserved external register as far as these measurements can tell. This is an operational model, without a dynamical theory of a composite lepton. At the other extreme the same spin statistics require no such extra factor at all. In particular a measured gain in delayed sign accuracy consistent with phases 025–026 would not favor either explanation. Equality of a few scores would be a still weaker test.

## ZE3 · PROVED · A diagnostic for an omitted degree of freedom

Run a **different** experiment. Pick one of three equally likely secret labels and attempt to pass it to a reader through a single isolated two-level spin. Permit a common independent classical seed. Require that conditional on that seed every state reaching the reader factor as $\rho_x\otimes\tau$ with a common auxiliary state, or be a fixed channel applied to this product. There is no initially shared entanglement, hidden classical copy of x, timing side channel or postselection. In particular the motion and clock may not convey label-dependent correlations. A fixed channel can be pulled back into the measurement, and tracing the common auxiliary state against it gives a POVM $E_x$ on the spin. Then
$$
 P_{\rm correct}=\tfrac13\sum_x\operatorname{tr}(\rho_x E_x)
 \le\tfrac13\sum_x\operatorname{tr} E_x=\tfrac23 .
$$
The inequality uses $0\le\rho_x\le I$. Equality requires each nonzero $E_x$ to lie on the unit eigenspace of its corresponding state. Three pure trine states with Bloch directions 120 degrees apart and effects $2\rho_x/3$ attain it, since their Bloch vectors sum to zero. Mixing over independent seeds leaves the bound unchanged. This is the familiar dimension bound, compare [Saha and Chaturvedi, preprint, pp. 4–5, (17)](../00-references/electron-structure/1802.07215v4.pdf) and [de Vicente, preprint, pp. 1–2](../00-references/electron-structure/1809.02414v3.pdf). The number $2/3$ has no role as a ceiling for the two-sign experiment. That experiment explicitly includes motion and a reference.

**Decisive control.** Knowing the marginal of every auxiliary system is insufficient. Three orthogonal Bell states of spin and an accessible external two-state system have exactly the same individual marginals, $I/2$, yet a joint projection recovers all three labels perfectly. For instance take $(|00\rangle\pm|11\rangle)/\sqrt2$ and $(|01\rangle+|10\rangle)/\sqrt2$. This changes no constituent assumption. It falsifies an inference from identical auxiliary histograms to the required product structure. If the actual three joint inputs are within mean trace distance $\delta$ of the product model, the bound becomes $2/3+\delta$ by the positive part of each traceless difference. This requires an independent bound on the **joint** leakage. The two equal marginals supply none.

## ZE4 · OPEN · What observation could separate the explanations?

An additional effective level would first demand controls against orbital, valley, photon, environmental, timing and detector memory, including a change of trap and field. A discrepancy could also isolate an interaction outside the original model without implying any constituents. To give an electron-structure hypothesis predictive content one must specify a coupling that breaks ZE2, fit it on one observable and independently test a linked prediction. Examples of relevant data include a magnetic moment after Standard Model corrections, momentum-transfer dependence of scattering amplitudes and a proposed excited-lepton production and decay channel. Those effects need not coexist in every model. There is no model-independent conversion from the sign advantage, a two-level dimension witness or magnetic precision to an electron radius. The present project has neither such a verified microscopic fit nor experimental evidence of constituent particles.

## ZE5 · PROVED · An adjustable counterexample

**Illustrative extension after inspection, 12 December 2026.** Rechecked the ZE3 assumptions and [decision rule](../03-research/phase-024-delayed-axis/DECISION.md). The full-coherence endpoint uses the familiar dense-coding idea of [Bennett and Wiesner, 1992, p. 2881](https://courses.grainger.illinois.edu/phys513/sp2019/reading/week9/PhysRevLett.69.2881.pdf#page=1). Additional literature searches used dense coding, EPR pairs, three messages and partial entanglement. This is a worked example with a direct derivation, without a novelty claim.

Let the first bit denote spin and the second a two-state external memory. For equally likely messages A, B and C prepare respectively
$$
 |\psi_{\pm}\rangle=\sqrt{1-p}|00\rangle\pm\sqrt p|11\rangle,\qquad
 |\chi\rangle=\sqrt{1-p}|10\rangle+\sqrt p|01\rangle,\qquad 0\le p\le1/2 .
$$
Start with the plus state shared between sender and reader. The sender can generate the other two by a phase or a flip of the spin alone. On the memory apply the identity with probability $(1+v)/2$ and a sign flip with probability $(1-v)/2$, discarding the key, $0\le v\le1$. This multiplies off-diagonal terms between distinct memory levels by v. The optimal probabilities for the specified encodings are
$$
 P_{\rm spin}=2(1-p)/3,\qquad P_{\rm external}=1/3,\qquad
 P_{\rm joint}=(2+2v\sqrt{p(1-p)})/3.
$$
The external marginal is $\operatorname{diag}(1-p,p)$ for every message. The spin marginals are this same diagonal twice and its reverse once. Choosing the largest prior-weighted diagonal in each outcome is optimal since all are diagonal in the same basis. For the joint optimum parity separates C perfectly. On the even space the two equiprobable states differ by a matrix with zero diagonal and off-diagonal $2v\sqrt{p(1-p)}$. Its eigenvalues are opposite, with that magnitude. A measurement in the two Bell directions of this space attains the binary success $(1+2v\sqrt{p(1-p)})/2$ by the positive-part bound. Combining with C gives the formula. At $p=1/2,v=1$ each side alone is exactly blind and the pair is perfectly informative. At $v=0$ classical correlation still separates parity, but never distinguishes A from B. The [interactive example](../05-meta-and-planning/12-CORRELATIONS.html) is a separate ideal experiment with no erasure, energy restriction or oscillator. It cannot be used as an estimate for the phase 026 detector.

## One spin operation with unrestricted prior correlations

### Record check

13 December 2026. See [design](../03-research/phase-039-training-cost/DESIGN.md), [context](../01-context/), [particle and communication sources](../00-references/electron-structure/), [calibrated memory](../03-research/phase-027-memory-witness/), [finite identification](../03-research/phase-039-training-cost/IDENTIFICATION.md) and [routes through 039-172](../05-meta-and-planning/ROUTES-INDEX.md). The keyword coverage and incomplete priority check are in the particle catalog. ZE3 restricts the inputs to a product with a common auxiliary state. Here the spin may already be entangled with motion or a detector memory. This is a distinct test of the encoding operation. The equal-weight simplex and noise examples below were selected after inspecting the known bound. No experimental data. See the [interactive comparisons](../05-meta-and-planning/17-SPIN.html).

### ZE6 · PROVED · A bit carried entirely by correlations

A single electron has two orthogonal orbital modes $L,R$ and a spin doublet. In the ideal model, choose a uniform hidden sign $s\in\{-1,1\}$ and prepare
$$
 |\psi_s\rangle=(|\uparrow,L\rangle+s|\downarrow,R\rangle)/\sqrt2 .
$$
Both reduced states are $I/2$ for either sign. Every measurement confined to either subsystem has success $1/2$. Recombine the paths in the basis $(L+bR)/\sqrt2$ and measure spin in $(\uparrow+a\downarrow)/\sqrt2$, for signs $a,b$. These two projective measurements commute because they act on different factors. If a random phase flip has attenuated the off-diagonal entries by a real factor $0\le v\le1$, the Born probabilities are
$$
 p(a,b\mid s)=(1+v s a b)/4 .
$$
Guess $s=ab$. Success is $(1+v)/2$. This is optimal since the states differ by a matrix with eigenvalues $v,-v$ on the occupied span and zero elsewhere. A binary effect cannot collect more than its positive part. At $v=1$ this recovers a full bit with no constituent assumption. At zero the states agree. This experiment reads a relative phase. The path taken, absolute trajectory and a pair of precise canonical values remain undetermined. It is the two-sign part of ZE3 with an orbital reference specified explicitly.

### ZE7 · CITED · The entanglement-assisted dimension bound

[Tavakoli et al., preprint v3](../00-references/electron-structure/2103.10748v3.pdf), pp. 7–8, Proposition 1 and (29)–(31), [published 2021](https://doi.org/10.1103/PRXQuantum.2.040357), bound the optimal guess probability by the largest prior times the product of message dimension and maximal Schmidt number. A two-dimensional quantum message with arbitrary prior entanglement thus permits at most four times the largest prior. The bound is informative for five equiprobable choices. Its numerical value of 4/5 is unrelated to the transmission in the [two-occupation paper](../04-papers/02-optimal-capture-modes/).

### ZE8 · PROVED · A five-choice test with noise on the spin

**Definition.** Start with a spin $S$ of dimension two and any auxiliary system $B$ in a common state. B includes motion and every register that could reach the decoder. Draw a fresh label $j$ uniformly from five after preparation. One trace-preserving local channel chosen by j acts on S only. Its only output to the reader is this doublet. There can be arbitrary prior correlations. Before the joint readout there is an independent known spin Pauli channel with probabilities $p_k$ for $P_k=I,X,Y,Z$ and no error flag. All subsequent processing is common, with one final guess including any assigned on rejection. There is no intervening interaction with B during encoding and no other message. This is a resource assumption requiring independent calibration.

**Proposition.** Over initial states, encoders and joint measurements, allowing two orbital modes as B, the optimum is
$$
 P_{\rm guess}^\star=\frac45\max_k p_k .
$$
For pure dephasing with probabilities $((1+v)/2,0,0,(1-v)/2)$ it is $2(1+v)/5$. In particular the noiseless ceiling is 80 percent. It applies to arbitrary correlations with B. It is a ceiling on a specified task, with no implication for a different number of messages.

**Upper bound.** Each encoded density $\rho_j$ has the same B marginal $\tau$ by trace preservation. The identity
$$
 \sum_{k=0}^3 (P_k\otimes I)\rho_j(P_k\otimes I)^\dagger=2I_S\otimes\tau
$$
follows by summing its two-by-two blocks. Positivity bounds the noisy state by $2(\max_k p_k) I_S\otimes\tau$ in operator order. Taking traces against the five decoding effects and summing yields the claim, since their sum is identity. The argument is valid on an arbitrary auxiliary Hilbert space with trace-class states. For the noiseless case the only necessary hypothesis in this proof is a common **joint** B marginal, even if the preparation mechanism differs. Separate histograms of parts of B do not establish that hypothesis.

**Attainment with equal performance on every label.** In the real hyperplane perpendicular to $\mathbf{1}$ in $\mathbb R^5$, take
$$
 q_j=\sqrt{5/4}\,(e_j-\mathbf{1}/5).
$$
These are unit vectors. Direct summation gives $\sum_j q_j q_j^t=(5/4)I$ on the hyperplane. Choose any orthonormal coordinates there and write $q_j=(a_j,\boldsymbol b_j)$. Act on the spin with $U_j=a_j I+i\boldsymbol b_j\cdot(X,Y,Z)$. The Pauli relations give $U_j^\dagger U_j=I$. Use the state $\Phi=(|\uparrow,L\rangle+|\downarrow,R\rangle)/\sqrt2$ and write $\phi_j=(U_j\otimes I)\Phi$. The images of the four coordinate vectors are an orthonormal complex basis by Pauli trace orthogonality. Thus $\sum_j|\phi_j\rangle\langle\phi_j|=(5/4)I$ on the four-dimensional system. Undo a most likely error on S and use the five effects $(4/5)|\phi_j\rangle\langle\phi_j|$. Every other Pauli error has zero overlap with the correct vector, since its product with the correction has trace zero and the reduced spin is maximally mixed. The conditional success equals $4\max_k p_k/5$ for each label. Either subsystem alone is blind in this construction. This requires a coherent joint analyzer and does not assert that the nine-word detector implements it.

### ZE9 · PROVED · An ordinary route past 80 percent

Suppose an extra orthogonal time slot reveals the label perfectly with probability $q$ independent of j. The remaining trials use ZE8 with exactly the same priors. The reader can distinguish the flagged sector from the unflagged one. Conditioning on the sector proves and attains
$$
 P^\star=q+(1-q)4\max_k p_k/5 .
$$
In the noiseless case a 10 percent leak produces 82 percent success with the same elementary electron. The change violates the spin-only encoding restriction. No calibration of spin alone can rule it out. With perfectly readable distinct orbital slots the information can be carried entirely by motion.

### ZE10 · CONDITIONAL · A finite falsification rule

If every trial, conditional on history, differs from some admissible ZE8 ensemble by at most $\delta$ in prior-averaged **joint** trace distance before a common readout, the probability of a correct guess rises by at most $\delta$. This follows by applying each decision effect to the positive part of its trace-zero difference. Include every accessible leakage register in the comparison. A bound on the average trace distance of spin marginals alone is insufficient. Any uncertainties in the channel must be included or use the noiseless ceiling.

For a predeclared $\delta\le .01$ and 50,000 fresh uniform choices, 41,000 or more correct guesses have probability at most $\exp(-10)$ under this null. Indeed for a success indicator with conditional mean m, the log moment generating function of its centered value has zero initial value and derivative, and second derivative at most $1/4$ by the tilted Bernoulli variance. Iteration bounds the moment generating function of the centered sum by $\exp(Nt^2/8)$. Markov's inequality with $t=4(.82-.81)$ gives the stated upper tail. This is a one-sided bound for one fixed test. An independent uncertainty in certifying the leakage premise requires its own failure allowance. There is no assertion of power against local alternatives or of an available one-percent calibration.

**OPEN ZE4.** A rejection challenges the combined assumptions of isolation, the doublet, apparatus and calibration. Repeat under changed orbital confinement, time windows, spin axes, reference and detector. Blind the choice electronics, monitor timing and radiation, test for label-dependent losses and reverse the control order. A different internal state, an unmodeled interaction and ordinary leakage are rival explanations. To infer constituents requires a dynamical model predicting a second, discriminating measurement outside these fitted data. Neither the noiseless ceiling nor a breach alone determines a microscopic structure.

## Can two interventions reveal what carries a record?

### Record check

13 December 2026. See the separate control in [design](../03-research/phase-039-training-cost/DESIGN.md), [order and trace sources](../00-references/electron-structure/), [context](../01-context/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-218, ZE2, ZE4 and ZE8–10. This example tests a dynamical prediction for a doublet. It changes the intervention and the readout from the earlier message test. It is independent of the two calibration devices. The probability example and counts were chosen after inspection. No data were acquired.

### ZE11 · CITED · Two known identities

The [Fricke trace identity, Goldman, preprint v1, (2.2.8)](https://arxiv.org/pdf/0901.1404v1#page=12) gives $\mathrm{tr}(ABA^{-1}B^{-1})=x^2+y^2+z^2-xyz-2$ for $A,B\in SL(2,\mathbb C)$ and $(x,y,z)=(\mathrm{tr}A,\mathrm{tr}B,\mathrm{tr}AB)$. The coherent difference of AB and BA at a balanced port is familiar from [Procopio et al., preprint v1, (1)](https://arxiv.org/pdf/1412.4006v1#page=2). Compare [Swingle et al., preprint v3, (2)–(3)](https://arxiv.org/pdf/1602.06271v3#page=2). These are precedents for the ingredients of the control.

### ZE12 · PROVED · Predict one probability from three other settings

**Model.** A single incident electron enters an ideal balanced two-path interferometer. The path is prepared independently in $(|0\rangle+|1\rangle)/\sqrt2$. Each arm implements a specified product of the same two fixed operators $A,B\in SU(2)$ on the spin. The known free propagation and relative scalar phases have been compensated. All other systems see identical evolution on both paths. Both exits are counted. This mathematical comparison can use separate copies of gates in each arm with fixed timing. It assigns no advantage for query count or indefinite causal order.

If the arms apply U and V, interference in the plus/minus basis gives
$$
 C(U,V)=p_+-p_-=\operatorname{Re}\operatorname{tr}(\rho U^\dagger V),\qquad
 p_-=\tfrac14\operatorname{tr}\rho (U-V)^\dagger(U-V).
$$
Here $\rho$ is the reduced spin state. Expansion of the two output amplitudes gives both formulas, including for a mixed spin by linearity. Correlations with systems evolving identically on the two paths are allowed. All operators are bounded. For each $W\in SU(2)$, $W=wI+i\boldsymbol w\cdot\boldsymbol\sigma$ with real coordinates on the unit three-sphere, so $(W+W^\dagger)/2=wI$. The real contrast equals half the trace for every spin input.

Measure $a=C(I,A)$, $b=C(I,B)$ and $c=C(I,AB)$ on independent runs. Reserve the fourth setting $(AB,BA)$ for prediction. With $\boldsymbol u,\boldsymbol v$ the vector parts of A and B, Pauli multiplication gives $c=ab-\boldsymbol u\cdot\boldsymbol v$ and $AB-BA=-2i(\boldsymbol u\times\boldsymbol v)\cdot\boldsymbol\sigma$. Hence
$$
 \boxed{p_-(AB,BA)=(1-a^2)(1-b^2)-(ab-c)^2
 =1-a^2-b^2-c^2+2abc.}
$$
This is ZE11 in real spin coordinates. The expression is invariant under a common spin basis change and interchange of A and B. It is the Gram determinant of the two vector parts. It vanishes exactly for collinear parts, including a zero part. It equals one exactly for perpendicular unit parts. All intermediate values are attainable by varying the angle between unit parts. Conversely $|a|,|b|\le1$ and a nonnegative right side suffice to construct vectors of the required lengths and dot product, taking a zero vector when necessary. This supplies a complete consistency test for these four real numbers within the model. It does not determine the physical origin of the matrices.

### ZE13 · PROVED · An entire interval of false constituent signals

At $a=b=c=0$, the fixed model predicts the minus port with certainty. For example, use $A=i\sigma_x$, $B=i\sigma_z$. Now take two independent fair classical signs r and s in the control electronics. Keep them fixed across the two paths of each shot, resampling on each subsequent shot regardless of setting. Set $A=ir\sigma_z$ and $B=is\sigma_z$. The first two contrasts vanish identically. The third is $-rs$ and averages to zero. The gates commute in every shot, so the minus probability on order reversal is zero. Mixing the two procedures with probability q of the first gives exactly the same three mean contrasts and **any** fourth probability $q\in[0,1]$. All use an elementary spin doublet. Even independent and identically distributed attempts permit this discrepancy. It is the stability of the operations within the ensemble that matters. Averaging the three traces before applying a nonlinear identity can destroy its predictive content.

One can encode this classical mixture by block diagonal unitaries controlled by a register with orthogonal labels for the five possibilities. Putting that register in the apparatus or mathematically adjoining it to the electron gives the same probabilities after tracing it out. ZE2 also permits extra unpopulated levels when all four numbers agree. A discrepancy can locate a missing assumption without locating a constituent. An actual structure model must break this observational equivalence in a separately controlled experiment.

### ZE14 · CONDITIONAL · A possible rejection criterion

Use four predeclared settings and 2000 independent incident attempts per setting in a randomized schedule. Score both outputs as $+1,-1$ and assign a fair bit on every loss, including unclassified exits. Assume an independent calibration bounds the absolute bias of the expected sign in each setting, relative to the ideal fixed model, by .01 including phase, unequal splitting, gate error and loss. Keep the calibration failure probability separate. These are assumptions. No implementation accuracy is established.

The centered Bernoulli argument of ZE10, rescaled to signs, bounds the joint probability that any empirical sign mean misses its expectation by more than .10 by $8e^{-10}<.000364$. Under the null add .01 for bias. Intersect the first three intervals of radius .11 with $[-1,1]$ and compare the range of the polynomial in ZE12 to the observed minus fraction plus or minus .055. Empty feasible intersection rejects the fixed model on this test. In particular, observed first three absolute contrasts at most .10 imply a predicted minus fraction at least $1-3(.21)^2-2(.21)^3=.849178$. An observed fraction at most .10 allows at most .155. This conflict would be unambiguous under the stated error budget. ZE13 gives it an ordinary competing explanation.

Before inferring structure, log the applied rotations shot by shot and compare the average of the conditional predictions with the prediction from the pooled data. Change the orbital paths, apparatus and phase standard independently. The same three contrasts and different order response can persist under unresolved classical variation. A microscopic alternative must specify a coupling and successfully predict an independent quantity such as the momentum-transfer dependence of a scattering amplitude after known corrections. Neither this control nor an improvement in reconstructing motion supplies that prediction. The electron-composition question ZE4 remains OPEN.

**CITED ZE1, experimental illustration.** In [Fan et al., preprint v2, PDF p. 2](../00-references/electron-structure/2209.13084v2.pdf), the magnetic gradient makes the axial oscillation frequency sensitive to spin and cyclotron transitions of one trapped electron. The experiment uses a controlled interaction to infer spin from motion. Inferring motion from spin would require specifying the prepared correlation or a reciprocal interrogation protocol and its noise.

## Can a spin test survive classical changes between shots?

### Record check

13 December 2026. Rechecked ZE2, ZE4 and ZE11–14, the [brief](../01-context/RESEARCH-BRIEF.md), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-235, [design and choices made after inspection](../03-research/phase-039-training-cost/DESIGN.md#cross-task-check-and-separate-spin-interpretation) and [prior work](../00-references/electron-structure/#repeated-gates-and-matrix-identities). The test changes the intervention. Replace a nonlinear function of pooled contrasts by a single amplitude constrained to vanish separately on every launch. This is an ideal coherent-control model, independent of the detector training budget.

### ZE15 · CITED · The matrix identity and its physical projection

For any two complex $2\times2$ matrices $A,B$, the commutator $C=AB-BA$ is traceless and $C^2=-\det(C)I$ by Cayley–Hamilton. Hence $[C^2,A]=0$. See [Navascués and Vértesi, v6, sections 2–3, (5) and Table 1](https://arxiv.org/pdf/1509.04507v6#page=3) for the identity and annihilating projections. [Navascués, v4, (3) and Appendix A](https://arxiv.org/pdf/1710.02470v4#page=4) implements homogeneous matrix polynomials via probe projection. In particular a probe isometry with components $A/\sqrt2,B/\sqrt2$ for unitary gates creates the entire string register after five repetitions. A signed projection on the six selected strings gives the polynomial below with amplitude denominator $\sqrt{32\cdot6}$. Preparing only six paths changes that normalization. The identity and general projection method have established priority.

### ZE16 · PROVED · A dark output with a minimal number of gate applications

In one launch prepare six equally weighted coherent paths independently of the spin. They apply the following ordered products, rightmost gate first. The signs specify the normalized output vector, with magnitudes $1/\sqrt6$.
$$
 \begin{array}{c|ccc}
 + & BABAA & AABBA & ABAAB\\
 - & ABBAA & BAABA & AABAB
 \end{array}
$$
One output therefore has Kraus amplitude
$$
 K=\tfrac16[C^2,A],\qquad p_{\rm port}=\operatorname{tr}(\rho K^\dagger K).
$$
The two $ABABA$ terms cancel in the expansion. Complete both path vectors to unitary beam splitters. Count this port over **all incidents**, including losses as no click. Each path has five gates, three of type A and two of type B. Full coherence, calibrated path phases, identical copies of each gate in all slots of a given launch and no additional path-dependent evolution are required. No superposition of causal orders is required. The products can run in five synchronized slots. Independent phase factors common to each gate type cancel from the probability because the counts agree.

ZE15 forces zero for any $U(2)$ pair in that launch. A spin entangled with a passive spectator also gives zero since the amplitude is then $K\otimes I$. Either gate and the state may change arbitrarily from shot to shot, even adaptively. This removes the particular averaging failure of ZE13. Equal spin channels averaged over a shot ensemble do not suffice. Coherent action in each path is an additional assumption.

**Length check.** Consider a single scalar path port with no interspersed target operations and no inverse gates, summing words in two arbitrary unknown unitaries. Require zero for all qubit pairs and all inputs. A zero matrix polynomial on unitaries is zero on arbitrary complex square matrices of the same dimension. Indeed fix the left and right unitaries of a singular-value decomposition and first vary the diagonal entries independently on the complex unit circle. Polynomial uniqueness extends each variable to the full plane. Apply this to both matrices. Separate bidegrees by scaling A and B independently. Zero minority count gives no identity, and one B gives $\sum c_i A^i B A^{m-i}$. Taking diagonal A and the 12 entry separates all coefficients.

For length at most five the only remaining case up to exchange has two B's and $m\le3$ A's. Write
$$
 \sum_{i+j+k=m} c_{ijk} A^i B A^j B A^k,\qquad
 P(x,y,z)=\sum c_{ijk} x^i y^j z^k .
$$
For $A=\operatorname{diag}(x,y)$ the 12 entry has independent coefficients $P(x,x,y)$ and $P(x,y,y)$ at $B_{11}B_{12}$ and $B_{12}B_{22}$. The 11 entry at $B_{12}B_{21}$ gives $P(x,y,x)$. Consequently P contains all three distinct linear factors $x-y,y-z,z-x$. This forces $m\ge3$ for a nonzero coefficient vector. At $m=3$ only a scalar multiple of their product is possible. ZE15 exhibits that multiple. Thus five is minimal in this class, with exactly two independent length-five identities on exchanging A and B. This agrees with the codimension $32-30$ in ZE15. It is no lower bound for protocols with other primitives.

### ZE17 · PROVED · Sharp bright alternative in the same class

With unitaries in arbitrary dimension put $B_j=A^j B A^{-j}$. Direct expansion gives
$$
 6K A^{-3}=B_0(B_1-B_2)+B_1(B_3-B_1)+B_2(B_2-B_3).
$$
On a unit input v set $x=B_1v,y=B_2v,z=B_3v$. The norm is at most the perimeter of this triangle. Its squared side lengths sum to $9-\|x+y+z\|^2$, so Cauchy–Schwarz bounds the perimeter by $3\sqrt3$. It follows that
$$
 0\le p_{\rm port}\le 3/4 .
$$
Equality in the upper norm estimate needs a centered equilateral triple and alignment of the three summands. Take a three-level system with $A|j\rangle=\omega^j|j\rangle$, $B|j\rangle=|j+1\bmod 3\rangle$, $\omega=e^{2\pi i/3}$. Then $B_j=\omega^j B$, and the displayed sum is $3(\omega-\omega^2)B^2$. This realizes $3/4$ on every input to the three levels. A mixed input attains the maximum precisely if supported on maximum right singular directions of K with squared singular value $3/4$.

For an arbitrary normalized input and single output path vector the sum of magnitudes of the grouped word coefficients is at most one by Cauchy–Schwarz. By ZE16, at length at most five every qubit-null port is a linear combination of the displayed K and the version with A and B exchanged. Their word supports are disjoint and each coefficient list has absolute sum one. Hence the two scalar multipliers have absolute sum at most one. The same $3/4$ bound holds by the triangle inequality. This statement prices **one** monitored output in the specified path model.

### ZE18 · NO-GO · A bright output cannot locate a constituent

Use an ordinary electron spin and one external two-level memory. Identify $|00\rangle,|01\rangle,|10\rangle$ with the three basis vectors above and let both gates fix $|11\rangle$. The same input on the first three states gives $3/4$ with no electron substructure. With a passive memory the result is zero. Even keeping only a qubit, a sign error on the three negative paths can give probability one for $A=B=I$. This violates the common path-phase assumption. An inaccessible constituent with all gates acting trivially on it can equally well remain invisible.

A reliable excess would reject a **closed, repeatedly addressed doublet with the stated controls**. It would identify neither the location nor the microscopic nature of an additional degree of freedom. To test a microscopic hypothesis, first vary or remove the external memory, change guides and spin couplings, and independently certify path phases and loss. Then require a specified microscopic model to predict a separate observable, such as a momentum-transfer dependence in scattering, using parameters fixed in advance. The conditional microscopic question in ZE4 stays open.

### ZE19 · CONDITIONAL · How imperfect repetition enters

An illustrative decision after inspection. For each launch assume a common ideal pair of qubit unitaries. Each actual occurrence differs in operator norm by at most .01 from its ideal gate on the full common space including spectators. Assume unitary implementations or consistent contractions in the same dilation. The signed path recombination has additional amplitude error at most .01 in operator norm. Telescoping each product of contractions costs at most .05. The six absolute path weights sum to one, giving final amplitude norm at most .06. Allow a further .001 upward probability bias for dark counts and unmodeled readout. Conditional on every previous history the port probability is then at most $.06^2+.001=.0046$.

For 1,000 incident attempts, fix the rule to reject this joint model at 30 or more clicks. For the sum X of clicks, iterate the conditional moment of two to the power of each bit. Markov gives
$$
 \Pr(X\ge30)\le(1.0046)^{1000}2^{-30}<10^{-7}.
$$
Add any independent calibration failure probability separately. These budgets are hypotheses. No measured gate error, device realization or click count is reported. The [verifier](../05-meta-and-planning/verify.py) checks the word expansion, ordinary qubit cancellation, the exact three-level example and the rational threshold.

### ZE20 · PROVED · A matched reference for ordinary phase errors

**Record check and extension after ZE18.** Rechecked the [prior record](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/) and local null experiments. A web search on phase leakage, reference ports, interferometric nulling and multibeam phase errors returned optical nulling and two-slit work as leads only. This extension tests the explicit phase counterexample in ZE18. It uses the same calibrated splitters with an extra control setting. No priority inference follows from the search.

Let u be the uniform path vector and v the normalized signed vector in ZE16. In a common launch model let W be the unitary controlled by the path word and let $P=|u\rangle\langle u|\otimes I$. The science event has effect $E=W^\dagger(|v\rangle\langle v|\otimes I)W$. For qubit gates ZE16 gives $EP=0$, hence $E\le I-P$. Switch off the gates on randomly interleaved control launches and measure the **uniform** port P. The joint path and target state just before W must have the same distribution in both settings, including any shared classical variables that determine the gates. Under those assumptions
$$
 \boxed{p_{\rm test}+p_{\rm return}\le1.}
$$
The projection argument works for arbitrary path states, including random phases that can be moved before the controlled gates. Loss after either projection without false counts only reduces the left side. Calibration must exclude changes in the paths caused by the switch itself. This is a statement about population probabilities. Finite frequencies would require simultaneous bounds and a switching-bias allowance.

The [interactive control](../05-meta-and-planning/spin-interference.html) compares two explicit models with a common test probability $t\in[0,.75]$.

* With closed spin gates $A=B=I$ put phase $\phi$ on the three negative paths. The signed and uniform projections have probabilities $\sin^2(\phi/2)=t$ and $\cos^2(\phi/2)=1-t$. This saturates the bound.
* Prepare the perfect path and activate the three-level block of ZE18 with probability $4t/3$, using the identity otherwise. The test gives t. Switching both gates off leaves perfect return, with probability one.

At $t=.75$ the first model has $\phi=120^\circ$ and return .25. The second has return one. An external system interacting during the words accounts for the violation. An unobserved microscopic system with identical couplings could give exactly the same data. This extra control rules out the stated common path noise explanation for a true excess without choosing between these two locations.

### ZE21 · CONDITIONAL · One finite decision for the two settings

**Extension after inspecting the two extreme predictions in ZE20.** Use 200 incident launches and one independently randomized fair setting per launch, after preparing the shared path state. Count a hit if the test port clicks on an active launch or the uniform port clicks on a control launch. Record every other outcome, including a lost electron, as zero. No conditioning on the number assigned to each branch. Require a separate bound .01 on the absolute error of each conditional hit probability, including switching bias and readout error, at every history. Under ZE20 the chance of a hit given the past is at most $.5+.01=.51$. Under the particular perfectly active memory alternative with $t=.75$ it is at least $.875-.01=.865$.

Freeze a rule before acquiring data. Reject the matched closed-doublet model at 140 hits or more. For the upper error, represent each bit using a fresh independent uniform variate and its conditional success probability given previous bits. Replacing that probability by .51 dominates the bit at every step. For the lower error use the reverse coupling with .865. Consequently the two error probabilities are bounded respectively by
$$
 \Pr(\operatorname{Bin}(200,.51)\ge140)<3.693\times10^{-8},\qquad
 \Pr(\operatorname{Bin}(200,.865)<140)<3.88\times10^{-10}.
$$
These are exact binomial sums with rational parameters in the [verifier](../05-meta-and-planning/verify.py). Any calibration failure is additional. The second bound is for the specific bright benchmark alone. This comparison needs 200 launches **after** independent calibration, whose cost has not been determined. No inference of a constituent or feasibility of these tolerances follows.
