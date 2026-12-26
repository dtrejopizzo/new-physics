# Finite response · mathematical and control literature

12 December 2026 · [Phase question](../README.md) · [Design](../DESIGN.md) · [Background](README.md)

**OPEN — priority and physical threshold.** Minimum second-moment tapers, energy truncation estimates, passive pulse capture, first-order response models and control costs involving time derivatives all have direct precedents. The passages inspected did not yield a threshold for the two-occupation discrimination task with a filled channel, finite aperture, prescribed efficiency and fixed command budget. This screen establishes no priority or experimental feasibility.

## Record check

Read the [status](../../../05-meta-and-planning/02-STATUS.md), [goal](../../../05-meta-and-planning/05-GOAL.md), [routes](../../../05-meta-and-planning/ROUTES-INDEX.md), [research brief](../../../01-context/RESEARCH-BRIEF.md), [passive model](../../phase-003-fermionic-readout/CAPTURE.md), [phase 004 decision](../../phase-004-global-modes/FINAL-MEMO.md), [boundedness and edge behavior](../../phase-004-global-modes/ELECTRONIC-TEST.md), [previous priority audit](../../phase-004-global-modes/bibliography/PAPER-02-PRIORITY.md) and the phase 005 question and design. Searched the project including context for switching, Dirichlet, bandwidth, derivative, slew rate, Slepian, temporal mode and subspace. The finite-response trigger is route 004-9. Earlier occupation and trace-distance work is covered by the [arXiv comparison](../../phase-004-global-modes/bibliography/ARXIV-REVIEW.md). This review adds resource constraints.

The equivalence test admits a paper on selecting a pair of modes, a rank-two subspace or a mixed determinant under a Dirichlet trace bound even if it omits electronic terminology. For an electronics threshold, check where the constraint acts. The design distinguishes normalized mode $g$, actual complex coupling $b$, and drive $u$ with $\theta b'+b=u$. Its RMS ceiling applies to $u$. A restriction on the probe state, stored photon number, or maximum of one coupling gives a different optimization. Test the two scores separately, including the strict inequality at first gain.

**CITED** below refers to the identified arXiv preprint version and locator unless otherwise stated. The relevance and scope comparisons are the assessment of this review.

## Derivative cost, subspaces and approximation

