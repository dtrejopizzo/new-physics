# CLOSED · A charge pointer in the same shot

## Record check

[Coverage](bibliography/). PR1294D ruled out transfer from a visible separate monitor without coupling assumptions. Change the experiment to a relational measurement with a trusted interaction. All results DERIVED. Constants selected during analysis.

## CP1295A · PROVED · Exact simultaneous encoding

On the six-mode register Q is the upper count minus lower count. Its seven projections P_q cover all occupations including invalid rail pairs. Use one ancillary electron on seven paths indexed j=−3,...,3 with path charge J|j⟩=j|j⟩. The isometry

Vψ=Σ_q P_q ψ ⊗ |−q⟩

preserves norm by orthogonality. Register and pointer use disjoint CAR modes with even couplings and fixed pointer number. Starting at j=0, implement V using exp(i Q⊗P), where P has eigenvalues 2πk/7 in Fourier vectors with components exp(2πikj/7)/√7, k=−3,...,3. Acting on a path j it sends j to j−q modulo seven in sector q. A Fourier transform, a density interaction diagonal in the transformed paths and its inverse suffice. The interaction is a sum of products of register and pointer occupation operators. It conserves total particle number but requires a genuine two-body control.

One continuum embedding uses thirteen independent chiral lines with the same normalized positive-energy FC1287C packet and distinct capture levels. The interaction acts on stored modes. The target state is the state on the six register levels at encoding. Preparation and capture prior to encoding must be accounted for separately when attributing a witness to the incoming field. The pointer must start in the specified pure path.

During storage any Hamiltonian I⊗H_E(t)+(Q+J)⊗B(t) acts on the image as environment evolution alone, even for noncommuting bounded time-dependent bath operators and arbitrary memory across runs. Here and below suppress identity factors and use angular-frequency units. The statement follows from (Q+J)V=0 by uniqueness of evolution. Among exact charge-preserving encodings retaining each register sector and requiring the same scalar total charge on all of them, seven pointer eigenvalues are necessary: in sector q the pointer must carry that scalar minus q. This minimality does not extend to protecting only one coherence.

## CP1295B · PROVED · A Fourier readout isolates coherence under differential noise

Allow storage with joint evolution diagonal in the pointer paths, possibly implementing arbitrary register and environment dynamics conditional on each path. Require a fresh input density ρ independent of the pre-existing environment conditional on history. Input type is private and the same conditional apparatus applies to both choices. Read the pointer with effects E_t=|v_t⟩⟨v_t|/13, components (v_t)_j=exp(ijt), t=2πk/13, k=0,...,12. They sum to identity by root orthogonality. Zero-padding into thirteen paths and a discrete Fourier multiport implements this measurement. Only seven paths participate during storage. The binary score Y of a register analyzer must not use the pointer outcome. The two outputs are compatible.

For X=2Y exp(−6it), the joint expectation is exactly g z, where z=2ρ_BA from DC1290A and |g|≤1. Indeed the encoded block P_q ρ P_r has pointer factor |−q⟩⟨−r|, contributing exp(i(q−r)t)/13. Storage preserves the path labels. Fourier summation leaves q=3,r=−3, hence only the matrix unit |B⟩⟨A|. With conditional unitaries U_j, bath state σ and analyzer contraction O,

g=Tr[(O⊗I) U_{−3} (|B⟩⟨A|⊗σ) U_3*].

The trace-norm bound gives |g|≤1. The same conclusion holds with a shared dilation. No uniformity of the measured t distribution is required. This replaces the commanded random phase with a measured Fourier outcome. Differential fields affect power through g and cannot create an additive false harmonic under these hypotheses.

