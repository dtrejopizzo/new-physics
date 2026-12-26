# Priority audit of the finite reference

12 December 2026. **OPEN.** The basic instrument, the binary optimum with ideal readout and the adjacent harmonic-mean phase information each have direct predecessors. A combined constrained optimum needs its own comparison. All numbered sources are [archived preprints](../../../00-references/finite-reference/README.md) with dates, versions and reading depth. Equation and page numbers refer to the local versions.

## Record check

Compared the [frozen receiver class](../DESIGN.md), the [temporal instrument](../INSTRUMENT.md), the [reference profile](../REFERENCE-PROFILE.md), [routes 006-3 and 006-4](../../../05-meta-and-planning/ROUTES-INDEX.md), [previous search](../../phase-006-modular-reconstruction/bibliography/SEARCH.md) and the [research brief](../../../01-context/RESEARCH-BRIEF.md). Searched local records for reference phase, calibration record, phase tag, first harmonic and twirling. The earlier angular bound and the temporal gate optimum were obtained with a specified alignment. The present comparison fixes the same fresh reference and record rule across two separate downstream experiments. It does not measure both objectives on the same electron.

## What was already available

### Conserved charge, calibration and transmission

**CITED.** Sources 1 and 4 identify the first band of coherence as a resource. In 1, pp. 6–8, Propositions 4–5 bound the trace norm of each mode under covariant operations, including the mean over recorded branches. For a nondegenerate ladder the first band has singular values $|R_{n,n-1}|$ by the weighted-shift expression immediately before (2.18). Equations (2.23)–(2.26) already give the Fourier multiplier of a random classical phase and exhibit complete loss of a selected harmonic. Equations (2.27)–(2.29) on p. 9 explicitly combine the reference and signal in opposite coherence bands under a common uniform phase. This keeps the full operators in those bands. The [mixed token tests](../COUNTEREXAMPLES.md) address the loss of information from replacing those operators by their norms.

**CITED.** Source 4, (24)–(29), (54)–(58), gives the general blockwise compression of charge-conserving effects, the mixed-state adjacent norm and the simulation of any qubit measurement with this attenuation on its off-diagonals. That simulation is one attainable subclass. Their block matrices may depend on the charge, whereas the phase 007 decoder fixes a common receiver after calibration.

**CITED.** Source 2, (55)–(59), computes both the averaged partial dephasing and the flagged interior and endpoint outputs for a uniform pure reference. For $d$ levels the interior is perfectly decodable with probability $(d-1)/d$. Their average entanglement-fidelity comparison allows the receiver to measure the token and realign. It does not establish equivalence of tagged and averaged experiments for every loss.

**CITED.** Source 3, (3)–(4), is a close optical realization of the pure-state branch algebra. It sends amplitudes $(\alpha,\beta)$ to a vector proportional to $(\alpha c_n,\beta c_{n-1})$ after correcting the phase. Its squared norm is the probability of the photon-count branch. They then apply a filter, with joint success $\min(|c_n|^2,|c_{n-1}|^2)$ in (8). Uniform amplitudes optimize this different success criterion. Filtering and throwing away branches would change the present design.

### Binary discrimination and the sine ladder

**CITED.** Source 5, (14)–(15), (21)–(25), treats balanced opposite phases with equal priors. With real aligned adjacent coherences the success is $(1+V)/2$ where $V=\sum_n|R_{n,n-1}|$. For $d=N+1$ the maximum visibility is $\cos(\pi/(d+1))$, with the sine amplitudes. Source 4, (32)–(34), independently identifies the same optimizer for its simulation criterion. Source 6, pp. 8–10 and (17)–(19), compares the decision rule with unambiguous discrimination. No priority attaches to the sine eigenvector or to a loss-independent claim of its optimality.

**PROVED, source check.** With $y=\pi/(N+2)$ the exact expression in 5, (25), obeys
$$
0\le (1+\cos y)/2-(1-y^2/4)\le y^4/48
$$
by the cosine series for $0\le y\le\pi/2$. The printed expansion of that preprint has twice the leading loss. The positive sine vector is the top eigenvector of the adjacency matrix compressed to levels $0,\ldots,N$ in (22)–(24), since its eigenvalue is $2\cos y$ and the remaining eigenvalues are $2\cos(jy)$ for $2\le j\le N+1$. Use the exact finite expression. The text saying “minimal” there is inconsistent with maximization.

