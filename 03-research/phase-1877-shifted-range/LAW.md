# An unsummed sign test throughout the strict low interval
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MR1874A–B](../phase-1874-modular-test/LAW.md), [CR1875A](../phase-1875-centered-response/LAW.md), [paired scalar relaxation](../phase-1876-paired-response/LAW.md), [core sign](../phase-1867-core-sign/LAW.md).

## SR1877A · PROVED · Passing the shift to the support
Assume the approaching sequence and full regular success of CR1875A, with any finite d≥3, interior error and M<T<T*. Use its regular algebra A and the normal functionals in A** from MR1874. Recall ρ=Σψ_j, ψ_j≥0, F_j=R_j/b and

    F_j(x)=ψ_j(α_{i/2}x),      F_j−F_j*=c[ρ,e_j],     c>0

on Gaussian tests for the first identity and on A** for the second. Here F_j denotes a functional. Let π,Ω,V_t be the invariant GNS representation of ρ, with normal extension π to A**. Write f for the support of ρ in A**. Real automorphisms preserve f.

We verify that both F_j and F_j* are supported on f. For a contraction x in A, represent ψ_j(α_t x) by a Fourier measure θ using the coefficient against π(x)Ω as in MR1874B. The commutator gives

    (exp(−λ/2)−exp(λ/2)) θ = c times the difference of the two cross measures

from ρ(e_j α_t x) and ρ(α_t x e_j). This follows by testing Gaussian translates and cancelling the Gaussian locally. The cross measures have variation on |λ|>R bounded in sum by twice the norm of the spectral tail of π(e_j)Ω there, by spectral Schwarz using π(x)Ω and π(x*)Ω. Thus the two exponential weights times θ have uniformly vanishing variation tails, by division outside |λ|≤1. In particular F_j(x) and F_j*(x) are the respective weighted integrals, removing Gaussian smoothing uniformly on the unit ball of A.

At each fixed Gaussian width the shifted integrals extend normally to A** by the GNS coefficient formula: the corresponding weighted Gaussian is a bounded spectral multiplier applied to π(x)Ω. Uniform convergence persists on the bidual unit ball by isometry of normal extension. If x f=0 then π(x)Ω=0, so both functionals vanish there. Taking adjoints proves the other side as well. Their commutator identity now implies f reduces e_j: on x=e_j(1−f) it gives ρ(e_j(1−f)e_j)=0. Hence (1−f)e_j f=0.

Work on f A** f, writing e_j for its compression. Here ρ is faithful. The real action is spatial and strongly continuous on bounded elements in the faithful normal representation on the range of π(f), implemented by the restricted V_t. The Gaussian shift identities persist on this corner. Indeed the fixed-width coefficient integrals just described coincide with evaluation of the normal functionals on the weak Gaussian averages by real covariance (first on A, then by normal extension using the coefficient approximants). More explicitly the unshifted Gaussian evaluation of F_j is the limit of the evaluations at widths w+ε of the shifted ψ_j formula as ε decreases to zero, by normal norm convergence of the width-ε approximants. Thus for norm-entire elements of the corner the identities follow by Gaussian removal, shifting the Gaussian contour on a bounded horizontal strip.

## SR1877B · PROVED · One analytic decision suffices for contradiction
Fix e=e_j in this corner. Write q=(1−r)² and use the pinching D of MR1874. From gY−qD(Y)=bρ we have Y/b=(ρ+(q/β)D(ρ))/g. In the density convention (aρb)(x)=ρ(bxa), direct right multiplication gives

    F_j* e = (z−1) B_j Y e/b = −u ρ e − v eρe,
    u=(1−z)r/g,     v=(1−z)(1−r+q/β)/g.

Both constants are strictly positive. Suppose e is norm-entire under the corner action. For norm-entire x the last equation and the adjoint shift give, with E=α_{−i/2}(e) and y=α_{−i/2}(x),

    (ψ_j+uρ)(E y) = −v ρ(E y E).

Indeed apply the column identity to x and shift both products in the invariant state. The imaginary translation is a bijection on entire elements, and the resulting equation is normal in y, hence holds on the whole corner by Gaussian density. E is a bounded idempotent, not presumed self-adjoint. Let p be the orthogonal projection onto its closed range. Then Ep=p and pE=E. Taking y=p yields

    0 ≤ (ψ_j+uρ)(p) = −v ρ(E) = −v ρ(e).

This excludes every positive-mass entire decision. No inverse of the reference density occurs. The argument also works if e has a bounded norm-continuous analytic continuation just on the closed strip from 0 to −i/2: apply the Gaussian shift to products by contour translation first in the interior and then by boundary continuity. In that case choose x entire so y still ranges over the entire elements.

## SR1877C · PROVED · Spectral consequence and scalar countertest
If the measure σ_j of π(e_j)Ω has compact support, choose a smooth compactly supported frequency function equal to one on that support. Its inverse Fourier kernel (with sign chosen for V_t) is integrable. Weakly averaging α_t(e_j) with this kernel gives a norm-entire element: complex translates of the kernel are integrable with locally uniform bounds for all derivatives by integration by parts on the compact frequency interval. The averaged element acts exactly like e_j on Ω by the spectral theorem. Faithfulness on the corner makes them equal. Thus every decision of positive ρ-mass has unbounded frequency support, even when just one such decision is examined.

The aggregate centered measure differs from Σσ_j only at zero. Positivity therefore excludes all compactly supported aggregate data, including every finite member of the three-atom construction and its zero-frequency mixtures in PR1876B. This applies even arbitrarily close to T* from below. It does not exclude noncompact laws or prove a uniform gap for limits of those laws. At z=1 the strict sign disappears. The conclusion concerns the limiting classifier under full regular success, not the physical frequency support of an electron pulse.
