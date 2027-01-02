# Observable delay and finite launch energy

## Record check
[Design](DESIGN.md), [sources](bibliography/), [local guides](../phase-3019-local-transit-ports/LAW.md), [insertion argument](../phase-2991-transit-energy/LAW.md), [characteristics](../phase-2990-static-transit/LAW.md), [overlapping contacts](../phase-2988-overlapping-array/LAW.md), [ring dynamics](../phase-2982-kinetic-pulse/LAW.md). Reopen 3019-7 by bounding a measured delay rather than the derivative of the complete state. Numerical parameters chosen after deriving the estimates.

## DC3020A · CONDITIONAL · Fixed access
Keep 3019A including the identical two independent rings, fresh zero-temperature resets, finite guides of duration τ=10⁻⁵, compact sine-squared launch χ and access only downstream of the imposed transit. Change width a to τ/4 and signal curvature β to 4×10⁻¹³. These are dimensionless designs, with no assertion that an electron band realizes β. The two bath pulses along a linear characteristic finish together, between τ and τ+a. Both parity readouts start at τ+a. Use w≤.541, |θ−π|≤.001 and the original smooth potential profile f supported on the unit interval with slope ≤200. The ring must contain the interval and both rims below.

## DC3020B · PROVED · A volume-independent local current estimate
Follow one occupied plane wave ψ scaled by the square root of ring length, of momentum |k|≤πw. During its pulse use a Lipschitz cutoff g equal to one on the unit interval and declining linearly to zero over rims of length l=.16. Put s=||g||₂=√(1+2l/3), M=sup ||gψ||₂ through the pulse. Free waiting before the pulse changes only the initial global phase.

Differentiate the driven equation in space. The spatial derivative of the potential has time-integrated peak ≤200θ. Variation of constants on the initial derivative, or on (∂−ik)ψ with zero initial value, gives ||(∂−ik)ψ||₂≤200θ M. To bound the actual local gradient also on the rims, write ψ=ψ_free+u. Under the driven propagator the differentiated difference ∂u has source terms from the potential derivative times ψ and the potential times ∂ψ_free. The latter has integrated norm at most θ|k| since |ψ_free|=1 on a unit support. The local gradient bound is |k|(√(1+2l)+θ)+200θ M.

The continuity equation for −∂² gives |d||gψ||₂/dt|≤(2/l)||1_supp(g)∂ψ||₂ by integration by parts and Cauchy (regularize the square root at zero). Consequently

    M ≤ s+(2τ/l)(πw(√(1+2l)+θ)+200θ M).

The replay shows M<1.2. This argument uses the fixed H² domain on every finite ring and is uniform in ring length.

For the joint Slater determinant the expected count on both unit intervals is then ≤μ=2w(1.2)². For the summed profile operator F of 2991B the first insertion has norm ≤√(μ²+μ)<2 by the Slater variance formula. On the vacuum plus one particle-hole pair relative to the evolved determinant the next insertion costs at most μ+2+3√μ: the scalar part is ≤μ, each diagonal block costs at most one, and the off-diagonal Hilbert–Schmidt norm is ≤√μ. Exterior multiplication on both factors gives at most twice that norm on a single pair, while contraction costs at most once. One-body propagation preserves excitation order relative to the transported determinant. Thus two ordered insertions cost less than 15.

## DC3020C · PROVED · Curvature
As in 2991C differentiate the conditional bath propagation with respect to the initial packet coordinate. The integrated absolute first and second spatial derivatives of the scalar pulse are at most 4θ/τ and 8πθ/τ². The two possible first-derivative insertions give a factor two canceled by the ordered simplex. Therefore derivative norm bounds and the full vector error are

    L=8θ/τ,   D=(16πθ+240θ²)/τ²,
    e=β(τ+a)(24/a²+8L/a+D).

Indeed the comparison path in translated coordinates is χ times this bath vector, so kinetic Duhamel uses the product rule with ||χ'||<4/a and ||χ''||<24/a². The common carrier phase is removed on both paths. The unselected path obeys the same upper bound. Both guide transfers retain individual error p=24βτ/a² on the specified packet. As in 3019C the projected bath amplitude obeys v≤.032²+e+p. Every complete linear pulse has the same vacuum overlap because the initial sea is stationary.

## DC3020D · PROVED · Delay costs the readout frequency
Let z₀ be the complex one-line transition between free and driven trajectories at the end of a pulse with the ideal parity of the fixed cubic-ramped mode of width .025. Remove the free sea phase. The pre-motion bound of 2988C,E gives in the limit

    |z₀| ≥ .741−2(.146)²−2(.775)(.475)(.146).

Use the strict slack in the replay for sufficiently large rings. For an extra delay d in [0,a] after pulse completion the unselected bra and selected ket propagate freely for d. The earlier starting time contributes only the common sea phase, so the observable is conjugated by free evolution. The actual contact vector differs up to phase from the ideal at capture start by at most τK/√2 with K=1260 by 2988C, including empty memory components. Conjugating the ideal mode by free motion changes it by at most dK by the spectral theorem and the H² bound on the mode. For unit vectors u,v the difference of number operators has norm √(1−|⟨u,v⟩|²): diagonalize the rank-two difference of projections with opposite eigenvalues and take occupation sums. Hence the parity difference is at most twice the mode distance. The delayed complex transition z_d satisfies

    |z_d−z₀| ≤ r(d)=2K(τ/√2+d).

This estimate uses both phases, not just two separate lower bounds on moduli. Rotate by the fixed argument of z₀ for analysis only. With ρ=|z₀| and r≤ρ/2, Re[(ρ+x+iy)²]≥(ρ−r)² on x²+y²≤r², by minimizing ρ²+2ρx+2x²−r² over |x|≤r. The two lines are identical and independent given the initial coordinate, so their product is z_d². Averaging the real part with density |χ|², whose mean delay is a/2, gives by Jensen a lower bound (.573−Ka)² on the absolute averaged product. No measured delay or phase correction is used. The 3019 interval argument subtracts 2e+3p. This replaces the initial whole-state delay charge La, which exceeds one here.

## DC3020E · NUMERICAL · Cost and risk
[Exact replay](checks/control.py) and [output](experiments/control.txt). Use 3019E with the same 45000 references and 55000 targets, g=.1075 below the certified response and the same comparator. The first conservative trial g=.106 gave only a rounded guarantee of 50 and was replaced using the available gain slack. The recorded endpoint lower bound and ratio-estimator upper bound apply throughout the continuous disk as minimax comparisons. The carrier 1/(4β) is 625000000000 in units E₀, a factor 40000000 smaller than 3019. The real-envelope kinetic correction 4βπ²/(3a²) is below one. This compares two sufficient carrier choices, not minima or total apparatus energy.

## DC3020F · NO-GO · Nonuniformity
The delay argument requires a readout orbit bound. On a periodic line take the equal superposition of the momentum-zero orbital and a momentum-k orbital. At delay π/k² the new vector is orthogonal to its initial value. The parity difference has norm two for arbitrarily small delays as k grows. Thus small delay alone cannot give uniform parity stability over unrestricted modes.

## DC3020G · OPEN · Remaining cost
Even after this reduction the carrier is extreme. Determine whether an exact scattering or energy-conservation argument can replace vector error by a selective bound on the bath return. A physical access test must also specify realizable dispersion, pulse strength, bath temperature and resets.
