# CLOSED · Physical detuning, pilot cost and phase diversity

## Record check

[986](../phase-986-observable-transfer-criterion/) assumes a fixed target and filter. [984](../phase-984-clock-gain-pilot-law/) prices a clock; here an all-pass parameter changes the spatial extent of the inverse test. [Design](DESIGN.md), [search limits](bibliography/). The two-setting obstruction was sharpened after deriving the three-setting identity. No priority claim.

## DPF1 · PROVED · Fixed device, uncertain pole

Use OTC1 with known stretched occupation, aligned clock and known efficiency. Replace the propagation by one lossless causal filter

    T_r(ω)=(r−iω)/(r+iω),   |r−1|≤δ≤δ₀,

with δ₀ sufficiently small and fixed. Units use the aperture duration. The impulse is minus feedthrough plus 2r exp(−rt) on positive times. It preserves the blank. The same unknown r applies throughout. Out of N fresh uses allow at most P≤N/2 independent trusted one-electron band pilots as in CGP1, no coherent storage. For fixed integer k≥1 choose two disjoint real nonzero nonnegative smooth interior bumps u,v and source rows

    A=(1+∂)^k u,    B=(1+∂)^k v.

Consider either occupation in A or Im〈A,C B〉, C the injected covariance in time coordinates. Fixed normalization factors are immaterial. Denote the aligned exponent by α=1/2 for occupation and α=min(1,1/p)/2 for imaginary coherence. Indeed the effective rows T₁ A,T₁ B equal (1−∂)(1+∂)^(k−1) applied to the bumps and stay linearly independent and real.

If δ=N^(−d+o(1)) with d finite nonnegative and log(P+1)/log N tends to λ, the minimax absolute risk over sources and detuning satisfies

    R = N^(−min{α, k d, max(d,λ/2)} + o(1)).

With the true r disclosed drop the last term inside the minimum. At exact alignment use α. The result concerns a fixed source question per chosen k; increasing k changes that question. It is not an improved tolerance for an unchanged arbitrary observable.

## DPF2 · PROVED · Upper bound and a pilot construction

Since T_r is unitary, the output test rows are T_r A and T_r B. Divide (r−s)(1+s)^k by r+s in the polynomial variable s=iω. The remainder is 2r(1−r)^k. Thus each output row is a real compact differential polynomial on its bump with uniformly bounded coefficients plus an L² term of norm O(δ^k), since ||(r+∂)^(−1)||≤1/r. Dropping tails costs O(δ^k) in the target by covariance contraction. The polynomial rows belong to a fixed span of real smooth tests, measurable by OTC4 at exponent α. This is uniform in the fitted coefficients by estimating the finite basis matrix first.

For any nonzero smooth real compact detector pulse scaled to the caps, its pulled-back band row w_r=T_r* w has constant norm. The derivative at one of its rank-one outer product is nonzero: the logarithmic phase derivative of T_r is 2iω/(r²+ω²), nonconstant on the band, and the pulse transform is nonzero almost everywhere. Choose a unit band pilot with nonzero expectation of this Hermitian derivative. By continuity its excess click probability is invertible with slope bounded away from zero on a sufficiently small fixed neighborhood. Measure floor(P/2) pilots and as many blanks, clip and invert the excess mean. For small P use the nominal value. Comparing with the nominal estimator gives expected pole error O(min(δ,(P+1)^(−1/2))). The polynomial coefficients are Lipschitz in r. This gives an upper bound by the sum of the aligned risk order, O(δ^k) and this pole error.

## DPF3 · PROVED · Three independent obstructions

Alignment itself gives the OTC1 lower bound; pilots cannot help there since their laws are source independent.

For calibration take a fixed output band packet g and use input T_r* g at each r. Every signal and blank law is identical across r. Choose g so the source target has nonzero derivative at one. Indeed conjugation of either finite-rank target by T_r has derivative given by the commutator with multiplication by the phase derivative above. Its kernel is nonzero since the target is nonzero on the band and the multiplier values coincide only on a null subset of the frequency square. Test the Hermitian derivative on a unit vector. Pilot overlaps at parameters separated by h have modulus ≥1−C h² uniformly by the bounded derivative of the transfer and the norm identity for unit vectors. As in CGP4 the transcript affinity is ≥(1−C h²)^P. With h a small constant times min(δ,(P+1)^(−1/2)) this gives a matching calibration lower bound by the common-part inequality.

For physical detuning disclose r=1+δ. Put L=log N/log log N. The band test T_r A has distance at least δ^k exp(−O(n)) from polynomials of degree below n for n=ceil((d k+3)L). To see this multiply by r+iω and evaluate at ω=i r as in OTC3. The numerator there is 2r(1−r)^k times the transform of u at i r, bounded below in modulus by const δ^k by positivity. Its Taylor remainder on the band and this compact pole set is exp(O(n))/n!, negligible relative to δ^k exp(−O(n)) for this n. Polynomial evaluation costs exp(O(n)) uniformly. Use the normalized residual h as one output wave. Its aperture norm is ≤exp(O(n))/n!. For occupation take a second output wave along T_r A on the band. For imaginary coherence take a unit wave orthogonal to T_r A with overlap with T_r B bounded below, possible by unitary multiplication and independence. Phase the signed cross block between h and that second wave for maximal target separation. Pull back through T_r*, compensate trace in vacuum and split as in EGD4. This gives gap ≥δ^k exp(−O(n)), while N times the uniform one-step variation tends to zero. Pilot laws agree. These three bounds prove DPF1.

## DPF4 · PROVED · Three selectable poles remove the source obstruction

Now allow three different, fixed, known, positive r_j, chosen before each fresh copy, with the same full source and no other change. For any smooth real compact rows a,b measure the output matrix element on

    (r_j−∂)a, (r_j−∂)b.

