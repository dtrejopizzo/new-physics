# CLOSED · Finite counting with an arbitrary excess pair

## Record check

[Design](DESIGN.md), [source comparison](bibliography/), [scattering input](../phase-093-chiral-interaction/FINAL-MEMO.md). All identities below are derived within the stated model. Priority open.

## EXC1 · PROVED · Pair insertion

On a separable one-particle direct sum Hs plus Hb take the even product of a density R on the antisymmetric two-particle space of Hs and a gauge invariant quasifree state of symbol 0 ≤ F ≤ I on Hb. Vacuum loss ports may be included. No independent sea assumption inside Hs is allowed. Fix any isometry V of k counter vectors into this sum, for instance supported on a common bounded arrival interval. Write S and W for its signal and bath rows, K=W*FW and Z=diag(z). With normalized exterior products,

    E product_i (1+z_i n_i)
      = det(I+KZ) Tr R Λ²(I+SZ(I+KZ)^(-1)S*).

Indeed a normalized Slater with orthonormal columns D has joint symbol compressed to K+S*DD*S. Wick expansion gives principal minors for products of distinct occupations, hence determinant of I plus this matrix times Z. Factoring I+KZ and interchanging rectangular factors gives the claimed formula since the resulting two-column determinant is the exterior square expectation. Any wedge x∧y is a scalar multiple of such a vector or zero. The difference of the two bounded forms vanishes on all these diagonals. In any finite basis the coefficients of conjugate(x_i y_j) x_l y_m vanish separately by complex polynomial polarization in independent x,y. Thus every wedge matrix element vanishes, and density gives the assertion including trace-class cross terms. The left polynomial uniquely continues the right through every singularity, e.g. evaluate at tZ near zero and retain degrees zero through k before setting t=1.

## EXC2 · PROVED · Two hierarchies and a falsification

Set z_i=u_i−1 and extract square-free u coefficients for exact words, or set every z_i=−2 for measured parity. With z_i=exp(t_i)−1, derivatives of the logarithm at zero give ordinary connected counts including repeats. Explicitly sum products of block moments over partitions of labeled slots with weight (−1)^(b−1)(b−1)! for b blocks. This follows from the log series by ordering blocks, with repeated indices idempotent inside each moment.

For connected normal field correlations use anticommuting sources p_i,q_i. Encode minors with ordered monomials p_I q_reverse(J) for increasing lists I,J of equal size, coefficient the expectation of creators I then annihilators reverse(J) in that order (use the creator-first contraction matrix throughout). Define connected coefficients by formal log. With C the degree-two bath contraction polynomial and A,D the degree-two and degree-four signal moment polynomials after restriction to the counters, the generating element is

    exp(C) (1+A+D).

Indeed permutations of field labels in the product of even factors supply exactly the exterior signs of grouping the normal fields by sector. Bath determinants arise by expanding the exponential with the factorial canceling all orders of the pairs. Higher signal moments vanish by charge two. Consequently the connected degree 2m term is

    δ_m1 C + sum over a+2b=m of
      (−1)^(a+b−1) binom(a+b,a) A^a D^b/(a+b),   m ≥ 1.

This gives D−A²/2 and A³/3−AD at orders four and six. Count cumulants need not vanish for Wick states. For a uniform mixture of words 1100 and 0011 with perfect collection, each mean is half and the full one-body matrix is I/2. The Gaussian replacement predicts zero full parity expectation and joint first-pair probability 1/4 versus actual one and 1/2. Thus one-body replacement fails even at fixed input charge.

## EXC3 · PROVED · Uniform weak scattering control

For bounded self-adjoint B on the pair space with norm ≤1 (rescale CI1), use R(g)=exp(−igB)R exp(igB), real dimensionless g. In EXC1 substitute the series with terms (−ig)^j ad_B^j(R)/j!. Its trace norm convergence follows from the commutator bound two. Through degree d the event probability error is at most (2 abs(g))^(d+1)/(2(d+1)!) by integral Taylor remainder along the isometric conjugation orbit and the traceless Hermitian remainder paired with an effect. This is uniform in k and the selected word union. The unexpanded expression holds at arbitrary coupling.

## Boundary

No interacting sea is encoded by replacing F with an evolved one-body marginal when it is correlated with the signal. Next retain off-diagonal conditional bath evolution.
