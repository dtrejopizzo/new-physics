# Two carriers and a product bath return

## Record check
[Design](DESIGN.md), [sources](bibliography/), [disk](../phase-2976-hidden-counter/LAW.md), [parity](../phase-2978-local-parity/LAW.md), [ports](../phase-3019-local-transit-ports/LAW.md), [local current and delay](../phase-3020-delay-covariance/LAW.md). Reopen 3020-7 by splitting the two conditional interactions between distinguishable paths. The second carrier and the two-arm analyser change the experiment. The pulse duration, width and curvature were selected after exploring the bounds. The Fisher comparison is a post-design consequence.

## PT3021A · CONDITIONAL · Resource boundary
Use two disjoint copies of the signal guide, one electron per copy, each with one of the two independent equilibrium rings of 3020. Even operators on the disjoint groups act as tensor products in fixed mode order. Both signal packets use a=τ=10⁻⁵, β=6×10⁻¹¹. The first electron encodes the unknown disk z=x+iy in two equal classical blocks of opposite Bloch vectors ±(x,y,0) on rails 0,1. The second starts on rail 0. Both follow the same mandatory encoder and transit before access. Each rail 1 triggers its own single-line potential. Block labels do not affect dynamics. No input bypass, purification or bath observation for the signal-only comparator. Grant it every signal output including missed launches, arbitrary collective storage, known parameters and 50000 target pairs. The joint instrument instead pays 22500 reference pairs at z=1 and 27500 targets, with the two bath ports of 3020. Both spend 100000 incident signal electrons. The background electrons belong to the reset reservoirs, not this injection count. Keep the fixed nuisance rectangle and sufficient ring sizes of 2991. Use dimensionless time and energy as in 2982.

## PT3021B · PROVED · Encoding cost and projected product
Before the two launches prepare both envelopes one extra τ upstream. On the launch guides for duration τ add

    (2π/τ) sin²(πs/τ) f(x₁) f(x₂) |1><1|₁ ⊗ |−><−|₂,

where |−>=(|0>−|1>)/√2 and f is the compact plateau of 3019B translated to cover the initial paths. The first projector acts in both blocks. This bounded spatial two-body multiplier has peak below 629000 and temporal slope below 2×10¹¹. It is a finite-range interaction between two guide segments, not point contact. With the two quadratic kinetic terms it is self-adjoint on H² of the two coordinates by bounded perturbation. Its mixed spatial derivatives through order two are bounded in the weak sense, so the evolution argument of 3019B applies.

In the translated zero-curvature comparison, the pulse has area π, mapping |b,0> to |b,b> on each computational basis state by reflection. This encodes the basis label coherently. A superposition produces entanglement. The ideal spatial factors translate unchanged. With the common carrier phase removed the kinetic residual is bounded by 48β/a² by the triangle inequality. Error per branch in vector norm is at most c=2p with p=24βτ/a². Compare the exact launched system with this ideally encoded input followed by the actual two launches and transits. Subsequent unitary evolution preserves the c bound.

For rail 0 the companion stays on 0 exactly even with dispersion, so the two seas remain free in branch A. Branch B from rail 1 is within c of a product of selected branches because after the ideal encoder the two Hamiltonians act on independent systems. The first signal rail keeps A and B orthogonal. Write Ω for the two free terminal seas. The projected norm of B on Ω is at most

    v=(.032+e+p)²+c.

Indeed each selected branch after its own imperfect launch has projection norm at most .032+e+p by the single-line overlap in 2990D and vector perturbation. The orthogonal projection on the joint free state is a tensor product. This reasoning does not multiply two marginal probabilities for a common fluctuating path.

## PT3021C · PROVED · Single-line bounds and measurement
The current estimate of 3020B applies unchanged to each ring. With μ=.541×1.2², the first insertion bound is √(μ²+μ)<1.18 and the ordered double insertion costs at most 1.18(μ+2+3√μ)<6.5. Therefore set

    L=4θ×1.18/τ,  D=(8πθ×1.18+16θ²×6.5)/τ²,
    e=β(τ+a)(24/a²+8L/a+D).

Here θ is bounded above by π+.001. These are the single-ring versions of 3020C. At delay d the modulus of the change relative to the ideal terminal parity tag is bounded by 2K(τ/√2+d), K=1260, by 3020D. Averaging at mean delay a/2 and subtracting from the ideal modulus gives at least .573−Ka for the linear one-line amplitude. Retain the interval projection of 3019D, its two branch errors e+p and free-bra error p. Thus each selected/unselected interference modulus exceeds u=.573−Ka−2e−3p. For ideal encoding the joint interference modulus exceeds u² by independence. For actual encoding the matrix element changes by at most 2c as both bra and ket are unit vectors and the measured operator is contractive.

