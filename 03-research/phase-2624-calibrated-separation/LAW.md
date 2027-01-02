# Sharp calibrated risks on a retained exchange triangle
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PT2587](../phase-2587-phase-triangle/LAW.md), [CT2588](../phase-2588-calibrated-triangle/LAW.md), [AO1999](../phase-1999-attainable-orientation/LAW.md). Reopen 2623-6. Replace the fixed analyzer of PT2587 by two operational classes. Restrict CT2588 drift to a local phase translation. No priority claim.

## CS2624A · CONDITIONAL · One experiment
Use PT2587A's continuum packets, independent blocks, flags and retained states. The three slots share a fresh uniform origin per block. Let the two relative phases be γ in m standard blocks and ψ=γ+β+δ in n signal blocks, modulo 2π. These are deterministic phase kernels in CT2588. The target is β on the full two-torus. The unknown common b=a² ranges in a known compact interval inside (0,1) with lower endpoint b₀. The known retention w=η²/2 is positive. Put N=mn/(m+n), and allow unknown fixed drift ||δ||₂≤r/√N for fixed r≥0. Risk is expected summed squared chord loss. Count six incident electrons per block, pilots included.

J allows arbitrary collective POVMs on all retained outputs. S first reads flags, measures every exactly-two-slot block with a separable POVM across its two logical slots, with arbitrary classical adaptation between pairs. It may then read all triples collectively conditioned on the transcript. Empty and single sectors are phase independent. No coherent pair memory in S. This enlarged benchmark covers independent slot counters with classical adaptation in that order. A passive interferometer across slots need not have separable effects. Neither benchmark prices the device implementing a collective measurement.

## CS2624B · PROVED · Sharp information order
Write L as in PT2587C and put

    P=w²(1−w)b²/4,    T=w³b²/(2+b),    g_S=P+T,    g_J=2P+T.

For one pair refine a separable effect into products of normalized one-qubit states times positive scalars. In finite dimension this is possible by convex decomposition, also pointwise for POVM densities with respect to their trace measure (the inequality below can equivalently be applied directly to the convex average). Under the maximally mixed law the density ratio is 1+x, x a sinusoid of the phase difference of amplitude at most h=b/2 by PT2587B and the transverse Bloch disk. Thus x'²≤h²−x² and

    x'²/(1+x) ≤ h²(1−x)−(1−h²)x²/(1+x).

The mixed-law mean of x vanishes by normalization. Fisher information is at most h², attained by local equatorial axes at quadrature. Joint pair access achieves b²/2 by the weight-one readout in PT2587C. Each of the three possible pair flags has probability w²(1−w). For triples PT2587C gives the common quantum contribution T L.

Conditional scores add in variance, including conditioning on independent flags. For each scalar direction the collective information is bounded by the symmetric logarithmic derivative norm by Cauchy–Schwarz, additive on products. Hence in (γ,ψ) the classical information is bounded by diag(m g L,n g L) with the respective g, even with b granted. At nominal alignment in S replace each pair by the quadrature record. The resulting classical and quantum direct sum has exactly this symmetric score matrix. In J retain the full state. Both score Gram matrices are real by PT2587C and the real classical component. For the contrast the inverse projected Gram is L⁻¹/(Ng), and its trace is 4/(3Ng). This also minimizes the locally unbiased Holevo functional at zero drift: the linear combination of scores with these inverse information coefficients has the required derivatives, vanishing imaginary penalty and minimum real Gram by projection. The b derivative is orthogonal since pair probabilities at quadrature have zero radius derivative and quantum radial derivatives are real symmetric in the aligned frame. Drift is handled as bounded ambiguity below.

## CS2624C · PROVED · Finite lower bound with calibration
Fix b=b₀ and independent uniform γ,ψ. For estimation of ψ−γ write R_i for the integrated chord risks. Periodic integration by parts against any constant score direction as in [CT2614B](../phase-2614-calibrated-torus/LAW.md), followed by inverse-matrix optimization, gives

    R_i ≥ z(1−R_i/2)² ≥ z(1−R_i),    z=2/(3Ng).

