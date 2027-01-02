# No intermediate alignment regime for a fixed five-character law
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [PC2435B–D](../phase-2435-phase-criterion/LAW.md). Keep exactly that fixed-law model. The proof uses the special five occupation types, including the absence of a CC pair. No generalization to arbitrary phase alphabets is presumed.

## PD2436A · PROVED · Statement and notation
Let V be the complex span of x²,xy,y²,xt,yt, in that order. The random linear functional Z on V has values given by PC2435B's phase vector. Put N={f: Z(f)=0 almost surely}. Equip V/N with the inner product E[conj(Z(f)) Z(g)]. Write G for the phase second moment in PC2435B. Its range W is the ordinary linear annihilator of N in the dual, of dimension 5−dim N, since a vector of coefficients f is null exactly when its conjugate is in ker G.

Then exactly one of the following holds:
* The ratio S is finite.
* A single frame and determinant have L=0 and K≠0.

The proof below is constructive up to polynomial roots and finite-dimensional linear algebra. The second case implies S infinite immediately. In the first case no sequence can give unbounded ratio. The task is to prove exhaustiveness.

## PD2436B · PROVED · Passive parametrization certificate
Write e(x,y,t)=(x²,xy,y²,xt,yt) for a point evaluation vector. Suppose G is a finite sum of positive semidefinite matrices G_i, each with range W_i spanned by one polynomially parametrized family of evaluations (the parameter can be multidimensional). Then S is finite.

Indeed for any output determinant w with five components w_l, the map T_w z=Σ z_l w_l sends each evaluation to a decomposable bivector or zero: scale the one-body orbitals by x,y,t on L,R,C. For each family integrate over a fixed compact parameter ball with interior and uniform measure. Its second moment has range W_i because a polynomial zero there vanishes identically. On that range this moment and G_i are bounded above and below by positive multiples of one another, uniformly in w and the frame. The norms of the scaled bivectors are uniformly bounded on the ball. For each evaluation, Plücker's four-index identity bounds the product of squared hp and jr amplitudes by a constant times the summed hj and hr mass, as in AP2423B. The integral of that product dominates a positive constant times the product of integrals: normalize the two squared amplitudes to integral one, ignoring zero cases. Nonnegative real polynomials of bounded degree on the ball with integral one form a compact set by equivalence of finite-dimensional norms using the integral of the absolute value. Two such polynomials cannot have identically zero product. This yields a strictly positive minimum. Positive Cauchy now gives |K_i|²≤C_i L_i for the effect T_w G_i T_w*. Summing by Cauchy proves the assertion. In particular N=0 is settled by all evaluations.

## PD2436C · PROVED · A factor witness
Let g be a nonzero linear form in x,y and h a nonzero linear form in x,y,t with gh in N. Define subspaces of V/N
    A = span(xh,yh),     B = span(gx,gy,gt).
If A and B are not orthogonal, an exact frame exists. To see this split the five orbitals into two rows (L₁,R₁) and three columns (L₂,R₂,C). Use the determinant of the uniform unit row vector with the uniform unit column vector. Its random pulled-back row-column amplitude matrix is
    [[Z(x²),Z(xy),Z(xt)],[Z(xy),Z(y²),Z(yt)]] / √6.
Choose the distinguished orbital in the column space with conjugated coordinates proportional to the coefficients of h, and the first clique orbital in the row space similarly from g. Their wedge amplitude vanishes by gh. The other clique orbital is any column perpendicular to the distinguished one, so its wedge with the distinguished orbital vanishes identically. The partner is the remaining orthogonal row. The distinguished-partner amplitude spans A, because contraction with the first clique row is zero. The two possible orthogonal column directions paired with that clique row span B. Thus some second clique column has nonzero averaged cross entry, with irrelevant wedge orientation signs. This is a normalized four-frame of the allowed five orbitals.