Choose σ uniformly ±1. Measure the signed first-block observable (X+σY)/√2 with its negative on the opposite block, and X on the second electron. For each observable choose an independent uniform eigenvalue label l=±1 and count the corresponding eigenspace in the output interval, with efficiency η=.997 and symmetric independent .01 flip. This grants a degenerate subspace detector for the first electron (or coherent block-conditioned sign routing to one binary detector). For click A the conditional mean observable of l(2A−1) averaged over l is η×.98 times the chosen Pauli operator times the interval effect: the constant cancels and the projector difference remains. Multiply these signs and the two recorded bath parity signs to get H. All misses are retained. Both bath bits have independent .01 flip.

The off-diagonal element of the first analyser between rail 0 and rail 1 is (1−iσ)/√2 in the positive block. Populations vanish from its expectation and the negative block sign cancels the sign of its input coherence. Thus (H,σH) has complex mean Gz with

    |G| ≥ η² .98⁴ (u²−2c)/√2.

The spatial matrix element is independent of σ, including encoder error, because the two first-electron rails are conserved until analysis. A real unit reference calibrates this fixed complex response. This assumes both common phase conventions and setting-independent effects.

## PT3021D · PROVED · Global risk and local Fisher comparison
For every disk diameter use opposite endpoint purifications as in 3019C. A reflection about Ω on the inaccessible baths of one purification yields overlap r≥1−v², real and common to both block labels. The argument holds for every orientation since the relative sign of the endpoints is opposite in each block. Thus even for N=50000 collective signal-only pairs the worst squared disk risk is at least (1−v²)^(2N). Use the thresholded ratio estimator of 3019E on the joint instrument, with g=.181, m=22500 and n=27500. Its upper bound is (2/n+2/m)/(3g/4)²+4 exp(−mg²/64).

At the center, along any diameter parametrized by t in [−1,1], the reduced signal family is the convex interpolation of its endpoints. It is a partial trace of the corresponding mixture of the two above pure vectors with weights (1±t)/2. In the normalized sum and difference basis its center is diagonal with entries (1±r)/2 and its derivative has off-diagonal entries √(1−r²)/2. The symmetric logarithmic derivative is √(1−r²) X. If r=1 there is no dependence. On N copies the sum of the individual derivatives in score form satisfies the symmetric logarithmic derivative equation by the product rule. Its second moment is N(1−r²) by centering. For any effect E the squared derivative of its probability is bounded by tr(ρE) tr(ρ S E S) by Hilbert–Schmidt Cauchy with score S. Summing or integrating yields directional information ≤2Nv², even after any collective processing.

The joint target statistic has covariance I at zero since H²=1 and σ is balanced. Its Jacobian is a rotation times |G|. By projection of the directional score onto the centered statistic, target information is at least n g² in every unit direction. The same bound survives projection off regular nuisance scores for the common gain as the target mean is identically zero there for any gain, and the references are independent. This is local Fisher information, not a bound on pointwise reconstruction away from zero.

## PT3021E · NUMERICAL · Energy and risk
[Replay](checks/control.py) and [output](experiments/control.txt) give risk above .527148 for signal only and below .008811 for the joint protocol, ratio above 59. The Fisher lower-to-upper factor exceeds 1411. The carrier per pair is 1/(2β)=25000000000/3 and the two kinetic corrections sum to less than 16. The total incident energy per pair is below 1/74 of the previous single carrier in the same units. This does not count the interaction work as incident energy. The ratio uses a changed apparatus and a different pair count. It cannot rank the old and new optimal receivers.

## PT3021F · NO-GO · Correlated paths
If selected branches share a hidden binary cause, the state sqrt(q)|free,free>+sqrt(1−q)|excited,excited> with orthogonal excitations has each marginal free probability q and joint free probability q, exceeding q² for 0<q<1. Thus identical marginal return bounds alone do not certify the squared amplitude step. Independence after ideal encoding and the explicit residual are essential.

## PT3021G · OPEN · Device
The injected energy scale remains high. The separable finite-range encoder, reset, equal capture efficiency and joint rail routing are assumptions. Test a concrete physical dispersion and interactions with absolute units. If the upstream encoder or the transit can be bypassed, the comparison class changes. Neither the global nor local advantage is universal.
