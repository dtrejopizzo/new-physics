# CLOSED · Harmonic connectivity, recovery and a calibration-free contrast test

## Record check

[Design](DESIGN.md), [screen](bibliography/), [OS1281](../phase-1281-operational-source-rigidity/FINAL-MEMO.md), [SP1272](../phase-1272-stopped-phase-cost/FINAL-MEMO.md), [continuum rail model](../phase-710-coherence-order/FINAL-MEMO.md). Same finite relative-charge representations, arbitrary multiplicities and unrestricted common-rotation invariant measurements. Distinguish a phase benchmark tested on a calibrated ensemble from deciding whether an unknown state retains inter-run coherence.

## HC1282A · PROVED · One phase record and a graph criterion

Let n≥1 equatorial signal probes have amplitudes √P_n(k) exp(ikθ) in the symmetric basis. For a finite reference state ρ write p_j for its charge probabilities and r_j=√p_j. Score a report φ by cos(h(φ−θ)) for positive integer h. Define

    a_h=Σ_k √(P_n(k)P_n(k+h)),     B_h=Σ_j r_j r_{j+h}.

The maximum uniform mean score, also the maximum worst-phase score, is

    a_h Σ_j ||ρ_{j,j+h}||₁ ≤ a_h B_h.

Indeed the phase integral selects a signal shift h, and common invariance forces the opposite reference shift. The resulting linear functional on the h-th moment contraction has that trace norm since both initial and final blocks are orthogonal across the shift pairs. For a single h its reference edges form chains. Align the adjacent blocks on each chain by the neutral embeddings of OS1281A. After discarding the aligned neutral register, read total charge and use the covariant Fourier POVM with characters exp(−ikφ) on the scalar basis at that total. Integrating the cosine realizes the sum uniformly. For a nonnegative pure reference the same POVM realizes every order at once. This also holds for the square-root acquisition of SP1272A with fixed stopped report kernel: at each total and report the normalized directions are orthogonal. Its h-th reward sums the products r_l r_{l+h}√(P_n(J)P_n(J−h)) times the root affinities of the corresponding report laws, the simultaneous upper bounds by branch Cauchy-Schwarz.

Given tested orders, draw vertices at positive p_j and edges j to j+h for tested h≤n. Simultaneous attainment of the pure benchmarks forces invariant extraction of the pure profile within each connected component, even if each optimum was measured separately. To see this purify the reference and write its normalized sector vectors as ψ_j with environment reductions σ_j. The trace norm of the cross block divided by r_j r_k equals

    f_{jk}=||√σ_j √σ_k||₁.

In coefficient matrices from the conjugate environment into the charge multiplicities the block is the product of the first matrix and the adjoint of the second. Polar decomposition removes the two outer isometries and leaves the square roots of the environment densities up to common transpose. Equivalently the trace norm maximizes purification overlap after neutral basis changes. Equality one forces identical environment reductions. Equality of the sum therefore identifies a common σ on every component. Sectorwise isometries can map all purifications of that σ to the same canonical purification, giving the extraction after neutral disposal. This avoids requiring simultaneous polar choices around cycles.

Conversely, if the graph is disconnected, dephasing the pure profile between components preserves every tested benchmark with one Fourier record. It even preserves the stopped frontier for these scores by conditioning the SP1272A construction on the component, since no contributing edge crosses it. It cannot yield the full pure target by deterministic invariant conversion: in each positive mixture branch this would require producing the same pure target from an input with fewer occupied charges, impossible by the convolution condition of [CF1279](../phase-1279-common-finite-standard/FINAL-MEMO.md). Thus connectivity is necessary and sufficient for certification over arbitrary delivered states with the given histogram. Extraction is state dependent, and does not identify an unknown gauge.

## HC1282B · PROVED · A finite deficit bound

Use positive weights w_h on visible orders. Let δ_h be the pure benchmark minus an achieved uniform mean score. For a connected graph with at least two vertices let λ be the best constant in

    λ Σ_j p_j |x_j−Σ_k p_k x_k|² ≤ Σ_{edges j,k} w_{k−j} r_j r_k |x_j−x_k|².

It is positive by compactness on the centered unit sphere. A sectorwise invariant extraction has pure-target fidelity at least

    1 − (4/λ) Σ_h w_h δ_h/a_h.