**ARGUED.** [FQ2](../INSTRUMENT.md) scales a fixed detector's signed outcome differences by nonnegative branch factors. Summing absolute values commutes with deleting these particular calibrated labels because the signs agree. This implication of linearity is too immediate for a broad priority claim. The fixed-speed gate optimization and the unconditional filled-channel probabilities still require their separate model checks.

### Phase sensitivity, the adjacent harmonic mean and its optimizer

**CITED.** Source 7, (31), is an exact prior formula for the phase quantum Fisher information of a balanced qubit with a pure reference of dimension $d$. With $p_n=|c_n|^2$, rearranging its expression gives
$$
2-2\left(\sum_{n=0}^{d-2}\frac{p_n^2}{p_n+p_{n+1}}+p_{d-1}\right)
 =\sum_{n=0}^{d-2}\frac{2p_np_{n+1}}{p_n+p_{n+1}}=:S_p.
$$
A zero denominator contributes zero by continuity. Figure 5 and the closing paragraph of Example I report numerical maximization at fixed dimension. The uniform value is $1-1/d$. The even-number squeezed vacuum in that example gives zero information despite number spread.

**CITED.** Source 8, Proposition 1, (13) and (C9)–(C15), recovers this same sum for a fixed-total-number ancilla in a weak optical source model with a local superselection rule. The ratio there neglects higher source orders. Their Theorem 2 bounds it by the cosine through the geometric mean. In (C14) the authors explicitly call this relaxation non-tight. Lemma 5, (C19)–(C23), proposes the leading loss $\pi^2/k^2$ for large number $k=d-1$ in a smooth-profile argument. A numerical maximizer or that smooth limit does not certify the exact optimum over every finite probability vector.

**PROVED, adverse check.** At $d=3$ compare pure probabilities $(a,1-2a,a)$, $0<a<1/2$. The visibility is $2\sqrt{a(1-2a)}$ and $S_p=4a(1-2a)/(1-a)$. The sine optimum $a=1/4$ gives $S_p=2/3$. Setting $a=1-1/\sqrt2$ gives $S_p=12-8\sqrt2>2/3$ since $17^2>288$. Thus the exact finite maximizer of visibility need not maximize phase Fisher information. This tests an overly strong reading of 8. It does not refute its bound. Also, the normalization for the $k+1$ sine probabilities below (C16) must be $2/(k+2)$ because summing $\sin^2(j\pi/(k+2))$ over $j=1,\ldots,k+1$ gives $(k+2)/2$ by a geometric series.

**CITED.** Source 9, §3, (5)–(6), cites 8 for a specified $r$-copy entangled-photon resource and uses the ratio $r/(1+r)$. The paragraph following (6) explicitly separates a quantum benchmark from achieved receiver information. This later multiparameter paper does not supply a general finite-ladder receiver optimum in those equations.

### What a retained label changes

**CITED.** Sources 11, (7)–(8), 12, (5)–(7), and 13, (9), already separate information in a classical record from information remaining within its branches. Source 10, (5)–(10), gives phase quantum Fisher information $\sin^2\theta\,e^{-2\Delta^2}$ for a phase-diffused qubit, maximal at balanced paths, and a normalized tradeoff when the second parameter is diffusion. This is a two-parameter optical model. A charge tag also carries population information.

**PROVED, comparison.** For an equatorial phase probe in [FQ1](../INSTRUMENT.md) the corrected conditional Bloch vector is $(v_l\cos\phi,v_l\sin\phi,x_l)$. Its derivative is orthogonal to it. The symmetric logarithmic derivative can be taken as the derivative vector dotted into the Pauli matrices, since the Pauli anticommutator gives the state derivative and its square is $v_l^2 I$. With phase-independent probabilities $w_l$, (8) of 11 therefore gives total phase quantum Fisher information $\sum_l w_lv_l^2$. Erasing the calibrated label gives $V^2$. At full labeling for a pure ladder the first expression is $S_p$. This local phase comparison alone does not solve the worst-direction tomography task.

