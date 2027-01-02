# A packet constraint changes the sharp exterior loss constant
## Record check
[Screen](bibliography/). Resume [2757-7](../phase-2757-energy-wall/LAW.md) with the finite real-linear constraints of [2755D–E](../phase-2755-exterior-strength/LAW.md). All priority statuses remain open.

## DN2758A · CONDITIONAL · Family
Keep the fixed smooth exterior first test of ES2755D and its electron and sea modes. Fix the detector plane. For the second real unit test require the global electron and sea orthogonalities in ES2755E and its restriction orthogonalities including the two incident profiles. Use the same linear dispersion and half occupation. Define R_D(B)=sup 2β² over those tests with dimensionless second-pair energy E≤B, as in EW2757. Natural logarithms throughout. The first test does not vary with B.

## DN2758B · NUMERICAL · Nonzero moment
Under the interior unitary transform of EW2757B the first restricted profile becomes w(x)=√(dt/dx) b₁(t) in physical normalization. Its integral is a nonzero constant times the arcsine probability average on y∈(−1,1) of

    ∫_{−1}¹ cos(πq/2) exp(−iπy(q+21/20)) dq.

Indeed y=tanh(x/2), and the square root Jacobian times dx is proportional to dy/√(1−y²). The imaginary part vanishes by symmetry. [Rational control](checks/control.py) uses cosine Taylor degrees 30 and 46 with arcsine moments binom(2j,j)/4^j by integration of even powers of cosine. Replacing π by the checked decimal costs at most 2(.5+2.05) times 10⁻¹⁵ by Lipschitz continuity. Taylor errors are bounded by 2(2³²/32!+2·7⁴⁸/48!) since the first polynomial has modulus below two. [Output](experiments/control.txt) places the average between −.069789097255 and −.069789097254. Also w decays as O(exp(−|x|/2)) by boundedness of the packet.

## DN2758C · PROVED · Smoothing the concentration variable
Let ψ be the convolution in EW2757B applied to the signed exterior profile φ. The interior restricted electron equals ψ up to constant phase and normalization in these coordinates. Hence 〈w,ψ〉=0. With loss D=1−||ψ||² the Fourier multipliers give

    ||φ−ψ||² ≤ D,     π²||ψ'||² ≤ D.

The first uses (1−sech)²≤1−sech² and the second uses sinh²(πk)≥π²k². Thus the dark constraint holds on an H¹ function even if no derivative of φ is controlled in the log coordinate.

## DN2758D · PROVED · Forced zero
Take B→∞ along any sequence with L²D bounded, L=log B. Put v(s)=√L ψ(Ls). Its norm tends to one, and ||v'||²≤L²D/π². Outside |s|>1+ε its mass vanishes by C and the EW2757B moment bound on φ, which gives a tail at most π²B/(cosh((1+ε)L)−1) before smoothing. Pass to a weak H¹ subsequence and a locally uniform limit using the uniform half-Hölder estimate from Cauchy–Schwarz and local norm bounds. The tail bound gives a norm-one limit supported on [−1,1], with zero endpoint traces. Moreover

    |v(0) ∫ conjugate(w)| ≤ ||v'|| L^(−1/2) ∫ √|x| |w(x)| dx

by the dark constraint. B forces the limit to vanish also at zero. The Dirichlet inequality on each unit half interval (sine expansion) gives derivative norm squared at least π². Weak lower semicontinuity gives liminf L²D≥π⁴. Sequences with infinite lower limit require no argument. The same lower bound holds for the infimum by choosing errors o(L⁻²).

## DN2758E · PROVED · Satisfying every constraint
Use the real unit sine arch on [√L,L−√L] in the exterior log coordinate, zero elsewhere. By EW2757E its loss is ≤π⁴/(L−2√L)² and energy O(exp(L−√L)). Its physical support lies within distance O(T exp(−√L)) of one edge. Every constraint is an inner product of the real test with a fixed function bounded near that edge or growing at most logarithmically in inverse distance. Indeed global constraints use the band packets and projections of the fixed smooth first test, bounded by Fourier integrability. Interior restrictions pull back by P₊J. The aperture functions are bounded by the [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex) resolvent expansion labeled wind, band limitation, or smooth first-test projection. The exterior Cauchy integral of a bounded aperture function is O(log(1+T/d)) at distance d.

Thus each residual is O((1+√L)exp(−√L/2)) by Cauchy–Schwarz on the strip. The finite real constraint map on smooth compact exterior tests has the full attainable image by density in exterior L² and finite dimensionality. Subtract fixed smooth preimages of an image basis with coefficients of this residual order and renormalize. This costs o(L⁻²) in loss by contraction and preserves E≤B for large B by the triangle inequality for √E. If smoothness of the initial arch is desired, first approximate in H¹ on its open support to error exp(−L) before correcting. This is possible by zero endpoint traces. The corrected restrictions are nonzero for large B by their concentration.

## DN2758F · PROVED · Sharp comparison
Combining D–E gives

    lim (1−R_D(B)) log² B = π⁴.

The relaxed value is π⁴/4 by EW2757E. Thus the leading loss at equal energy is four times larger. Equivalently, for target loss ε tending to zero, the log of the infimum dimensionless budget is asymptotic to π²/√ε, by sandwiching between the two budgets exp((1±δ)π²/√ε) at fixed 0<δ<1. The relaxed exponent coefficient is half as large. This is not a fourfold energy ratio or a fourfold change of the success probability. Adding the fixed finite first-pair energy does not affect the limit.

## DN2758G · OPEN · Finite budget
The limiting theorem gives no finite threshold without remainder estimates. Determine a finite-cost constrained bound for the actual receiver by incorporating the profile functional directly into the resolvent comparison. General paired sources and paid hardware performance remain open.
