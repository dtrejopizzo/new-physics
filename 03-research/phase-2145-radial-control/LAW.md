# Optimal isotropic Fourier control at eighth order
## Record check
[Design](DESIGN.md), [screen](bibliography/), [rotation](../phase-2144-coherent-kick/LAW.md), [corner projection](../phase-2143-weak-envelope/LAW.md). The dual score and explicit mesh were chosen in analysis. Internal sign check only. Independent proof and priority audit pending.

## RC2145A · CONDITIONAL · Class and benchmark
Keep CK2144A's designs and order of limits. Use the fixed score triple X, random frame, final three pointers and sphere posterior g of CK2144D. Vary the preliminary unitary to exp(−i H² f(Y)), where Y consists of normalized sums loaded from any fixed triple of local charge-preserving Hermitian matrices B by the same rotations as X. Use any real finite trigonometric sum f with arbitrary real frequency vectors. At finite n interpret each exponential separately as exp(i t·Y), pairing opposite coefficients by conjugacy. All coefficients and matrices are fixed before taking limits. Only the limiting Y commute in the fluctuation calculus.

For sufficiently small fixed H the optimal risk on the original nine outputs tends to B_H of CK2144C. The lower bound there applies. For the upper bound use g(R(p)x) with WE2143C's projected statistic. In the Gaussian limit its response is r and covariance a scalar times identity by rotation averaging, bounded above by v and equal to a at the corner. The scalar is smooth and strictly positive by full row rank from r>0. The radial and bath derivative argument of CK2144E at zero rotation therefore puts its maximum at the base sphere. LR2142D transfers the bounded rule. This fixes the comparator even if all classical decisions are allowed.

## RC2145B · PROVED · Dual geometry
At the base let σ be the central density, S its Jordan multiplication, L the three local scores and

    D_j=S⁻¹([σ,L_j]/i),    w=‖D‖².

Use the trace-third sum of real centered covariance forms for the triple inner product, quotienting constants. Every D_j is centered by its equation. The averaged real covariance between X and Y is c I, c=⟨L,B⟩. Their mean commutator divided by i is d I, d=⟨D,B⟩, by cyclic trace. Each same-triple commutator averages to zero by alternation. The two triples L,D are orthogonal by cyclicity, with squared lengths a,w. Normalize ‖B‖=1 by frequency rescaling (constants cancel by balance). Then

    c²/a + d²/w ≤ 1.

The Gaussian Y response is c h by the score identity and its covariance is I. Thus the joint real Gaussian representation has Y=(c/a)X plus independent centered noise at the base, even conditional on h. Under a sphere prior the conditional mean of h given both classical variables remains g(X). This is a device for evaluating ordered words, without joint sharp measurement of X,Y.

## RC2145C · PROVED · Transfer and stability
The word argument in CK2144D extends term by term: each power of the finite Fourier sum expands into words with coefficient absolute sum at most the Fourier ℓ¹ norm to that power. Factorials give convergence with arbitrary polynomial length weights. For fixed words the extra local rotations are O(n^(−1/2)) as required there. In the limit the Y terms on either side combine because their averaged bracket vanishes at every bath. With left and right frequencies l,j the kernel evaluates a test b as

    E exp(i(l+j)·Y) b(X+d(l−j)/2)

using the corresponding bath parameters. The sign follows directly from exp(i l·Y) X exp(−i l·Y)=X+d l. This independently checks the translation convention. At other baths all real cross forms and bracket matrices remain scalar by proper rotation averaging. If d≠0 the centered local triples are linearly independent modulo constants, so the real joint covariance is strictly positive at every faithful bath. Thus CK2144E's smooth derivative argument applies: the zero-kick risk controls the fourth-order bath and radius slopes, with perturbation O(H⁵) including first derivatives, and the maximum is on the base sphere for each fixed control at small enough H. If d=0 at the base, that sphere already gives B_H and no positive gain is possible.

