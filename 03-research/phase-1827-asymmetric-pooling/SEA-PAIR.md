# Accessible entanglement and the price of extracting it

## Record check

[Design](DESIGN.md), routes 247–248, [undrained causal model](CAUSAL-DRAIN.md), [interval transform, Appendix A](../../04-papers/02-optimal-capture-modes/main.tex), [screen](bibliography/). Test a proposed proof of the short-period converse by separability of field memory. The visibility cutoff and fractional exponent were selected after analysis. Priority OPEN. No novelty claim for vacuum entanglement or the general density mechanism.

## AP1827IN · NO-GO · Universal classical shared randomness

Use two distinct unit windows of the same two independent sharp chiral lines, with the same local source action on each line. Allow arbitrary collection rows as in the independent comparison, local even measurements and mandatory η=.8 vacuum transmission. The following preassigned test uses two rows per window and no quantum storage between windows.

In the source unitary of 258 write the outgoing field as f times the initial dot plus H times the incident field. If w is the incoming row to the terminal dot, then H*H=I−ww* and f*H is proportional to w*. For every unit u perpendicular to w, collecting Hu thus gives exactly the incident mode u before collection loss and no logical signal. These rows are local in time. Use the same row on each of two rails at a site. They can be taken from one four-rail source.

Let P be the negative-frequency projector. The projected window functions P L²(I) are dense in the negative-frequency space. Indeed an orthogonal negative-frequency function would vanish on I. Its half-plane Hardy extension is the Cauchy integral of its boundary values (by Fourier transformation of the Cauchy kernel, first for smooth frequency data and then by L² convergence). The integral restricted to the complement of I continues analytically through every interior subinterval by Cauchy-Schwarz, and its boundary there is zero almost everywhere, so the identity theorem forces zero. Removing one input direction therefore leaves a closed image span of codimension at most one. The two closed spans for the two windows intersect in an infinite-dimensional space. Approximate one common unit vector by images from each constrained window and then normalize the input rows separately. The normalized projected overlap tends to one. This argument does not bound the input norm before normalization.

Denote the resulting rows by u,v and set p=η||Pu||², q=η||Pv||², c=η〈Pu,Pv〉, z=|c|². On one rail the double probability is d=pq−z, empty probability e=1−p−q+d and single probabilities p−d,q−d, with coherence c up to convention. On two independent rails condition on one local particle at each window. In the local rail qubits the unnormalized density is

    de I₄ + 2z |singlet><singlet|.

Indeed equal rail labels have weight de, opposite labels have weight (p−d)(q−d)=de+z, and exchange gives −z by fermionic reordering. Acceptance is W=4de+2z and visibility t=z/(2de+z). As z/(pq) tends to one, t tends to one with W positive for sufficiently close approximants. The partial transpose has smallest normalized eigenvalue (1−3t)/4. Rail Pauli measurements are local even observables, with the usual orthogonal axes and their ±45 degree combinations giving CHSH magnitude 2√2 t on the accepted state. The occupation projection is setting independent and commutes with each local rail rotation. This excludes a separable state model of all such local tests. It is not a spacelike Bell experiment or a lower risk construction. The rows discard the signal.

## AP1827IO · PROVED · Fractional interval bound and rare acceptance

For any two unit rows in unit windows at center distance L≥12, let A be the local compression of P and B its cross block. For 0<α<1, θ=πα, with L>1/sin θ, one has the bounded extension

    ||A^(−α/2) B A^(−α/2)||₂ ≤ K=(1+θ/sin θ)/(2π(L−1/sin θ)),

where the norm is Hilbert-Schmidt and window spaces are identified by translation. In the cited unitary log coordinates write x(a)=tanh(a/2)/2 and j(a)=sech(a/2)/2. The cross kernel is up to sign i j(a)j(b)/[2π(L+x(b)−x(a))]. The two Fourier variables have opposite transform signs. The local multiplier λ(s)=(1+exp(−2πs))⁻¹ gives λ(s)^(−α)≤1+exp(−2θs). Expanding both weights in the squared norm thus asks for four Plancherel integrals with each coordinate either real or shifted by imaginary height θ in the corresponding direction. Indeed shifting a to a+iθ multiplies its negative-sign transform by exp(−θs), with the reverse shift for b. The shifts are legitimate since throughout the rectangles |Re x|≤1/(2 sin θ) (maximize |sinh a|/[2(cosh a+cos y)] for |y|≤θ), and the j factors decay exponentially. The shifted squared j integral equals

    ∫ da/[2(cosh a+cos θ)] = θ/sin θ

by substituting tanh(a/2), with value one at zero. Bounding the denominator and summing proves the claim. Initially use compact spectral cutoffs on the unbounded inverse powers, then pass by the finite weighted integral. The same estimate holds for the complementary projector by reversing shifts.

By spectral Jensen, ||A^(α/2)u||²≤〈u,Au〉^α. Hence z≤η^(2−2α)K²(pq)^α. For α=.9 the [check](checks/sea_pair.py) gives K<.201. Since vacuum attenuation alone gives e≥(1−η)², t≥.99 forces de≤z/198 and pq≤(1+25/198)z. Combining,

    W ≤ 4pq ≤ 4[(1+25/198)K²]^10 < 2·10^(−13).

[Receipt](experiments/sea_pair.txt). Even 50000 preassigned tests with that visibility have expected successes below 10⁻⁸ by linearity, with no independence assumption. This does not bound conditioning on previous outcomes, lower visibilities, collective encodings or the total value of sea memory. The fractional bound is independent of the two-rail test. OPEN. Use it to control how much joint phase information arbitrary adaptive five-row receivers can extract, without assuming a separable vacuum.
