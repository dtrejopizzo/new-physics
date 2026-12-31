# Clock clustering versus phase sensitivity
## Record check
[Design](DESIGN.md), [sources](bibliography/), [lift](../phase-2061-delay-lift/LAW.md), [conditional loss](../phase-2060-weak-port/LAW.md), [endpoint comparator](../phase-2059-trine-cost/LAW.md), [quantum score](../phase-2055-clock-compression/LAW.md), [path](../phase-2035-programmable-risk/LAW.md), [interpolation](../phase-2024-passive-delay/LAW.md). The cluster width, trace relaxation and cost asymptotics were developed after design. Priority open.

## CL2062A · PROVED · Uniform comparison
Take the IS2049C path, a single fresh signal, arbitrary passive parallel delays in [0,1], frequency-independent splitting and recombination, the prescribed minimum-rms gate and any finite number of distinct output ports. Give each output one clock center in [0,1]. If the largest center minus the smallest is at most .012 in half-aperture units, even the quantum Fisher information of the captured modes is below 4.275 M², where M²=E²+H² in PR2035A. At a common center the upper bound is 3.735 M². A retuned direct pair with freely separated endpoint clocks exceeds 4.35 M² by TC2059B,H. Thus the pair wins by over 1.7 percent throughout the cluster and by over 16 percent at coincidence. It uses a wider allowed clock span. The result does not compare receivers both constrained to the same narrow span.

## CL2062B · PROVED · Keeping all outputs in the bound
Complete the passive recombiner to a unitary, assigning all unused coordinates the midpoint clock. Write W=(W₀,W₁)ᵀ including gain. The captured amplitude is w=A W, with two columns of A obtained from the delayed interpolation coordinates α,β of PD2024B. For each output apply its recombiner row to the splitter column multiplied by the coordinate evaluated at delay minus that clock. Evenness permits signed arguments. The background remains bI since capture uses orthogonal ports. Restriction to measured coordinates discards data. For a continuous arm space the argument only needs an orthonormal completion on the separable span of the counted rows and the two families of Taylor coefficient vectors below. Alternatively retain just the counted rows and an orthonormal basis for the residual span of the two midpoint columns after projection off those rows. This finite extension captures the entire midpoint Gram, uses additional orthogonal ports at the midpoint, and suffices throughout.

At a common midpoint the column matrix A₀ has real Gram T₀ with nonnegative off-diagonal by PD2024B: it is the splitter average of the outer products of (α,β). Its trace is at most one. The true matrix A satisfies ‖A−A₀‖_F≤e=.026 by C. Consequently T=A* A has trace τ≤(1+e)² and for any Hermitian contraction P
    |Tr P(T−T₀)|≤δ=2e+e²
by expansion and Frobenius Cauchy. In particular twice the real off-diagonal is at least −δ and twice the imaginary part has magnitude at most δ. At coincidence take e=0.

## CL2062C · PROVED · A dimension-independent perturbation
For frequency pair 0≤u<t≤1 the coordinate β at signed delay x is averaged from
    [cos(xu)−cos(xt)]/[cos u−cos t]
with positive normalized weights independent of x. The paired α is cos(xu)−β cos u before averaging. At |x|≤1 the denominator is at least (5/6)∫_u^t s ds. For derivative order n≥2 the numerator after differentiation in x is the difference at u,t of sⁿ cos(xs+nπ/2), whose derivative in s has magnitude at most (n+1)s. For n=1 use |sin(xs)+xs cos(xs)|≤2s. Thus the first derivatives of α,β are bounded by 3.4,2.4 respectively. Higher derivatives are bounded by 1+1.2(n+1)≤2·3ⁿ.
At order n, apply the common recombiner to the splitter column times that derivative, then multiply each output by its own signed clock displacement to power n divided by n!. The column norm is bounded by the scalar derivative cap times rⁿ/n!, r=.006, by contraction. This avoids a factor growing with port count. The Taylor remainder from order two onward per column is at most 2(3r)²/[2(1−r)] by the ratio test. The two column bounds in quadrature give B. These are absolute series bounds on real segments inside [−1,1].

