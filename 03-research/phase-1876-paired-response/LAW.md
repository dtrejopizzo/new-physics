# Exact limit of the summed response test
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MR1874B](../phase-1874-modular-test/LAW.md), [CR1875A–C](../phase-1875-centered-response/LAW.md).

## PR1876A · PROVED · Reduction and upper certificate
Use the same finite d=n+1≥3 and strict low budgets as CR1875. Write a=1/d, V=1−a, c=z(1−r)/g and A=(1−z)/β. Suppose a sequence of faithful normal stars approaches the harmonic upper bound and retains full reoptimized regular classifier success in some free ultralimit.

Take the even measure τ of mass V and odd imbalance x of CR1875B. Put y=−dθ/dτ, even and real by reflection and the commutator equation (at zero use Hermiticity). The exact summed constraints imply

    |x|≤1,     y sinh(λ/2)=c x,     ∫ y²/(1−x²) dτ ≤ V,
    P(t)=a−∫ y cos(tλ) dτ ∈ [0,1],    A+a=∫ y cosh(λ/2) dτ.

Here P(t) is the overlap of the translated classifier with the dominated functionals, positive and at most one by their total mass. The last identity follows from the shifted response including the centering atom. The cost forces y=0 on singular sectors, hence |x|=1 cannot have positive mass. All statements use the summed data only.

Put u=y²/(1−x²). For 0<w≤1 the pointwise bound is

    y cosh(λ/2) − (1−w)y ≤ c + w²u/(4c).

For y≤0 the left side is nonpositive. Otherwise y cosh(λ/2)=√(c²x²+y²). If u≤c² this root is at most c. If u>c² it is √(c²+(1−c²/u)y²), a convex function of y on [0,√u]. After subtracting the linear term its maximum is at an endpoint, hence at most max(c,w√u). Complete the square to bound the latter. The inequality is strict wherever x≠0: in the last case the argument is interior and strictly convex, and in the small-cost case positive u gives positive slack.

Integrating and using P(0)≥0 yields A≤Vc+Vw²/(4c)−aw. Equality requires x=0 almost everywhere, which would imply A=−P(0)≤0. Choosing w=min(1,2c/n) therefore gives

    A < D(c) = c(n−1)/n                    for c≤n/2,
               V(c+1/(4c))−a               for c≥n/2.

## PR1876B · PROVED · Sharpness for the scalar constraints
Fix c>0 and the optimizing w. Let h=2c/w≥n, p=V/h². Concentrate mass p at zero, the remaining V−p equally at ±2s with s tending to infinity. On the pair put x=±(1−exp(−s)), y=c|x|/sinh s. At zero put x=0, y=h−exp(−s/2). Then the pair cost is O(exp(−s)) and its overlap contribution is O(exp(−s)), by the exponential definition of sinh. The slack at zero is of order exp(−s/2) for both constraints since ph²=V and ph≤a. Thus for all sufficiently large s the cost is at most V and 0≤P(t)≤1 uniformly (the oscillation has amplitude at most (V−p)y on the pair). The objective A tends to

    ph + (V−p)c − a = D(c).

The same supremum holds if the scalar response must remain a probability at every time. Every intermediate 0<A<D(c) is feasible in this relaxation by mixing a sufficiently good example with the zero-frequency measure of mass V and x=y=0 there (objective −a). At the shared zero atom average y by its masses, using convexity of its squared cost. This is a sharp obstruction to resolving the rest of the interval using only these scalar inequalities. Neither the mixing nor the atoms provide a star or a representation of the classifier algebra.

## PR1876C · PROVED · Consequence for all finite counts
D(c) is strictly smaller than the disk bound B(c) in CR1875C. For c≤n/2 compare (n−1)/n with √((n−1)/(n+1)) by squaring. On [n/2,√(n²−1)] the difference D−B is convex and negative at both endpoints. At the right endpoint and beyond use c+1/(4c)<√(1+c²), valid by squaring for c²>1/8. Thus every old interior crossing is strictly improved. The inequality A≥D(c) excludes full regular success even with scale-dependent reoptimization in the order of CR1875A. It also excludes uniform bottom continuity and tight relative score laws by MR1874C's argument. This applies to type III as well as finite inputs.

At d=3, m=1, L=1/2, M=3/2, T=55/28 one gets z=22/25, β=13/50, c=44/51 and A=6/13. Indeed A/c=153/286 lies between 1/2 and 1/√3 since 306>286 and 3·153²<286². The disk admits this ratio while the paired test excludes it. At z=1 one has A=0 and D(c)>0. The remaining interval requires more than the summed constraints. No existence of approaching many-direction sequences follows.
