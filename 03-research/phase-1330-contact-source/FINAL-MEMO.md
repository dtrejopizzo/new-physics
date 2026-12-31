# CLOSED · Autonomous preparation by resonant contact scattering

## Record check

[Coverage](bibliography/). JE1329D supplied an entangled input. Here the incident pair is a product in the ordered lane representation. The interaction is a specified model, not inferred from measured Coulomb parameters. Constants chosen in analysis. DERIVED, priority OPEN.

## CS1330A · PROVED · A positive local generator

In units ℏ=1 with one-particle dispersion k² take two orthogonal lanes a,b each with internal energies 0,m (m>0). One electron per lane identifies the antisymmetric sector with the ordered tensor product. Work on h=|a₀,b₁〉 and k=−|a₁,b₀〉 of JE1329C, with Pauli X exchanging these signed words and Z positive on h. Both have internal total m. Let x=(x_a−x_b)/√2 and y=(x_a+x_b)/√2. Use the free Laplacian in x,y plus m and a repulsive contact 2κδ(x)P with κ>0 and

P=(I−(X+Z)/√2)/2.

This is a rank-one projection by anticommutation. The other internal sectors evolve freely. The coupling includes resonant exchange and a differential diagonal term. It preserves the number in each lane and total internal energy. In particular the resource is a two-body interaction.

Precisely, Fourier transform y with momentum K. The relative operator acts by −∂² on H² of each half-line, with continuity and derivative jump ψ'(0+)−ψ'(0−)=2κPψ(0). Integration by parts gives the nonnegative form ∫‖ψ'‖²+2κ‖Pψ(0)‖² on H¹ (the omitted measure is dx in the integral). The adjoint has the same domain: tests off zero force the second weak derivative into L² on each half-line, hence H² there by integrating twice near the endpoint and using a smooth cutoff and Fourier transform away from it. Varying the common value and left derivative independently in the boundary form forces continuity and the same jump. Piecewise compact smooth functions with prescribed jets give these variations. Thus the operator is self-adjoint. The form domain follows also by density in H¹: correct a smooth function's derivative jump with a multiple of |x| cut off in a shrinking neighborhood, of vanishing H¹ norm. The full operator is the direct integral after adding K²+m, with square-integrable fiber graph norms. Fiber resolvents at ±i are bounded by one and depend continuously on K by the resolvent identity, giving surjectivity there. This is a static contact along the entire coincidence line, not a point device confined in y.

## CS1330B · PROVED · Visibility law

For relative momentum p>0 incident from x<0 the wave is the incoming plane wave plus

r(p) exp(ip|x|)P,   r(p)=−iκ/(p+iκ)

acting on the incident internal vector. Indeed the derivative jump is 2ip r P=2κ(1+r)P. The two propagation directions combine into even and odd channels with multipliers U(p)=I+2r(p)P and I respectively. Since Re r=−|r|², U is unitary. Both conserve free energy. The packet argument below justifies the scattering interpretation for compact incident bands away from zero. Right incidence follows by reflection and finite superpositions are dense, so the isometric input-output law extends by continuity.

Write S for exchange of the two kinetic momenta. In the doublet, the balanced plus-count event compresses to (I+X⊗S)/4: reordering the two plus-port creation operators in the k alternative cancels its defining minus sign and exchanges the envelopes. The comparison score is therefore W=−X⊗S/16. In the even channel a direct multiplication using 〈h,XP h〉=−1/(2√2) and 〈h,PXP h〉=−(1−1/√2)/(2√2) gives

〈Uh,XUh〉=κ²/(p²+κ²).

The odd channel stays h and contributes zero. Thus for a normalized incident product f⊗g on h, with even kinetic projection F₊=(I+S)(f⊗g)/2, the outgoing visibility is exactly

−〈W〉 = (1/16) ∫ |F₊(K,p)|² κ²/(p²+κ²) dK dp,

using both signs of p and the orthogonal momentum change. The even weight is (1+|〈f,g〉|²)/2. At fixed packets the limit κ→∞ follows by bounded convergence. At |p|≤b the relative loss from that limit is at most b²/(κ²+b²). Hence even orthogonal incident packets can produce visibility approaching 1/32. JE1329D's overlap formula assumed unchanged factorized kinetic envelopes in the two alternatives. Scattering here correlates their directions.

## CS1330C · PROVED · Finite evolution from an exact product

Choose unit rectangular momentum amplitudes f on [1,2], g on [−2,−1], and κ=12. Then K has support of length √2 and p at each K ranges over an interval inside [√2,2√2]. The free kinetic mean is 14/3. The previous formula gives scattering visibility at least (18/19)/32.

For precision, in each K fiber superpose the waves in B with factor exp(−it(p²+K²+m))/√(2π) over this interval acting on h. Call this solution Ψ(t). The free term and the two restricted Fourier transforms of the reflected term are square integrable with two derivatives on each side by bounded spectral support. They satisfy the boundary conditions and differentiate in L², hence evolve exactly under A. At −T compare with the freely propagated incident product. The difference is the reflected correction on both half-lines. At +T compare with the free outgoing state obtained by extending the p correction to the full right-moving wave and the −p correction to the full left-moving wave. Only the wrong half of one correction differs on each side.

All these unwanted integrals have phase derivative in modulus at least |x|+2T and monotone there. Integration by parts gives norm at most 4/[√(2π)(|x|+2T)] since |r|≤1, the variation of the reciprocal phase derivative costs at most one additional inverse minimum and ∫|r'|≤√2/12. Integrating the square over both sides and K gives norm below 3/√T for each comparison. This also proves the asymptotic statements for rectangular subbands separated from zero, with band-dependent constants for other intervals.

Prepare the exact free product at −T and evolve for 2T with the static interaction. Unitarity and the two comparisons bound the final distance to the free outgoing state by 6/√T. Since ‖W‖=1/16 and W commutes with free evolution, at T=10⁶ the measured visibility exceeds 1/36. The initial product belongs to the form domain. At x=0 the same integral bound for amplitude one gives integrated squared trace at most 2/T². Thus its conserved mean total energy is at most m+14/3+48/T²<m+5, including contact energy. The [check](checks/local.py) verifies finite inequalities and scattering identities.

With vacuum scored zero, admitting this product with probability E/(m+5) for 0<E≤m+5 achieves more than E/[36(m+5)] at the finite readout. The source is autonomous. The finite-time count commutes with the free Hamiltonian but need not commute with the contact Hamiltonian. Exact conservation for the complete scattering comparison refers to the asymptotic free in/out experiment, whose score pulled back through the energy-diagonal scattering unitary commutes with the free generator. At m=L+1 the asymptotic construction retains the linear cutoff order with product incident electrons. No time or energy cost for initiating a finite measurement is claimed.

## CS1330D · NO-GO · Repulsion alone does not suffice

For a contact proportional to identity on this doublet the outgoing internal vector remains h, so the score vanishes. More generally any contact matrix commuting with X preserves the expectation of X in each propagation parity channel, initially zero. This follows by diagonalizing the contact in the X basis and using the unit-modulus scalar even multipliers. Thus even exchange-symmetric repulsive coupling can fail. The chosen real projector breaks this symmetry. The result is a statement about the specified count, not all possible measurements.

## OPEN

Replace the interaction extending along the entire coincidence line with a spatially finite coupler and quantify the energy cost of finite-time detection. The dimensionless duration is a conservative existence estimate, not a realistic shot rate.
