# CLOSED · Occupied input and loss fields without scalar correction

## Record check

[287-1](../phase-287-tied-transmission/FINAL-MEMO.md) reopens with occupied continua. Use [EMR1–3](../phase-283-packet-emission/FINAL-MEMO.md), [TPR3](../phase-284-three-path-router/FINAL-MEMO.md), [LPR1](../phase-285-lossy-router/FINAL-MEMO.md) and [CSC1](../phase-258-causal-source/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## OPL1 · PROVED · A replacement bound for an even environment

Let k terminal annihilators be a canonical row [A,B] on independent system and environment inputs, with BB*≤λI, λ<1. Include arbitrary inert references. Replacing one even environmental state by another changes the terminal state in half trace norm by at most

    2 k² λ/(1−λ).

Rotate the terminal basis to diagonalize BB*. Each output is then the cosine times a normalized system mode plus the sine times a normalized environment mode, by orthogonality of the two sets of rows. Ignore zero sine terms. All angles lie in [0,arcsin √λ]. Work on these finitely many input modes even for non-Fock continuum states. The sum of the commuting exchange generators weighted by their angles has norm at most k arcsin √λ since each pair generator has norm one. Interpolate from zero to full rotation. The reduced first derivative at zero vanishes because each first commutator against a terminal observable contains one odd environment factor. The second trace-norm derivative is bounded by four times squared generator norm by expanding the double commutator. Integrate twice and compare each output to the same system marginal at zero. The stated bound follows from arcsin t≤t/√(1−t²). This requires no factorization within the environment or Wick expansion.

## OPL2 · PROVED · The scattered source and the extra ports

Use TPR3 with δ=10⁻¹³ instead of 10⁻⁷ in the tapered dual. The tail remains below 3·10⁻¹⁵, so the Gram gap exceeds 9·10⁻¹⁴. The [check](checks/occupied.py) repeats the local endpoint argument with degree 33, the same .003 interval and exterior estimate, yielding peak below 622/√T, slew below 2.8·10¹¹/T^(3/2) and action below 93 per coupler. These larger sufficient costs buy a small accumulated comparison error over 100000 attempts.

Retain TIE1 and the LPR1 tolerances. Require a frequency-preserving unitary completion of the router including loss ports. Use the same band packet isometry J and K*=√(1−δ)J+E with ||E||<r=6.4·10⁻⁸. In the retarded clock the scalar line-to-line multiplier M differs on each band from its intended complex amplitude by at most u=3.1·10⁻⁸, including the compression allowance of EMR2. Write D for that diagonal amplitude matrix, so ||K M K*−D||≤δ+u.

Allow an arbitrary even joint state of the incident source field and auxiliary input continua independent of the prepared local code, its reference and the empty capture dots. The source field itself has no occupation cap. On auxiliary modes in the union of the three positive bands assume one-body density ≤exp(−40)I as a quadratic form. For example equilibrium Fermi fields with chemical potential zero satisfy this for k_B Θ T/ℏ≤40.5, since the lowest angular frequency is 1620/T and the Fermi factor is at most the Boltzmann exponential. No occupation restriction applies on other frequencies. Require fresh independent fields each attempt.

Only the span of the three terminal rows projected onto these auxiliary bands matters there. Its nonvacuum probability is bounded by its mean number ≤3 exp(−40). Projecting a purification onto vacuum and normalizing changes half trace distance by at most √(3 exp(−40)), by the pure overlap formula. Replacing the conditional complementary marginal by the original one costs at most the same again by contraction. Thus this part can be made independent vacuum for less than 8·10⁻⁹ in half trace norm, even with initial correlations.

Write H for the source field scattering block. By unitarity HH*=I−K*K. In particular ||H*J||=√δ, since KJ=√(1−δ)I. The terminal row on the original incident source field has adjoint H*M*K*, of norm ≤√δ+u+r by inserting J D* and using ||D||≤1. This is why treating the outgoing line as an unchanged sea would be incorrect. The terminal row on **all** remaining auxiliary inputs outside the bands has norm ≤r: the network is contractive at each frequency and only E has support there. The squared norm on their direct sum with the original source field is at most

    λ=(√δ+u+r)²+r².

Apply OPL1 to these remaining modes jointly, with k=3. The auxiliary in-band vacuum and empty dots belong to the system side for this comparison. The result bounds distance to the all-vacuum channel uniformly, despite arbitrary correlations among the unbounded-occupation inputs.

## OPL3 · CONDITIONAL · Occupied comparison on both sides

Keep the same calibrated prior, measurement assumptions and physical receiver class as TIE2. For one prepared electron in the all-vacuum comparison the unnormalized charge-one trace-norm error against D is at most 2(δ+u) by telescoping the amplitude. Add twice the two half-distance charges of OPL2. The [receipt](experiments/occupied.txt) verifies that their total with this amplitude error is below .00000027. TIE2 uses precisely that block bound before conditioning, so its upper integrated risk .000224633 rad² still holds.

For the lower bound choose filled zero-temperature seas on **all** field inputs, the equal .85 corner, perfect routing within TPR2's ideal design, and the original CRP2 lower receiver corner. No high-band replacement is necessary. Apply OPL1 and then EMR3's vacuum comparison with ideal erasure of transmission .85, paying at most 4(δ+2·10⁻¹⁴) more per launch. Project estimates onto the radius .2 disk. Adaptive history variation times maximum loss .16 over 100000 launches costs less than 6·10⁻⁸ rad². Subtracting this conservatively from TIE2's separable floor leaves .000224826 rad². The separation thus holds also if vacuum field inputs are excluded but this cold submodel remains. It is not a lower bound at each positive temperature.

## OPEN

Can the tight occupation constraint on the positive auxiliary bands be relaxed by adapting the estimator to thermal replacement events? The present comparison treats such events as errors and does not model interactions in the scatterer.