Pulling these rows back by T_r* gives (r_j+∂)a and (r_j+∂)b exactly. Thus the measured source element as a function of r is a quadratic polynomial with leading coefficient 〈a,C b〉. The leading coefficient is the sum of the three values weighted by

    1 / ∏_(l≠j) (r_j−r_l).

This works componentwise. Each blank remains unchanged. Fixed nonzero pole spacing gives finite weights. OTC4 supplies an upper risk N^(−α+o(1)) with a fixed split of trials, taking α appropriate to the requested quadrature. No cancellation of the original tests is required. Real occupation attains exponent 1/2 by the source-label bound. For imaginary coherence the converse needs a common perturbation across settings, supplied in DPF6.

If the three actual values are unknown in small disjoint neighborhoods of the nominal ones, the DPF2 pilot argument works separately at each positive nominal value. Row substitution and divided-difference weights are Lipschitz on these boxes by bounded band and a positive spacing floor. Independent pilot fitting therefore adds O((P+1)^(−1/2)) to the upper risk. This is sufficient, not a necessity result for multiple settings. The resource is a tunable lossless dispersive element, not another detector row or a second source line. Pole switching dynamics between trials are not priced.

## DPF5 · PROVED · Two poles cannot guarantee this for all targets

Fix any two positive known pole values and a nonnegative nonzero smooth interior bump a. For each j=1,2 use OTC3 at that pole to obtain a normalized band input f_j with |〈a,f_j〉|≥exp(−O(n)) and ||T_(r_j) f_j|| on the aperture ≤exp(O(n))/n!. Explicitly pull back the normalized polynomial residual of T_(r_j) a by its unitary. Noncancellation follows from positivity at i r_j. The signed cross block between f_1 and f_2 with suitable phase changes occupation in a by at least exp(−O(n)). Its trace is compensated in vacuum and the two physical alternatives have bounded normalization as in EGD4. In either setting at least one factor of the *same* cross block is dark on the aperture. Hence every conditional single or coincidence law changes by at most exp(O(n))/n!, including adaptive choice between the settings. With n=ceil(2L) this gives risk ≥exp(−O(L)); one setting already gives the matching logarithmic order by OTC1. Thus three is the minimum number of fixed selectable poles in this family for a polynomial guarantee on every such occupation. The conclusion excludes coherent recombination of different filter outputs on one copy.

## Next dependency

The three-pole design is exact algebraically but ill conditioned for coalescing poles. Quantify the joint effects of spacing, pilot resolution and control time, and determine whether phase diversity improves the imaginary-coherence exponent beyond the fixed-transfer law. No claim of hardware availability, independent verification or priority.

## DPF6 · PROVED · Post-design converse for any fixed finite pole menu

The imaginary rate in DPF4 is also sharp for nonzero imaginary coherence of two independent real smooth interior rows. The conclusion is for a fixed finite menu, not a continuously variable pole. Here is the simultaneous alternative missing from the single-transfer argument.

Include the identity setting for evaluating the source target. Write Q(s)=∏_j(r_j+s), degree m fixed. Each symbol T_j is P_j/Q for a real polynomial P_j of degree ≤m, including the identity. For the signed sea synthesis of STT4 replace the moment representative of order l at frequency −ξ by

    g_l(ω;ξ)=Q(iω) g^old_(l+m)(ω;ξ)/Q(−iξ).

In every setting T_j g_l matches the moments through l of the plane wave at −ξ multiplied by T_j(−ξ), since multiplying a test polynomial by P_j raises its degree by at most m. This multiplier has modulus one. Therefore the total-degree construction of S before the device approximates the same compressed sea after every setting. In detail, each increment g_l−g_(l−1) (start at zero before l=0) costs at most [C(2+W)]^(l+m+1), and its restricted transformed wave costs at most that divided by l! by cancellation through l−1. The fixed extra powers in the two trace bounds are absorbed in exp(O(n)) for W polynomial in n. The factor 1/Q(−iξ) is bounded uniformly on the real axis. The matrix S is common to all settings.

Choose K=i(t^j r^l−t^l r^j) with nonzero source target pairing as in OTC5. For each needed monomial of degree h synthesize a band wave f by prescribing, on all functions P(ω)/Q(iω) of numerator degree ≤2n+m, the functional

    ∫ f(ω) P(ω)/Q(iω) dω = √(2π) i^(−h) (d/dω)^h [P(ω)/Q(iω)] at zero.

This is realized by multiplying the polynomial moment representative by Q(iω). The functional on P is a fixed combination of derivatives through h, so cost is exp(O(n)). The time wave of T_j f matches through order 2n the real polynomial obtained by applying the same derivative functional to T_j(ω) exp(iωt)/√(2π). Reality follows from T_j(−ω)=conj T_j(ω); degree is ≤h and the identity setting yields t^h. The uniform Taylor error is exp(O(n))/(2n)!. Antisymmetrize the two outer products with factor i as in OTC5. Each setting now sees a purely imaginary antisymmetric polynomial kernel up to the factorial error. All such polynomials satisfy the wedge estimate by finite linear combination, regardless of their individual target pairings.

Form the one signed source perturbation with pair block −L_S(C_n) using these common constructions. Exterior-square functoriality gives RCEG3 cancellation separately in each setting. The source pairing stays nonzero in the identity setting. For p>1 the cutoff, normalization, four-cell bounds and conditional affinities of RCEG3–5 work uniformly over the finite menu. This proves the lower scale N^(−1/(2p)+o(1)). For p≤1 use the label lower bound. In particular a selectable triple restores the aligned exponent but cannot beat it. This resolves the finite-menu part of the preceding next dependency.
