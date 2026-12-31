# A many-direction modular escape interval
## Record check
[Design](DESIGN.md), [screen](bibliography/), [allocation](../phase-1856-star-allocation/ALLOCATION.md), [graph tests](../phase-1863-modular-defect/DEFECT.md), [rigidity](../phase-1866-many-threshold/LAW.md), [relative score law](../phase-1873-relative-score/LAW.md).

## MR1874A · PROVED · Regular limit with an optimal classifier
Take d=n+1≥2 faithful normal star directions with unrestricted quadratic reports, m=M−L>0, 0<L<nm, M<T<T*=m[2+(n−1)r]. Set

    r=√(L/(nm)), s=1+nr, H=ms²−M, k=T/(T+H), z=ks,
    β=zs−(1+nr²), g=β+(1−r)², b=mβ=(1−k)(T−M).

Suppose C tends to kH and the bottom functionals ω_j have uniformly norm-continuous orbits at zero under the common modular groups α. Take the unital C* algebra A of bounded sequences with uniformly norm-continuous orbits, under the component flows. Write ω_j,ν_j also for the ultralimits on A of bottom and common graph functionals from MD1863A, extended normally to A**. The optimal classifier mass on A** is m. Indeed Gaussian averaging the component optimal POVMs gives elements of A with success approaching m as the width decreases by the assumed continuity. Conversely any POVM in A** is a strong-star limit of POVMs from A. Approximate its square-root column by contractive columns using matrix Kaplansky density and add the positive missing mass to one effect. Thus no larger success is possible. Normality and ultraweak compactness give attainment.

For any allocation E in A** bounded below by a positive scalar, the trial k times the separate scores has limiting cost

    (1−k)²T + k² Σ ω_j(E_j⁻¹−I) ≥ kH.

For allocations in A this is the component inequality from SA1856B. For A** approximate as above after subtracting a smaller uniform floor and rescaling the remaining POVM, so inverses converge strongly. At E_j=(rI+(1−r)p_j)/s for an optimal classifier p, the chord bound forces equality. The allocation part of MT1866A applies inside A**: opposite variations give a common positive Y, strict chord equality confines its support to endpoint sectors of every p_j, and completing the orthogonal unit sectors gives a partition e_j. Thus with B_j=rI+(1−r)e_j,

    ω_j=B_j Y B_j,    Y(1)=m,    E_j=B_j/s

is an equality allocation (the last expression denotes the replaced allocation).

For Gaussian smoothings x of elements of A and all their complex translates,

    R_j(x)=(1−k)ν_j(α_{i/2}x),    R_j=(zI−B_j)Y B_j.

Indeed approximate the replaced E by uniformly invertible allocations in A. At each approximation take the graph variation along x* a_j before passing to the ultralimit. As in RS1873C the linear error is bounded by the square root of the trial excess times a fixed constant depending on x and the floor. The excess tends to zero along the approximation net. The unshifted term ω_j(x(kE_j⁻¹−I)) converges by normality and bounded strong convergence. This avoids any modular shift of an arbitrary bidual element.

## MR1874B · PROVED · A commutator sum rule
Put D(Y)=Σ e_j Y e_j. By expansion R=Σ R_j=gY−(1−r)²D(Y) is Hermitian. On A the two opposite imaginary shifts of Σν_j therefore agree on Gaussian tests. The entire periodicity argument of MD1863B gives R=(1−k)Σν_j invariant on A and hence equal as normal extensions. Put ρ=R/b, ψ_j=(1−k)ν_j/b, so Σψ_j=ρ is a state. In A**,

    (R_j−R_j*)/b = c [ρ,e_j],     c=z(1−r)/g,
    Σ R_j(e_j)/b = (z−1)/β.

Indeed D(Y) commutes with e_j. The formulas need no tracial pairing.

Use the invariant GNS space of ρ with cyclic unit vector Ω, representation π extended normally to A**, and strongly continuous implementing group V_t. Write ξ_j=π(e_j)Ω. Define σ_j by ⟨ξ_j,V_t ξ_j⟩ with Fourier convention exp(itλ). Let θ_j represent ψ_j on translates of e_j, meaning the coefficient ⟨η_j,V_t ξ_j⟩ where ψ_j(x)=⟨η_j,π(x)Ω⟩ by domination. These finite measures satisfy, with reflection denoted by a prime,

    (exp(−λ/2)−exp(λ/2)) θ_j = c (σ_j−σ_j').

To verify the sign, [ρ,e_j] evaluated at x=ρ(e_j x)−ρ(x e_j). Approximate e_j by positive contractions in A strongly-star. Test the commutator on real translates of their fixed-width Gaussian averages. On the left the two shifts insert the two exponentials against the Gaussian. On the right the two orderings give the correlation and its reflection in the limit. Vector convergence permits passage under all shifted Gaussian integrals. Fourier uniqueness and local Gaussian cancellation give the identity. In particular the same approximation gives

    Re R_j(e_j)/b = ∫ cosh(λ/2) dθ_j.

Here one first keeps the Gaussian, then removes it. For fixed width the smoothed left side converges under the approximation because R_j on A is a shifted Gaussian functional when tested after smoothing. To identify its zero-width limit on e_j, note that the commutator identity makes both exponentially weighted θ_j finite away from zero and hence everywhere. More explicitly, for arbitrary self-adjoint contractions x in A the same Fourier identity uses the two cross measures between ξ_j and π(x)Ω instead of σ_j and its reflection. Their total variations are bounded by 2||ξ_j|| in sum. For |λ|≥1 division by the exponential difference bounds the weighted tail by a constant times those cross tails. The cross tails tend uniformly to zero by spectral Schwarz using the fixed vector ξ_j. Thus the Gaussian removal is uniform in x. Normality now allows passage to e_j. This argument does not require continuity of the action on all of A**.

Subtract θ_j(total)=ψ_j(e_j)≥0 and use (cosh(u)−1)/sinh(u)=tanh(u/2). Summing yields

    (z−1)/β = Σ ψ_j(e_j) − c Σ ∫ tanh(λ/4) dσ_j.

The last sum of integrals is strictly less than 1−1/d. Indeed total mass is one, the zero atoms include Σ |⟨Ω,ξ_j⟩|²≥1/d, and tanh is strictly below one at all finite frequencies. If no mass remains the strict bound holds directly.

## MR1874C · PROVED · Escape interval
Consequently uniform regularity is impossible whenever

    (1−z)g ≥ (1−1/d) z(1−r)β.

This includes a nonempty interval immediately above M for every fixed interior error: z increases from (1+nr²)/s<1, β starts at zero and g starts positive. The equivalent comparison (1−z)/z ≥ (1−1/d)(1−r)β/g has strictly decreasing left side and increasing right side, giving a unique crossing before T*. At the crossing the strict spectral bound still excludes regularity. Above it this argument gives no verdict. For d=2 the sharper RS1873C covers all strict low budgets.

By RS1873A summed over d labels the relative log score law is spectator invariant, has exponential moment (T−M)/M and cannot have any tight subsequence in the indicated interval. This includes type III inputs. Escape alone remains insufficient: use two equal scalar flags with bottom masses m/2 on one label and L/(2n) on every other label per flag. Use ratios ε and 2(T−M)/M−ε respectively as in RS1873D. Half the law escapes but the bottom orbits are constant. No existence of approaching models for d≥3 is inferred.
