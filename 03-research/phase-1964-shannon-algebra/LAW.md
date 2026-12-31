# Exact retention at nonzero amplitude
## Record check
[Design](DESIGN.md), [sources](bibliography/), [1831](../phase-1831-hybrid-saturation/SATURATION.md), [1957](../phase-1957-normal-amplitude/LAW.md), [1963](../phase-1963-two-thermal-scores/LAW.md). No identification of the finite-amplitude observable with the symmetric score is assumed.

## SA1964A · PROVED · Unique posterior observable
On the accessible von Neumann algebra N with faithful normal s, let the sign states be s±u h, with centered normal Hermitian h between ±αs and 0<uα<1. Write a=uα. In nats the accessible information for equal signs is the maximum over self-adjoint T with norm at most a of

    L(T) = [(s+u h) log(I+T) + (s−u h) log(I−T)]/2.

Indeed use the posterior mean of the sign as classical report in [−a,a]. The expected logarithmic reward log(1±report) equals mutual information, and any other report gives at most that information by binary relative entropy. For a reporting POVM, compress multiplication by the report from a spectral dilation. Operator concavity of log bounds the reward by L of its first moment. Conversely spectral measurement of T with eigenvalue reports gives L(T). A maximizer exists by [1957 B](../phase-1957-normal-amplitude/LAW.md) for a single question with d=1 (all classical POVMs are allowed before a single known question).

For clarity, the compression inequality follows by integrating the inverse compression inequality for I±T+tI over t≥0 in the logarithm formula. For a positive invertible block operator the compressed inverse exceeds or equals the inverse of its compression by the Schur complement, with equality precisely if the off-diagonal block vanishes. Equality of rewards forces equality throughout by faithfulness, positivity and norm continuity in t. Thus the report dilation reduces the embedded subspace, so the report second moment equals the square of the first. Applying the same test to the equal mixture of spectral reports of two maximizers forces their equality since the noise is one quarter of their squared difference. Denote the unique optimizer by T(u). Any stationary point in the open norm unit ball is optimal by concavity, even if sought on the larger ball: spectral reports still cannot exceed accessible information and strictness holds there.

## SA1964B · PROVED · Necessary and sufficient dimension at fixed amplitude
Give each of finitely many questions positive weight and compare with separate optimal readout after disclosure. Under 1957's free standard Borel labels and d coherent levels, the optimal average equals the full accessible average iff

    W*(T_i(u) for all i) is d-subhomogeneous,

meaning its type I matrix fibers have sizes at most d. Otherwise the deficit is strictly positive, since a maximizing strategy exists by 1957B at fixed amplitude.

Indeed equality forces equality separately. Let L₀ be the normal unital CP storage adjoint on the matrix field and B_i the decoder posterior first moment there. The decoder second moment dominates B_i². After L₀ it equals T_i² by A, while Schwarz gives L₀(B_i²)≥T_i². Thus each B_i is in the multiplicative domain. In a normal Stinespring dilation this domain consists of elements whose represented operators commute with the range projection, hence is ultraweakly closed. Its image is a normal homomorphic image and contains the generated algebra. Subalgebras and normal quotients of the d-level field cannot have a nonzero (d+1)-matrix system: for subalgebras evaluate finitely many matrix units fiberwise off a common null set, and normal quotients are central summands. This proves necessity by the standard finite type I decomposition as in 1831.

Conversely the generated algebra has separable predual since finitely many generators acting on the cyclic space of the restricted faithful state have a countable dense polynomial orbit. Its bounded-size type I decomposition therefore uses standard Borel labels with a probability measure from s. Compress each d-square field to its leading fiber corner of the required size and include the result in N. This normal unital CP map is an allowed storage adjoint. Lift spectral decoders by filling unused levels with the zero report. They realize every optimum. No state-preserving conditional expectation onto the generated algebra is required.

## SA1964C · PROVED · An analytic interval independent of d
Specialize to [1963 A](../phase-1963-two-thermal-scores/LAW.md) with P=X,Y. Set R=(1+b)/(1−b), H=2c√R. Then T_P(u)/u extends analytically in operator norm to |u|H<1/8 with value c S_P at zero. The analytic continuation need not represent a measurement for complex u.