## RC2145D · PROVED · Exact coefficient functional
Let Z be standard Gaussian in three dimensions and Δ the ordinary Laplacian. For d≠0 the coefficient of H⁸ in the reduction from B_H is

    G(f)=−(d³ c/90) E Δ² f(Z) − (d²/9) E |∇f(Z)|².

To check the linear term take f(y)=cos(t·y) and differentiate in a separate kick amplitude at zero. The shifted loss difference after conditioning on X,Y factors as in CK2144F with shift d t/2. Its leading term is −H⁶ d³ |t|² (t·X)/90: the linear difference is H² d t/3 and the cubic second difference is −H⁴ d² (|t|²X+2t(t·X))/90. The derivative of risk multiplies this by −sin(t·Y). At zero signal the Gaussian sine moment of t·X is c |t|² exp(−|t|²/2). Sine generators instead give zero by parity. This gives the displayed sign for gain after multiplying by H². For the quadratic term, conjugation in the limiting word rule sends X to X+ε d ∇f(Y) exactly, since Y commute there. Hence the second amplitude coefficient from H⁴|X|²/9 is H⁴ d² E|∇f|²/9 at leading order. Linear X terms have zero second commutator. The remaining Taylor terms and all higher amplitude terms are o(H⁸) after scaling as in CK2144F. These moment manipulations follow by differentiating finite Gaussian word identities before the absolutely summable series.

## RC2145E · PROVED · Exact supremum
Gaussian integration by parts three times gives E Δ² f=E ∇f·U with U(Z)=Z(|Z|²−5), since summing third Hermite tensors over two equal indices yields U. Its squared norm expectation is 105−10·15+25·3=30. Completing the square gives

    G(f)=d⁴ c²/120 − (d²/9) E |∇f+(dc/20)U|².

Thus the best split has c²=a/3 and d²=2w/3, by maximizing x(1−x)² on [0,1]. It is realized by B=L/√(3a)+D√(2/(3w)). The supremal gain coefficient is

    a w²/810.

A bounded Fourier sum cannot have the required nonzero cubic gradient exactly. This is a supremum, not an attained maximum.

## RC2145F · PROVED · Finite controls
Set q=Σ_i 2(1−cos(τ y_i))/τ² and f=−(dc/20)(q²/4−5q/2). The polynomial factor has gradient (q−5) sin(τ y)/τ componentwise. With r=|y|, one has 0≤q≤r², |q−r²|≤τ²r⁴/12 and |sin(τ y)/τ−y|≤τ²r³/6. Thus gradient error relative to U is bounded by τ²(r⁵/4+5r³/6). Its squared expectation tends to zero. At τ=.1 it is below .12 by G, giving more than 99.6% of the supremum in this class. Taking τ to zero increases the Fourier coefficient budget. No uniform finite-n convergence in τ is used.

## RC2145G · NUMERICAL · Certificates
[Code](checks/control.py), [output](experiments/control.txt). The central solve has OR2138F's score errors below 10⁻⁹⁹. The commutator increases those errors by at most two in Hilbert–Schmidt norm as a multiplicative factor, then the second solve costs at most 10⁸. Computed dual entries are below 100 in modulus. The 10⁻⁶⁵ trace allowance covers both Gram values by Cauchy. Imaginary multipliers switch to real on the y axis and conversely on x,z. The radial moments 105,945,10395 follow by integrating the three-dimensional Gaussian radial density recursively.

| Capture | Supremum coefficient in units of 10⁻¹² | Finite control lower bound in same units |
|---|---|---|
| .90 | [32619,32620] | 32498 |
| 1 | [44899,44900] | 44732 |

These multiply H⁸ in a normalized squared-risk reduction after the large-sample limit. They do not measure a percentage improvement in raw risk.

## RC2145H · OPEN · Next test
Allow noncommuting control directions across different harmonics. The quadratic term then needs the full ordered-word metric and a second commutator check. Compare the resulting bound with the unrestricted Bayes residual and price finite control complexity. No claim of universal optimality or experimental advantage.