Indeed align the purifications to the vectorized positive roots √σ_j in one common neutral space. The overlap with the pure target after tracing the neutral system is ||Σ p_j √σ_j||²_HS in the projector-fidelity convention. Its deficit is the left variance above for matrix-valued x_j=√σ_j. The scalar inequality applies coordinatewise. For positive roots A,B of density matrices, ||AB||₁²≤Tr(AB): choose a unitary U attaining the trace norm in Tr(UAB) and apply Hilbert-Schmidt Cauchy-Schwarz to B^(1/2) U A^(1/2) and A^(1/2) B^(1/2). The first squared norm is Tr(B U A U*)≤1, the second Tr(AB). Thus ||A−B||²_HS≤2(1−f²)≤4(1−f). Summing proves the bound. Small signal visibility a_h and weak graph links explicitly worsen conditioning. No optimality of the factor four is claimed.

## HC1282C · PROVED · Separated copies and the role of calibration

For the two identical runs of OS1281C on [0,W] and [L,L+W] with L>W+1 and positive internal weights p, the first possible bridge is h=L−W. Its score advantage over the dephased profile is a_h √(p_0 p_W)/2. If n<L−W no invariant measurement on the supplied system can see the cross blocks, since total-charge pinching annihilates them. If n≥L then order L pairs every corresponding site. Its pure score is a_L/2 versus zero after dephasing. Orders 1 and L together certify the whole profile. For equal graph weights their gap is min(λ_run,2), by decomposing functions into the mean and difference of their two run restrictions. The vertical edge energy is twice the variance of the antisymmetric part and the horizontal energies are copies of the run form. For singleton runs take λ_run infinite.

For known θ and equal priors the optimal success for coherent versus dephased copies is

    1/2 + (1/4) Σ_t √(b_t b_{t−L}),     b=p*P_n.

Indeed at each total t the pinched difference has just two off-diagonal rank-one blocks between orthogonal run vectors with norms √b_t and √b_{t−L}, scaled by 1/2. Its two nonzero eigenvalues when both are present are ±√(b_t b_{t−L})/2. Projecting onto the positive directions attains the formula. A uniform unknown signal phase instead kills all signal off-diagonals, hence a single preparation gives success 1/2 on average and in the minimax sense. An observed angle alone cannot estimate its own error against an unknown true phase.

## HC1282D · PROVED · Two independent preparations reveal contrast without a phase standard

Identify |j+bL⟩ with |j⟩|b⟩, b=0,1, generator j+Lb. Take a product of the internal run profile with a tag density having diagonal halves and upper off-diagonal z/2, |z|≤1. Two independent copies share the same z. Project their tags onto (|01⟩±|10⟩)/√2, assigning outcomes ±1 and zero on the complement. Both tag alternatives have equal total charge. Their probabilities are (1±|z|²)/4, so twice the sample mean is unbiased for the continuous quantity |z|². The test ignores internal coordinates and is independent of the unknown common phase. It cannot identify arg z. Correlated preparations can mimic the contrast, for example a mixture of identical pure tags with a shared random phase has dephased individual tags but unit measured contrast. Independence is essential.

For |z|=1 versus z=0 the minus outcome has probabilities zero versus 1/4. With r independent pairs declare dephasing on the first minus and coherence otherwise. False dephasing has probability zero, missed dephasing (3/4)^r. The [exact check](checks/graph.py) verifies the first r below one percent and the finite graph identities. This is a test of the promised families, not a device-independent witness.

In the dual-rail embedding of phase 710 choose orthogonal excess orbitals in the positive-energy sector, one electron per cell in unary order, with disjoint copy labels. The displayed projectors act on the two unary strings at fixed total rail charge, with identity on the run labels. Finite occupation matrix units are products of creation, annihilation and vacancy projections on those modes, with equal creation and annihilation counts for the cross terms. Thus the witness belongs to the ideal number-conserving CAR algebra and commutes with common rail rotations. This uses coherent many-cell exchange and does not implement a bounded time aperture or finite-bandwidth gate.

## OPEN

Find the least costly control that resolves the bridge or the tag swap under local operations and calibration noise. No priority claim. The higher-order benchmark and the two-copy test are different experiments.
