# Separating incident states without identifying frame gain
## Record check
[Design](DESIGN.md), [screen](bibliography/), [hidden motion](../phase-2162-hidden-motion/LAW.md), [tracked schedule](../phase-2161-tracked-banks/LAW.md), [tetrahedral measurement](../phase-2155-terminal-tetrahedron/LAW.md), [flag correction](../phase-2153-phase-flag/LAW.md). Internal derivation.

## SF2163A · CONDITIONAL · Which record
Retain the classical frame, random sign, flag and occupation labels before discarding them. Use independent incident Bloch vectors both equal to s, |s|≤R=.15, common calibrated survival q=.99e with e=.98 also the spectator efficiency. Compare different p in [.47,.53], collision phases and arbitrarily different frame-bank histories. Gain acts only on active frame pulses. Skipped commands implement identity. First-register axial storage A with transverse factor ≥exp(−.018), downstream unitary within .04 in norm of the ideal, and pair depolarization exposure ≤.009 are common across hypotheses and independent of flags. Pair depolarization acts after double survival as in RS2156. A common stochastic mixture of these responses is allowed. The claim concerns the continuous incident family loaded into two orbitals, not arbitrary incoming wavefunctions.

## SF2163B · PROVED · Empty words
Select both input rotations equal to identity, common final rotation G equal to the z half turn, and both nominal phase corrections equal to Z. Their products GZ are identity on density operators and are compiled as empty words. Use terminal total charge two. No frame pulses run anywhere in this branch. Use the raw tetrahedral report W before classical rotation back, with zero for double occupation. The frame choice alone has probability 24⁻³. On a spectator click the correction is always Z. On a miss it is Z with probability u=(1−r)/2=1/51, r=e/(2−e). Thus both possible flag values occur in this branch.

## SF2163C · PROVED · Remove the bath by signed weights
Give each selected miss weight one and each selected click weight −u(1−e)/e. Multiply the two weights and the selection indicator to obtain B. For a vacant bath site the expected single weight including sign selection is u. For an occupied site it is (1−e)u−e u(1−e)/e=0. Conditional on occupation and the selected sign, a click and a miss leave the same signal channel. Hence by independence and linearity

    E B = q² 24⁻³ u²(1−p)² = M(p),
    E[B W] = M(p) F(s),

where F is the raw downstream mean on inputs with vectors As and s and no occupied bath sites. This holds for arbitrary occupied-site phase. The ratio of expectations cancels p. It is not an unbiased sample ratio.

## SF2163D · PROVED · Uniform inverse modulus
For ideal gates without pair depolarization the four parallel probabilities are 3(1+v·As)(1+v·s)/16 at tetrahedral vertices v. Summing reports 2v gives linear term (I+A)s/2 since the vertices sum to zero and their second tensor sums to 4I/3. Its least singular value is at least .991. The quadratic remainder has Lipschitz constant at most 4(3/8)2R=3R on the ball, by subtracting products.

For any unit test direction the terminal report observable has norm ≤2. Pullback by a unitary perturbed by t changes it by ≤4t by expanding the difference into two terms. The two-copy input difference has trace norm ≤2|s−s'| by telescoping and the single-qubit trace norm formula. Thus the response perturbation has Lipschitz constant ≤8t. Depolarization multiplies the response by at least .991 since the uniform output has zero mean. Taking the inner product along s−s' before averaging yields

    (F(s)−F(s'))·(s−s') ≥ .991(.991−3R−8t)|s−s'|² ≥ .1842 |s−s'|².

This also proves the mixture assertion. In particular F is injective without fitting bank gains.

## SF2163E · PROVED · Separation of laws
For variation distance V between two labeled records, |Δ E B|≤2V and |Δ E[B W]|≤4V since |B|≤1. Since |F|≤2, subtracting the two moment identities gives M(p)|F(s)−F(s')|≤8V. Consequently

    V ≥ .1842 q² 24⁻³ u² (.47)² |s−s'| / 8.

One pair suffices at the level of probability laws. The inequality survives adding all other data by marginalization. It excludes exact cross-state equality for this shared response class. It does not establish useful finite accuracy.

## SF2163F · PROVED · Ambiguity under separately varying hardware
Now allow separate storage and terminal responses but restore the full TB2161 assumptions. Use the mean of the ordinary unprojected reports W/(c q²) with classical frame inversion. On good pilots its expectation is within [R(A₀−c)+4D]/c of s, using TB2161D–E with A₀ the upper slope. On failure both the raw estimator and s have norms ≤2/(c q²). Thus the unconditional displacement is at most

    H = [R(A₀−c)+4D+4β/q²]/c.

Equal ordinary transcript laws imply |s−s'|≤2H by the triangle inequality. More generally add 4V/(c q²) on the right. This is an ambiguity bound for distributions, not a finite sample confidence radius.

## SF2163G · NUMERICAL · Exposure
[Code](checks/control.py), [output](experiments/control.txt). Exact rationals, directed integer rounding. Selection probability per pair is q² 24⁻³[pe+(1−pe)u]², increasing in p. In 18844 pairs the expected count is below .359, hence probability of no hit exceeds .641 by the union bound. At p=.5 the expectation is about .321. The separation coefficient exceeds 133 trillionths. Under separately varying hardware, n=34 and 20 mrad, 2H<.006368. The first replay attempt omitted the ppm unit definition and stopped before the diameter calculation. The corrected script writes the ratio explicitly.

## SF2163H · OPEN · Next
The cancellation identity suggests forcing a fraction of pairs to bypass frame controls and retaining flags without postselection. Test a bounded-variance direct estimator against the paid schedule, including the opportunity cost of those pairs. Shared terminal response is a real assumption. Independent priority, hardware and the unrestricted reconstruction gates remain open.