**PROVED, erasure check.** If the signal component is $r_z$, the label probability is $w_l(1+x_l r_z)$. A state-blind detector miss of probability $1-\eta$ retaining this label contributes $(1-\eta)\sum_lw_l x_l^2$ to the central longitudinal Fisher information by squaring its derivative and dividing by its probability. A pooled miss contributes zero because $\sum_lw_l x_l=0$. A cost-free independent calibration flag has $x_l=0$. A signal-derived label surviving a miss constitutes an extra informative record. Crediting it to phase preservation alone would be misleading.

**CITED.** Source 14, (63)–(64), solves the qubit E-optimal design problem when arbitrary single-copy measurement designs are admitted. For an axially dephased qubit at the center with nonzero visibility $V$, substituting the diagonal symmetric-logarithmic-derivative Fisher matrix $(V^2,V^2,1)$ gives $1/(2/V^2+1)$ per detected copy. This anticipates the continuous-angle, tag-erased benchmark. The three-bin angular penalty has a separate scalar precedent in [phase 006](../../phase-006-modular-reconstruction/bibliography/SEARCH.md).

### Binary channels and the two measures

**CITED.** Source 19, p. 3 preceding (3), represents a binary channel by the law of its posterior under a uniform input. This is the Blackwell measure. Its functionals include Bhattacharyya affinity. Sources 15, (1.6)–(1.8), and 16, (2), (27)–(28), connect the harmonic-mean sum, triangular discrimination and affinity. Source 15 uses twice the triangular discrimination of 16.

**PROVED, correspondence.** For the label alone write $P_l=w_l(1+x_l)$ and $Q_l=w_l(1-x_l)$ for the laws given each input rail. Then $P_l/(P_l+Q_l)=(1+x_l)/2$ on positive weights. Thus $\mu$ of [FQ4](../REFERENCE-PROFILE.md) is precisely this posterior law transformed by $s\mapsto 2s-1$. Also,
$$
\frac12\sum_l\frac{(P_l-Q_l)^2}{P_l+Q_l}=\int x^2\,d\mu,\qquad
\sum_l\frac{2P_lQ_l}{P_l+Q_l}=1-\int x^2\,d\mu .
$$
For a pure fully tagged ladder these laws are shifts of the same padded vector. Their affinity is then $V$ and the second sum is $S_p$. Inequality (28) of 16 gives $V^2\le S_p$, while the harmonic mean is bounded by the geometric mean termwise. For general mixed or pooled branches the classical posterior need not determine the coherence weight $\nu$. A pure uniform two-level token and its fully dephased version have identical population laws, while their first off-diagonals are $1/2$ and zero.

### Translated distributions and the joint frontier

**CITED.** Source 20, Proposition 20 and Example 7, studies a discrete distribution and its unit shift for binary testing. The bilateral geometric law $p_j=(1-t)t^{|j|}/(1+t)$ with $0<t<1$ is the discrete Laplace distribution for $t=e^{-\epsilon}$. This is a classical precedent for the shape of the [FQ9 construction](../FRONTIER.md).

**PROVED, comparison.** The ratios $p_j/p_{j-1}$ take only the two values $t$ and $1/t$. Consequently $2\sqrt{p_jp_{j-1}}/(p_j+p_{j-1})$ is constant, namely $2\sqrt{t}/(1+t)$. This saturates the classical affinity bound on the infinite line. Restricting the support to consecutive finite levels introduces two one-sided outcomes with zero conditional visibility. A tight general inequality for arbitrary binary channels by itself therefore cannot certify attainment within a fixed finite ladder.

**OPEN.** For pure full labeling the optimization in [FQ7–FQ9](../FRONTIER.md) involves $V$ and $1-S_p$, with one longitudinal term surviving state-blind erasure. Prior work treats the scalar scores, their inequality and flag accounting. The reviewed results did not establish the clipped worst-direction envelope, its dimension thresholds or its simultaneous frontier under an independent visibility floor. Recheck finite-support translates, charge and phase marginals, partial erasure and the exact mixed counterexamples before making a priority claim.

## Priority limits

