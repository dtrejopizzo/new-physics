# When an electronic sea is indistinguishable from phase noise
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SM2496](../phase-2496-sea-memory/LAW.md). Reopen the equal-tag comparison for arbitrary pairs of histories. The four-path test below changes the controlled dynamics.

## PM2497A · CONDITIONAL · Null
A classical phase channel draws a vector ξ with every |ξ_x|=1 and multiplies signal matrix entries by E ξ_x conjugate(ξ_y). Allow arbitrary correlations and nonlinear dependence on the entire occupation string x. Require the same draw law independent of later measurement settings. No adversarial source changes, amplitude errors, extra readout noise or signal-dependent postselection. This includes arbitrary mixtures of diagonal unitaries. A violation cannot exclude arbitrary classical devices equipped with knowledge of the setting.

## PM2497B · PROVED · Exact simultaneous simulation
Suppose the initial bath is diagonal with weights p_b and all controlled histories act as U_x |b⟩=α_x(b)|π_x(b)⟩ with permutations π_x and phases α_x. Draw b from p and an independent fair sign ε_c for each output label. Put
    ξ_x=α_x(b) ε_{π_x(b)}.
The sign average enforces equal final labels, so E ξ_x conjugate(ξ_y)=Tr(U_x ρ_bath U_y*). This gives the entire channel at once, including arbitrary references entangled with the input. SM2496 has precisely this form for every angle, ordering and tag, including the fermionic exchange sign. The tracial marginal suffices even though the gates can be entangled with the rest of the lead. Thus changing readout alone cannot separate that channel from A. This does not model interventions between pulses.

## PM2497C · PROVED · A four-history test
For four branches define the positive functional on a Gram matrix G_xy=⟨v_y|v_x⟩ by
    W=‖v₃−(v₁+v₂)/√2‖² + ‖v₄−(v₁+i v₂)/√2‖².
It is linear in G. For a scalar phase realization the two target squared moduli are 1+a,1+b with a²+b²=1 (real and signed imaginary parts of the relative phase). Reverse triangle inequality bounds each residual below by a²/(1+√2)² or b²/(1+√2)² respectively, by rationalizing the square root. Hence W≥3−2√2 for every mixture. Orthogonal unit vectors v₁,v₂ and their two indicated superpositions give W=0. Their availability requires a changed bath preparation or coupling compared with B.

## PM2497D · PROVED · Finite aperture implementation in the effective model
Take the same filled negative-frequency continuum lead, now using on (0,T) the normalized envelope f=√(2/T) sin(πt/T), zero elsewhere. Let g₁,g₂ be f modulated to angular frequencies −2πn/T,+2πn/T respectively for positive integer n, Fourier kernel exp(−iωt). They are orthogonal by the frequencies of f². The zero extension has weak derivative of squared norm π²/T². Plancherel bounds the wrong-half mass of either gate by 1/(4n²). Thus the two-mode bath assigns probability at least 1−1/(2n²) to occupation 10 by the union bound. Gauge invariance forbids coherences between different particle numbers but allows 10,01 coherence.

Choose v₁=10 and v₂=01 in the one-particle sector and v₃,v₄ as in C. For each path j choose a one-body unitary taking g₁ to v_j (identify the occupation basis with the gates). Its second quantization U_j acts on the full two-mode Fock space. A Hermitian logarithm H_j with exp(i H_j) equal to the one-body unitary exists by diagonalization. A pulse with dimensionless generator Σ_j n(signal j) dΓ(H_j) implements this control for a single occupied signal path. Here dΓ is the sum over occupied particles, bounded on these two modes. Use the stored-mode interaction convention of SM2496A. The instantaneous free-field locality and cost of these mode-selective controls remain open.

For any initial gate density ρ the measured W equals Σ_a Tr R_a ρ R_a* where R_a are the two residual combinations in C with U replacing v. Both annihilate 10 and have norm ≤1+√2. Consequently
    W ≤ (1+√2)²/n².
No diagonal approximation to ρ was used. Already n=6 suffices since (3+2√2)²<36. Larger n prices the margin in carrier frequency, not in a strict bandlimit.

## PM2497E · PROVED · Passive calibration and finite records
Send a trusted equal coherent superposition of four orthogonal single-electron paths into D. The output density is G/4. Choose one residual coefficient row c from C uniformly and measure the occupation of the normalized mode conjugate(c)/√2 by passive mixing. Since each row has squared norm two, the unconditional click probability is W/16. Count every trial. At n=50, under ideal unit-efficiency readout,
    p_classical ≥ (3−2√2)/16 > 1/100,
    p_sea ≤ (3+2√2)/(16·2500) < 3/20000.
With 3000 independent freshly prepared trials declare the phase model excluded for fewer than eight clicks. Under the null the probability of this event is at most exp(8−3000(1−1/e)/100)<1/1000 by applying Markov to exp(−count). Under D the probability of at least eight clicks is at most exp(−8+3000(e−1)3/20000)<1/1000 by the opposite tilt. The controls verify conservative rational versions. This is a prospective test, with no acquired data. Uncalibrated loss could mimic the small probability.

The same four-history functional can be accessed within a changed continuous charge experiment. Use four rails with one fixed species per rail in the SP2492 mixture, condition algebraically on the four strings having one full C and three full B determinants at Q=2, and control U_j by the marked C orbital on rail j. On these strings the total is ten, all diagonal entries are w⁴η^10, and off-diagonals are this weight times z exp(i(φ_j−φ_k)) G_jk by the independent rail product. Use known equal phases and calibrated z>0. The entries are accessible without coherent postselection: full occupation tomography by varying passive bases gives all ten-body diagonals and their polarizations, and insertion of the finite signal vacuum projector excludes extra particles as in CR2490B. Thus divide the off-diagonals by the known factor to obtain G. This extension needs more channels than the original eight and carries no 3000-trial guarantee.

## PM2497F · NO-GO · Interpretation
Unequal tags and noncommutation of swaps with kicks alone cannot witness departure from classical phase mixtures by B. The modified test excludes A under trusted controls. It neither certifies non-Gaussianity of the reduced one-electron probe nor rules out arbitrary classical counter simulators. In particular a single fixed occupation law admits a mixture of deterministic strings. A device-independent contextuality conclusion would require additional restrictions.

## PM2497G · NUMERICAL · Controls
[Checks](checks/control.py) compare the exact influence with shared-sign averaging on a finite set of monomial histories and verify the tail inequalities by rational bounds. No simulation of hardware or priority claim.