If N contains a nonzero binary quadratic, then ξ has at most two values: multiply its relation by exp(iξ) to obtain a nonzero polynomial of degree at most two, and use the small interval. The empty-C design of SB2433E at those nodes gives L=0 and |K|>0.44 (add an arbitrary distinct allowed node for one atom). This handles all ranks below three. In what follows projection of N onto the xt,yt coefficients is injective, so dim N≤2.

## PD2436D · PROVED · One relation
Write N=span(gt−Q), g nonzero binary linear and Q binary quadratic. If g does not divide Q, the evaluations at
    (x,y,t)=(g(u,v)u, g(u,v)v, Q(u,v))
span W. Indeed a relation lt−R on these points gives lQ=gR by cancellation of g. Coprimality forces l proportional to g and R to Q with the same multiplier. Apply B.

Otherwise Q=g l with l binary linear. Set h=t−l. Apply C. If the witness fails, A⊥B in V/N. Here A has dimension one and B dimension two: in V their generating spaces have dimensions two and three and both contain the sole relation. The annihilator of A in W is spanned by evaluations on h=0 (dimension three since binary quadratics remain free). The annihilator of B in W is spanned by evaluations on g=0 (dimension two since the remaining binary coordinate squared and its product with t vary independently).

For precision, decompose V/N orthogonally into A,B and the residual line. Each orthonormal basis vector defines a dual functional by inner product in the second argument. The outer products of its evaluation-coordinate vectors sum to G by the inner product identity. Assign the A and residual vectors to one group and the B and residual vectors to another, splitting the residual outer product equally. The two resulting positive matrices have ranges exactly the annihilators of B and A respectively, by dimensions. Both admit the polynomial plane parametrizations just described. Apply B.

## PD2436E · PROVED · Two relations
Now N has basis xt−Q₁, yt−Q₂ with Q_i binary quadratics. Thus V/N is identified with binary quadratics. Define the homogeneous cubic
    P=x Q₂−y Q₁.
If P is identically zero, coprimality gives Q₁=x l and Q₂=y l for a common linear l. Evaluations on t=l span W and B applies.

Otherwise take any projective root, use invertible binary coordinates X,Y sending it to [1:0], and transform the two relations by the same linear change. Write them Xt−R₁, Yt−R₂. The transformed cubic is the old one times a nonzero determinant in the new coordinates, so multiplicity is preserved. Since R₂ vanishes at this point write R₂=Y l. Apply C with g=Y and h=t−l in the original variables. Modulo N, A is spanned by F=R₁−X l and B by XY,Y². F is nonzero since the transformed cubic is −Y F.

If C fails, F is orthogonal to every binary quadratic vanishing at this point. Hence F cannot itself vanish there, by positive definiteness. In particular that root is simple. Thus a repeated root gives an exact witness. If no root yields the witness, all three complex projective roots are distinct (factor the binary cubic over the complex numbers). The three resulting F polynomials vanish at the other two roots and are nonzero at their own. They form an orthogonal basis by the same vanishing-space argument. Each normalized basis vector induces a dual functional proportional to evaluation at its root, extended to t=l there: both functionals vanish on the same binary plane and the relations hold at that point. As in D the three rank-one outer products sum to G. Each range is spanned by a single evaluation, so B applies. This completes A.

## PD2436F · PROVED · Operational corollary
For fixed known noise in PC2435A, in the alignment-dominated regime U=o(V_passive), the optimized continuum risk has order either V_passive or U, with no intermediate order. Indeed PC2435C supplies the passive lower bound for finite S and PC2435D attains U from an exact witness. The unrestricted four-mode lower bound still applies. The result rules out a gain available only by approaching a singular setting in this model. The test needs the phase Gram matrix, not a sample-by-sample noise label. The constants in B need not be uniform along varying laws. No claim is made about uncalibrated drift, extra pulse stages, arbitrary auxiliary orbitals, or a universal uncertainty principle.

## PD2436G · NUMERICAL · Controls
[Checks](checks/control.py) test the cubic reduction and transformed roots on exact finite grids. They do not certify all phase laws or independent priority.
