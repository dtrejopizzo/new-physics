# A finite interaction and a label-insensitive orbital effect

## Record check

12 December 2026. Read [design](DESIGN.md), [phase 027](../phase-027-memory-witness/FINAL-MEMO.md), [WM1–WM4](../phase-027-memory-witness/MOTION.md), [the prior registers](../../05-meta-and-planning/ROUTES-INDEX.md) and [context](../../01-context/RESEARCH-BRIEF.md). The [passive obstruction](PASSIVE.md) motivates changing the generator. Searched for two-electron scattering, parallel guides, momentum exchange, wave-packet collisions, on-site interactions, two-particle walks and distinguishability. The [finite-line scattering matrix](../../00-references/finite-collision/) is prior work. See [the finite-length proof](LENGTH.md) for its use. The routing, direction parity and finite-segment test below were selected after examining the infinite scattering limit. The two particles are counterpropagating. In [the quadratic benchmark](RANGE.md) the directions, band law and test port differ. See [the guide comparisons](bibliography/GUIDES.md) for prior controlled interactions on parallel chains, occupied directions and time truncation.

## GL1 · Definition · The stationary circuit

Use two carriers in otherwise empty, parallel single-mode lattice guides of equal spacing, with no exchange of particles between guides. The signal guide has a balanced path splitter into an interacting arm and a bypass. The other electron is a fresh independent reference in its own guide. The calibration consumes this extra electron. Use the same guide spectrum, interferometer, alignment, reference and one report for either hypothesis. No phase measurement of a postselected collision is allowed. Every particle may carry an arbitrary spectator Hilbert space including spin. All operations below act as identity on both internal spaces. A test with no interaction uses precisely the same resources. This depleted-band test is a different platform from the filled chiral sea of the articles. There is no identification of the two source technologies.

Measure energies from the empty band minimum in units $E_0=h/T$, $T=100$ ps. A guide has one-body energy
$$
 \epsilon(p)=2J(1-\cos p),\quad-\pi<p\le\pi,\qquad J=2,
$$
with normalized momentum measure $dp/(2\pi)$. Let $H_0$ be the sum of the two such operators. In one arm the Hamiltonian is
$$
 H=H_0+U\sum_{m=-M}^M |m,m\rangle\langle m,m|,\qquad 0<U<\infty .
$$
This is a density coupling $U n_{1m} n_{2m}$ summed on corresponding sites, with total occupations summed over labels. No spin exchange operation is assumed. On the one-in-each-guide sector the ordered two-creation isometry gives exactly this tensor model for fermions. Particle identity is respected. All these operators are bounded self-adjoint on the full two-guide space. The contact is a stipulated effective Hamiltonian. A realistic screened interaction can couple unequal sites and would need to be characterized before applying the proof.

The bypass has Hamiltonian $H_0$. Reference phases at infinity are fixed by free propagation on both arms. The interacting arm scattering operator S exists, is unitary and commutes with total free energy by the trace-class scattering theorem since the perturbation is finite rank and $H_0$ is purely absolutely continuous. For the latter, single-particle spectral densities follow by change of variables off the band extrema and extend by density, and the sum has the same property by convolution. Bound states of H do not remove weight from the asymptotic scattering operator. See [sources](../../00-references/finite-collision/) for the scattering hypotheses. This argument gives no finite completion time. Apply the trace-class argument on the orbital space first. For infinite internal multiplicity, factor the two evolutions and tensor the strong limits with spectator identity by density. The full perturbation on all factors need not be trace class.