## CL2062D · PROVED · Quantum information in the two-column Gram
Let s=‖w‖², p=b+s, d=s' at frozen controls. CC2055B's quantum score calculation depends only on bI+ww* and its derivative. It remains valid after unequal-clock capture since no implementation of the score is required for the upper bound. The squared bright-dark tangent equals
    ‖w‖²‖w'‖²−|〈w,w'〉|²=det(T)|det[W,W']|².
The latter endpoint determinant squared equals M²+G² since the derivative of WW* is traceless with diagonal ±H and off-diagonal G±iE, and its determinant is −|det[W,W']|². Hence
    Q=d²/[p(1−p)]+4 det(T)(M²+G²)/[2bj+(1−2b)s].
At zero amplitude both terms vanish. This includes any single-shot measurement on the captured outputs, with no access to discarded signals or the source.

## CL2062E · PROVED · Scalar relaxation
For τ>0 set x=|T₁₁−T₂₂|/τ. Positive semidefiniteness gives 4 det(T)≤τ²(1−x²) and 2|T₁₂|≤τ. TC2059H gives M>.0171, |H|≤.0092, |G|≤.0008, so
    |d|/M ≤ τ(.54x+.047)+δ,   (M²+G²)/M²≤1.003.
Here the imaginary off-diagonal contribution uses |E|≤M. The nonnegative real endpoint cross coefficient C≤.193435, |B|≤.014 and |Z|≤.041 imply
    τ(.193429−.041x)−.208δ ≤ s ≤ .387τ.
The upper bound follows from the endpoint column norm squared 2V. Thus p<1/2, and inserting the lower s in both denominators of D is safe even where negative, since b minus .208δ stays positive.
On each interval [i/1000,(i+1)/1000] use the upper x in the slope and lower s, the lower x in 1−x². The resulting bound is convex in τ. Indeed 1/[p(1−p)]=1/p+1/(1−p), so each term is an affine square divided by a positive affine function. Only τ=0 and τ=(1+e)² must be checked. The certificate H yields A. A first attempt to prove monotonicity failed its sufficient derivative test near zero trace. Convexity handles both boundaries.

## CL2062F · PROVED · The cost saving vanishes quadratically
For DL2061E fix 0<m≤.08, endpoint delays, retained clocks 0,h and omitted clock zero. Let c(h) be the minimum mass for exactly the two retained complex amplitudes with those clocks. As h decreases to zero,
    1−c(h)=Θ_m(h²).
In DL2061A notation f_h(d) interpolates 1,−1 at delays 0,1. Its coefficients are analytic near h=0 by invertibility. The function is even about h, hence ∂_d f_h(h)=0. Differentiating gives ∂_h∂_d f_h(0) at h=0 equal to −f₀''(0)≥4 because α(d)−β(d)≤1−2d² by PD2024B. Thus for some fixed interior delay the mismatch has magnitude bounded above and below by positive multiples of h by Taylor's theorem. DL2061C's explicit perturbation gives a saving at least a positive multiple of h²: both p entries are nonzero, the gap is fixed, the coordinate norms remain bounded, and each cutoff for ε is at least a constant times the mismatch.

Conversely |f_h(d)−f₀(d)|≤K h d(1−d) for a finite K by bounded mixed derivatives and vanishing at both endpoints. Also 1−|f₀|²≥1−α²−β²≥1.6d²(1−d²) by PD2024B's polynomial bound. For a feasible splitter of mass c≤1 write J for the integral of this slack against splitter mass. Applying the common f₀ to both retained rows gives output norm at most √(c−J), differing from the required unit vector by at most K h √(J/1.6) via row contraction. Thus 1≤√(c−J)+K h √(J/1.6)≤√(c(1+K²h²/1.6)). This proves the upper order even for continuous delays. Constants need not be uniform as m vanishes.

## CL2062G · NO-GO · Why preserving the two responses can fail
At θ=0 the omitted real row in F has positive excess but zero derivative. At h=0 the retained rows have nonzero opposite derivatives by their imaginary cross products and E≠0. WP2060A therefore gives strictly positive conditional information loss for fixed m. By continuity this loss stays bounded away from zero near h=0. Amplifying the retained amplitudes by the best common factor at those clocks changes their information by only O_m(h²) by F and the smooth positive cell denominators. Thus this restricted redesign loses to the triple for sufficiently small h, although the freely retuned pair wins by A. The distinction is between keeping the responses and reoptimizing them. WP2060G transfers the direct risk converse to adaptive actions satisfying A under the same resource assumptions. No finite-sample attainment or universal ceiling follows. Next test whether the Gram bound extends to separated clock groups with a small outlying component.

## CL2062H · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). Rational endpoint checks cover 1000 x intervals at each of two clock radii. Normalized upper bounds are 3.734991 and 4.274527. Constants inherit the endpoint certificate of [TC2059H](../phase-2059-trine-cost/checks/control.py). The radius is sufficient and was selected during analysis. No maximal radius or independent priority is claimed.
