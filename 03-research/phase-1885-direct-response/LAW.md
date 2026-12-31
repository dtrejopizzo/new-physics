# Direct response before inversion
## Record check
[Design](DESIGN.md), [screen](bibliography/), [finite estimates SM1884A–C](../phase-1884-single-model/LAW.md). Use the same hypotheses, notation and raw projective amplification. In particular ε²=kH−C, U=T−M, b=(1−k)U, Y has mass m and D₂,D₃ are the constants there. The defect is in summed Fisher gain units. These are local star classifiers.

## DR1885A · PROVED · All finite direction counts
For Gaussian variance 2w write R=exp(1/(16w)), J=√((R²+R⁻²)/2), and set

    B=b[(J−1)/2 + d D₃ R ε],     X=(z√m + √(z²m+4B))/2.

Then the deficit δ(w)=m−m(w) obeys

    δ(w) ≥ [m−X²−d D₂ ε]₊.

Indeed let p_j be any smoothed decision effects. Put S=Σ (B_j Y B_j)(p_j) with B_j=rI+(1−r)e_j as in 1884. Actual success differs from S by at most d D₂ ε. The real sum of normalized shifted responses satisfies

    b Re Σ F_j*(p_j) = z Re Σ Y(p_j B_j) − S ≤ z√(m S) − S.

This is Schwarz on the lists √p_j and √p_j B_j in the Y seminorm, using Σ p_j=I. On the other side (2) of 1884 bounds the error in the sum by d D₃ R ε. The real kernel of the negative imaginary half translate is the original Gaussian times R cos(t/(4w)). Its integral is one and its absolute integral is at most J by Schwarz and the Gaussian characteristic function. Thus its negative mass is at most (J−1)/2. Each unsmoothed effect lies between zero and identity and the positive ψ_j have total mass one. The shifted sum therefore has real part at least −(J−1)/2 before the error. Solving S−z√(mS)≤B proves the assertion.

## DR1885B · PROVED · Complementary binary effects
For d=2 a stronger test gives

    δ(w) ≥ [m−L−U J−2(D₂+U D₃ R) ε]₊ / 2.

Write X₀=p₊−p₋, a smoothed self-adjoint contraction. For the surrogate densities W_j=B_j Y B_j the exact identity is

    b Re (F₊*−F₋*)(X₀) = −(1−k)(W₊−W₋)(X₀).

Indeed B₊+B₋=(1+r)I, hence W₊−W₋ equals (1+r)/2 times the anticommutator of B₊−B₋ with Y. The real part of the linear term in the response difference is z/(1+r) times the score difference, with z/(1+r)=k. Apply (2) of 1884 separately to X₀. The shifted signed contrast has real magnitude at most J by the absolute kernel bound since ||ψ₊−ψ₋||≤1. The two original score densities differ from their surrogates by at most D₂ ε each. Success is (M+(ω₊−ω₋)(X₀))/2. Taking the supremum gives the claimed inequality.

## DR1885C · PROVED · Transfer to arbitrary fine widths
For any W≥w and any positive lower bound G≤m on δ(W), one also has

    δ(w) ≥ (G/2) √(W/w) (G/(4m))^(W/w−1).

For a fixed raw classifier the success shortfall under each real translate lies in [0,m] by optimality of m. Its Gaussian average at W is at least G. Outside |t|≤√(4W log(4m/G)) the Gaussian probability at W is at most G/(2m) by the two-sided Gaussian Chernoff bound. On the interval the density ratio at w versus W is bounded below by the displayed factor after G/2. Integrate, then optimize over raw classifiers. This argument allows different optimizers at each width.

At ε=0 the bound in A tends to m(1−z²)>0 as W increases. For an approaching sequence choose any fixed sufficiently large finite W and any G strictly below that limiting-in-ε bound at W. Then C applies eventually, giving a positive liminf for every fixed w. The transfer only incurs exponential dependence on 1/w at fixed W,G. No uniform positive claim as w decreases to zero follows.

## DR1885D · PROVED · Exact binary control
At M=5, L=1, T=6, w=1/(16 log 2), R=2 and J=√(17/8). Along approaching binary stars,

    liminf δ(w) ≥ (3−√(17/8))/2 > 77/100.

Thus the normalized loss in classifier success exceeds 0.154 in the limit. The unsmoothed optimal success is 4/5. The smoothed optimal success has limsup below 0.646. Existence of approaching models here follows from [BE1865B](../phase-1865-binary-envelope/LAW.md). This is not an electron readout probability or a calibration of w in seconds. A large loss means reduced success after smoothing. It is not a gain over a physical detector.

## DR1885E · NUMERICAL · Rational certificate
For the same parameters, kH−C ≤ 10⁻⁸ gives ε ≤ 10⁻⁴. In B use J < 73/50 and the upper constants in the [script](checks/control.py). The [output](experiments/control.txt) gives δ/M > 65071/450000 > 0.144. Comparison with SM1884D concerns guaranteed floors only.
