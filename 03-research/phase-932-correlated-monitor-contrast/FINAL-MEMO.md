# CLOSED · Correlations as a phase reference with blind marginals

## Record check

[930](../phase-930-noisy-environment-monitor/) and [931](../phase-931-causal-monitor-lags/) assume individually visible tags. Compare [621](../phase-621-same-state-saturation/) on a separate Bell and information task. Here the score uses a uniform continuous phase, all loss events and an arbitrary joint POVM. [Search](bibliography/), [control](checks/contrast.py), [receipt](experiments/contrast.txt). No priority claim.

## CMGX1 · PROVED · Exact phase score

Use two distinguishable rail groups A,B with exactly one electron each, occupation basis 0,1 in each group. Use ordered creation by group. All local qubit operations are even. Fix both reduced states I/2; then the four-mode one-body matrix is I/2 because intergroup hopping leaves this sector. The joint state τ is independent of the pilot. Each tag undergoes diag(1,exp(iφ)). A third electron in distinct rails has surviving path vector

    (√η |T⟩ + exp(i(θ+φ)) |BYP⟩)/√2

and orthogonal vacuum probability (1−η)/2. Here η in (0,1] is a calibrated signal transmission, θ is the unknown signal phase and φ a uniform nuisance independent of uniform θ. This is an interferometric task, not inference of an absolute electron phase. Optimize E cos(estimate−θ), including misses. Equivalently take worst φ at uniform θ, since the averaged optimum below can be chosen invariant under the common rotation.

Let Π_j project onto j occupied 1-rails of the two tags and F=Σ_(j=0,1) Π_j τ Π_(j+1). The θ Fourier coefficient multiplying exp(iθ) after φ averaging is H=(√η/2)|BYP⟩⟨T| ⊗ F. The exact optimum is

    S(τ)=||H||₁=√η ||F||₁/2.

Indeed the score is Re Tr(H ∫ exp(−it) E(dt)) for estimate POVM E. The first moment is a contraction by Cauchy–Schwarz applied to positive effects and normalization. For H=V|H|, use density (I+exp(it)V*+exp(−it)V)/(2π). It is positive since V maps orthogonal input to output sectors with norm one, and integrates to identity. V preserves total nuisance charge since H does. A uniform four-point phase grid gives the same first moment. The POVM only needs a single classical angle record; it can also be implemented by random choice between spectral measurements of V+V* and i(V*−V) with appropriate angle labels on the paired subspace, randomizing the kernel. Equivalently use the displayed positive effects directly. All commute with total electron number.

Put u=⟨(X+iY)⊗Z⟩ and w=⟨Z⊗(X+iY)⟩. Zero local transverse means imply that the two conditional off-diagonal entries for each rail have opposite signs, each of magnitude |u|/4 or |w|/4. The two rectangular blocks of F have orthogonal domains and ranges and each has one singular value √(|u|²+|w|²)/4. Consequently

    S=√η √(|u|²+|w|²)/4.

Each modulus is ≤1 by optimizing a transverse Pauli direction. For a separable state, decompose into products of Bloch vectors a,b. The triangle inequality and two-dimensional Cauchy–Schwarz give |u|+|w| ≤ average(|a_perp||b_z|+|a_z||b_perp|) ≤1. This is sharp at an equal mixture of |+⟩|0⟩ and |−⟩|1⟩, where ± are X eigenstates. The product of the two required marginals gives zero.

The state G=(|00⟩+|01⟩+|10⟩−|11⟩)/2 has both marginals I/2, XZ=ZX=YY=+1 in expectation and u=w=1. Thus the optimal separable and unrestricted scores are √η/4 and √(2η)/4. A depolarized preparation λ|G⟩⟨G|+(1−λ)I/4 exceeds the separable ceiling exactly for λ>1/√2. The ratio concerns this score, not Fisher information or percentage points of identification probability.

## CMGX2 · PROVED · What is certified

For the four-mode monitor model with no unresolved orbitals, in this fixed local charge sector any fermionic quasifree density is a product. Indeed global fixed charge forces vanishing anomalous contractions, and Wick expansion gives local count variance Tr(C_A−C_A²). Zero variance and unit trace force the local covariance to be a rank-one projector, hence the local qubit is pure and the joint density factors. The same support holds componentwise in a positive mixture by positivity of the outside projection. Thus exceeding the ceiling also excludes convex mixtures of four-mode quasifree preparations under the sector promise. With extra orbitals, for local rail readout after tracing orbitals the product conclusion for a quasifree component still holds: the two local one-particle blocks are rank-one projections, so each definite local occupied orbital forces factorization across groups, and tracing orbitals preserves separability. The phase-averaged tag density alone need not be entangled. The score uses a shared phase with the pilot.