Launch the signal in the positive direction and the reference in the negative direction. Identify the two incoming orbital spaces by momentum magnitude $0<p<\pi$. A unit energy amplitude $\phi(u)$ on the [WM1 band](../phase-027-memory-witness/MOTION.md) becomes
$$
 F(p)=\sqrt{2\pi\epsilon'(p)}\,\phi(\epsilon(p)),\quad
 \phi(u)=\mathbf1_{[.05,2.05]}(u)\cos(\pi(u-1.05)/2).
$$
Set F to zero elsewhere. The reference is this mode in the opposite direction. This change of measure preserves all energy overlaps. The two incoming directions are sign promises, requiring separate path control. A coherent packet not in the target may be anywhere in the incoming half band. Calibration must check additional guides or sectors elsewhere.

## GL2 · PROVED · A readout by three binary path measurements

Let B invert **both** outgoing momenta on their full bands. Its individual factors exchange the two outgoing directions at unchanged energy. Let A exchange the entire two **orbital** lattice coordinates and leave internal factors alone. The equal hoppings and centered contact imply that S commutes with A and B, which commute with each other. On $A=-1$ the contact is identically zero, so S is exactly identity. On the incoming $(+,-)$ subspace the product $C=BA$ swaps only the two orbital magnitudes.

Use the path superposition $(|0\rangle+|1\rangle)/\sqrt2$ on the signal. Relative to the bypass the output is $(|0\rangle\Psi+|1\rangle S\Psi)/\sqrt2$. Read the path Pauli X and the two individual direction parities. Reject if their product is +1. Each parity uses a balanced coherent recombination of equal-energy leads, routing both left and right outputs to the analyzer at matched phase. X and the direction parity on the signal commute and are measured by the tensor product of two Hadamard matrices on its four leads. The reference needs a two-lead Hadamard. The port decision uses the two electrons jointly with all outputs retained. It requires separate incoming and outgoing routing without feedback into the collision and phase coherence over the full occupied output band. A one-sided port current or a time stamp is insufficient for this prescription.

For the pure incoming vector the rejection is
$$
 q=\tfrac12(1+\operatorname{Re}\langle\Psi,B S\Psi\rangle).
$$
This is the Born rule for the parity product. The linear probability extends to density operators and spectators. Both B and the path mixers conserve asymptotic energy. The interaction changes individual energies and violates the independent label-dependent phase symmetry of GD1.

## GL3 · PROVED · The one-sided guarantee survives truncation

Write $W_\pm=(I\pm A)/\sqrt2$ restricted to incoming $(+,-)$. Their ranges are orthogonal and they are isometries because A takes this quadrant to a disjoint one. For $C=c=\pm1$, the parity B acts on $W_+\Psi$ by c and on $W_-\Psi$ by $-c$. Since S is free on the minus subspace, the effect on the incoming magnitude variables is
$$
 B_0=W_+^\dagger\frac{2I+S+S^\dagger}{4}W_+,\qquad
 Q\big|_{C=+1}=B_0/2,\qquad Q\big|_{C=-1}=I-B_0/2 .
$$
Indeed $\operatorname{Re}\langle\Psi,B S\Psi\rangle=c(\operatorname{Re}\langle W_+\Psi,S W_+\Psi\rangle-1)/2$. There are no cross terms between C sectors. No assumption of conserved total momentum or perfectly reflected particles entered. Since $0\le B_0\le I$, $Q\ge (I-C)/4$. With the independent reference F, tracing over its orbital gives the effective rejection effect
$$
 \boxed{Q_F\ \succeq\ \tfrac14 (I-|F\rangle\langle F|)\otimes I_{\rm internal}.}
$$
The partial matrix element of C is precisely the reference projector. Equality on a particular input requires zero $B_0$ on its symmetric component and identity $B_0$ on its antisymmetric component. For a fixed normalized target the rejection probability is exactly
$$
 q_0=\tfrac12\left\|\frac{I+S}{2}\,W_+(F\otimes F)\right\|^2 .
$$
Thus only **one known two-body wave** needs an upper certificate. For a packet orthogonal to F the ideal rejection is at least 1/4. For a correlated signal the bound is one quarter of its reduced orbital leakage. For an untranslated target with an extra orthogonal internal label the same $q_0$ applies. With $U=0$ one gets $q=1/2$ for every input, including the target. This control rules out attributing selectivity to the extra direction measurements alone.

This is a one-sided calibration of the rejection effect. It need not approximate half the orbital complement in operator norm. A finite aperture may reject a late packet more often. The [length certificate](LENGTH.md) makes $q_0$ small, and the [finite decision](TRIAL.md) uses the correct coefficient for the lower bound. The guarantee requires exact symmetry or a calibrated approximation. A detector that couples to a proposed extra label differently can again confound internal and orbital distinctions.
