# CLOSED · Joint span and sample law for affine resets
## Record check
[Screen](bibliography/). Reopen [1614 D](../phase-1614-drift-relations/FINAL-MEMO.md). [414](../phase-414-growing-phase-blocks/FINAL-MEMO.md) handles one common phase with repeated factors. Here equal time sums matter and repeated indices are forbidden. Regularization and reported spans selected after bounding. Priority OPEN.

## AS1615A · PROVED · Two-parameter law
Let N=nb, b≥4. Assume n known disjoint blocks of b fresh signal copies. In block coordinates j=0,…,b−1 the common disk rotation is α+jβ, with arbitrary exogenous offsets and slopes per block. No reference. For drift acting on the incident source, the minimax expected squared Frobenius error for X=zz* is

    Θ(1/N + 1/(b√N)).

Constants depend on the fixed calibrated detector, not on b,n. The lower bound allows collective measurement of the rotated inputs. For the upper bound it suffices to have independent bounded unbiased estimates of the rotated vector per slot conditional on the phase path. This holds for the calibrated vacuum Bell rows of 1613. Section B also gives a separate moment implementation for correlated lines. The finite results below use the thermal comparison for the actual Bell design. No universal lower bound is asserted when the drifting environment itself supplies an extra phase standard.

For the first term restrict z to (u,0) with u=1/2 or 1/2+δ/√N at zero drift. The single-source eigenbasis is fixed and the two varying eigenvalues are (1±u)/4. The one-shot chi-square relative to u=1/2 is ≤δ²/N by direct summation. Thus product variation is ≤√(exp(δ²)−1)/2; choose δ=1/4. Squared target separation is at least δ²/N. Nearest-target testing gives the required lower order.

For the second term only n≥b needs proof. Average the two phases independently and uniformly per block. Compare u=0 against u²=c/(n b³)^(1/4), c a small positive constant. At the null the state is uniform on dimension 4^b. In the product expansion the normalized single-slot perturbations are u times opposite matrix units with phase factors. The identity and both matrix units are mutually orthogonal for normalized trace, each of norm at most one. Thus only equal signed patterns contribute to chi-square. Each surviving pattern uses k positive and k negative slots of equal time sum, k≥2. There are at most b^(2k−1)/(k!)² since all but the last ordered slot determine it. The block divergence is at most

    b^−1 Σ_{k≥2} (bu²)^(2k)/(k!)² ≤ C b³ u⁸,

as bu²≤c. Multiplying one plus the divergence over n blocks bounds total variation away from one for small c. The two states commute with the null; postprocessing their eigenlabels covers all measurements. Squared target separation u⁴=c²/(b√N) proves the lower order.

## AS1615B · PROVED · Pooling all distinct quartets
Write s=||X||_F=||z||²≤2. Within each block average

    W_i W_j* (W_l* W_k),     i+k=j+l,

over all M ordered distinct quartets. W denotes the per-copy estimate as a complex column. Each mean is Y=sX. Average over blocks. For a sum with h ordered pairs including diagonals there are e=2 floor(h/2) nondiagonal pairs and e(e−2) permissible quartets: after choosing one pair, exclude both its orders. The multiplicities h ascend from 1 to b and descend to 1. Hence M is of order b³ by summing (for b≥8 a fixed fraction of sums have h≥b/2+1; the remaining b are finite).

Expand each product in centered errors. Different nonempty error supports are orthogonal by independence. For r=1,2,3 fixed errors there are O(b^(3−r)) completions, and for four at most eight since only the extreme pair balances the middle pair. There are binom(4,r) M occurrences of that size, each squared norm in expectation at most a constant times s^(4−r). By Cauchy–Schwarz within each support, the squared error for Y is at most

    C/n [s³/b + s²/b² + s/b³ + 1/b³] ≤ C' [s³/N + 1/(nb³)].

For the last step split at s=1/b. Alternatively on correlated lines use the private source tags and complementary matrix-unit measurements of 1614 B. Integration over a slot tag and its local input trace replaces the estimator by its deterministic mean times the identity on all bath factors. This still holds inside products with other slots because the retained CAR rows are orthogonal and the readouts are even. Hence any singleton centered factor vanishes even in a second moment, and boundedness handles repeated factors. This gives the same order with different constants, without assuming independent baths.

Project the Hermitian average to the positive cone, obtaining H. For any matrix error D=||H−Y||_F, the radial inverse H/√||H|| (zero at zero) has squared error at most both 2D and 5D²/(4s²) for s>0. Indeed write v=√||H||/s and h the normalized inner product in [0,1]. The normalized squared error is 1+v²−2vh, and D²/s⁴=1+v⁴−2v²h. At h=0 the first quantity is ≤√2 times the square root of the second and ≤5/4 times the second by the quadratic inequality 5v⁴−4v²+1≥0. At h=1 use (1−v)²≤|1−v²| and (1−v)²≤(1−v²)². Interpolate by concavity or linearity. The first bound extends to s=0. Split at s=(nb³)^−1/4. Above it use the second bound, below use the first and Jensen (s³/N≤s⁴ at the split since N≥(nb³)^1/4). This proves A.