- **CITED.** K. S. Riedel and A. Sidorenko, [*Minimum bias multiple taper spectral estimation*](https://arxiv.org/pdf/1803.04078v2), v2 (2018), §3.1, pp. 5–6, (6)–(8), Theorem 3.1, [journal, 1995](https://doi.org/10.1109/78.365298). Successive real tapers of minimum raw spectral second moment on the unit interval are $\sqrt{2}\sin(k\pi t)$ up to sign. The minimum at step $k$ is $k^2/4$ in squared cycles per unit time. The primary objective there is spectral estimation bias. The authors credit [A. Papoulis, 1973](https://doi.org/10.1109/TIT.1973.1054956) for the first taper, reference [9] on p. 16. The original 1973 text was not inspected.
  
  **PROVED — convention check.** With the exponential $e^{-2\pi i f t}$ of (6), Plancherel gives $\int |V(f)|^2df=\int |v(t)|^2dt$. The additional $2\pi$ in the line after (6) is inconsistent with that convention. Zero extension of an $H^1_0$ gate has weak derivative equal to its extended derivative, by integration by parts with vanishing traces. Consequently $4\pi^2\int f^2|V(f)|^2df=\int |v'|^2dt$, and substitution of the normalized sine yields $k^2/4$ as stated in the theorem. A raw second moment in a fixed frame includes carrier rotation. Sequential minimization does not select a unique ordered pair under a basis-invariant sum.
- **CITED.** X. Liu, [*Guaranteed Lower Eigenvalue Bounds for Spectral Galerkin Methods with Application to Schrödinger Operators*](https://arxiv.org/pdf/2607.04247v1), v1 (2026), pp. 6–7, Lemma 3.1, (3.3)–(3.4), §3.2. For projection onto the first $N$ normalized Dirichlet sines on $(0,1)$ the omitted $L^2$ norm is bounded by the omitted derivative norm divided by $\pi(N+1)$. The first omitted sine attains this constant. Its square extends additively over real and imaginary parts and columns. This is directly relevant to the continuum error. It does not by itself guarantee orthonormality after projection, admissibility after normalization or feasibility under the command ceiling.
- **CITED.** R. Altmann, D. Peterseim and T. Stykel, [*Riemannian Newton methods for energy minimization problems of Kohn–Sham type*](https://arxiv.org/pdf/2307.13820v2), v2 (2024), pp. 2–3, (2.1)–(2.5), place real frames in a Sobolev space, impose $L^2$ orthogonality and include a trace of gradient energy. R.-C. Li, [*Approximations of Extremal Eigenspace and Orthonormal Polar Factor*](https://arxiv.org/pdf/2601.04479v1), v1 (2026), pp. 3–5, Theorem 3.1, (3.1) and §4, relates a Hermitian trace deficit and eigengap to subspace angles and treats polar normalization. This covers finite matrices. A nonlinear optimum under a hard resource ceiling needs its own converse.
- **CITED.** S. Weis and M. Shirokov, [*Extreme points of the set of quantum states with bounded energy*](https://arxiv.org/pdf/2002.03969v1), v1 (2020), pp. 5, 7, discuss compactness for an unbounded discrete energy spectrum of finite multiplicity. M. E. Shirokov, [*Uniform finite-dimensional approximation of basic capacities of energy-constrained channels*](https://arxiv.org/pdf/1707.05641v2), v2 (2017), pp. 3–4, (2), bounds the trace norm of an off-diagonal projection block by the square root of discarded state weight. S. Becker, N. Datta, L. Lami and C. Rouzé, [*Energy-constrained discrimination of unitaries, quantum speed limits and a Gaussian Solovay–Kitaev theorem*](https://arxiv.org/pdf/2006.06659v3), v3 (2021), p. 3, Theorem 1, constrain the state used to distinguish two unitary channels. The phase instead fixes two states and varies the receiver. Their ancilla conclusion cannot be transferred without a reduction.
- **CITED.** F. Nicola, F. Riccardi and P. Tilli, [*On the existence of extremizers for the sum of eigenvalues of Toeplitz operators*](https://arxiv.org/pdf/2607.20965v1), v1 (2026), p. 2, Theorem 1.1, prove attainment over planar sets of fixed measure in Fock space. F. Manganello, [*Ground states of the Kohn-Sham energy with prescribed occupation numbers*](https://arxiv.org/abs/2612.16872v1), v1 (2026-12-10), abstract only, reports existence and Aufbau estimates. The variable sets and functionals differ in both cases.

## Compressed sea and sine matrix

**CITED.** H. Casini and M. Huerta, [*Reduced density matrix and internal dynamics for multicomponent regions*](../../../00-references/electron-coherence/0903.5284v3.pdf), v3 (2020), pp. 5–6, (30)–(36), give the finite-interval Cauchy resolvent and continuous modes relevant to the half-line sea. V. Eisler and I. Peschel, [*Free-fermion entanglement and spheroidal functions*](https://arxiv.org/pdf/1302.2239v2), v2 (2013), pp. 4–5, (13)–(15), give the sinc kernel of a finite occupied momentum band. The latter is a materially different spectral assumption. A sine kernel and the matrix of a half-line projector in a sine basis are distinct objects.

**CITED.** E. V. Kirichenko, P. Garbaczewski, V. Stephanovich and M. Żaba, [*Ultrarelativistic (Cauchy) spectral problem in the infinite well*](https://arxiv.org/pdf/1505.01277v2), v2 (2016), p. 3, (7), (9), exhibit sine and cosine integrals for a trigonometric test function under a related singular operator. They study a fractional Laplacian with a finite-part kernel of order two. The order-one principal value in the sea requires a separate calculation. No directly verified reference for the entire off-diagonal sine matrix with our Fourier sign emerged. That is a gap in coverage. It conveys no claim of originality for any integral identity.

## Passive capture, finite time and filtered controls

1. **CITED.** N. Yamamoto and M. R. James, [*Zero-dynamics principle for perfect quantum memory in linear networks*](https://arxiv.org/pdf/1403.1698v2), v2 (2014), p. 5, (2), p. 10, (14), pp. 15–16, orthonormality before (24) and (24)–(27). A passive network can associate orthogonal temporal waveforms to its internal modes. The perfect write uses a semi-infinite past and vanishing output. In the citing work H. Nakao and N. Yamamoto, [*Optimal control for perfect state transfer in linear quantum memory*](https://arxiv.org/pdf/1702.05959v1), v1 (2017), pp. 5–8, (7)–(12), p. 19, reference [16], a backward control problem prices intensity-shape changes and integrated control. The derivative of intensity loses phase winding. The phase 005 budget prices both complex quadratures.
2. **CITED.** H. I. Nurdin, M. R. James and N. Yamamoto, [*Perfectly capturing traveling single photons of arbitrary temporal wavepackets with a single tunable device*](https://arxiv.org/pdf/1609.05643v1), v1 (2016), pp. 10–11, end of §3.2 and start of §3.3. Their scalar perfect absorber uses the incident amplitude divided by square root of accumulated energy, up to a phase and sign. They investigate truncation of a divergent initial coupling. E. Chatterjee, D. Soh and M. Eichenfield, [*Optimal Quantum Transfer from Input Flying Qubit to Lossy Quantum Memory*](https://arxiv.org/pdf/2011.05667v1), v1 (2020), pp. 1–2 and reference [7], p. 17, consider intrinsic loss and initial loading. In both works a single transfer target is specified. The endpoint difficulty at unit transfer cannot be assumed unchanged at efficiency $4/5$.
3. **CITED.** W. J. Hughes, J. F. Goodwin and P. Horak, [*Optimising finite-time photon extraction from emitter-cavity systems*](https://arxiv.org/pdf/2403.10355v2), v2 (2024), §II.B, pp. 4–6, (12)–(15). Relaxing the admissibility conditions yields an upper comparison via an Euler–Lagrange equation and a sinusoidal envelope. Rescaling gives a feasible lower witness. This is an important precedent for bracketing finite-duration transfer. The extraction probability and cavity population constraints differ from the two-count discrimination score and causal drive constraints.
4. **CITED.** J. F. Ralph, E. J. Griffith, T. D. Clark and M. J. Everitt, [*Guidance and Control in a Josephson Charge Qubit*](https://arxiv.org/pdf/cond-mat/0408356v2), v2 (2004), p. 7, “First-order time delays”, Fig. 4, already model control bandwidth by $F(z)=1/(1+zT_d)$ in Laplace frequency. U. Hohenester, [*OCTBEC*](https://arxiv.org/pdf/1309.5575v1), v1 (2013), pp. 19–20, (10), uses a squared time derivative as a control penalty. The first-order filter and the penalty separately have precedents. The one-pole model is a calibratable choice of apparatus, with no claim that all electronic interfaces implement it.
5. **CITED.** X. Dong et al., [*Quantum Optimal Control Theory for the Shaping of Flying Qubits*](https://arxiv.org/pdf/2404.09487v2), v2 (2024), §IV, pp. 4–5, Appendix A, p. 10, apply a low-pass matrix, a vanishing endpoint envelope and a separate control amplitude cap in a simulation. J. D. Teske, P. Cerfontaine and H. Bluhm, [*qopt*](https://arxiv.org/pdf/2110.05873v1), v1 (2021), p. 3 before §B on noise simulation, distinguish the electronics transfer function from a possible nonlinear map into Hamiltonian amplitudes and discuss idle time. J. Singh et al., [*Compensating for non-linear distortions in controlled quantum systems*](https://arxiv.org/pdf/2210.07833v2), v2 (2023), p. 3, Fig. 1(a) discussion and §III, exhibit a simulated distortion that a linear model misses. The latter is a specific rival to an unvalidated one-pole calibration.

## Contrary evidence and detector checks

- **CITED — resonant cross-talk.** G. F. Peñas, R. Puebla and J. J. García-Ripoll, [*Multiplexed quantum state transfer in waveguides*](https://arxiv.org/pdf/2403.12222v2), v2 (2024), §III.B, p. 5, Fig. 3(c) discussion and paragraph before §IV. The rejected pulse can acquire phase distortion. The authors report cross-talk when attempting simultaneous generation with two resonant emitters despite orthogonal target modes. This concerns their implementation. It challenges the assumption that separately calibrated one-mode settings suffice for simultaneous use. K. Sunada et al., [*Temporal-Mode Engineering for Multiplexed Microwave Photons and Mode-Selective Quantum State Transfer*](https://arxiv.org/pdf/2603.10506v1), v1 (2026), Fig. 3(d), pp. 4–5, observe strong matching and finite rejection, and discuss pulse distortions and amplification instability. The measurements select a receiver mode per setting.
- **CITED — efficiency versus selectivity.** S. Zhang et al., [*Super-resolving frequency measurement with mode-selective quantum memory*](https://arxiv.org/pdf/2506.20514v3), v3 (2026), pp. 3–4, Fig. 1(d), [publisher](https://www.nature.com/articles/s44460-026-00073-9), report $99.61\pm0.48$ percent selectivity for a matched lowest-order Hermite–Gaussian signal while diagonal total efficiency in that test is about 11 percent. S. Babel et al., [*A high-performance quantum pulse gate in thin-film lithium niobate*](https://arxiv.org/pdf/2608.09346v1), v1 (2026), p. 7, Fig. 4 and following paragraphs, p. 9, measure selectivity at low gain and separately obtain high internal conversion using a higher photon number and a pump power sweep. Combining the best values across settings would invent a simultaneous operating point.
- **CITED — calibration of accessible modes.** V. Ansari et al., [*Temporal-mode measurement tomography of a quantum pulse gate*](https://arxiv.org/pdf/1702.03336v3), v3 (2017), p. 2, (6)–(7) and subsequent discussion, reconstruct an effect on the probe subspace. L. Serino et al., [*Programmable time-frequency mode-sorting of single photons with a multi-output quantum pulse gate*](https://arxiv.org/pdf/2410.03606v1), v1 (2024), abstract, report multiple outputs and finite-dimensional detector tomography. Such checks leave coupling to unprobed directions unresolved.
- **CITED — capture and readout times.** L. Fricke et al., [*Counting statistics for electron capture in a dynamic quantum dot*](https://arxiv.org/pdf/1211.1781v1), v1 (2012), p. 2, Fig. 1(b) discussion. A roughly 40 MHz single-cycle capture pulse coexists with roughly 600 Hz charge-sensor bandwidth and 40 ms pulse spacing. Electron capture, drive response, final count readout and repetition period are separately measurable. This is an electronic example of distinct time scales, with no calibration for the proposed 100 ps window.

## Coverage and remaining uncertainty

The comparison concerns inspectable passages in selected works. It does not rule out an equivalent theorem in optimal detection, singular integral theory, pulse-shaping, system identification or control. Other substantive limitations are the missing primary 1973 article, incomplete citation chains and unverified device transfer functions. The two explicit citation paths above cover [16] in Nakao–Yamamoto and [7] in Chatterjee et al. This is a targeted forward and backward screen. No exhaustive citation graph, full-text publisher census or patent review is implied. No software from these sources was run. A hardware invention would require separate patent searches and a claim-level comparison.

For review of an eventual result, check whether omitted frequencies, polar normalization, the actual filtered response and any cross-talk or faster phase resource all enter the quantitative guarantee. Verify the retained comparator is feasible before describing it as a competing device. A preliminary literature search provides no independent validation of any calculated threshold.

## Ranked arXiv searches

The 30 queries below produced 304 query–accession pairs after removing repeats within each query, covering 285 distinct identifiers. These are retrieval counts. They include off-topic titles, and the accession log is confined to this search stream. Only the cited passages above carry evidential weight. The supplementary web queries overlap the ranked searches and earlier phases.

1. `arbitrary temporal-mode selective quantum memory optimization single photon capture finite bandwidth control slew limitations`
   - `2603.06558` `0805.1927` `1504.06251` `2506.20514` `2506.12223` `2608.12544` `1803.04316` `1511.04018` `1402.0481` `2106.02530` `1309.3202` `1709.03155`
2. `quantum network optimal capture arbitrary temporal modes with bounded coupling measurement decay rate impedance matching efficiency memory`
   - `2506.02570` `1004.1370` `1301.1858` `0808.2010` `1009.5771` `1708.05814` `quant-ph/9912046` `1512.01371` `2501.18704` `1105.1699` `1303.2235`
3. `kinetic energy constrained measurement subspace optimization Hilbert Grassmannian non-linear variational problem optimal finite energy projections`
   - `2505.17757` `2312.07691` `2605.16978` `2302.04919` `2410.07674` `2603.21254` `2611.27787` `2402.07100` `1903.11196` `2503.21405` `2601.22897`
4. `temporal mode discrimination quantum hypothesis testing receiver optimization limited bandwidth temporal pulse gate single electron distinguishability Fermi sea`
   - `2312.00274` `1404.0185` `1606.07794` `2212.12311` `1205.4346` `2501.16218` `2211.10814` `1411.7065` `1912.07387` `2612.11843` `2410.03606`
5. `finite Hilbert transform sine Fourier basis Dirichlet analytic matrix elements singular integrals sine integral`
   - `2609.15076` `1701.00776` `1505.01277` `2611.16670` `2511.16338` `2110.01036` `1708.07386` `math/0701236` `nlin/0205030` `2512.06004` `2307.15212` `1008.5046`
6. `Sobolev subspace Fourier sine series approximation Dirichlet Laplacian Ritz energy orthonormal frame finite dimensional errors bounds eigenvalue trace`
   - `0903.0686` `1112.0436` `2308.06090` `math/0701784` `2607.04247` `2607.25927` `2410.06006` `2006.10427` `2009.06677` `2601.04479`
7. `quantum discrimination state distinguishability energy constrained trace distance measurement approximation finite dimensional projection bounds`
   - `1706.05807` `1810.12335` `2509.09813` `2102.01622` `2110.04387` `2108.08406` `1807.05762` `1802.05719` `1407.3319` `2403.01419` `1808.01498`
8. `bandwidth constrained optimum electromagnetic pulse concentration Dirichlet energy support prolate spheroidal time frequency rms derivative optimum orthogonal`
   - `1611.00188` `1212.3374` `2510.15195` `2602.07350` `quant-ph/0512073` `2604.16781` `2606.02127` `2602.22266` `1804.00003` `1708.05769`
9. `free fermions Dirichlet sine basis finite interval plane wave matrix elements negative frequencies Hilbert transform quantum backflow Fermi sea projector`
   - `1509.01219` `2301.02259` `hep-th/0506197` `2411.10430` `2111.09878` `1507.07896` `2004.00002` `0711.2680` `hep-th/0312192` `1302.2239`
10. `optimal control quantum absorption single photon shaping Schrödinger input output limited control bandwidth slew rate`
   - `2409.05117` `2403.10355` `0808.2531` `1902.07720` `2301.08772` `2211.08762` `2408.01177` `2603.10506` `2405.07885` `2404.09487` `0903.4706` `1011.4755`
11. `fermionic quantum memory temporal mode filters electron capture quantum Hall quantum dot tunable coupling phase quantum state transfer`
   - `1801.07497` `2011.05667` `1610.04354` `1009.5897` `1712.08569` `2403.12139` `2305.16528` `2505.22472` `1110.3788` `1212.4981` `1506.08305` `1903.05672`
12. `realistic binary state discrimination finite bandwidth receivers two modes joint measurement Fermi electron discrimination detector response time`
   - `1711.00074` `1807.05199` `1002.0232` `2310.07198` `2207.07518` `2207.12234` `2205.11424` `2005.07116` `2611.09081` `1404.5033` `quant-ph/0210014`
13. `first-order filter resonator response time transfer function low pass quantum optimal control finite bandwidth inverse pulse envelope detuning`
   - `2601.20287` `2603.01649` `1802.03181` `1604.04668` `1907.09715` `2107.08417` `2611.07802` `2002.10320` `2412.19561`
14. `derivative constraints bandwidth limited quantum control H1 Sobolev penalty slew rate quantum optimal control`
   - `1709.09423` `1611.00188` `2405.07885` `2106.13705` `1505.00209` `2602.20582` `1007.2572` `2009.02231` `2509.19537` `2504.10938`
15. `arbitrary signal temporal mode selective quantum memory passive linear system zero dynamics perfect absorption multi mode continuous time tunable coupling matrix`
   - `1403.1698` `1702.05959` `1409.7473` `1511.04018` `1608.05959`
16. `capture arbitrary single photon pulse impedance matching tunable couplers control shape bandwidth limitations dark counts`
   - `1603.06615` `1107.3476` `1509.05858` `1104.2866` `2404.09487` `1501.03881` `1402.2624` `1606.01031` `2111.05597` `2312.06911`
17. `high-dimensional multimode state transfer passive linear systems time reversal pulse shaping flying qubits orthogonal modes`
   - `1503.05328` `1504.06251` `2603.25264` `2605.12018` `2302.08756` `2412.06104` `2003.01175` `1409.7473` `1110.2364` `2503.03938` `2403.12222`
18. `finite Hilbert transform negative energy Fermi sea frequency aperture quantum transport truncated Hilbert transform modal decomposition`
   - `2603.07872` `2608.18466` `2603.14995` `2211.00282` `cond-mat/0102275` `1707.06243` `2307.09690` `2009.12249` `2610.04724` `2508.19330`
19. `finite Hilbert transform on interval Dirichlet sine basis integral sin(m pi x) sin(n pi y) Cauchy kernel 1/(x-y) matrix elements Galerkin`
   - `2310.15818` `1912.10473` `1112.1176` `1108.2890` `0805.1980` `math/0602425` `1802.08992` `nlin/0105066` `1402.1259` `2406.11031` `quant-ph/0101037` `1304.0534`
20. `minimum bias orthogonal taper sinusoidal Fourier spectrum multiple orthogonal bandwidth local spectral smoothing prolate uncertainty`
   - `q-bio/0309028` `2009.01474` `1803.04078` `2312.02385` `2112.10847` `2102.01784` `2211.16549` `2505.06368`
21. `nonlinear finite element eigenvalue error optimization Grassmann Stiefel finite-dimensional Hilbert space trace plane orbital Kohn-Sham Sobolev`
   - `2603.15870` `2111.02779` `1907.06321` `2307.13820` `0805.1190` `2503.16225`
22. `Dirichlet Galerkin Fourier sine basis tail bounds norm inequality sine series first derivative spectral truncation Sobolev H1 error Galerkin`
   - `0903.0686` `1411.2887` `2609.30181` `1912.11293` `2607.04247` `1905.02476` `1607.04619` `2005.02755` `1008.2519` `0806.3016`
23. `orthonormal temporal modes electron capture integrated derivative constraints globally optimal occupation detector two orthogonal gates electronic single-electron discrimination finite bandwidth`
   - `2211.04016` `1801.07497` `cond-mat/0409568` `2507.20192` `1211.1781` `cond-mat/0512712` `1610.02086` `1402.6180` `2112.14857` `1408.1845` `2110.02960` `2108.11804`
24. `fermionic Gaussian trace distance compression optimize two-dimensional Stiefel manifold derivative norm constrained orthonormal measurement eigenvectors Fermi sea`
   - `2604.06146` `2104.02249` `2006.07046` `2312.16335` `2501.08872` `1209.0537` `0805.0465` `1705.03853` `1612.03930` `2106.13332` `2211.02641` `1109.3336`
25. `time aperture single electron optimal antenna two orbital detector threshold finite ejection probability Fermi occupied chiral electronics classification`
   - `1809.10081` `1901.10985` `cond-mat/0612178` `1311.7402` `1911.07550` `2105.03255` `1206.5875` `0910.2520` `2409.06701` `2312.00274` `0902.1089` `0909.0904`
26. `quantum receiver optimal Bayesian measurement joint two channel error probability constrained pulse shaping derivative Sobolev optimization restricted Helstrom`
   - `1404.5033` `2309.15914` `quant-ph/0202119` `1001.2447` `1307.0014` `2501.16218` `1907.12515` `2312.13693` `1307.0128`
27. `passive linear quantum perfect memory finite finite horizon arbitrary time modulation orthogonal absorption modes partial efficiency coupling Gram matrix`
   - `1702.05959` `2512.17156` `2108.08698` `1409.7473` `2603.11824` `2603.06558` `2611.35726`
28. `quantum pulse gates discrimination optimal measurements spectral temporal selection finite time bandwidth efficiency coherence`
   - `2202.04205` `1803.04316` `1709.03155` `2503.00176` `1803.04398` `1301.6924` `2507.08102` `2506.20514` `2608.10078` `2608.09346`
29. `first-order low pass calibration filtering phase-quadrature microwave qubit hardware induction command response passive optimal control two channel capture`
   - `2601.20287` `2203.01523` `2203.16520` `2411.00170` `2606.10114` `2210.02513` `2206.07716` `2605.25948` `2606.03815` `2406.09764`
30. `Fredholm eigenvalues variational projector trace minimizer sum Dirichlet derivative costs orthonormal frames trace Ky Fan orthonormal inequality energy`
   - `2610.13139` `2611.02701` `2607.27116` `2612.16872` `1408.5174` `2607.20965` `2001.10013` `2108.10741`

## Supplementary web searches

1. `(site:arxiv.org OR site:nature.com) optimization temporal mode filtering single fermion electron receiver finite bandwidth capture quantum statistics frequency sensors`
2. `"quantum" "kinetic energy" discrimination measurements trace distance "energy-constrained" Hilbert space optimal subspaces compactness projection Shirokov`
3. `"optimal" "root mean square bandwidth" signal window finite duration orthogonal pulses time domain minimum Fourier sine Dirichlet`
4. `"finite Hilbert transform" "sine" matrix Galerkin basis sine integral interval principal value matrix elements`
5. `Dirichlet "negative momentum" probabilities infinite square well projectors Fourier Hilbert transform sine functions matrix elements`
6. `"control" "bandwidth" optimal flying qubit capture time dependent coupling arbitrary pulse impedance matching phase detuning bound`
7. `"temporal-mode" "mode-selective" detector optimum electronics single photons realistic constraints quantum pulse gates selectivity theory limits`
8. `site:arxiv.org Grassmannian optimization subspace trace constrained operator energy minimization infinite dimensional Galerkin Stiefel Sobolev`
9. `site:arxiv.org projection selector Fourier sine Dirichlet trace inequalities kinetic energy orthonormal functions Poincare Ky Fan`
10. `site:arxiv.org reduced spectral concentration sine series minimum bias multiple tapers orthonormal time limited RMS bandwidth`
11. `site:arxiv.org trace norm energy bounded set compactness truncation projections cutoff Hamiltonian Hilbert Shirokov`
12. `site:arxiv.org optimal quantum filtering channels restricted measurements in infinite dimensional Hilbert space quantum hypothesis testing response bandwidth`
13. `site:arxiv.org "first-order" "low-pass filter" quantum control optimization time constant response realistic bandwidth GRAPE`
14. `site:arxiv.org "transfer function" limited bandwidth quantum optimal control GRAPE pulse distortions realistic hardware first order filter`
15. `site:arxiv.org "derivative" "Sobolev" penalty quantum optimal control smooth pulses H1 Gross Pitaevskii`
16. `Riedel Sidorenko minimum bias multitaper Thomson 1995 IEEE spectral tapers Papoulis minimum bias 1973 DOI original`
17. `analytic sine Fourier basis finite Hilbert transform Dirichlet matrix kernel principal value interval sine-integral Hilbert matrix elements integral equation Cauchy Galerkin site:arxiv.org`
18. `finite Hilbert transform matrix elements sine infinite well negative momentum probabilities "sine integral" site:arxiv.org`
19. `site:arxiv.org "sine" "singular" kernel 1/(x-y) "matrix elements" Coulomb basis sine integral t Hooft equation`
20. `limited bandwidth filter response optimal control distortion corrected pulse qubit spin resonance "time constant"  arbitrary waveform generator bandwidth phase qubits`
21. `site:arxiv.org "energy-constrained" measurement distinguishability norm restricted detectors bound discrimination finite-dimensional projection Sobolev`
22. `site:arxiv.org "kinetic energy" "projections" compactness density matrices trace orthonormal Dirichlet Laplacian Ky Fan`
23. `first-order response optimal control quantum gated pulse amplitude "low-pass" RC filter finite response time acceleration pulse arXiv GRAPE transfer function`
24. `site:arxiv.org "first-order" "transfer function" constraints quantum optimal control GRAPE filters bandwidth time constant RC`
25. `site:arxiv.org first order low pass "RC filter" optimal quantum control pulses control circuit filtering quantum dots cutoff finite bandwidth electron`
26. `site:arxiv.org "transfer functions" "optimal control" pulses filter functions ringdown pulsed EPR bandwidth first order circuit spin quantum control`
27. `site:arxiv.org "slew rate" electron spin quantum dot semiconductor optimum pulse filtering realistic electrical control time detuning`
28. `site:arxiv.org "derivative" "control cost" regularization for quantum optimal control smoothness lambda penalty derivative time Sobolev`
29. `Papoulis "Minimum-bias windows" spectral high resolution estimates 1973 10.1109`
30. `site:arxiv.org "minimum bias" tapers sine Riedel orthogonal eigenfunctions higher moments 2026 taper bandwidth prolate`
31. `site:arxiv.org "zero-dynamics principle for perfect quantum memory" pulse orthogonal passive generalized 2026 transfer zero dynamics optimal cavity capture`
32. `site:arxiv.org "Perfectly capturing traveling single photons of arbitrary" Nurdin coupling singularity pulse shape analytic`
