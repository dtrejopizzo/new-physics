# CLOSED · Resonant scalar gates with a finite propagation bound
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1518-4. Momentum, potential design, packet length and thresholds are post-design. Keep the routing, capped count, register preparation, ideal signal transfer and readouts of [1518](../phase-1518-local-accumulator/FINAL-MEMO.md). Change the scalar profiles, including their dependence on the pointer site. ℏ and mass equal one; each of two successive interaction cells has length one.

## RP1519A · PROVED · Wrapped resonance
Fix k=8π. For target phase exp(−iα), 0≤α<2π, choose width b=(6π+α)/k≤1, interior momentum h=6π/b and height V=(k²−h²)/2. This gives 0≤V≤7k²/32. Use a rectangle at the left of the cell and zero elsewhere. The stationary solution inside propagates its value and derivative through six half wavelengths, hence the transfer across the rectangle is identity. Relative to free propagation the transmitted amplitude is exp(−ikb)=exp(−iα), with no reflection. In the first cell use α=θ when the chosen signal site is occupied and zero otherwise. In the second use α=jθ modulo 2π on pointer route A for pointer site j, otherwise zero. Each is a sum of finite-range lead densities times localized occupations. This demands individually tuned site profiles, not a single potential scaled linearly in j. The bounded real step potentials preserve the self-adjoint H² domains and nonnegativity of 1518 B. There is no delta interaction at a step.

## RP1519B · PROVED · Uniform control away from the central momentum
For |p−k|≤.1 propagate the column (ψ,ψ'/p) on [0,2] by M with generator [[0,p],[−p+2V/p,0]]. On a constant segment the transfer is a rotation conjugated by diagonal scaling, of norm at most p/sqrt(p²−2V)≤3/2. Free propagation has norm one. There are at most two barriers, so every subinterval transfer has norm at most 9/4. The derivative of the generator in p has norm ≤2. Inserting this derivative in the propagation integral bounds the norm of the transfer derivative by 2·2·(9/4)²<21. In fact at any insertion point at most one barrier is split into two. The product of the two transfer norms is then at most (3/2)³, giving the sharper derivative bound 13.5 used below.

Use the constant orthonormal basis (1,±i)/√2. The full transfer entries a,b,c,d in that basis have determinant one and |d|≥1 (real transfer of determinant one gives d=conjugate(a), c=conjugate(b)). A left incident wave with amplitude one has reflection r=−c/d and transmission t=exp(−2ip)/d. Since c(k)=0, for x=p−k,

    |r|≤14|x|,     |t−t(k)|≤16|x|.

For 0≤y≤2 let ψ_p(y) denote the full left incident solution. Applying the partial transfer to the incoming column plus reflection gives

    |ψ_p(y)−ψ_k(y) exp(ixy)| ≤ √2 [14+(9/4)14+2(9/4)] |x| ≤71 |x|.

Here |ψ_k|≤4. Outside, ψ_p is exp(ipy)+r exp(−ipy) to the left and t exp(ipy) to the right. These estimates include multiple reflections.

## RP1519C · PROVED · Finite-time preparation
Let L=300000, u(y)=sqrt(2/3)(1−cos(2πy)) on [0,1] and zero outside. It has unit norm, ||u'||≤4, ||u''||≤40. Start with the free packet built at time zero from L^(−1/2)u(y/L) exp(iky), spectrally cut to |p−k|≤.1 and renormalized. Prepare its free backward evolution at time −2L/k and compare at time 2L/k with its free evolution times t(k). Thus the actual incoming state has strictly positive momentum, with finite spatial tails.

The removed norm is at most 4000/L² by the second derivative bound and Plancherel. The normalized cut differs by ≤8000/L² and its momentum deviation RMS about k is ≤4.01/L. Write F_s for this free cut packet at time s. At either endpoint it differs from rigid free translation of the uncut envelope with carrier phase by at most

    h0=8000/L²+40/(kL),

using |exp(−is x²/2)−1|≤|s|x²/2. The translated support is wholly left initially and wholly right finally. In particular the initial RMS about the central energy k²/2 is bounded by (k+.05)4.01/L for the free Hamiltonian. The actual extra initial potential energy is at most (7k²/32) h0².

Form the exact solution by replacing plane waves in F_s by ψ_p with the same Fourier amplitudes and time factors. Compact momentum support gives differentiability in time in L² by the exterior Fourier formulas and bounded interior solutions; matching both traces gives global H² membership and the Schrödinger equation. No completeness assumption for scattering states is needed. Compare it to F_s initially and t(k) F_s finally. On both exterior half-lines combined the reflection and transmission deviations cost ≤30·4.01/L by Plancherel, and the wrong-side free tail costs ≤2h0. Inside [0,2] subtract ψ_k(y) exp(−iky) F_s(y). The B bound and Cauchy–Schwarz cost at most 71 sqrt(.4/(2π))·4.01/L in L². The remaining interior difference costs ≤5h0. By unitarity the net error is therefore at most

    2[(30+71·.26)4.01/L+7h0] < ε=.0014.

This is a uniform vector error on the control sectors, including arbitrary superpositions by orthogonality. The price is duration 4L/k and a spatial envelope of length L. These are constructive sufficiency estimates, not lower bounds.

## RP1519D · PROVED · Risk transfer using only the varying coherence
For fixed labels, count K and routes, let ξ_0,ξ_1 be the outgoing normalized carrier and pointer vectors conditioned on the signal site bit. Each differs from its ideal counterpart by ≤Kε by telescoping. Conditional phase corrections after the pointer POVM multiply the signal off-diagonal by a matrix element between these vectors of a contraction (the POVM moment times the parity sign). The change in multiplier is therefore ≤2Kε. Diagonal populations are fixed. This argument avoids charging a full trace distance against a large inverse score. After correction and frame-averaged capture the state is still the 1471 disk with an attenuated and rotated harmonic. Thus the same 112 second moment bound applies. The correction can be implemented as a conditional orbital rotation before analysis after collection, since the averaged channel is phase covariant.

Use the known ideal gain c of 1518 A, ≥cos(π/17) exp(−.96). With N=100000, corrected risk is ≤[112/N+(6.4ε)²]/c² < .0086. For the matched timing arm with no pointer coupling, the fair labels 0,π have averaged overlap modulus ≤2ε by C. The 1518 D lower bound 4/[24+N L_info (exp(−3.2)+4ε²)] remains above .0113 with L_info=(1+1/(1−(25/56)²))/28. This grants timing metadata but no transmitted waveform or angle labels. It is a model comparison, not a device demonstration.

## Decision
Carrier momentum times cell length is now 8π in units of ℏ. With physical cell length ℓ and mass M the central energy is ℏ²k²/(2Mℓ²), and elapsed time is 4LMℓ²/(ℏk). Reducing the energy by increasing ℓ lengthens the required storage. Next test whether packet length and coherence time can be reduced by exploiting cancellation of first-order scattering errors after tracing the leads. Priority, fabrication tolerance and all gates remain open.