## AS1615C · PROVED · Finite constants for the Bell record
Use the stationary calibrated randomized Bell design of 1613 with single-copy central score u, W=4u/G and V=16/G. Work first in the vacuum replacement. In real coordinates E WWᵀ=(V/4)I because the central distribution is sign symmetric and the likelihood perturbation is odd. Conditional centered covariance is bounded by this matrix. For the mean square of the centered expansion we may replace errors by independent centered circular Gaussian vectors of real covariance (V/4)I as an upper bound: holding others fixed, the matrix polynomial is real affine in each error and its expected squared norm increases with covariance. Undo the known phases for this calculation only, using quartet balance.

An explicit bound is

    B(s)=[5 floor((3b²+1)/4) V s³ + 24b V² s² + 16 V³ s + 2 V⁴]/(n M).

For one error at a fixed index let m_i count its appearances in the first role, equal by symmetry to its count in each role. The derivative summed over roles is m_i times
    s(e z*+z e*) + 2 Re(z*e) X.
In coordinates z=(√s,0) its squared norm expectation without m_i is 5V s³ from 16 Var(Re e₁)+2 E|e₂|². Also Σ m_i=M and m_i≤floor((3b²+1)/4) by summing b consecutive entries of the triangular pair multiplicities, maximized at the center.

For the other terms Gaussian circular symmetry forces matching error indices with matching signs (conjugated or not) in the Frobenius second moment. Two fixed signed errors have at most 4b completions assigning their positions and one free index; three have at most four; four at most four. Multiply by the occurrence counts 6M,4M,M. For four errors the single term second moment is V⁴/2 since the scalar inner product of independent two-component isotropic errors has second moment V²/2. Cauchy–Schwarz gives the displayed bound.

For the finite calculation use H/max(τ,√||H||), τ=1.4. This map is 1/τ Lipschitz by its radial and tangential derivatives, continuous at the transition. At s≤τ the root mean square error is at most √B(s)/τ+s−s²/τ. At s≥τ the second inverse bound in B still holds: if v<τ/s the new normalized radius is between v² and v, and the squared error is convex in that radius. At radius v² the normalized error equals D²/s⁴. Thus use 5B(s)/(4s²), maximized at an endpoint by convexity. The [script](checks/local.py) partitions [0,τ] into 100 equal intervals, uses monotonicity of B and the exact bias maximum (the midpoint is a partition boundary). Finally project eigenvalues onto [0,2]. This cannot increase error and caps squared loss at eight, so [1612 C](../phase-1612-causal-standard/FINAL-MEMO.md) adds at most 16·10^−9 on the continuous stream.

## AS1615D · PROVED · Short-span obstruction for this design
For the two extreme targets of 1614 D, average over independent intercept and slope. With fixed independent Bell settings the central complex score has zero pseudocovariance and E|u*z|²=G for either target. Hence signed supports are orthogonal under the null as in A. The factors 1/2 in the real likelihood give a block chi-square upper bound

    b^−1 Σ_{k≥2} (bG/4)^(2k)/(k!)².

With y=bG/4<3 bound the series by y⁴/[4(1−y²/9)]. Call n times this block bound w. When w<1, the product and triangle arguments of 1614 D give variation between the extreme laws at most √(w/(1−w))+4·10^−9 and squared risk at least twice one minus that variation, i.e. 2(1−TV). This finite converse is for the specified randomized readout, not the collective input lower bound of A.

## AS1615E · NUMERICAL · What the span buys
[Outward estimates](experiments/local.txt) for N=100000 with the 1611 faults, known response coefficients and fixed known block boundaries follow. Lower and upper columns refer to different spans and the same Bell measurement family. The no-data minimax risk is two.

| Nominal t | Lower at b=100 | Upper at b=10000 | Upper at b=20000 | Upper at b=50000 | Upper at b=100000 |
|---|---:|---:|---:|---:|---:|
| .080 | 1.8266 | 2 (fallback) | 1.3404 | .5112 | .3525 |
| .110 | 1.3752 | .5773 | .3401 | .2476 | .2296 |

These are sufficient spans rather than exact transition points. At .110 and a 4T schedule per 1612 D, maintaining a single affine law for 10000 slots means 40000T; a 400 ps illustrative T gives 16 microseconds. This is phase trajectory stability, not storage of a single quantum state. The moment statistic can be streamed by accumulating vector pair sums by total index and subtracting equal unordered pairs before contraction, avoiding explicit quartet storage. No independent hardware validation. Next test the price of unknown block boundaries or bounded curvature. All gates OPEN.