For example add Q⊗B_s(t)+J⊗B_p(t) to the common-field model. Conditional bath generators on encoded strings differ by 6(B_s−B_p) between the extreme sectors. If Δ=∫‖B_s−B_p‖dt, integrating the derivative of the relative propagator gives distance from identity ≤6Δ. Its real expectation is at least 1−18Δ² by the unitary squared-distance identity. Thus |g|≥|O_AB|(1−18Δ²). At |O_AB|≥.999 and Δ≤.05 this exceeds .95. This is sufficient, not necessary. A bath recording orthogonal extreme labels makes their interference disappear after tracing, showing the absence of unconditional power.

## CP1295C · PROVED · Priced implementation and calibrated test

For the encoder take generator −u(t) Q⊗P with u=(2/T)sin²(πt/T) on [0,T]. The area is one. Operator norm peak and derivative peak are 36π/(7T) and 36π²/(7T²) respectively. These exclude Fourier optics and load/unload time. If integrated operator norm errors in the joint unitary stages outside the allowed path-diagonal storage model sum to ≤1/400, the expectation of X changes by at most b=.01. Indeed the product-unitary distance is bounded by the integrated error by Duhamel and telescoping. The state trace-norm change is at most twice that distance, and the complex score operator has norm ≤2 by measurement dilation. This applies also to a perturbed pointer multiport. Constant state preparation errors must be added separately. For a pure fractional encoder area error η the sufficient tolerance is |η|≤7/(7200π) since ‖Q⊗P‖=18π/7.

Use two blocks of 9000 Slater pilots and 41000 private trials each, with science probability 1/3 and probe probability 2/3, no separate monitor. Set w to the conjugate unit direction of each pilot mean, one at zero. Over n=82000 private trials let S,C average wX times the indicators divided respectively by 1/3 and (2/3)c, c=1/4. The mean biases from zG,G are bounded by b,4b for G the average predictable wg. The residual increments for |z|≤R have modulus ≤max(6,12R). The four-tail Hoeffding argument of PR1294B at coordinate tolerance .16 for R=1 or .08 for R=.5 costs <.003 in either case. Thus report the disk |S−zC|≤.227+5b and reject the convex Gaussian null if |S|−.5|C|>.114+3b. The latter uses the independent DC1290C coherence bound. These are separate unconditional guarantees for a common repeated input and arbitrary predictable apparatus changes within the specified error model.

For power at |z|=1 assume nominal gain constant within each block of magnitude ≥.95. Pilot bias ≤.04 leaves π/8 cone failure at most 4 exp(−9000(.95·.38−.04)²/128) by SM1293C. Good pilots give |G|≥.874. Eight projections each for S,C bound their deviations from average conditional means by .10,.20 except with probability ≤16 exp(−82000·.85·.10²/72). Thus |S|−.5|C|≥.437−.11−.14=.187>.144. Total miss probability is below .01 by [exact checks](checks/local.py).

This uses 100000 joint shots and 100000 extra pointer electrons, including on pilots. It consumes 200000 separately initialized signal/probe and pointer subsystems if each is counted individually. It does not certify a budget of 100000 individual subsystem preparations. The .01 bias ceiling is a specification, not an experimentally calibrated bound.

## CP1295D · PROVED · A path error can fake the witness

Replace the encoder by a faulty map labeling solely the first rail pair, sending lower to +3 and upper to −3 on the singly occupied sector. Extend to other occupations by assigning path zero. This is an isometry by orthogonal control. Take the Slater science and conditional first-pair analyzer of PC1291A, and the ordinary Slater probe. Fourier outcomes are uniform since the labeled register sectors are orthogonal. Conditional binary means are cos(6t) and cos(6t)/4, respectively. The ideal encoder with an equal A,B science superposition and the analyzer exchanging only A and B has exactly the same joint laws. Thus arbitrary encoding errors cannot be certified from these transcripts. If the pointer result is leaked to the analyzer, the Fourier selection argument also loses its fixed observable assumption.

## OPEN

Bound or measure encoder error independently under realistic interactions. Price matched reference resources and establish what can be certified about the state prior to capture. The shared-field cancellation is a model result, without an experimental or novelty claim.
