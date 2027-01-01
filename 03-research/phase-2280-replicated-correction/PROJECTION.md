# A visibility pattern that defeats compressed residual curvature estimates
## Record check
[Design](DESIGN.md), [screen](bibliography/), [split variance](ENDPOINT.md), [unrestricted converse](ADAPTIVE.md). This tests a method within the open interval. It makes a stronger demand on an intermediate estimate than integrated minimax accuracy alone.

## RC2280P · PROVED · Continuous submodel
Take one coarse square of side h=1/J, subdivided into m by m squares of side 1/K, m=K/J a power of two ≥2. Let W be the m by m Walsh sign matrix with WᵀW=mI, indexing rows so its first column is constant. Set D equal to W except with the first column zero. Thus sum D=0 and sum of entrywise squares is m(m−1). Use doubled angle x=h, η=1 and baseline r₀=3/4, p₀=r₀ cos(h/2), A₀=(3/4)r₀ sin(h/2). Inside each small square set
    A_ij=A₀/(1+D_ij/8),    B=A_ij p₀ + z_ij ψ_i(u) ψ_j(v).
Here ψ is the unit-height triangular tent on its interval, zero elsewhere. Outside the coarse square take A=A₀,B=A₀p₀. Define p=B/A, r=p/cos(h/2), d=−2 log r, w=A/(r sin(h/2)). At z=0 visibility lies between 2/3 and 6/7. For sufficiently small h and z in a neighborhood of zero all constraints hold: d is continuous across edges, with coordinate Lipschitz constants bounded by C K max|z|/h, so shrinking the neighborhood enforces any required exponent ≤1. The perturbed w remains strictly inside its allowed range. The oracle may know A and p₀. Length one gives signed contrast 2B. Only these residual queries and any parameter-independent pilots are considered.

Target M is the coarse average of B²/A. The weighted diagonal curvature operator L=sum D_ij ∂²/∂z_ij² satisfies
    LM = 2 sum(D_ij/A_ij)/(9m²) = (1−1/m)/(36 A₀),
since each tent has mean square 1/3. The same holds for the residual-square correction around any fixed known pilot. Suppose a statistic T has finite second moment at zero and |L E_z T| at zero at least LM/2. This includes local unbiasedness. Shrinking neighborhoods suffice for this derivative condition. They do not force it on all small-risk estimators.

## RC2280Q · PROVED · Adaptive score bounds
Use N trials including arbitrary randomized choices based on past outcomes. Factor out all policy kernels. At zero write the single observation score as X/K, an m by m matrix of derivatives of log likelihood. For each predictable mask b set b_j=K∫b(v)ψ_j(v)dv with |b_j|≤1. Then X=y bᵀ where b now denotes this vector. On a click in row i, y has only entry i equal to S ψ_i(u) divided by the click density. On an outside click y=0. On a miss its entries are −S/(2K times the miss probability). This follows by integrating the click derivatives, including the tent area. Recorded fair S may be conditioned on. The probability floor 1/4 gives E[y|past]=0, ||y||≤C and E[yyᵀ|past]≤C I/K, since the miss contribution has norm O(m/K²).
Let Y=D entrywise multiplied by X, and R_n=sum of the first n Y matrices. Then ||Y||≤C√m and both conditional second moment matrices E YYᵀ and E YᵀY are bounded by vI, v=C m/K. Indeed Y=diag(y)D diag(b), ||D||=√m, and use the coordinate variance bounds for the right product and E diag(y)² for the left. All norms here are operator norms. The next score satisfies
    E[⟨R_n,X⟩_F² | past] ≤ C ||R_n b||²/K ≤ v ||R_n||².
For a predetermined mask schedule, conditioning on all independent policy seeds fixes b in advance, so E||R_n b||²≤nv m by martingale orthogonality.

## RC2280R · PROVED · Moment estimate without independence
For each fixed integer q≥1 and N≥m²K,
    max_{n≤N} E||R_n||² ≤ C_q m^(1/q) N v.
To see this, replace each matrix by its symmetric dilation with original and transpose in opposite off-diagonal blocks. Call the dilated sum H and next increment Z, of dimension 2m. Its norm is bounded by B=C√m and conditional E Z²≤vI. Set F=max_n E tr H_n^(2q), U=(F/(2m))^(1/(2q)). Expand the trace of (H+Z)^(2q) into words. Single Z terms vanish in conditional expectation. Two Z terms have absolute conditional expectation bounded by v tr H^(2q−2): in the eigenbasis of H the absolute sum is bounded by sum over i,j of |λ_i|^a |λ_j|^(2q−2−a) Z_ij², then apply weighted arithmetic-geometric mean and symmetry (for q=1 use tr Z²). Expected trace of this lower power is ≤2m U^(2q−2) by power means.
For r≥3 occurrences of Z the absolute trace is at most ||H||^(2q−r) B^(r−2) tr Z² by splitting at two increments and applying Frobenius Cauchy-Schwarz. After conditioning and averaging this costs at most 2m v B^(r−2) (2m U^(2q))^((2q−r)/(2q)), with power zero interpreted as one. If U≤√(Nv) we are done. Otherwise mB/U≤C because N≥m²K. Thus every term costs at most C_q 2m v U^(2q−2). Sum over the finitely many words and telescope up to a maximizing n to get U²≤C_q Nv. Finally ||H||^(2q)≤tr H^(2q) proves the claim.

## RC2280S · PROVED · Curvature variance obstruction
Each conditional observation density is affine in z at a fixed history. For a full transcript the likelihood ratio relative to zero is therefore a finite product of affine factors with bounded coefficients. Policy kernels cancel. Applying L at zero gives the centered likelihood derivative
    Z* = (2/K²) sum_{n=0}^{N−1} ⟨R_n,X_(n+1)⟩_F.
There are no within-trial second derivatives of the density. By conditional centering, Q and R,
    E (Z*)² ≤ C_q N² m^(1/q) v² / K⁴.
For predetermined masks the last assertion of Q removes m^(1/q). Since L E_z T at zero equals E₀[(T−E₀T) Z*] by finite polynomial expansion, the curvature condition implies
    Var₀(T) ≥ c_q K⁶/(N² m² h² m^(1/q)).
With K comparable to h^(−k), N comparable to h⁻⁹, 2<k<7/3, the size condition holds and the lower bound has exponent 14−4k+(k−1)/q in h. Taking a fixed integer q>(k−1)/(4k−8) makes this exponent strictly below six. Thus even adaptive random masks cannot provide O(h⁶) variance for this curvature task in the proposed fine-grid range. For predetermined masks this matches the product noise power of [RC2280J](ENDPOINT.md). It does not exclude deliberately biased curvature, use of the nonlinear third contrast, or a joint estimator that avoids the intermediate target.

## RC2280T · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the Walsh curvature identities, a small adaptive likelihood derivative and moment-exponent choices. They do not establish the asymptotic law independently.

## RC2280U · OPEN · Remaining question
The threshold stays in [3/7,1/2]. Next test whether a mixture lower bound can exploit the varying visibility while matching the entire length response to sufficient order. In particular the present submodel fixes x, so using it alone for an angle-risk lower bound would be invalid.