**CITED.** Source 17, Fig. 3 and (19a)–(19b), already poses an operational frontier for guessing path and phase bits. Its two binary losses differ from the combination of a binary covariance decision with three-axis Fisher precision. Source 18, Fig. 2 and opening analysis, considers two copies with reversed encoding in a distributed network. That resource change is a direct warning against extrapolating a one-copy phase loss to arbitrary shared-reference protocols.

**OPEN.** In the inspected passages no single result combined a common charged token, the specified tagged decoder, the same sector-independent downstream controls, the temporal electron decision and the two-pixel three-angle Fisher optimum with the stated miss rules. The decorated measure $\nu$, the resulting two-pixel optimization and any exact finite-dimensional frontier require separate priority review. Do not promote them on the strength of this screen. The broad statements about reference dependence, sector encoding, optimal sine amplitudes, information in monitoring records, phase quantum Fisher information and a binary posterior measure already have explicit precedents.

## Coverage and limits

The query log below records arXiv full-text and general web searches, including older optical and measurement work, later citations, competing task definitions and the classical channel reformulation. Checked the selected primary passages in the 20 archived versions. Followed comparisons from 7 to its references [9], [19] and [23] (here 5, 2 and 6), and the optical bound in 8 forward to reference [10] of 9. No exhaustive citing graph was available. The arXiv metadata, selected journal identifiers and relevant preprint passages were compared. The publisher reader failed on the [2015 article](https://doi.org/10.1088/1367-2630/17/3/033012) and the Nature Communications articles [on phase diffusion](https://doi.org/10.1038/ncomms4532) and [on reversed encoding](https://doi.org/10.1038/s41467-025-67771-9). Their archived preprints supply the locators. A hit for [2512.22558](https://arxiv.org/abs/2512.22558) could not be read in the PDF search reader and is excluded as evidence. Check journal revisions, historical phase sharpness and the entire graph of subsequent finite-ladder variational results before submission. This audit covers a mathematical protocol. Physical transducers, hardware patents and empirical validation remain separate.

<details>
<summary>arXiv literature queries (44)</summary>

1. `U(1) finite quantum phase reference discrimination qubit relative phase optimal success probability distinguish states reference frame Bartett degradation`
2. `quantum reference frame phase superselection distinguish two states phase reference optimal finite number qubit discrimination trace norm`
3. `Fisher information quantum phase reference finite resources coherent states sector total photon number twirling estimation finite qubit resource lack reference frame`
4. `phase reference finite size quantum tomography relative qubit observables approximate projectors distinguishability calibrated phase superselection twirling`
5. `modes asymmetry resource phase coherence first harmonic monotones optimal distribution preserving coherence Uhrig qubit reference`
6. `sequential reference frames estimation two qubits phase first harmonic coherence trace norm measurement resource discrimination optimal reference sine`
7. `optimal state particle number finite reference relative phase observable restricted qubit POVM off diagonal adjacent coherence Fisher information post selection calibration record`
8. `qubit phase estimation quantum Fisher information classical flag environment monitoring conditional records dephasing transverse noise imperfect calibration environmental measurement Fisher information assisted trajectory`
9. `qubit tomography Fisher information tradeoff parameter estimation and hypothesis testing one-shot state discrimination jointly optimal qubit measurement total variation binary antipodal`
10. `classical Fisher information total variation simultaneous estimation discrimination quantum measurement tradeoff tomography qubit tomography Gill Massar`
11. `U(1) reference frames controlled calibration flag accessible information symmetric quantum state discrimination directional Fisher information over POVM decomposition`
12. `quantum Fisher information phase reference superselection rule conditional loss missing reference distribution estimation calibrated phase trajectory qubit recovery`
13. `Optimal estimation information of relative phase of two signals finite reference qubit restricted measurement photon number exact harmonic mean channel`
14. `best strategy tomography noisy phase reference frames qubits joint calibration tomography unknown phase estimate misalignment robust noise self-calibrating state estimation`
15. `optimal ancilla entanglement assisted long baseline quantum telescopy protocols optimal probability distribution photon constraint local SSR QFI harmonic mean`
16. `optimal reference state number cutoff upper bound quantum Fisher ratio ancilla phase estimation harmonic mean adjacent probability reference frame twirl`
17. `quantum Fisher information imperfect reference frame maximal state autocorrelation distinguishability qubit finite reference total energy coherent phase eigenstate`
18. `optimal quantized optical phase reference state Fisher distinguishability SLD relative phase wavefunction U(1) storage recovery adjacent coherence`
19. `Maximum harmonic mean nearest neighbor discrete probability distribution triangular discrimination shift finite support optimization Fisher information derivative`
20. `triangular discrimination discrete Fisher information translation PMF finite support optimizer neighbor harmonic mean Hellinger distance`
21. `quantum astronomy telescopy 2026 "QFI ratio" optical interferometers entanglement auxiliary states tight optimal saturation Zhang Jennewein "superselection" local SSR`
22. `triangular discrimination "Bhattacharyya coefficient" quantum distance inequalities classical f-divergences fidelity Hellinger overlap`
23. `lower upper bounds Le Cam divergence symmetric chi square triangular discrimination Hellinger fidelity binary experiments statistical information Topsøe Sason Verdú`
24. `global optimal initial ancilla state optical quantum telescope harmonic mean maximum entanglement assisted QFI Zhang Jennewein source count visibility phases constrained resources SLD Fisher 2026`
25. `visibility phase wave particle duality path predictability Englert triality quantum eraser conditional visibility squared average which path interference weighted bias certainty Dürr Banaszek`
26. `continuous variable fringe visibility and distinguishability duality relation measured squared averages root mean square path knowledge Fisher triality`
27. `fluctuating interferometer phase contrast which path conditioned measurement tag erased information quantum eraser subensemble visibility conditional path polarization ancillary detector quantum optics Fisher Ma`
28. `Fisher information path distinguishability information which path visibility interferometric tradeoff phase estimation measurement record particles conditional detection paths distinguishability tradeoff`
29. `KLM teleportation optimal ancilla states fidelity sine coefficients weighted neighboring amplitude squared quantum Fisher information distinguishability tridiagonal`
30. `teleportation nonmaximally entangled photon superselection Fisher information phase qubits resource number uncertainty optimal sine states KLM chain adjacent probabilities`
31. `discrete Fisher information source coding optimizing triangular discrimination two adjacent inputs additive perturbation bounded random shift Fisher information minimax absolute phase`
32. `quantum estimation phase diffused qubit simultaneous estimation visibility phase diffusion balanced interferometric multiparameter optimal classical Fisher qubit equatorial X Y`
33. `quantum phase and phase diffusion tradeoff qubit limited precision equatorial multiparameter measurement state tomography interferometer optimal Fisher bound`
34. `energy preserving unknown phase resources charge conserving qubit transmission discrimination "average fidelity" "sine" WAY Ashby apparatus tomography amplitude covariance`
35. `Finite reference frame induced POVMs quantum information restriction measurements dependence reference states finite clocks dephasing symmetric energy ladder incompatibility`
36. `Blackwell measure binary input channel posterior experiment symmetric density mu normalized reliability binary input channel erasure Hellinger phase records Arikan polar`
37. `Blackwell measures BMS channels difference probability polarization exact density evolution ratio numerator 1+xy magnetization variable input channel symmetry`
38. `binary input channel Blackwell measure posterior sufficient characterization reliability z coefficient Fisher information Blackwell measures classical input quantum channel polarization`
39. `likelihood ratio binary experiment standard canonical representation posterior probability Blackwell measure binary channel two independent outputs product trigonometric Fisher Information balanced prior`
40. `Fisher matrix qubit measurement classically controlled classical binary channel efficiency first moment effect decomposition maximum minimum eigenvalue`
41. `differential privacy discrete canonical noise distribution geometric mechanism two-sided count query adjacency one tradeoff function binary random response exact privacy loss distribution`
42. `privacy loss distribution geometric mechanism truncated geometric mechanism loss values plus minus epsilon Laplace reduced two points symmetric discrete noise differential privacy`
43. `discrete canonical noise distribution epsilon DP geometric mechanism f differential privacy exact tradeoff threshold adjacent shifted symmetry`
44. `optimal mechanism count queries geometric finite truncated noise discrete Laplace privacy loss distribution truncated shift bounded support adjacent differential privacy`

</details>

<details>
<summary>Web queries (46)</summary>

1. `site:arxiv.org qubit finite "phase reference" maximal discrimination "reference" success probability Bartlett sine phase first moment resource`
2. `site:arxiv.org minimal error distinguish relative phase finite phase reference |+> |-> qubit single rail phase estimate measurement U(1) superselection rules`
3. `site:arxiv.org qubit phase finite resources reference frame total charge blocks distinguishability "trace distance" reference frame fidelity transfer phase Fisher joint measurement mode coherence`
4. `site:arxiv.org "reference" "Fisher" "charge" finite optimal phase reference qubits Fisher information "sine" Zhang Jennewein telescope cone ancilla harmonics`
5. `site:arxiv.org U(1) phase covariant "quantum reference frames" "discrimination" superselection rules finite bounded phase qubit tomography first moment`
6. `site:arxiv.org "phase reference" qubit distinguishability perfect discrimination coherent reference joint estimation phase "maximum likelihood" WAY theorem asymmetry`
7. `site:arxiv.org "phase reference" "ancilla" qubit "Fisher" calibration information erasing information reference frame record external phase visibility first harmonic`
8. `"2501.16670" "ancilla" optimal ratio local SSR photon state Fisher ancillary states telescopy Zhang Jennewein arxiv optimal bound`
9. `"quantum parameter estimation with imperfect reference frames" qubit optimization finite QFI phase resource cosine maximizing coherent probe number`
10. `"optimal" "quantum reference frames" U(1) "Fisher information" sine state clock relative phase distinguishability quantum entanglement`
11. `"phase reference" "superselection rule" quantum information 2026 discrimination reference optimum single photon ancilla optimal interferometry optical telescopy Fisher`
12. `"bounded-size quantum reference frame" qubit fidelity U(1) "phase" Bartlett transmission tomography preserving reference phase superselection`
13. `quantum state discrimination "way theorem" qubit finite references cosine optimal binary orthogonal adjacent energy reference discrimination spin rotational arxiv`
14. `site:arxiv.org resource theory "first mode" "trace norm" asymmetry reference coherence modes qubit trace distance phase references maximum visibility`
15. `"Informationally complete distributed metrology without a shared reference frame" arXiv measurement quantum equations qubits relative phase`
16. `"How energy conservation limits" qubits measurement battery discrimination POVM phase resource tomography calibration arxiv Fisher distance`
17. `"superselection" "phase reference" qubit tomography state reconstruction informationally complete PAPOVM qubit work battery`
18. `site:arxiv.org qubit tomography "superselection rules" "phase reference" optimal finite reference recovery qubit phases classical phase calibration`
19. `site:arxiv.org telescopy ancilla optimal quantum fisher "Zhang" superselection harmonic mean number optimal precision phase sensitivity reference 2026`
20. `"QFI ratio" "ancilla" "telescopy" phase reference bounds optimal ancillary state photon number 2026`
21. `"quantum telescopy" "optimal ancilla" phase optimal quantum Fisher information three photon Wang Jennewein ratio npj`
22. `"2501.16670" 2026 "entanglement-assisted" superselection recent interferometry upper bound photon number long baseline`
23. `"triangular discrimination" "Bhattacharyya" "harmonic mean" sharp bound overlap affinity Hellinger relation classical f-divergences two distributions`
24. `"triangular discrimination" "optimal" distribution additive noise minimum shift bounded support discrete probability derivative Fisher`
25. `"harmonic mean" "QFI" adjacent "phase" optimal number ancilla qubit reference finite distribution sine state phase estimation`
26. `"Fisher information" "measurement" "reference frames" energy conservation qubit measurement battery Navascués Popescu phase calibration POVM 2026`
27. `Bhattacharyya parameter conditional MMSE BMS channels upper lower bounds reliability square Jensen binary input polar codes BSC BEC inequalities`
28. `site:arxiv.org "MMSE" "Bhattacharyya" BMS inequalities root square bit estimation channel mean squared reliability`
29. `site:arxiv.org "Bhattacharyya" "triangular discrimination" affinity bounds Hellinger capacitory discrimination`
30. `site:arxiv.org "visibility" "which-way" "Fisher information" quantum eraser averaged conditional detector fringes tomography inequality QFI`
31. `site:arxiv.org relative phase "finite reference" "interference visibility" U(1) superselection ancilla ladder qubit phase estimation min error`
32. `"optimal estimation of phase" "which-path" quantum Fisher finite reference visibility number tagging single-photon balanced source`
33. `"long baseline" "Zhang" "Jennewein" optimal ancilla photon number bounds interferometry superselection rules 2026 interferometric telescopy ratio site:arxiv.org`
34. `phase superselection "harmonic mean" "ancilla" probability Zhang Jennewein "QFI" adjacent photon interferometry phase 2026 arXiv C19`
35. `qubit pure state reference finite harmonic oscillator QRF Fisher information optimization quantum communications relative phase qubit Šafránek Fuentes phase constraints maximizing`
36. `minimize triangular discrimination between distribution and translation optimal bounded support "Fisher" triangular discrimination shift variational problem`
37. `minimizing "Le Cam" distance probability and translated discrete distribution step size cyclic path translation "Hellinger"`
38. `Fisher information summed adjacent probabilities harmonic mean successive probability "KLM" teleportation telescopy distribution phase superselection`
39. `site:nature.com "reference frame" phase uncertainty joint measurement visibility qubit "Fisher" information erasure tagging interferometry quantum`
40. `"degradation of a quantum reference frame" phase reference "inequality" cosine optimal sharpness Fisher information bidirectional coherence resource multiple measurement relational`
41. `site:arxiv.org geometric mechanism neighboring databases binary randomized response Blackwell equivalent count query adjacent two sided geometric Laplace mechanism extremal f divergence`
42. `site:arxiv.org "geometric mechanism" "randomized response" count neighboring datasets optimal privacy region tight composition two sided geometric likelihood ratio epsilon differential privacy`
43. `site:arxiv.org "geometric" "triangular discrimination" Hellinger randomized response differential privacy mechanism two adjacent counts affinity Bhattacharyya`
44. `site:arxiv.org "geometric" "Hellinger" "Bhattacharyya" "randomized response" f-divergence differential privacy two-sided geometric`
45. `site:arxiv.org "geometric mechanism" count queries "binary" adjacent equivalence randomized response neighboring distributions Blackwell universal optimality`
46. `site:arxiv.org "two-sided geometric" "neighboring" "privacy loss" discrete Laplace likelihood ratio separated by one noise mechanism binary privacy loss distributions`

</details>

## Post-derivation supplement to FQ12, 12 December 2026

Additional web searches after the [partial-record proof](../PARTIAL-RECORD.md) used the three initial combinations below and four refinements. These are separate from the inventory above.

- `information combining BMS channel extremal binary symmetric channel bounds MMSE chi squared mutual information two conditionally independent channels extrinsic variance BSC lower bound posterior means density evolution`
- `Fisher information two independent binary channels MMSE 1/(1/(1-x) + 1/(1-y)-1) BSC extremes broadcast trees chi square contraction odds ratio extremality information combining`
- `finite quantum phase reference loss flag erasure probability reference reference frames charge postprocessing partial calibration Fisher information optimal discrimination visibility threshold`
- `site:arxiv.org "chi-squared" "BMS" information combining extremal BSC product lower bound channel broadcasting trees chi square capacity Gu Polyanskiy` and `site:arxiv.org "MMSE" "BMS" information combining variance constraint extremality binary symmetric channel minimum Bhattacharyya two channels BSC BEC` in one batch
- `"information combining" "MMSE" bounds binary symmetric optimal channels variance of soft bits Sutskover Land Huber`
- `"information combining" "soft bits" "moments" variance parallel BSC binary input extremes "reliability" Land Huettinger Hagenauer Huber`
- `"moments of soft bits" "extremal" moments second binary input arxiv`

**OPEN.** [Jiang et al., journal abstract, catalog lead 21](../../../00-references/finite-reference/README.md#bibliographic-lead-without-an-archived-text) is relevant to the posterior-moment step. An indexed extract was available. Direct repository opening failed. Check the full journal text before assessing whether its extremal measures imply the classical bound. The present derivation permits asymmetric pixel and sector channels, then uses a common pixel constraint, finite translated charge distributions, a fixed angular alphabet, two loss flags and a binary floor. An elementary linear-prediction argument alone earns no priority claim. The four refinements are search batches, not an exhaustive citation graph.
