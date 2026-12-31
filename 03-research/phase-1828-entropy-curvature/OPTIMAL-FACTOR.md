# Full access retains the classical universal coefficient

## Record check

[Design AG](DESIGN.md), [classical bound AD](CLASSICAL-LABEL.md), [two-level law AE and bracket AF](FULL-ACCESS.md), [source screen](bibliography/). Reopen 1828-32 with a separating measurement certified by a global dual inequality. The growing simplex argument was developed after the three-outcome test. Priority remains open.

## Common dual certificate

Use finite matrices, positive reference S of trace Z, commuting diagonal reports Y_l whose joint values at index i are real vectors q_i, and tangent matrices

    L_l = (S Y_l + Y_l S)/2 + B_l,

where each B_l has zero diagonal. Divide S,L by Z for probabilities. Center the reports by subtracting their reference means and subtract the same multiples of S from L. This translates the optimization variable and changes all quadratic rewards by the same integrated constant. Below b is in the original coordinates. Let B_ij be the vector of entries and suppose B_ij·(q_i−q_j)=0. For all real b test the matrix

    D(b)_ij = S_ij (q_i−b)·(q_j−b) + 2 B_ij·(q_i−b).

If positive semidefinite for every b, the coordinate PVM maximizes the full Fisher trace. Indeed D(b)=H−2Σ b_l L_l+|b|² S with fixed Hermitian H=D(0). Integrate against any POVM with posterior reports b, using the reference probability as dominating measure. The posterior report is the componentwise tangent density relative to that probability, maximizing integrated linear reward twice minus quadratic cost. Reports are bounded for each finite faithful instance. The trace of H divided by Z bounds the reward and the coordinate measurement attains it since its reports are q_i and D(q_i)_ii=0. This compares even continuous outcomes. The dual certificate does not restrict the competing measurement algebra.

## EC1828AG · NO-GO · Failure already in three dimensions

Use a maximizing u of AE, r=exp(2u), P the projection onto the normalized all-ones vector, S=1+(r−1)P in dimension three. Take

    q₁=(−1,0), q₂=(1,0), q₃=(0,−1),
    B₁=0, B₂=ε(E₁₂+E₂₁).

The S part of D dominates diag(d_i²), d_i=|q_i−b|, since the remaining term is a positive Gram matrix. The only perturbation is −2ε b₂ in entries 12 and 21. Since |b₂|≤min(d₁,d₂) and max(d₁,d₂)≥1, the test holds for |ε|≤1/2.

Write QY=PY(1−P)+(1−P)YP for the transverse score projection, orthogonal in the symmetric score norm. Center Y as above. The actual scores x=Y+εw solve the symmetric multiplication equations with w₁=0 and (S w₂+w₂ S)/2=E₁₂+E₂₁. The predicted scores remain Y. The two input scores fail to commute for ε nonzero: w₂ cannot be diagonal since its defining right side has zero diagonal but is nonzero, and Y₁ has simple spectrum.

At ε=0, I=c(K−F) by AE's scalar identity R=c(g−1) on Q and zero cost on its complement. The derivative of I−c(K−F) at zero from AD is

    2(1−h−c(g−1)) (w₂,QY₂) = 2(h−v)·4/(9Z) > 0.

Indeed (w₂,Y₂)=0, (QY₂)_12=2/9, and g>1. Thus for sufficiently small positive ε the ratio exceeds c. Since W≥F and c>1, this also breaks the sharper two-cost inequality of AE. The statement of AE on two-level fields is unaffected.

## EC1828AH · PROVED · Sharp universal coefficient at optimal full access

The least C such that I≤C(K−F) for every full-access optimal shared measurement and every finite score list of finite curvature is exactly C_* of AD. This is a supremum over list sizes. The same constant is necessary for type III factors alone.

### Simplex measurements and their optimality

Take a maximizing u of AD, r=exp(2u)>1, v,g,h evaluated there, and

    a=(C_*−v)/(C_*−h)>1,    k=(a−1)(1+r)/2.

