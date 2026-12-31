# Recovering a thermal score pair from its Shannon optimizers
## Record check
[Protocol](DESIGN.md), [1963](../phase-1963-two-thermal-scores/LAW.md), [1964 A–D](../phase-1964-shannon-algebra/LAW.md), [sources](bibliography/). We replace the scalar analytic witnesses of 1964D by a single inverse estimate. Amplitude, signal and polarization conventions are unchanged.

## MI1965A · PROVED · Two letters suffice
Put R=(1+b)/(1−b), S_P=Σ 2^(−j) P_j for P=X,Y, and D=(S_X+i S_Y)/2. This is a norm-convergent sum of upper matrix units and ||D||≤1. Set U=ucD and η=2√R uc. Assume the strict domination of 1963. The input to the logarithmic stationary equations of 1964C is U+U* for X and −i(U−U*) for Y. The two letters U,U* have modular ratios R,1/R. In particular s(U F)=R s(F U) and the reciprocal relation holds for U*, first by local matrix multiplication and then by normality and norm convergence. The rule for products follows by repeated movement.

Use formal letters p,q with involution interchanging them. Give a word W of length n weight

    w(W)=max(√r_W,1/√r_W),    r_W=R^(number of p minus number of q).

For a scalar-coefficient series F let ||F||_x be the sum of absolute coefficients times w(W)(x/(2√R))^n. This submultiplicative word norm majorizes norm evaluation at (V,V*) whenever 2√R ||V||≤x. At x>0 the completion is a Banach algebra. The linear series L_X=p+q and L_Y=−i(p−q) each have norm x. This grouping is exact because the word rotation coefficient in 1964C depends on grades only, never on site indices.

For either P form F_P=L_P+N_P(F_P), where N_P consists of the symmetric gradients of the terms of order k≥3 in the log functional. Explicitly take −s(F^k)/k for even k≥4 and s(L_P F^k+F^k L_P)/(2k) for odd k≥3. For each differentiated copy of F replace the surrounding word A [variation] B in the state by 2r_A BA/(1+r_A r_B). This gives a formal recursion even before evaluation. At the physical input it represents the derivative by symmetric pairing with the variation, as proved in 1964C. It respects the involution by reversing the words. The linear gradient and quadratic gradient are kept exactly as L_P and −F.

## MI1965B · PROVED · Dimension-independent nonlinear remainder
Let x₁=1/6 and t₁=1/5. The weight of the rotated word including its scalar factor is at most 2w(A)w(B), since w(BA)≤(1+r_A r_B)/√(r_A r_B). The absolute series for N_P on a ball of radius t at scale x is bounded by

    f(t,x)=2(t³+xt²)/(1−t²).

The k choices of insertion cancel 1/k. Telescoping products bounds the Lipschitz constant in F by f_t. At (t₁,x₁) the image bound is 71/360<t₁ and f_t=347/864<1. Thus iteration from zero defines a convergent formal solution. For η≤x₁, evaluated at U it is self-adjoint, of norm ≤1/5 and stationary against all bounded self-adjoint variations. By 1964A it is the unique optimal posterior T_P. No claim of stationarity is made when substituting arbitrary V unrelated to the modular state.

Write G_P=F_P−L_P and let M_P(x) be its absolute weighted series norm. The following bound includes the endpoint:

    M_P'(x₁) ≤ (f_t+f_x)/(1−f_t) = 419/517 = γ < 1.

Here the derivative is the sum with degree factors, taken from the left. To verify it, majorize iteration coefficientwise in the degree variable by the positive scalar recursion t_next=x+f(t,x) starting at zero. The word estimate above holds coefficientwise by convolution. Each finite degree stabilizes since all nonlinear terms increase the order of differences on zero-constant series. At x₁ the scalar iterates are bounded by t₁ and their derivatives are bounded inductively by (1+f_x)/(1−f_t) using the partials at (t₁,x₁), where f_x=1/12. Apply the same argument to the nonlinear part alone, or subtract the unit linear coefficient. Pass to the limit on finite degree sums and then increase the cutoff. This avoids differentiating an unproved boundary extension.

## MI1965C · PROVED · Exact algebra recovery without exceptional points
Use the paired combination

    G=(G_X+iG_Y)/2,   T=(T_X+iT_Y)/2=U+G(U,U*).

The rotation p↦−ip, q↦iq takes the X recursion to the Y recursion since the word rule preserves total grade. Every term has odd length by induction. Hence G selects precisely the X words with grade (#p−#q) congruent to 1 modulo 4, killing those congruent to −1. Adjoint reversal pairs these two classes with identical absolute coefficients and weights by formal self-adjointness. Thus the selected mass is exactly half at each degree. Also every odd word has weight at least √R. This factor of two matters: applying the separate majorant to each component without cancellation would not prove contraction at x₁.

For any operators V,W on the same Hilbert space of norms at most x₁/(2√R), telescoping the n positions of each evaluated word now gives

    ||G(V,V*)−G(W,W*)|| ≤ γ ||V−W||.

Indeed the sum of n times the absolute selected coefficients times (x₁/(2√R))^(n−1) is at most (2√R/√R) M_X'(x₁)/2. The evaluated series has scalar coefficients and is equivariant under all simultaneous unitary conjugations. No invariance of the thermal state under those unitaries is needed.

If a unitary J commutes with T_X and T_Y, then U and J U J* solve the same equation V=T−G(V,V*) inside this ball. They coincide by the strict Lipschitz estimate. Since the commutant is generated by its unitaries, the bicommutant theorem gives U in W*(T_X,T_Y). Conversely the convergent series give the reverse inclusion. For every physical u>0 with 2√R uc≤1/6,

    W*(T_X,T_Y) = W*(S_X,S_Y).

By 1963A the latter is the full Powers factor for 0<b<1. By 1964B the delayed Shannon optimum with any finite d and free classical labels is strictly below the unrestricted value. This removes every possible exception in the prior disk and includes a larger closed radius. It also gives the norm estimate ||[J,U]||≤||[J,T]||/(1−γ) for every unitary J. This is an operator norm statement, not a uniform lower bound on information loss.

## MI1965D · PROVED · Constructive inverse on the old interval
At x₀=1/8 the smaller scalar iteration is bounded by t₀=7/50 since x₀+f(t₀,x₀)=66469/490200<t₀. The same half-mass argument applies to the full pair including its linear term. Therefore if η≤x₀,

    2√R ||T|| ≤ x₀+f(t₀,x₀),
    2√R ||G(V,V*)|| ≤ f(t₁,x₁)   for 2√R ||V||≤x₁.

The sum of right sides is 122171/735300<x₁. Thus iteration V₀=0, V_{n+1}=T−G(V_n,V_n*) stays in the ball and converges to U with error ≤γ^n ||U||. This reconstructs observables algebraically from both optimal operators, not simultaneous outcome values from one shot.

For example b=3/5 gives R=4. With c=1/64 the constructive bound applies for every 0<u≤1. More generally 12c√R≤1 ensures the algebra result throughout the physical interval. Outside the proved radius this method does not establish or refute equality.

## MI1965E · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the rational constants, grade rescaling and the selection rule for finite words. The all-degree proof is above.
