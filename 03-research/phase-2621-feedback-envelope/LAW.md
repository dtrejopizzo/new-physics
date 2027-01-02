# A converse for arbitrary reverse axes
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TS2620](../phase-2620-terminal-steering/LAW.md), [FA2619](../phase-2619-finite-alignment/LAW.md). Reopen 2620-5 with feedback at every node. The first trial penalties 1.70 and .85 in the two-hit inequality failed the quadratic coefficient test. The certified .849 was chosen after inspection. Priority open.

## FE2621A · CONDITIONAL · Experiment
Keep FA2619A including uniform independent offsets, unknown uniform phases, fixed allocation and mandatory five reversals after a forward hit. Permit any history-dependent axis including reactions to the forward sign. Reveal the reverse hit pattern in advance as a relaxation. Flags have constant probability. Conditional on the fair forward sign (absorbed into the angular origin), the latent reverse angle θ has density (1+v cos(θ−2d))/(2π) after choosing coordinates. All derivatives below are in d. Set a=v²/2.

## FE2621B · PROVED · Quantum upper experiment
Given n reverse hits, prepare n auxiliary qubits conditionally independently with matrix having diagonal 1/2 and lower entry v exp(iθ)/2. An equatorial spin measurement has exactly the required sign distribution. Any adaptive strategy thus defines a POVM on the mixture ρ. This representation does not grant physical qubit access. At d=0 the matrix entry for binary words i,j is 2^(-n) v^(Hamming distance) times 1,a/v,0 for absolute weight differences 0,1,larger respectively by Fourier integration. The derivative is i times twice the signed weight difference times the entry. Other d give unitary conjugates.

Solve ρL+Lρ=2ρ' uniquely since the mixture is strictly positive. For each effect E, the probability derivative is Re Tr(E Lρ). Hilbert–Schmidt Cauchy–Schwarz bounds its square by Tr(Eρ) Tr(E LρL). Summing information gives at most Tr(ρ'L). At zero L is imaginary antisymmetric by uniqueness and conjugation, invariant under simultaneous word permutations. Pair orbits are determined by both weights and intersection size, so equal-weight entries vanish by exchange symmetry. The [solver](checks/control.py) solves one row per remaining orbit by exact elimination for n=3,4,5.

## FE2621C · PROVED · Charging the first axis
Let x be the cosine of the relative angle of the latent density peak u to the first reverse axis e, both unit vectors. For one hit information divided by v⁴ is (1−x²)/(1−a²x²) ≤ 1−(1−a²)x². For two hits grant an optimal second measurement at the true point. Given first sign plus, probability D/2 with D=1+ax, the remaining qubit has Bloch vector B/D with B=a(e+u) by circle integration. For minus replace e by −e.

For a Bloch vector r the information ceiling is |r'|²+(r·r')²/(1−|r|²), by solving the preceding equation with L=l Id+h·σ, l=−h·r, h=r'−lr. Adding the flag term (D'/D)² to that ceiling and multiplying by D gives
|B'|²/D+(D D'−B·B')²/[D(D²−|B|²)].
Since B·B'=aD', |B'|²=v⁴ and (D')²=v⁴(1−x²), the two-sign average in units v⁴ is at most the even part H of

    1/D+(1−x²)(D−a)²/[D(D²−2a²(1+x))].

H(x) ≤ H(0)−.849 x². Indeed clear the two positive denominators (D≥.92, |B|≤.16). The difference has degree at most eight. Interpolate at 0 through 8 as a polynomial identity, outside the physical region when necessary. Constant and odd terms vanish and the quadratic coefficient dominates all negative higher coefficients in absolute sum on the unit interval. See [coefficients](experiments/control.txt).

## FE2621D · NUMERICAL · Reproducible comparison
Write w_n for Bin(5,q) masses. Let J average the above ceilings at x=0 for n=1,2 and the quantum bounds otherwise (zero for no hit). Let K=v⁴[(1−a²)w₁+.849w₂]. [Exact control](checks/control.py) checks the one-qubit normalization, rational inequalities and rounds the localization square root upward at spacing 10⁻¹⁵. At 100000 the bound divided by price lies between 1.013376 and 1.013377 with outward rounding. This is an enclosure of a converse, not measured performance.

## FE2621E · NO-GO · Finite budget
Apply [FA2619C,E](../phase-2619-finite-alignment/LAW.md) with this J. The stopped lengths are unchanged and each previous successful attempt contributes at most J after averaging its independent reverse flags. At the current attempt each of n=1,2 may use a different first axis. Conditional on either pattern and fair first sign the prior score budget is unchanged by independence, so the periodic inequality applies separately to each x² (a quarter-turn converts cosine to sine). Thus with μ=1+5q and A=(N+12)max(I/4,qJ/(2μ)), information per expected consumed direct use is bounded by

    (q/μ)[J−K(1−√(A/(16+A)))/2].

The monotone enclosure excludes crossing through 65667 preparations. This concerns the averaged information price, not finite minimax risk.

## FE2621F · PROVED · Remaining gap
Even an oracle for the second axis was charged only for locating the first axis. For three or more hits the bound permits collective readout without any calibration loss. The common-axis schedule remains admissible, but its own converse in FA2619 is not an achievable lower bound. Crossing at 100000 remains open. A tighter test should charge the same uncertain d simultaneously to all reverse axes.
