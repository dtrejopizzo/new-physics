# The positive-energy concentration curve
## Record check
[Design](DESIGN.md), [screen](bibliography/), [WM1925A–C](../phase-1925-window-mass/LAW.md). Write x=ET/ℏ>0. After unitary dilation H multiplies by u≥0 on its maximal domain, K restricts the normalized Fourier transform to (−1/2,1/2), Q=K* K. Denote maximal probability by A(x). The aperture is a preparation test on an ideal single particle. All logarithms are natural.

## WS1926A · PROVED · Exact dual and simple extremizer
For s>0 let B_s=K(H+s)⁻¹K* and b(s)=‖B_s‖. Then

    A(x)=min_{s>0} (x+s)b(s).

The map K(H+s)^(−1/2) is compact by Hilbert–Schmidt truncation with tail norm at most (U+s)^(−1/2) above energy U. Thus b is a positive top eigenvalue and equals the best ratio of window mass to energy plus s times squared norm by the substitution g=(H+s)^(1/2)f. Equality requires Qf=b(H+s)f first as forms and then as vectors since Q is bounded.

Existence for A follows from WM1925C. The curve is concave by mixing, below one by the support argument in WM1925A, and tends to one by scaling any finite-energy unit pulse to increasing energy (its time density contracts into the interval). Hence all supporting slopes at interior points are positive. Take such a slope β and intercept a=A(x)−βx. Then Q≤aI+βH as forms by testing each normalized finite-energy vector. The intercept is positive by the unbounded window-mass to energy ratio in WM1925B. Every maximizing state exhausts its budget and all its occupied eigenvectors attain the form equality, by positivity and summation. Thus s=a/β attains the formula with b(s)=β. Conversely the ratio bound gives every upper line in the formula.

Every nonzero equality vector has f(0)≠0 in its continuous representative: Qf is continuous by finite interval Fourier integration and f=Qf/[b(H+s)]. If f(0)=0, shift left to f_h(u)=f(u+h) for h>0. Window mass changes by o(h) because the removed interval has L¹ norm o(h) and translation on the full line only modulates the time wave. Squared norm changes by o(h) while energy decreases by h‖f‖²+o(h), contradicting the ratio bound. Evaluation at zero is therefore injective on the equality space, proving simplicity. Eigenvectors of B_s at b map injectively there by (H+s)⁻¹K*. Hence the optimum is a unique pure state up to phase. Two supporting lines would both give equality on it, forcing an H eigenvector if slopes differed, impossible for Lebesgue multiplication. Thus A is differentiable. An affine segment would give two different saturating energies for one simple equality line, also impossible. This proves strict concavity.

## WS1926B · PROVED · Short-aperture law with constant term
Put L=log(1/x) and define the convergent constant

    C=∫₀^∞ [sinc²(u/2)−1_{u≤1}] du/u,    sinc z=sin(z)/z.

As x decreases to zero,

    2π A(x)/x = L + log L + 1 + C + O(log L/L).

Indeed let e_u(t)=exp(−iut) on the unit window and P_u its rank-one projector. In weak integrals 2π B_s=∫ P_u du/(u+s). Subtract log((1+s)/s)P₀. On [0,1] the residual integrand is (P_u−P₀)/(u+s) with numerator norm at most 2‖e_u−e₀‖≤u. On [1,∞) the integral is bounded in norm by 2π by Plancherel. Replacing s by zero in the residual costs at most s log((1+s)/s)+2πs by the same bounds. The residual at zero has expectation C in e₀. For a bounded self-adjoint residual of norm ≤M added to a rank-one term of size l>2M, the largest Rayleigh quotient exceeds the e₀ expectation by at most M²/(l−2M): split a unit vector along e₀ and a perpendicular part of length d, then maximize 2Md−(l−2M)d². Consequently

    2π b(s)=log(1/s)+C+O(1/log(1/s)).

Using s=x/L gives the claimed upper expansion. Any minimizer has s<√x for small x: s b(s) is nondecreasing by spectral multiplication, and at √x already exceeds the trial value of A. Hence log(1/s)≥L/2. Writing v=s/x, comparison with the upper expansion first bounds v by an absolute constant and then gives v=O(log L/L), using −log v bounded below. In particular v≤1 eventually. The objective divided by x/(2π) is at least L+C−log v+vL−O(log L/L) since −v log v≥0. Now vL−log v≥1+log L. This proves both sides. The asymptotic is for the optimized family, not a fixed pulse.

## WS1926C · PROVED · A fixed fraction of the best capture
For fixed 0<γ<1 set α=γ A(x). The minimum retained mass m of WM1925 satisfies

    m ~ exp(−(1−γ)(1+C)) (x/L)^(1−γ) / γ.

Indeed m A(x/m)=γ A(x) by continuity and minimality (the left side tends to zero at m=0). The ratio A(y)/y at y=x/m diverges by B, so y→0. Put U=log(m/x). Then U+log U+1+C=γ(L+log L+1+C)+o(1), whence U/L→γ and log U=log L+log γ+o(1). Substitution proves the formula. Thus the asymptotic minimax trace-distance floor √(1−m) tends to one for any fixed suboptimal fraction. At γ=1 it is zero by WM1925C. This comparison takes the sample limit first and is not uniform in γ near one.

## WS1926D · NUMERICAL · Independent finite enclosures
For a unit window test the squared Fourier integral against e_u is ≤1 and integrates over positive u to at most 2π. Subtracting the constant weight 1/(6+s) and discarding the negative tail gives

    b(s) ≤ 1/(6+s) + [log(1+6/s)−6/(6+s)]/(2π).

For small x use trial f(u)=1/(u+a) on [0,1], zero elsewhere. Its squared norm is 1/[a(1+a)], energy before normalization log(1+1/a)−1/(1+a), and the window kernel there is at least (23/24)/(2π) by sinc. For x=1 use the exponential trial of WM1925C. The [script](checks/control.py) encloses logarithms by the odd atanh series with geometric tail and π by Machin's identity with alternating tails (the tangent addition formula gives 4 atan(1/5)−atan(1/239)=π/4 in the first quadrant). [Output](experiments/control.txt) uses outward rounding. These bounds bracket the optimum without discretizing the spectrum.
