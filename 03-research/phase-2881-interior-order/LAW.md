# Simultaneous ordering throughout the open Bloch ball
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2880-7](../phase-2880-shared-matrix/LAW.md), [block calculation](../phase-2875-short-sea/LAW.md), [physical transfer](../phase-2879-ball-capture/LAW.md). The expansion point now moves. The occupied corner requires the joint row budget.

## IO2881A · CONDITIONAL · Model
Keep the sharp incident model of SM2880A with any known full-rank input density ρ on two orbitals. Write S=BρB*, Y=BδρB* for traceless Hermitian tangents δρ, s=tr S, r=1−s, h=det S, d=tr Y, h'=tr(adj S Y). Require tr BB*≤.2 and A+BB*≤.8I as for the weak aperture with orthogonal filled and signal inputs. Then s+2√h≤.2. Indeed in the eigenbasis of ρ with eigenvalues p,1−p and squared column norms u,v, the unused trace is (1−p)u+pv≥2√(p(1−p)uv)≥2√h. First assume B invertible.

## IO2881B · PROVED · Local metric
Use quadratic forms H=d²/(sr), G=(−4 det Y+h'²/h)/s. The empty SLD matrix is H+G by the single-block solve of SS2875B, now with determinant derivative h'. H is the number contribution. G is the conditional single-sector SLD weighted by s, positive definite because a vanishing conditional derivative would imply Y proportional to S and hence δρ proportional to ρ. Work in G-orthonormal tangent coordinates so G=I. As in SM2880B each basis adds at most a rank-one matrix bounded by I, and each unit direction attains one by diagonalizing its conditional SLD. Thus domination by at most three recorded empty bases is equivalent to tr(F−H)₊≤1 in these coordinates.

For a filling A the double probability is b=det A+tr(adj A S) by affinity over pure additions, e=1−tr A−s+b, T=1−b−e. The single block is A+S−bI with determinant h+be. Set Q=b'²/b+e'²/e and q=eb'+be'. For sector Fisher C and count Fisher F,

    TC ≤ Q,     TF ≤ −4 det Y + Q − q²/(be) + (h'+q)²/(h+be) ≤ sG+Q.

The first bound is SM2880C. The next follows from the same two-by-two SLD solve, and the last by weighted Cauchy. Below nonempty vertices have b,e,T positive.

## IO2881C · PROVED · Reduction
It suffices to prove Q−TH≤(T−s)L² for one linear form of dual G-norm at most one and T≥s. Indeed on the positive space of F−H align one basis vector with the projection of the conditional binary score direction as in SM2880D. Only that vector needs the TF bound, all others use TC. Summing gives T tr(F−H)₊≤s+(T−s)=T whenever the space is nonzero.

Let D=.8I−S. Independently round eigenvalues of D^(−1/2) A D^(−1/2) to zero or one preserving means, then conjugate back by D^(1/2). Freeze the weights and vertices at the local point. Each increment is rank one so the determinant is separately affine even without orthogonality. All vertices are physical since D+BB*≤I. Their count laws average exactly for every nearby input with the same weights. Fisher convexity thus reduces the test to zero, rank one and D. Zero is automatic.

## IO2881D · PROVED · Rank one
In the filling eigenbasis let A=diag(a,0), x=S11, z=S22, v=Y22, l=v−zd/s. Then L=√(s/(xz)) l has dual norm at most one by measuring the empty conditional single sector in this basis (its weighted Fisher is L²). T−s=a(1−2z). The square identity SM2880C applies algebraically since a≤.8−x and

    1−2s−a(1−2z) ≥ .2−x−.4z−2xz ≥ 0

by x+z≤.2. Hence Q−TH≤as(1−2z)l²/(xz) as required.

## IO2881E · PROVED · Upper corner
Diagonalize S=diag(x,z), so D=diag(.8−x,.8−z). Use the same v,l,L. Write δ=z−x, t=.8−2h/s. Then b=.64−h, e=.04−h, T=.32+2h and b'=td+δl, e'=b'−d. Here D is fixed when differentiating. To check TH+(T−s)L²−Q≥0 multiply its d diagonal by srbe and its l diagonal by hbe/s. The resulting diagonals are

    P=Tbe−sr[t²e+(1−t)²b],
    Rδ=(T−s)be−(h/s)δ²(b+e).

The correspondingly scaled determinant is P Rδ−hrδ²[te−(1−t)b]². Replace δ² by s² to lower bound both Rδ and the determinant once P≥0. Since h≤min(s²,(.2−s)²)/4, write h=s(.2−s)u/4 with 0≤u≤1. The three lower bounds are nonnegative throughout this rectangle by F. This completes C.

## IO2881F · PROVED · Rational certificate
[Replay](checks/control.py) interpolates P, R at δ²=s² and the reduced determinant in the degree-twelve tensor Bernstein basis on (5s,u)∈[0,1]². Substituting t=.8−(.2−s)u/2 removes division. The separate degrees are at most (6,3) for P, (5,3) for R and (11,6) by the crude product bound. In fact P has s degree at most six and R at most five. To cover the product use degree twelve in each coordinate in the final certificate. The subtracted square term has degrees at most (11,6) by direct multiplication. Distinct nodes give unique interpolation by successive univariate root counting. Exact rational elimination on each axis gives [nonnegative coefficients](experiments/control.txt), sufficient because every basis function is nonnegative. The initial degree-ten exploratory grid is superseded by this certificate.

## IO2881G · NO-GO · Scope
For rank-one B all derivatives factor through the scalar captured mass. Approximate B by invertible matrices scaling down to preserve the trace bound, and A by shrinking it enough to preserve the joint bound (first scale both covariance contributions by 1−ε then perturb B by o(ε)). Along each fixed tangent the empty SLD converges to H because det Y and h'²/h both scale as |det B|² at fixed positive ρ. Filled count Fisher is lower semicontinuous by its variational formula. Thus F≤H, attained by empty number counting. Zero B is trivial.

At each interior point any filled schedule is dominated simultaneously in every tangent by a randomized empty schedule of at most three bases, by convexity and B. This excludes optimized local Fisher gains under the stated assumptions. The design may depend on ρ. A single design valid over an unknown region, boundary rank changes and finite decision risks are not settled.
