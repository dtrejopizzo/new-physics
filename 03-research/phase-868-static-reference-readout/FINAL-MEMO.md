# CLOSED · Buying a timestamp-free detector with a quantum ladder

## Record check

[867](../phase-867-local-sideband-converter/FINAL-MEMO.md) SPCV4 calls for pricing interference between different total energies. [518](../phase-518-energy-fibre-control/FINAL-MEMO.md) EFC2 resolves conserved energy for a different success window. Here we use a single independent finite ladder and construct a static matrix interaction in the same parabolic channel as SPCV1. [Search limits](bibliography/), [arithmetic](checks/ladder.py), [receipt](experiments/ladder.txt). The finite ladder is an extra physical resource. This changes the access model of [866](../phase-866-gated-timing-noise/FINAL-MEMO.md).

## SRDO1 · PROVED · Sharp circular score

Use the ideal converted upper packet of SPCV2 in units ℏ=Ω=1. Its right-moving kinetic energy x lies in [1/2,1], with normalized density |f(x)|², and its rail j=0,...,D−1 contributes threshold j and coefficient c_j exp(i j θ). Allow arbitrary normalized c independent of x. The receiver has an independent ladder of M levels n=0,...,M−1 with energies n and amplitudes b_n at the same free scattering origin. No correlated preparation, arrival record or other phase resource is available downstream. The outgoing POVM commutes with the spectral projections of joint free energy and has invariant labels. Optimize over pure or mixed independent preparations (revealing mixture indices only strengthens converses). Fix D,M≥2.

Write C_L=cos(π/(L+1)). The best worst-phase expected cosine of reported angle minus θ is

    S = C_D C_M.

To see this, resolve total energy x+l. Since the packet width is less than one, l=j+n is unique almost everywhere. In each fiber the incoming coefficients, ignoring the common envelope, are v_j exp(i j θ) with v_j=c_j b_(l−j) on consecutive allowed j. Arbitrary invariant effects compress to positive matrices on these fibers by spectral decomposition. For a uniform θ prior the integrated first harmonic contributed by each outcome matrix E has modulus at most

    sum_j |v_j v_(j+1)| sqrt(E_jj E_(j+1,j+1)).

Use effect densities against the finite fiber trace measure for continuous outcomes. Sum or integrate over outcomes using Cauchy–Schwarz and normalization, then sum l and integrate x. This bounds the mean posterior harmonic modulus by

    (sum_j |c_j c_(j+1)|)(sum_n |b_n b_(n+1)|) ≤ C_D C_M.

Coarsening cannot increase it by the triangle inequality. The last step is the path Rayleigh bound of [859](../phase-859-shared-phase-budget/FINAL-MEMO.md). Equality requires sine moduli for each pure input by simplicity of the largest eigenvalue. Choose positive sine vectors, then on each length-L sector read the Fourier basis with phases t=δ+2πk/L, uniformly mixing δ=0 and π/L. Report t with the sign convention that the basis coefficients are exp(i j t). The 2L roots remove first-harmonic wrap and give expected phasor S exp(iθ) after summing the sectors, including zero contribution for L=1. Thus the average upper bound holds sharply at every θ. A diagonal energy reference instead erases all phase since each fixed n contributes just one j per fiber.

## SRDO2 · PROVED · Squared loss and the confidence gap

For a fixed report radius r the optimum worst squared complex error for target exp(iθ) is 1+r²−2rS, minimized at r=S with value 1−S². With arbitrary disk reports let R be minimax risk. Then

    1−C_min(D,M) S ≤ R ≤ 1−S².

Indeed with uniform prior, conditional mean reporting gives Bayes risk one minus the expected squared posterior harmonic modulus. For any refined outcome the same neighbor bound divided by its probability is at most C_min(D,M) by applying the path inequality to |v_j| sqrt(E_jj). This cap survives averaging. Multiply the cap by the SRDO1 mean bound to control the second moment. The upper bound uses the fixed-radius construction.

Variable confidence strictly improves that construction for finite D,M. For sector l set p_l=sum_j |v_j|² and a_l=sum_j v_j v_(j+1)/p_l for the positive sine inputs. Report radius a_l. The same Fourier calculation gives worst risk 1−sum_l p_l a_l², smaller by the variance of a_l since singleton and nonsingleton sectors both have positive mass. This is not an optimality claim for variable confidence.

## SRDO3 · PROVED · Compact static readout

Take the free generator H₀=P²/2+B+N on the direct sum of lower and upper rails tensored with the ladder. Here B has the thresholds of SPCV1 and N is the ladder Hamiltonian. On upper states of each internal energy l choose a unitary V implementing the desired Fourier analysis, mapping basis outcomes to the original rail and ladder labels. Extend by identity on lower levels. A single independent fair bit selects the two offset choices in all blocks. Choose a Hermitian logarithm G with V=exp(−iG), norm at most π by finite spectral decomposition within blocks. Both commute with B+N.

Use W(x)=exp(−i h((x−2)/2) G), with the smoothstep h of SPCV1. Conjugate the entire time-dependent converter plus free ladder by W. On [−1,1] this is unchanged. On [2,4] it adds only the static matrix vector potential h'((x−2)/2)G/2 inside the kinetic square, norm at most 3π/4. There is no threshold change. The full operator remains nonnegative on H² by unitary conjugation. This assumes an arbitrary matrix coupling among co-located internal channels and the reference, not an implementation by independent one-body phase gates.

For right-moving free input W approaches identity on the incoming packet and V on the outgoing packet in norm. For smooth momenta compactly inside p>0 this follows by the wrong-side integration-by-parts estimate of SPCV2 with a fixed spatial boundary, then by density for all positive momenta. Left-moving outgoing components see identity. Thus the ideal interaction implements V in transmission with no extra reflection. The same conjugation preserves the converter's vector error before output projection. Measure upper port and ladder populations with the direction flag, assigning an arbitrary fixed allowed report to the complement. These labels commute with free energy. No clock time is read. The reference amplitudes are defined in the free interaction picture, so the relative phase of their preparation to the source must be controlled. The interaction is static but asymmetric resource preparation is not free.

## SRDO4 · CONDITIONAL · Reference budget at the isolated threshold

Use D=6144 and the pulse of SPCV2. Any downstream invariant receiver differs in scaled risk from its ideal input calculation by less than 0.0000004 since the tensor reference does not increase trace distance and disk loss is bounded by four. The rational check uses the alternating cosine and Machin enclosures from [865](../phase-865-arrival-phase-record/FINAL-MEMO.md).

* At M=500 the variable-confidence scaled lower bound exceeds 3.945113. Smaller M are excluded by embedding.
* At M=502 the static fixed-radius scaled upper bound is below 3.926977. The reference spans 501ℏΩ and has mean excitation 250.5ℏΩ by sine symmetry.
* At M=501 the variable-confidence bounds straddle 3.94. For fixed radius the ideal optimum scaled loss exceeds 3.94253 even after allowing the switching error (the displayed check prints the upper rounded endpoint, and the lower endpoint follows by replacing c,v with C,V in the same expression and subtracting the margin).

Thus 502 levels are necessary and sufficient for the fixed-radius class. The general minimum is either 501 or 502. The factor 100000 scales a single use. It does not count repeated trials. The 294 classical timing labels of 866 and the ladder dimensions here are different resource types. Neither number prices a realistic hardware implementation.

## OPEN

Optimize the second posterior moment over invariant measurements and ladder states. Test dephasing, initialization cost and temporal duration of the output counter. A stationary scattering matrix is not a finite-time click model. No priority or macroscopic advantage claim follows.
