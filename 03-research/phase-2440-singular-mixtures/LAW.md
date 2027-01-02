# Unobserved mixing of individually protected analyzers
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AF2439E](../phase-2439-adaptive-frames/LAW.md) by replacing full-rank contamination with a range condition. Use the same model including its five-mode rotations, separate matched pilots, single diagonal pulse and complete charge records. Write X=Nb², q=4s/(8s+3), U as in FM2424E, 0<s<1/2. Cap risks at one and use constant order at zero budget.

## SM2440A · CONDITIONAL · Hidden branch
Take ξ uniform on [−1/50,1/50], χ=c fixed in [1/25,3/50] and independently η=+a with probability 1−p, −a otherwise, 0≤a≤1/50. The three parameters c,a,p are unknown and may change between experiments. Draws are iid, independent of sources. No per-trial branch flag is given. The two integrated auxiliary couplings c±η are nonnegative and exchange roles. Define δ=p(1−p) sin² a. Constants below do not depend on c,a,p,N,M,b.

## SM2440B · PROVED · Protected endpoints and a learnable upper bound
Use the full AF2439B search, with no preassigned center or protected orientation. To exhibit a competitor only, write η₀ for a more probable branch and k=exp(i(c+η₀)). Use the uniform row-column output of PD2436C, rows L₁,R₁ and columns L₂,R₂,C. Set the distinguished column h=(C−conj(k) R₂)/√2, partner row R₁, clique row L₁ and second clique column L₂. For the pulled-back row-column matrix the forbidden amplitude on h with L₁ is, up to orientation,
    (exp(i(c+η))−k)/√12.
The other forbidden amplitude is identically zero. Thus L=min(p,1−p) sin²(a)/3≤2δ/3. The useful hp and clique amplitudes up to orientation are
    (exp(i(c−η))−ik exp(−iξ))/√12,    i exp(iξ)/√6.
The averaged transfer has modulus at least (√2−0.08−0.10−0.04)/√72>0.13 by the chord bound, comparing the numerator to its zero-angle value and accounting for the last unit phase. Hence for design margin 0.1, AF2439D gives upper order min(1,U+(δ/X)^q) with the same M pilots. The search does not require knowing c,a,p or the exhibited frame. As a separate check UA2438B–D gives the same order since |E exp(i(χ+η))|²=1−4δ.

## SM2440C · PROVED · Rank and conditioning
Write d=exp(ic) cos a, e=i exp(ic) sin a and σ the random sign of the branch (assign it also at a=0). The phase column equals
    (i exp(iξ),1,i exp(−iξ),d+eσ,d−eσ).
The first three components have a fixed positive definite second moment by linear independence on an interval. Centering σ gives an independent fourth direction. In detail, let B have first and third columns the corresponding coordinate vectors, second column (0,1,0,d+e Eσ,d−e Eσ), and fourth column (0,0,0,1,−1). Then G=B diag(G₃,4δ) B*, with G₃ the first three second moment. B has rank four and uniformly bounded condition number by compactness and independence of the columns. Thus for δ>0 the range W_d is the hyperplane z₄+z₅=2d z₂, and
    c₁ δ P_d ≤ G ≤ 5 P_d
for the orthogonal projection P_d, c₁>0 fixed. At δ=0 rank is three. In particular no law in this family has positive definite five-dimensional Gram.

## SM2440D · PROVED · A range criterion with moving null space
More generally suppose a phase Gram satisfies γP≤G≤5P on its range projection P. Suppose also that range is spanned by evaluation vectors (x²,xy,y²,xt,yt) polynomially parametrized over a fixed compact ball, with uniformly bounded coefficients and degree, and their integrated second moment bounded below by a positive constant times P. Then S≤C/γ in PC2435B. Indeed apply PD2436B's normalized product inequality to the two projected hp,jr intensities. Their physical means are bounded above by constant multiples of their integrated means. The integrated product is controlled by the integrated mixed mass by the minor identity and bounded norms. The physical mixed mass is at least a constant times γ times the integrated mixed mass by the uniform upper bound on the evaluation moment. Positive Cauchy finishes the proof. The polynomial compactness constant depends only on the fixed ball and degree. This argument compares unnormalized wedge amplitudes, so the parametrization need not be physically realizable.

For W_d use (x,y,t)=((u+v)u,(u+v)v,2duv) on the unit ball of two complex variables. This lies on (x+y)t=2dxy. Its evaluations span W_d: a relation l(x,y)t−R(x,y) with l linear and R quadratic requires 2duv l(u,v)=(u+v)R(u,v). Since d never vanishes, u+v divides l and the relation is proportional to the displayed one. The four positive moment eigenvalues are uniformly bounded below by continuity on the compact set of d including a=0, where this auxiliary parametrization still spans a four-plane. Thus S≤C/δ for δ>0.

## SM2440E · PROVED · Matching all-record lower bound
PC2435C now bounds mean KL against the AP2423 sign mixture by C b² t⁴/(δ D^(3/2)) per trial for the sign amplitude t and star dimension D. Conditional pilot histories carry no sign information. Choose D the ceiling of a large constant times max(1,(X/δ)^(1/(4s+3/2))). The AP2423C test gives lower order min(1,(δ/X)^q), even with c,a,p known. The independent FM2424E lower bound U holds at every δ including zero. Together with B this gives the uniform squared orbit minimax order
    min(1,U+(p(1−p) sin²(a)/X)^q).
The law-aware comparator knows the distribution, not the realized branch. For fixed interior p and positive a the additional term has passive order. For s=1/8, b=N^(−1/4), M=N, p=p₀N^(−α), a=a₀N^(−β) with 0<p₀≤1/2, 0<a₀≤1/50 and nonnegative exponents, the decay exponent is min(1/14,1/16+(α+2β)/8). Ideal order returns exactly for α+2β≥1/14.

## SM2440F · PROVED · Flag control
For comparison give the realized sign after each trial and reveal c,a to the designer. Choose the matching frame of B for the more probable sign when p is known. Multiply its filtered score by the indicator of that sign divided by its probability. Since that probability is ≥1/2, the expectation is the protected conditional one and the second moment increases by at most a factor two. Apply the same procedure on matched transfer pilots. Other batches are passive. The joint order U follows, including the lower bound because the flag is source independent and conditional measurements are still four-signal-mode effects. This compares two information budgets and does not assume postselection without charging discarded records.

## SM2440G · NUMERICAL · Controls
[Checks](checks/control.py) verify the circular dispersion identity, the polynomial relation and the crossover on exact grids. No finite hardware or priority assertion.
