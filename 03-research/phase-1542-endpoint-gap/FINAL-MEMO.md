# CLOSED · Endpoint geometry protects the full-period crossing
## Record check
[Screen](bibliography/). DERIVED. Reopen [1541 D](../phase-1541-commutator/FINAL-MEMO.md) for the physical target. The Fourier-grid bound, quaternion clock and constants are post-design. Use the same unit interval I centered at zero, single pulse and drift-free Hamiltonian. Set b₀=2π, b=b₀+ε, 0≤ε≤1/125, a=arccos(−1/4)/2<1. Use [1538](../phase-1538-switch-cap/FINAL-MEMO.md) caps with ∫E>a. At equality [1539 C](../phase-1539-spectral-price/FINAL-MEMO.md) already applies. Write Q_b for the dimensionless out-of-band form.

## EG1542A · PROVED · Uniform coercivity without prolate tables
For every scalar input h on I,

    Q_b(h) ≥ (γ−ε/π) ||h||²₂,     γ=(1−2(1+√13)/(3π))/2.

At b₀ partition frequencies into grids θ+2πZ, θ in (−π,π). Each grid is an orthonormal Fourier basis on I by modulation. For 0<θ<π the in-band pair is θ,θ−2π. For θ−π the pair is θ−π,θ+π. The cross Gram matrix is (2/π) times [[1,1],[1,−1/3]], of norm 1−2γ. The sum of their projection energies is at most (2−2γ)||h||² by the four-column Gram bound (identity diagonal blocks, off-diagonal norm 1−2γ). Integrating over 0<θ<π with factor 1/(2π) proves the claim at b₀. The added band collects at most ε||h||²/π by Cauchy–Schwarz on the unit interval.

## EG1542B · PROVED · Physical scalar candidate across the crossing
Construct f=min(E,λ+K_b f) of area a by the contraction in 1541 C with lower clipping during iteration. Here are the changes required beyond b₀. The odd difference kernel is still nonnegative. For x,y in [0,1/2] let v=b(x+y), w=b|x−y|. If v≤4 use monotonicity of sinc through four (sin v−v cos v increases to π then decreases to a positive value at four). Otherwise w≤b−v<2.3, so sinc w≥sinc(2.3)>1/4≥sinc v. Integration by parts against the derivative of an even decreasing Lipschitz iterate vanishing at the ends thus preserves decrease of its convolution on the right. The integral of the odd difference on the positive half is at most .997634+2ε/π²<1 by 1541 C,E: the extra integral in r has length ε/2 and absolute integrand including prefactor at most 4/π². Thus the slew cap survives the iteration.

For completeness the lower clip is inactive in the final interior. Use λ=2 max E for saturation in the area interpolation since K_b E≥−(ε/π)max E by 1541 A and the kernel perturbation bound. For the selected λ, the fixed point satisfies Q_b(f)≤λa by multiplying the clipped equation by f. Hence λ≥(γ−ε/π)a by A. The nonnegative even decreasing f has K_{b₀} f≥0 by 1541 A, so λ+K_b f≥(γ−2ε/π)a>0. This also ensures envelope contact near both endpoints. The scalar comparison by the box variational inequality of 1539 B is unchanged.

## EG1542C · PROVED · A displacement penalty for every terminal phase
For an arbitrary admissible vector pulse u put

    J=∫ |u|²/f,    V= min_c ∫ |u−cf|²/f

with constant real three-vector c. These integrals are finite by envelope contact. If the measured Bloch displacement is at least 2a, then

    J−a ≥ V/3.

Indeed change clock to s=∫_{−1/2}^t f/a, giving quaternion velocity generator w=a u/f. The SU(2) propagator q on the unit three-sphere satisfies q'=w q in imaginary quaternion coordinates (identify −iσ_j with the quaternion basis). Thus ∫|q'|² ds=aJ and min_d ∫|w−d|² ds=aV. The change of variable is regular inside and w bounded for each fixed feasible envelope. Let r∈[0,π] be the spherical distance of the actual terminal quaternion from identity. The induced rotation moves a Bloch vector at most 2r, so r≥a regardless of terminal phase or lift. If r≥π/2 then aJ≥r² by length and Cauchy–Schwarz, and J−a≥(1−4a²/π²)J≥V/3.

Otherwise join the same quaternion endpoints by p(s)=exp(sd) for constant imaginary d of norm r. For h=q−p the endpoints vanish. Integration by parts using p''=−r²p and 2p·h=−|h|² gives

    aJ−r² = ∫(|h'|²−r²|h|²) ds ≥ (1−r²/π²)||h'||²₂

by the Dirichlet sine expansion on [0,1]. Also (w−d)q=h'−d h, hence √(aV)≤(1+r/π)||h'||₂. The ratio (1−r/π)/(1+r/π) is at least 1/3, proving the claim. This bound compares actual trajectories, including arbitrarily large variations.

## EG1542D · PROVED · Global optimum beyond the spectral threshold
For any cutoff k define

    L_k(u)=∫ (K_k f/f)|u|² − ⟨u,K_k u⟩.

By 1541 B applied at b₀ to the very same profile f from B, L_{b₀}≥0. The difference form has the identity

    L_b−L_{b₀} = (1/2)∬ (K_b−K_{b₀})(t,s) f(t)f(s) |u(t)/f(t)−u(s)/f(s)|² dt ds.

The kernel difference is bounded in modulus by ε/π. The weighted variance identity therefore yields L_b≥−(ε/π)aV. On the other hand 1−K_b f/f equals λ/f off contact and is at most λ/f on contact where |u|≤f. Consequently

    Q_b(u)−Q_b(f) ≥ L_b(u)+λ(J−a)
                     ≥ a V [(γ−ε/π)/3−ε/π] ≥ .000376 a V.

If V=0 then u=cf and the target forces |c|≥1, with strict cost increase unless |c|=1. Thus a fixed axis is optimal and necessary for the individual limiting displacement. The same optimum holds for the worst setting of the cost-eight design by [1538 C](../phase-1538-switch-cap/FINAL-MEMO.md), using compactness for a supremal displacement (uniformly bounded Lipschitz controls have uniformly convergent subsequences, propagators depend continuously on them by integrating the unitary difference, and Q is continuous in L²). The rim construction attains it. The negative spectral example of 1541 is therefore not a physical onset of noncommuting advantage.

## EG1542E · NUMERICAL · Arithmetic
[Enclosures](experiments/local.txt) use rational π bounds via the 1539 arctangent identity, an upper square-root bound and the 1541 derivative certificate. For the sinc signs use sin(π−2.3)≥x−x³/6 at x=3.1415−2.3 by monotonicity, and cos(4−π)≥1−(4−3.1415)²/2. Bounds are outward millionths.

## Decision
The decisive quantity is the negative part of the weighted form relative to the actual endpoint penalty. Next test a general global certificate via the control energy metric rather than incremental trace thresholds. The controller and storage model, transduction, spectral price of repeated trials and independent priority remain open. No gate closes here.