For a separate preparation test before unknown phase rotations, use A settings X,Z and B settings (Z+X)/√2,(Z−X)/√2. The CHSH sum is √2 times the sum of XZ and ZX, giving 2√2 λ. For deterministic local signs the sum is ±2 by factoring the two B sums and differences, hence bounded by two for all local mixtures with independent setting choices. This additional test presumes calibrated local axes and no discarded events. The joint angle score alone is not a Bell test. Unrestricted classical simulation of a single joint record is never excluded.

## CMGX3 · PROVED · Causal sampling with zero single-tag visibility

Use the same depolarized G, λ>0 known, in CLMX4 of 931 with respective rotations by α=φ(−h), β=φ(−2h). The first contrast ⟨(X+iY)⊗Z⟩=λ exp(iα), while ⟨(X−iY)⊗(X+iY)⟩=λ exp(i(β−α)) since XX,XY,YX vanish and YY=λ before rotation. The pilot score of 930 is conditionally independent of the joint tag state. Randomize privately between measuring the first contrast times the pilot and measuring the second contrast. Use the signed quadrature estimates of 930 on transverse factors and double for branch selection, zero on the other branch. These bounded unbiased scores use commuting local readouts within a branch. As in CLMX4 the path averages after normalization differ in angle by O(min(Lh,Ah²)), since each phasor differs by at most that amount up to a constant and real parts stay ≥cos(Lh). The same source risk upper bound is therefore

    O(1/d + min(Lh,Ah²) + 1/(λ√(Pη)))

for small Lh and P monitored exposures, under 930's other calibration assumptions. The two tasks use different readouts. Separable preparations can also supply nonzero contrasts, so this rate alone is not an entanglement test.

## CMGX4 · PROVED · Continuum collision and positive-energy approximation

In the one-per-group sector take L²(R²) for the two orbital coordinates and the four rails. Use ℏ=1, opposite velocities ±v, v>0, H₀=v(p_x−p_y) on the Fourier multiplication domain where (k_x−k_y) times the wavefunction is square integrable. Add W(x−y)|11⟩⟨11| with W smooth nonnegative compactly supported and ∫W=2πv. This bounded real multiplication is self-adjoint as a perturbation on the same domain (the adjoint domain is unchanged by a bounded self-adjoint summand). It describes a finite-range rail-selective density interaction. Prepare independent smooth compactly supported normalized envelopes with initial x−y below the support and choose finite time T so every initial relative coordinate plus 2vT lies above it. Start the rails in |+⟩|+⟩. Along characteristics the 11 component acquires exp(−i∫₀^T W(x₀−y₀+2vs)ds)=−1. All other components translate freely. The output factors into the translated orbital and G. This linear dispersion is unbounded below.

For a semibounded variant modulate by exp(iK(x−y)), K>0, and project to k_x≥0, k_y≤0 by Q. Use H_Q=H₀ restricted to Q plus QW|11⟩⟨11|Q, with restricted multiplication domain, positive and self-adjoint by the same argument. Normalize the projected input. For the full solution ψ(t) remove the carrier and its scalar time phase. The remaining envelopes have joint gradient norm bounded by a finite constant D independent of K on [0,T], by translation and the product rule (phase derivatives bounded by T||W'||∞ per coordinate). Thus ||(1−Q)ψ(t)||≤D/K by Fourier tail integration. Project the full evolution equation: the difference from the compressed generator acting on Qψ is the forcing QW|11⟩⟨11|(1−Q)ψ. Integrating against the compressed unitary and including normalization gives final vector error ≤(2+T||W||∞)D/K for K>D. Hence rail trace distance is at most this bound. The same fixed angle POVM loses at most twice this distance in score. For any η>0 finite sufficiently large K preserves a strict gap above √η/4.

Projection may perturb the marginal promise. Apply an independent uniform random stabilizer from {I,XZ,ZX,YY} on the rails after collision, forgetting the label. It fixes G, contracts trace distance and kills every local Pauli expectation by sign cancellation, restoring exactly the required marginals. The promise is about rail data, not the full orbital density. The projected interaction is no longer strictly local in position. No fixed-energy experimental gain follows from taking K large. Next quantify the tradeoff at fixed carrier and imperfect rail isolation.

## CMGX5 · PROVED · Conditional finite-shot test (post-analysis)

For trusted independent identical preparations, exact marginal and path assumptions and a fixed G-optimal angle POVM, take η=1/4. At λ=1 the ideal score is √2/8 and every separable score is ≤1/8. If the twirled output trace error is ≤1/200, the score is still >0.165 by √2>7/5. Test whether the empirical mean exceeds 0.145 on 100000 independent shots with independent uniform phases and known target labels withheld from the estimator. Either one-sided error is ≤exp(−20): a score in [−1,1] has centered log moment generating function bounded by t²/2 because its second derivative is a tilted variance ≤1 and value and slope vanish at zero. Apply exponential Markov to the sum at |t|=0.02. This is a controlled benchmark only. It excludes costs for verifying the marginal promises, preparing the tags, learning η and synchronizing the pilot, so cannot close the realistic 100000-shot gate.