Choose δ independently equal to ±(d,d) with d=min(r/√(2N),π/2) and β=ψ−γ−δ. Neither sign changes the observation law. Averaging the actual target loss gives a worst-risk lower bound

    4(1−cos d)+2 cos(d) z/(1+z).

Consequently liminf N times minimax risk is at least r²+4/(3g(b₀)). This includes biased, wrapped and randomized reports.

## CS2624D · NUMERICAL · Benchmark
At w=8/25 and b₀=16/25 the [rational control](checks/control.py) checks the paired inequality identity on a grid, limiting flag controls and exact coefficients. The [output](experiments/control.txt) gives a reduction exceeding 36.8593 percent in the leading zero-drift risk going from S to J. The 99996-electron entries are finite lower bounds only. The grid is not used as proof.

## CS2624E · NO-GO · Separate pairs cannot match the joint coefficient
Here is the uniform attainment argument needed for strict separation. Work independently within an arm of size M tending to infinity. Spend ceil(M^(3/4)) blocks on PT2587B's two quadratures. CT2588B's edge means with the b division omitted estimate b times the two anchored phasors. Take their arguments with the appropriate edge orientation and clip the first modulus to the allowed interval. The resulting angular and radius error norm e has E e⁴=O(M^(-3/2)) uniformly. Indeed bounded independent centered means have fourth moment O(pilot size^(-2)) by the pair index expansion. Arguments are Lipschitz in chord distance away from zero and large errors are covered by the fourth moment bound using b₀>0. Use shortest angular lifts for analysis.

For the remaining l blocks freeze the apparatus at this pilot. In S measure the pairs at pilot quadrature. In J leave them quantum. In either direct sum take A,B to be the two inverse-information-weighted angular scores at the pilot. They are uniformly bounded by compactness and positive eigenvalue floors on each fixed flag support. At the pilot their means vanish, angular response is identity, radial response zero, real covariance (g L)⁻¹ and mean commutator zero. With settings frozen all state entries are smooth, so true means equal the angular correction plus O(e²), variances change by O(e) and the expected commutator is O(e).

Measure the sum of A divided by √l with the Gaussian Kraus density of AO1999B, variance τ=l^(−1/4), then the normalized sum of B sharply. Divide both outputs by √l and add to the pilot angles. In S classical pair scores just translate the pointer and second output. The remaining coherent operations act on triples only, so this obeys the prescribed order. For the second marginal the pointer averages a common rotation of each B by exp(ipA/√l) with p centered Gaussian of variance 1/(4τ). Conditional on p the sample has independent blocks. The one-block mean shift is bounded by C(|p|e/√l+p²/l) by the commutator bound and bounded second derivative. Its squared expectation times l is O(E e²/τ+1/(lτ²))=o(1). Variances change by O(E|p|/√l)=o(1). The first marginal adds τ/l to the sample variance. Pilot Taylor remainders have l E e⁴=o(1). These estimates prove uniformly that the real lifted errors have mean o(M^(−1/2)) and summed second moments 4/(3Mg(b))+o(1/M). No joint Gaussian approximation is needed for this loss.

Subtract the independent arm reports. The real squared error upper bounds chord loss, and the bias cross term with drift is o(1/N). As both arm sizes diverge the exact minimax limit is therefore

    lim N inf_report sup_risk = r²+4/(3g(b₀))

where the supremum is over CS2624A and the infimum includes the allowed measurements. Since P>0, S cannot reach J's coefficient. This does not rule out entangling passive counters.

## CS2624F · PROVED · Allocation and scope
For fixed total blocks m+n the harmonic size is at most (m+n)/4, attained at balance up to integer rounding. At zero drift this gives the optimal leading split among fixed allocations. Equal visibility and coherent phase drift are material assumptions. Arbitrary unknown complex kernels may have gauge-invariant loop phase. The calculation has not established a sharp law there, or finite-budget separation, nor converted a joint logical measurement into a passive device.
