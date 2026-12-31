# CLOSED · A continuous correlation invisible to every one-body density

## Record check

[Design](DESIGN.md), [sources](bibliography/), [Majorana conventions](../phase-079-paired-stability/FINAL-MEMO.md). The comparison uses identical fixed-charge inputs and two simultaneous output occupations per shot. The paired arm additionally needs phase-coherent particle-hole conversion. No claim of cost equivalence or novelty.

## FR1 · PROVED · A one-parameter experiment with a global sufficient record

Use four orthogonal positive-frequency orbitals above the sharp negative-frequency sea of a free chiral channel. In the code use c_j=a_j+a_j* and H=c_1 c_2 c_3 c_4. The four anticommuting reflections give H*=H and H²=1. H complements each occupation word up to sign and preserves the two-particle sector E of dimension six. In E it has three disjoint complementary pairs, so the two eigenspaces each have dimension three. Write H_E for this restriction. For -1<=t<=1 prepare

    rho_t = (I_E + t H_E)/6

and the common sea on the orthogonal complement. The sector embeds isometrically by creating two positive-frequency electrons above the sea. The support has exactly two added charges, and the density is positive and normalized. The complete one-body density on the rails is I/2 because no one-body monomial connects complementary two-particle words. All anomalous means vanish. The entire one-body field kernel, hence both marginal densities, is independent of t. A sharp fixed total number and half occupation show Wick fails, since a gauge-invariant Gaussian with this kernel has independent Bernoulli rail occupations and nonzero number variance.

The two commuting bilinears i c_1 c_2 and i c_3 c_4 have negative product H. Their record gives a sign Y with mean t. Every measurement on the full state is a stochastic postprocessing of Y, since conditional on H=±1 the state is the corresponding normalized eigenspace projector with the common sea, independent of t. Thus the full Fisher information per shot is 1/(1-t²) on the open interval. This is inference of a continuous mixture parameter from repeated shots, not determination of t from one sign.

## FR2 · PROVED · Optimal passive Fisher information

Let any two orthogonal complex output modes be fixed before the shot, with arbitrary passive linear processing, independent vacuum ports and access to the sea. Project their wave functions to the four rails. The projections lie in a complex subspace S of dimension at most two. Complete to two dimensions if necessary. The record is a channel on the reduced state on S, because the other contributions to the two fields are in the common independent exterior. The even product state makes this true also with occupied exterior modes. Measuring two occupations in an arbitrary such S therefore upper bounds every passive setting if the reduced states are diagonal there.

For orthonormal x,y spanning S put z=x wedge y and h=<z,H_E z>. The probability of joint occupation is (1+t h)/6 by the fixed total charge. Each marginal is 1/2. Charge symmetry and vanishing one-body off-diagonal entry force the reduced density to be diagonal in this occupation basis. In order 00,01,10,11 its probabilities are

    (1+t h, 2-t h, 2-t h, 1+t h)/6.

Thus Fisher information is h²/[(1+t h)(2-t h)]. It cannot increase by a fixed stochastic channel because the output score is the conditional expectation of the input score. For fixed absolute h choose t h nonpositive, then the numerator grows and the positive denominator decreases with |h|. Both h=±1 occur. Indeed H anticommutes with each c_j and commutes with each complementary Majorana i(a_j*−a_j), hence H a_j* H = -a_j. Take x=(e_1+i e_2)/sqrt(2), y=(e_3±i e_4)/sqrt(2). H sends the occupied plane to the orthogonal complement of its conjugate, the same plane. Flipping the sign in y reverses the eigenvalue by reflection of rail four, which negates H. Thus the exact pointwise passive full-line ceiling is

    I_pass(t) = 1/[(1-|t|)(2+|t|)].

This even allows an oracle choice at each parameter for the pointwise bound. Recorded random settings obey it, and adaptation between independent shots adds at most N times this value by conditional zero-mean scores. The ratio of full to passive information is (2+|t|)/(1+|t|), exactly two at zero. The comparison excludes within-shot adaptive choice of the second mode, extra observed outputs, joint processing of different copies and nonlinear passive gates.

## FR3 · PROVED · Exact finite-aperture visibility

Choose four consecutive disjoint frequency intervals of width W Hz above a strictly positive lower edge b Hz. On each use the real normalized half sine sqrt(2/W) sin(pi (nu-left)/W) inside and zero outside. These functions have square-integrable weak derivative of norm pi/W, and total excitation energy at most 2 times Planck's constant times (b+4W). Denote the four-column time map by J, with Fourier frequency in cycles per second. Use the centred time gate Q on (-T/2,T/2). Let

    R=J* (1-Q) J,    G=Q J (1-R)^(-1/2),    K=J* G=sqrt(1-R).

The matrix R is real by symmetric time integration of signals with real spectra. The columns G also have real spectra. By Parseval and the second time moment, Tr R <= 4/(WT)². Assume WT>2. The gated columns are orthonormal and define four Majoranas c(G_j). Read the two paired bilinears as in FR1.

