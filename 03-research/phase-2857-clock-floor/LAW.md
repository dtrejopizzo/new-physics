# A local obstruction to bounded harmonic playback
## Record check
[Design](DESIGN.md), [screen](bibliography/), [bank](../phase-2856-autonomous-bank/LAW.md), [target](../phase-2854-uniform-clock/LAW.md). Reopen 2856-7 with integrated differences, not a count of harmonic coefficients. Order, first fifteen knots and spacing chosen after exploratory scans. Overlapping stencils are excluded from the certificate.

## CF2857A · CONDITIONAL · Contract
Use the rounded UC2854 vector command u. Test finite real vector harmonic sums b of arbitrary frequencies within angular radius Ω in normalized time, with global Euclidean peak ≤31 before the AB2856 gate. No bound on individual coefficient magnitudes. Require gated L¹ tracking error ≤16 millionths, a relaxation of the sufficient additive allowance (365 ppm minus UC2854 response bound, divided by 1.265 times 1.000001). This tests command substitution only. A better response proof need not require this tolerance.

## CF2857B · PROVED · Derivatives under cancellations
For Ω>0 put a=π/(2Ω). On |x|≤π/2 the triangular wave identity is

    x = (4/π) Σ_{m≥0} (−1)^m sin((2m+1)x)/(2m+1)².

Indeed extend x oddly and reflect at π/2 to make a continuous periodic triangle. Integration by parts on each linear piece gives the displayed sine coefficients and zero even harmonics. The absolutely convergent series equals the function by uniqueness (convolution of their difference with the unit-mass kernels in AB2856C is zero and tends uniformly to the difference by uniform continuity and vanishing second moment). At π/2 all summands have positive sign after multiplication by the alternating factor. Substitute x=aω and divide by a. Thus b' is the corresponding sum of centered translate differences [b(t+(2m+1)a)−b(t−(2m+1)a)]/2 with absolute weight sum Ω. Iterating gives sup norm ≤31Ω^j for derivative j. The constant case is immediate.

## CF2857C · PROVED · Disjoint tests
Take h=1/(640·13). At each of the first fifteen knots t_i=(i−4)/640, i=0,…,14, integrate the order twelve centered forward difference over a bin of width h about the knot, dividing by binom(12,6). Equivalently the thirteen successive bins centered at t_i+(j−6)h carry weights (−1)^j binom(12,j)/924. All bins have disjoint interiors and lie on the gate plateau. The sum S of the fifteen Euclidean output norms is therefore 1-Lipschitz in ordinary L¹ by reverse triangle inequality. By twelve uses of the fundamental theorem of calculus and B,

    S(b) ≤ 15·31 h (Ωh)^12 /924.

## CF2857D · PROVED · Exact target evaluation
Extend the left cubic through each knot. The difference annihilates that polynomial since each forward difference lowers degree. On the right only the difference of the two cubic expansions remains. With local coordinate x=640(t−t_i), let t_r be the weighted integral of x^r over positive bin portions, r=1,2,3. The constant jump vanishes by continuity. For controls a,b,c,d measured outward from the knot the contribution is

    J = 3(b−a)t₁ + 3(a−2b+c)t₂ + (d−3c+3b−a)t₃.

Subtracting the left polynomial at negative x adds its outward J with the even term reversed. This gives the [script](checks/control.py) formula, including the initial zero extension. Each square root is rounded down to a multiple of 10⁻¹⁵ for the target lower bound.

## CF2857E · NUMERICAL · Separation
The [last line](experiments/control.txt) gives S(u) ≥18.717949 ppm and S(b)<2.596196 ppm for Ω≤6400. Thus even local integrated error exceeds 16.121753 ppm. The UC2854 sufficient extra allowance is below 15.187059 ppm. The calculation uses integer and rational arithmetic only.

## CF2857F · NO-GO · Internal rate
No such bank through Ω=6400 tracks this command within A, even allowing arbitrary cancellations. At T=47 ps it needs frequency above 6400/(2π·47 ps)>21 THz. This is internal frequency, not the downstream filter pole. The [sufficient bank](../phase-2856-autonomous-bank/LAW.md) meets the global pre-gate cap by positive averaging and rounding and tracks within A. Its 638–639 THz cost is not proved necessary.

## CF2857G · OPEN · Operational boundary
The filter can suppress precisely the local differences measured here. Test delivered response after the pole instead of unfiltered command tracking. Preserve independent gain and common shift. No operational ceiling or hardware validation follows from this obstruction.