Here are details controlling the unbounded modular grades. Use the free unital word algebra on the two off-diagonal matrix units at each site. A word A has ratio r_A given by multiplying its letters' ratios R or 1/R under conjugation by the finite product density. Give it weight w_A=max(√r_A,1/√r_A). The weighted absolute coefficient sum defines a Banach algebra after completion, since weights are submultiplicative. Reversing and adjoining letters preserves weights. Evaluation in N is contractive. The formal Hermitian series C=c S_P has norm H. Define J_D(F)=s(DF+FD)/2. A differentiated word with variation F between words A,B satisfies

    s(A F B)= J_{BA}(F) · 2r_A/(1+r_A r_B).

This follows by moving the prefix across its finite local density, extending from local F by normality. The norm cost of representing this term by a symmetric gradient is ≤2w_A w_B since w_{BA}≤(1+r_A r_B)/√(r_A r_B). This estimate uses the total grade, not a bound on the number of sites.

Expand L as minus the sum of s(T^k)/k for even k≥2 plus u times the sum of J_C(T^k)/k for odd k≥1. The derivative represented through J is −T+uC+N(T,u), keeping the leading terms exactly in the free algebra. For the rest use the displayed word rule on each insertion, averaging the two positions of C in J_C. The construction respects adjoints for real u by pairing reversed terms. With t=||T|| in the word norm and η=|u|H,

    ||N|| ≤ 2(t³+ηt²)/(1−t²).

Indeed the k insertion positions cancel the factor 1/k, leaving k−1 copies of T. The derivative of this scalar majorant in t also bounds the Lipschitz constant on each ball by telescoping. At t=1/4 and η=1/8, adding η to the bound gives less than 1/4 and the derivative is less than one. Iterating T↦uC+N from zero gives a uniformly convergent analytic fixed point on the stated disk, self-adjoint for real parameters. The expansion gives the derivative against every bounded self-adjoint variation F after evaluation by absolute convergence. Thus A identifies it with the optimizer for positive physical u. Differentiating at zero gives the claimed extension.

## SA1964D · PROVED · Generic simultaneous exclusion of all finite dimensions
For each d write n=d²+1. The alternating polynomial

    Σ_{σ} sign(σ) X_{σ(1)} Y₁ X_{σ(2)} … Y_{n−1} X_{σ(n)}

vanishes on d-square matrix fields by alternating multilinearity in n matrix variables. It does not vanish identically on the factor in 1963: in a local matrix block of size at least n take X_i=e_ii and Y_j=e_{j,j+1}. Only the identity term survives. Since c S_X,c S_Y generate the full factor, the variables can be replaced by noncommutative polynomials in those two self-adjoint operators with nonzero evaluation. Indeed by ultraweak density and separate normality of multiplication one can approximate one variable at a time, preserving a nonzero value under a fixed normal functional.

Fix these substitutions and that functional for each d. On replacing the generators by T_X(u)/u,T_Y(u)/u, C yields a scalar analytic witness nonzero at zero. Thus equality in B is possible only at isolated zeros for this d within the disk. Taking the countable union over d gives:

* For every physical amplitude 0<u≤1 satisfying uH<1/8 outside an at most countable exceptional set, **every** finite d has a strictly positive Shannon deficit even with unrestricted classical labels.
* If 16c√R<1 the interval covers every physical amplitude, still subject to that possible countable set. For example b=3/5,c=1/64 gives R=4 and 16c√R=1/2.
* The union need not be discrete by this argument. No exceptional point has been shown to allow equality. The deficit need not be uniform in d and indeed tends to zero by 1963D.

This improves the quantifier order of the 1963 lower bound. Exclusion of every exceptional point and control outside the analytic disk remain OPEN.

## SA1964E · NUMERICAL · Checks
[Checks](checks/control.py) certify the contraction margins, example and low-order alternating substitutions. Finite substitutions do not prove the general result.