Then (a,1) maximizes the pencil by its second row. In dimension n use the same S as above with P now the uniform rank-one projection. Set q_i=e_i in real n-space and B_ij=k(e_i+e_j)/n for i≠j, zero otherwise. These obey the edge condition. The centered diagonal scores are Y_l=E_ll−1/n times the identity in the subtracted term, i.e. E_ll−I_n/n. The sum of the actual scores need not vanish. All velocities are traceless after centering and are admissible on some open parameter neighborhood by faithfulness.

For b away from all vertices divide D on both sides by diag(d_i). The reference contribution dominates identity. The remaining matrix has zero diagonal and entries

    2k(1−b_i−b_j)/(n d_i d_j).

Remove temporarily an index m nearest b. On all other indices d_i≥1/√2 by the triangle inequality. Write f_i=1/d_i, t_i=b_i/d_i there. Then ||f||≤√(2n) and ||t||≤3: if |b|≤2 use √2 |b|, otherwise use |b|/(|b|−1). Before removing its diagonal the remaining perturbation is

    (2k/n)(ffᵀ−ftᵀ−tfᵀ).

Its negative part in operator norm is at most (2k/n)6√(2n). Removing its diagonal costs at most (2k/n)(2+6√2) by the coordinate bounds. On edges incident to m use |1−b_m−b_j|≤√2 d_m by pairing e_m+e_j with e_m−b. The omitted star therefore has norm at most 4k/√n by its row Euclidean norm. The total negative bound tends to zero uniformly in b. Hence D is positive for all sufficiently large n, including vertices by continuity before scaling. The coordinate PVM is optimal by the common certificate. In fact for those n the scaled lower bound is strictly positive away from vertices, and D(e_i) has kernel exactly the ith coordinate by the same bound. Any optimizer therefore refines the coordinate measurement up to null outcomes (integrate the nonnegative slack). Such refinements give the same prediction columns.

### Ratio and controlled limit

Use the unnormalized real score norm squared Tr S X², summing over l, so the common 1/Z cancels in the ratio. Let J_S X=(SX+XS)/2. Its inverse contracts Hilbert–Schmidt norm since S≥1. The actual and predicted scores are x_l=Y_l+J_S⁻¹ B_l and Y_l. Now

    B_l = k(P E_ll + E_ll P − 2 E_ll/n)
        = k QY_l + (2k/n)(P−E_ll).

Since J_S acts by (1+r)/2 on Q, x_l=Y_l+(a−1)QY_l+e_l with Σ||e_l||_S²≤8rk²/n by the Hilbert–Schmidt estimate. Also Σ||QY_l||_S²=(1+r)(1−1/n), by summing the squared off-block vectors (1−P)E_ll P. This stays bounded away from zero.

Use AD's exact forms A and B, not a subtraction of divergent norms: the coordinate prediction is an orthogonal projection, so the extra term F−||y||² vanishes. On the complement of Q both quadratic forms reduce to the squared difference and thus contribute O(1/n). On Q the pair differs from (a QY,QY) by a vector of norm O(n^(−1/2)). The fixed two matrices have finite norms, so both summed forms differ from their values on (a,1) times (1+r)(1−1/n) by O(n^(−1/2)). The denominator limit is positive by definiteness of A at u>0. Division gives C_*. AD supplies the matching upper bound for all algebras. Each finite example lifts to a type III factor by the faithful spectator and slicing argument of AF. No claim about a positive uniform deficit after trace normalization follows.

## Implications and remaining scope

The two-level improvement fails with just two questions on a three-level factor. The unrestricted constant already holds for measurements forced by optimality, without hiding a sector from the detector. For exactly two questions the argument gives a strict lower separation above c and an upper bound C_*, not equality. The number of parameters in AH grows. No claim about a universal uncertainty relation for laboratory coordinates follows from this recovery comparison alone.

Update: [AI](TWO-QUESTIONS.md) closes the two-question gap with circle reports.
