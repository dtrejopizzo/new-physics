# Centered overlap limits the asymmetric response
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MR1874A–C](../phase-1874-modular-test/LAW.md), [binary test](../phase-1873-relative-score/LAW.md).

## CR1875A · PROVED · Reoptimized regular decisions
Keep the faithful normal star assumptions and constants of MR1874A with d≥3. Suppose C tends to kH. Fix a free ultrafilter and let m_reg denote optimal classifier success in the bidual of the regular sequence algebra there. For Gaussian modular smoothing of variance 2w write m_i(w) for the supremum on model i after smoothing the decision effects, allowing a different input classifier at every i and w. Then

    m_reg = sup_{w>0} lim_ultra m_i(w) ≤ m.

Indeed at fixed width the smoothed near-optimizers give a regular POVM by the uniform translation bound on the Gaussian kernel. Conversely regular POVMs converge uniformly in operator norm under smoothing as w decreases to zero, and MR1874A gives strong-star approximation of bidual decisions. The order of limits matters. Slicing by the independent state and lifting by identity intertwine the modular flows, so the smoothed optima are spectator invariant.

Assume m_reg=m. This alone supplies the classifier used in MR1874A, since uniform continuity of bottom functionals was only used to obtain that equality. Thus MR1874B applies, including to reoptimized classifiers. Put

    a=1/d, V=1−a, A=(1−z)/β, c=z(1−r)/g,
    I=Σ ∫ tanh(λ/4) dσ_j,   P=Σ ψ_j(e_j).

Then A=cI−P, P≥0 and I>0.

## CR1875B · PROVED · Centered disk
In the invariant GNS space write F_j for the commutant effects representing ψ_j by domination by ρ. Explicitly the forms ψ_j(x* y) on π(A)Ω are positive and sum to the inner product, hence define effects summing to identity, commuting with π(A) by multiplication. In the direct sum of d copies put

    ξ=((π(e_j)−aI)Ω)_j,   η=((F_j−aI)Ω)_j.

Here aI inside the vector definitions means a times the identity. Then ||ξ||²=V and ||η||²≤V by F_j²≤F_j. Write σ for the frequency measure of ξ and θ for the cross measure from η to ξ. Centering changes the summed measures of MR1874B only at frequency zero. In particular σ has mass V, its tanh integral is I, and θ has mass P−a. The function represented by θ is real because the commutant effects commute with all translated classifier projections. Therefore θ is its conjugate reflection. By spectral projection onto the cyclic subspace of ξ,

    θ ≪ σ,    ∫ |dθ/dσ|² dσ ≤ V.

Let σ' be the reflected measure, τ=(σ+σ')/2 and x=dσ/dτ−1. Then x is odd with |x|≤1, and h=dθ/dτ vanishes on |x|=1 by reflection. Averaging the last integral with its reflection gives

    ∫ |h|²/(1−x²) dτ ≤ V,

with zero integrand on the singular sectors. Schwarz now yields

    (P−a)² ≤ V ∫(1−x²) dτ,   I² < V ∫ x² dτ.

The strict inequality uses I>0 and |tanh(λ/4)|<1 at every finite λ, with I=∫ x tanh(λ/4) dτ. This treats the atom at zero without discarding the centered invariant component. Consequently

    I²+(P−a)² < V².

## CR1875C · PROVED · Extended exclusion
Maximizing cI−P on the closed disk cut by P≥0 gives

    B(c) = c √(V²−a²)                if c ≤ √(V²−a²)/a,
           V √(1+c²) − a             otherwise.

Indeed the unconstrained maximizing P is a−V/√(1+c²). When negative use the boundary P=0. The strict disk inequality excludes the maximum. Also B(c)<cV for c>0 since equality in the latter would need both P=0 and I=V. Hence

    A ≥ B(c)  implies  m_reg < m.

This strictly extends MR1874C for every fixed d≥3 and every interior error: at its interior crossing A=cV there is strict slack, which persists on a neighborhood by continuity. At z=1, A=0 and B(c)>0, so an interval near threshold remains undecided. No uniqueness of the revised crossing is needed.

For example take d=3, m=1, r=1/2, M=3/2, L=1/2 and T=25/13. Then H=5/2, z=20/23, β=11/46, g=45/92, A=6/11 and c=8/9. The ratio A/c=27/44 lies strictly between 1/√3 and 2/3 (3·27²=2187>1936=44² and 81<88). The old test is inconclusive and the centered test excludes regular optimal classification.

Uniform bottom continuity or tight relative log score laws would give m_reg=m by MR1874A and RS1873A. Both are excluded under the displayed test, also for type III. This is a conditional obstruction for approaching sequences. It does not imply that such sequences exist, or a common positive lower bound on m−m_reg over all ultrafilters.
