# CLOSED · A second-order count signal invisible to static charge profiles

## Record check

[769](../phase-769-axial-capacitance/FINAL-MEMO.md) cancels the second-order mixed difference of centered rigid densities. Here retain off-diagonal orbital transitions during [767](../phase-767-smooth-contact/FINAL-MEMO.md) transfer. [Search limits](bibliography/README.md), [check](checks/exchange.py), [receipt](experiments/exchange.txt). The pair, short-time lower estimate and margins were selected during analysis. No priority claim.

## ROE1 · PROVED · An equal-energy continuum test

Take two neighboring ports at pitch D, one spin-polarized electron per port, with the other ports empty. Use the ordered wedge identification with two box-plus-dot spaces. The rail kinetic and dot generators and symmetric middle-quarter pulse are those of SMC1, with no static error, identical drives, τ=TE/ℏ in [10,12], ΔT≥10000 and z=w/D in (0,.004]. The longitudinal coordinate x lies in [−1/2,1/2]. Write g=√2 cos(πx), e=√2 sin(2πx). Both are normalized positive-energy eigenmodes. Define

    A=g⊗e,   B=e⊗g,   ψ±=(A±iB)/√2.

The two endpoints have identical one-body matrices since the strings differ in two orbitals. Their initial joint position densities agree as well because the wavefunctions are real before weighting by ±i. Both strings have the same free energy 5E₁. This is a many-body phase example, not the single-electron input promise of the risk comparison.

During extraction use the exact two-position multiplication kernel in units E,

    V_z(x,y)=(1+z²(x−y)²)^(−1/2).

On a dot leg average over the symmetric dot profile of AXC1, with no off-diagonal rail-dot density matrix elements. This specifies a channel-dependent microscopic interaction, not a derivation of a dot wavefunction from a solid. For additional same-port pairs one may use (a²+z²(x−y)²)^(−1/2) with fixed a>0 and the same dot averaging. This bounded regularization acts identically as zero on the whole test sector since each total port charge is one. It does not validate a many-port bound. The kinetic domain is unchanged by the bounded potentials and pulse.

Subtract the scalar 1. With X multiplication by x on the rail and zero on the dot, and Y multiplication by x² with the dot second moment on the dot,

    V_z−I=z² V₂+R,    V₂=X⊗X−(Y⊗I+I⊗Y)/2,
    ||V_z−I||≤z²/2,   ||V₂||≤1/2,   ||R||≤3z⁴/8.

These follow from the pointwise Taylor bounds and normalized averaging. In contrast to a product of centered densities, ⟨A,V₂ B⟩=|⟨g,Xe⟩|² with ⟨g,Xe⟩=16/(9π²) by integrating the sine products. The two parity-changing factors act together.

## ROE2 · PROVED · The contrast survives actual capture

Use scaled time u in [0,1]. Let U(u) be the one-port evolution without inter-port coupling and let M be the final first-dot occupation pulled back under U(1)⊗U(1). Since e is odd it evolves freely and is never captured. Thus MB=0, while ||MA−A||≤.000702 by the projection identity and SMC3. M has zero endpoint contrast without the coupling. The interaction-picture V₂(u) obeys

    ⟨A,V₂(u)B⟩=|⟨U(u)g,X U(u)e⟩|².

The single-leg terms vanish by orthogonality. Equality of the ports cancels the complex transition phase. The integrand is nonnegative at every time, so later oscillations cannot undo its first-order integral.

During the first eighth, the integral of absolute coupling up to u is at most (π/.68)/8 since the raised cosine factor is at most one there. Starting on g, dot amplitude is bounded by the running absolute area by variation of constants in the dot equation, including its diagonal bias. Thus the **rail component** differs from free g evolution by at most half that area's square, by integrating the dot amplitude against the coupling. Since ||X||≤1/2 the transition modulus on this interval is at least

    l=16/(9π²)−[(π/.68)/8]²/4 > .096.

The first-order observable correction is i τ z² times the integral of [V₂(u),M]. Its AB entry is −i τ z² times the integral of ⟨MA,V₂(u)B⟩. The difference of expectations in ψ+ and ψ− is minus twice the imaginary part of the AB entry. Replacing MA by A costs at most .000702/2 in the integral.

For the full interaction-picture propagator W(u), ||W(u)−I||≤u τ z²/2. In the exact integrated observable derivative replace W* i[V_z(u)−I,M] W by the bare commutator. Since ||[H,M]||≤||H|| for a projection M (center it at I/2), integration costs at most (τ z²/2)² per endpoint. Dropping R costs at most 3τz⁴/8 per endpoint. Consequently the first-dot probability difference before independent attenuation satisfies

    (p+−p−)/(τz²) ≥ 2(l²/8−.000702/2)−3z²/4−τz²/2 > .0015.

The upper bound below also makes this a uniform second-order law in the dimensionless family. Terminal independent transmission q multiplies the difference by q. A diagonal mixture of A and B eliminates the sign. Any occupation-only phase model commuting with separate port reflections gives identical endpoint records. Hence a uniform fourth-order extension to these counts is ruled out. The AXC1 statement about rigid averaged capacitances remains valid.

## ROE3 · NO-GO · This fixed detector cannot resolve the sign reliably at the current budget

Reflect the first rail coordinate, acting trivially on its dot. This interchanges the endpoints, commutes with the uncoupled drive and preserves all terminal dot counts. Comparing the two endpoint laws therefore reduces to the same input with reflected versus original interaction. The pointwise difference is bounded by 2z²|xy|≤z²/2 by the derivative of (1+t)^(−1/2), also after dot averaging. Duhamel bounds final vector distance by h=τ z²/2. This bounds single-shot total variation and in particular the first-dot contrast from above.

For 100000 independently prepared copies with the same unknown sign, classical root affinity of one record is at least the absolute vector overlap by measurement Cauchy–Schwarz, hence at least 1−h²/2. Product affinity is at least (1−h²/2)^100000. The same induction works for fresh trials chosen from this bounded family by prior classical outcomes, since conditional affinities obey the same uniform bound. By Cauchy–Schwarz on sums and differences of square roots, total variation is bounded by the square root of one minus squared affinity, at most √100000 h < .031. Equal-prior success is therefore below .5155 even before additional loss. This is a ceiling on this count protocol, not on arbitrary measurements of orthogonal input states. It is not evidence for a useful gain.

The demonstration rules out replacing orbital action by a universal fourth-order remainder. It neither overturns nor proves the six-electron risk separation for the microscopic model. Next test spectral staggering or a controlled block estimate that prices resonant coherences without summing worst-case amplitudes over all trials.
