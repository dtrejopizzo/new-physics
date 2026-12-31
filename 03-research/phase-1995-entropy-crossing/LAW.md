# Matching both midpoint divergences and optimal recovery
## Record check
[Design](DESIGN.md), [search](bibliography/), [1994 A–F](../phase-1994-shift-recovery/LAW.md), [1988](../phase-1988-periodic-weights/LAW.md). Results use the earlier memory bounds subject to their independent audit.

## EC1995A · PROVED · Statement
For each finite m≥2 one can choose a common sufficiently small fixed amplitude λ>0 and, for every sufficiently small positive b, two flagless experiments of 1993A with matching full and visible score moments through m, identical optimal reference-preserving trace recovery risk E and identical values of BOTH

    V = D(ν_{Pσ} || ω),    F = D(μ_{Pσ} || Ω)

for every label. Thus the loss L=F−V also matches. Both full and visible Shannon memory powers separate between experiments. The argument works separately for unrestricted recovery. Use natural logs, a=3/4, c=1/4, λ≤1/64. Quarter turns identify the four divergences at each level. The amplitude is chosen in the proof, not asserted to equal 1/64.

## EC1995B · PROVED · Continuity without identifying thermal representations
Use standard Araki relative entropy properties (data processing, convexity and D(τ||ρ)≤log K for τ≤Kρ). For these transverse perturbations the order bound from 1994B gives deviations from the reference bounded on both sides by λ/g times the reference, g=√(1−b²), including for truncated scores. For two profiles at ℓ¹ distance h their states differ in order by at most λh/g times the reference. For 0<h≤1 the extrapolation τ=ρ₁+(ρ₂−ρ₁)/h is a state dominated by twice the reference since 2λ/g<1 for b≤1/20. Convexity along this segment and its reverse give absolute divergence difference ≤h log 2. The same argument applies to deleting a tail. With finitely many active spins the divergence equals its finite matrix value by discarding and restoring the independent thermal tail. Finite values are continuous in b and weights by faithfulness. Thus throughout a compact prefix family with fixed summable tails the divergences are jointly continuous by uniform approximation, including at trace. No continuity of the optimized recovery across inequivalent representations is assumed.

## EC1995C · PROVED · Local coordinates
Choose even n>m+1 and N=n+3 prefix weights initially u_i=2^(−i)/(1−2^(−N)). Append a tail εT or εT' as in 1994E. For the dyadic comparison take prefix (1−ε)u. Prescribe the other profile's head difference t and differences of total power sums p_j for 1≤j≤n+2, all zero except p_n and p_{n+2}. These coordinates are smooth near ε=t=0 and zero differences by the Vandermonde Jacobian on sites 2 through N, exactly as in 1994E. Normalization is included. For sufficiently small parameters and positive ε all required head and ratio inequalities persist.

At trace write M_j for the jth moment of the visible fair sign sum S. The logarithm of its moment generating function is Σ_i log cosh(w_i z). Each even coefficient of log cosh is nonzero since tanh has alternating nonzero odd coefficients by the recursion y'=1−y², y(0)=0 (each convolution has a common sign). Thus M_j for even j is a nonzero multiple of p_j plus a polynomial in lower power sums. Consequently we may replace the two free power differences by moment differences x=ΔM_n and y=ΔM_{n+2} with invertible triangular Jacobian. Lower moments stay matched. At ε=0 these are smooth finite prefix coordinates.

## EC1995D · PROVED · Two independent entropy responses
At trace the reference is scalar on finite prefixes. Average (1+z)log(1+z) at z=λcS for V and z=λ(cS+aξ) for F with an independent fair hidden sign ξ. The even coefficient at degree j≥2 is h_j=1/[j(j−1)]. In L the terms with zero hidden factors cancel. Thus at ε=t=x=y=0, for j=n,n+2 and coordinate z_j=x,y respectively,

    ∂_{z_j} ΔV = h_j c^j λ^j + O(λ^{j+2}),
    ∂_{z_j} ΔL = (a²/2)c^j λ^{j+2} + O(λ^{j+4}).

Indeed the first surviving term for L uses exactly two hidden factors and h_{j+2} binom(j+2,2)=1/2. All lower moment derivatives vanish. Taylor remainders follow by differentiation of a finite sum analytic for |λ|<1 near the base point (positive normalized weights). The determinant has leading coefficient

    (a²/2)c^{2n+2}(h_n−h_{n+2}) > 0

at degree 2n+4. Fix λ small enough for nonvanishing. This also explains why quadratic response alone cannot implement this tuning.

## EC1995E · PROVED · Simultaneous crossing
Use coordinates (t,v,l) where v,l are the differences ΔV,ΔL evaluated at ε=b=0 for the prefix coordinates (t,x,y). D gives a local inverse. Choose a small closed cube centered at zero in this chart. Reuse its inverse (t,x,y) for the actual tails at ε>0. B and C imply uniformly on the cube that actual ΔV,ΔL converge to v,l as ε,b tend to zero (tail deletion costs at most ε log 2 per divergence). Fix ε sufficiently small then b sufficiently small for strict matching signs on each corresponding pair of faces. For periodic minus dyadic differences, 1994C gives

    |−2ΔE/(λc)−t| ≤ (a/c+|t|)(1/g−1).

This follows by enclosing each scaled risk about a−cw₁ with lower slack cw₁(1/g−1) and upper slack (a−cw₁)(1/g−1), with the two heads differing by t. More precisely the combined slack is at most (a+c|t|)(1/g−1) before division by c, as used above.

Hence the first component also has strict face signs for all sufficiently small b. At each such b all three components are continuous in cube coordinates by B and 1994E. Subtract this vector field from the identity and project coordinatewise onto the cube. Brouwer gives a fixed point, necessarily interior by the strict face signs, hence a common zero. This proves exact equality, with no uniform lower estimate on the allowable b range.

## EC1995F · PROVED · Consequences and limits
The matched power sums through m+1 give the required noncommuting score moments by 1994E. The compact prefix argument of 1994F applies unchanged for the fixed λ and ε. The opposite quartic signs survive both on the full and restricted factors. Thus these scalar recovery and entropy data together with any prescribed finite order of preparation moments cannot determine the delayed-question memory powers. This does not match all pairwise divergences, the whole amplitude curve, or both channel conventions at once. It supplies no experimental scale or universal uncertainty law.

## EC1995G · NUMERICAL · Controls
[Rational controls](checks/control.py) verify the trace coefficients and determinant sign for selected orders. [Output](experiments/control.txt) is independent of the existence argument.
