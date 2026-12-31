# CLOSED · When restriction creates a simultaneous estimation penalty

## Record check

[070](../phase-070-compact-estimation/) supplies a general compact decision perspective. [823](../phase-823-shared-bath/) motivates distinguishing observed contrast from usable information. Here the variable is the algebra itself, with a fixed prior and all classical records allowed. [Search limitations](bibliography/). Priority open throughout.

## BRS1 · PROVED · Two separate costs

Let N inside M be unital von Neumann algebras. Take a Bochner integrable prior family of normal states with faithful mean w and finitely many real targets t_i in [-1,1]. Write b_i for the normal first moment functional obtained by weighting states by t_i. Use summed squared error with unrestricted real estimates (clip to the cube). For circular inference this estimates the mean vector in the disk, without requiring unit length.

In either algebra A define S_i(A) by

    Re w(S_i X) = b_i(X)   for every self-adjoint X in A.

Existence with self-adjoint norm at most one follows by minimizing w(X²)−2b_i(X) on the self-adjoint unit ball. It is weak-star compact and the quadratic is lower semicontinuous as the supremum over self-adjoint Y of 2 Re w(YX)−w(Y²), by completing the square. Spectral clipping of any bounded X decreases each state's squared loss by scalar functional calculus. Thus the minimum is global and arbitrary bounded directional derivatives give the equation. Faithfulness gives uniqueness by testing the difference against itself.

For a POVM on the cube write T for integration, X_i=T(x_i), D_i=T(x_i²)−X_i². These defects are positive by the compression of multiplication in a dilation (equivalently approximate by finite partitions with isometry columns given by square roots of effects). Expansion of the loss gives exactly

    R(T) − sum_i [E t_i² − w(S_i(M)²)]
      = sum_i w((S_i(M)−S_i(N))²)
        + sum_i [w((X_i−S_i(N))²) + w(D_i)]

for records in N. Indeed the score difference is real-orthogonal to N by subtraction. Each separate optimum is attained by the corresponding spectral measurement. The first sum is the restriction cost for separate optima. The infimum of the second is the shared-record penalty J(N). The identity applies also to the output of a fixed quantum memory by taking its induced experiment with faithful mean, but prices only a final common classical readout.

## BRS2 · PROVED · Exact zero criterion

J(A)=0 iff the S_i(A) commute pairwise. Sufficiency uses their joint spectral measure. For necessity the set of unital positive integrations from continuous functions on the compact cube into A is compact in pointwise weak-star topology by the product of norm balls and closed positivity and linearity constraints. Each gives a POVM by scalar Riesz representation against normal positive functionals, extending linearly to the predual (each set defines a bounded functional by positive decomposition), hence weak-star countable additivity. Risk is continuous in the first and second moments. Thus zero is attained. Faithfulness forces X_i=S_i and D_i=0. For any real continuous g the covariance block of x_i,g is positive by the same finite partition dilation. Its zero first diagonal forces the off-diagonal T(x_i g)−X_i T(g) to vanish by testing arbitrary vector pairs with scalar rescaling. Taking g=x_j proves commutation. This uses neither a trace nor a spectral gap.

## BRS3 · NO-GO · Shared penalty need not decrease under restriction

Let theta be uniform on the circle and targets cosine and sine. Record their signs u,v in a four-valued classical flag and prepare a qubit with density

    (I + c(u X + v Z))/2,    0 < c < 1/sqrt(2),

where X,Z are Pauli matrices. Take M the direct sum of four matrix algebras with each state in its selected block. The mean is faithful since both eigenvalues in every block are positive. Conditional target means are a(u,v) with a=2/pi by quadrant integration. Hence full scores are these central scalars, J(M)=0. Restrict to identical matrices in all blocks. The mean becomes normalized trace and averaging signs gives scores ac X, ac Z. Separate restriction costs total 2a²(1−c²).

Any qubit POVM has density I+n·sigma relative to its normalized trace probability by entrywise Radon–Nikodym, with |n|≤1 by positivity. Posterior target means are ac(n_x,n_z). Thus total explained square is at most a²c², attained by measuring X and using posterior means. Separate explained square is 2a²c². Therefore J(N)=a²c² strictly positive. Further restriction to scalars gives zero again. Total optimal risk remains monotone by inclusion of strategies.

Tensor both algebras with any sigma-finite type III factor in a fixed faithful normal product state on that factor. Slicing each effect by this state preserves all probabilities and every original measurement lifts, so all risks persist. Product mean faithfulness follows blockwise by diagonalizing each full-rank matrix density and using faithfulness on positive diagonal entries, then positivity for off-diagonals. The example embeds in type III algebras but its statistical variation uses only quadrant labels. It supplies no continuum electron realization or within-quadrant resolution.

## OPEN

Quantify the positive penalty via preparation correlations for nontracial means. Test whether small restriction cost controls the increase uniformly, including near singular means. No entropy recovery equivalence, hardware or priority conclusion follows.