All second moments of distinct such Majoranas vanish. Indeed the normal covariance on the full line is real in frequency coordinates and the anomalous covariance is zero, so the imaginary part controlling the off-diagonal Majorana covariance vanishes. For the fourth moment use the alternating product (the signed average over permutations), equal to the ordinary product for orthogonal columns. Terms with any exterior fields vanish: odd exterior moments are zero, and the exterior sea is Gaussian with zero antisymmetric contraction on real spectra. This remains true when the exterior projected columns are not orthogonal because antisymmetrization cancels the symmetric contraction. The pure signal term is det K times H since K is real. Consequently the negative product Y of the two recorded signs has

    E_t Y = V t,    V = sqrt(det(1-R)) >= sqrt(1-4/(WT)²).

The two marginal signs are fair, so Y is sufficient for this setting and its Fisher information is V²/(1-V² t²). In particular WT>=20 gives at least 0.99 at zero against the passive upper bound 1/2. The passive comparator even has full temporal access. This computation includes the sharp sea, without dropping the anticommutator of cut modes. A symmetric rectangular gate and ideal paired readout do not price physical switching.

## FR4 · PROVED · A calibrated finite-sample comparison under an explicit visibility promise

Post-design stress test. Suppose the actual sign mean is a+v t, with the same stationary channel and preparations on every independent shot and v>=99/100. This affine form follows from a fixed measurement on the specified affine state family. The slope promise is additional and implies |a|<=1-v by the endpoint probabilities. The ideal FR3 setting at WT>=20 meets it. No real detector is certified to do so.

Use N=100000 shots including 10000 at each independently supplied known endpoint and 80000 on the unknown t in [-1/8,1/8]. Let M be the unknown sample mean. Project the two empirical endpoint means in Euclidean distance onto the closed convex subset of [-1,1]² where the upper minus lower endpoint is at least 1.98. Interpolate these fitted values by the affine function L. Invert L at M and clip to the parameter interval. The true endpoint pair belongs to this set. Orthogonal projection cannot increase distance to that pair, by the projection variational inequality. The sum of the two endpoint variances per sign is 2(1-a²-v²)<=2(1-0.99²). The interpolation weight vector has squared norm (1+t²)/2. By independence and the zero mean of M minus its expectation,

    E[(M-L(t))²] <= 1/80000 + (1+1/64)(1-0.99²)/10000.

The slope of L is at least 0.99. Clipping cannot increase error, so the uniform mean squared error is at most the displayed bound divided by 0.99², strictly below 15/1000000 by rational arithmetic.

For any passive estimator allow all 100000 shots on the unknown with no calibration cost. Take prior density 8 cos²(4 pi t) on the interval. It vanishes at the endpoints and its squared log derivative integrates against the prior to 64 pi². Integration by parts in t gives expected product of the estimation error and the joint prior-data score equal to one. Indeed differentiate the joint density, move the derivative onto the error, and use zero boundary values. One can clip estimates first. Differentiation under recorded random settings is justified by the uniformly bounded individual scores on this interval from FR2 and conditional expectation. The data score has conditional mean zero and second moment at most 100000 times 64/119 by FR2. Cauchy–Schwarz therefore bounds worst-case mean squared error below by

    1/(100000 times 64/119 + 64 pi²) > 18/1000000

using pi²<10. This comparison includes biased estimators and adaptation across shots. The gap is conditional on the exact preparation, independent endpoint standards, and stable high visibility. It counts shots, not the cost of the superconducting phase reference or of producing the standards.

## FR5 · NO-GO · This is not a convex non-Gaussian witness

Within each real three-dimensional sign eigenspace of H_E choose an orthonormal real basis b_1,b_2,b_3. The complementary-pair signs of H_E agree up to a global sign with the oriented Hodge star, since H maps the vacuum to the filled word and replaces the two creators by annihilators. Hence the complex bilinear wedge square of a vector in a sign space is a fixed signed volume form times its bilinear squared length. Each (b_j ± i b_k)/sqrt(2), j<k, has wedge square zero and is a Slater vector. Indeed the skew coefficient matrix in four dimensions has zero Pfaffian and therefore rank two for a nonzero vector, which is equivalent to decomposability by skew elimination. Averaging the six projectors gives the normalized eigenspace projector by cancellation of cross terms. Thus every rho_t is a mixture of Slaters even though its Wick rule fails. The observed sign correlations cannot certify departure from the convex Gaussian hull or contextuality. They also admit classical sampling at one setting.

## Limits and next test

The uniform-angle source of 075 is not used. This family carries one continuous two-body coordinate, not a general wave-packet reconstruction. The passive upper bound applies to two simultaneous fixed occupation outputs, not all signal-subspace measurements. The paired readout is defined algebraically. It is essential to budget the particle-hole rotation, gate smoothness, thermal changes, loss, phase drift and preparation uncertainty before a hardware verdict. Next test adaptive within-shot controls and identify a globally sufficient statistic for a genuinely multiparameter family.
