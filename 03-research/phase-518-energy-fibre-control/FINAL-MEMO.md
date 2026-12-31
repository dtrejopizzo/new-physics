# CLOSED · One pair, two conservation constraints

## Record check

[517-1](../phase-517-coherent-control/FINAL-MEMO.md) reopens with matched signal and clock inputs and an explicitly different control resource. [Search](bibliography/). Priority OPEN. Phase code, tolerance, transfer circuit and stress parameters are post-design. This is a continuous single-shot decision, not the PPS4 repeated tomography task. Neither class has a free time origin.

## EFC1 · PROVED · Fixed inputs and an elastic ceiling

Use TPRX1 envelope energy x with μ=dx/(2π), carrier >6π/5. The first and second rails each contain one spin-polarized electron. Distinct input rails identify the ordered tensor product with its antisymmetric image. Use the same h as TPRX1 on the second rail, flat at 1/√γ on [−π,π], γ=16/15, with linear tapers to zero at ±6π/5. Both receivers get this single synchronized reference, stationary ancillary degrees of freedom and classical randomness. The input state is specified relative to the reference. Simultaneous translation of both launches has no effect on the allowed measurements.

For d≥2 partition [−π,π] into d cells of width Δ=2π/d with x_j(r)=−π+jΔ+r for 0≤r<Δ and j=0,...,d−1. Prepare

    ψ_θ(x_j(r))=√2 sin(πr/Δ) exp(ijθ),    θ on the circle.

Each cell has mass 1/d. All phases have identical spectral density and finite second time moment d²/4 by the weak derivative (zero traces at the joins). Take d=16 below. This increases the moment allowance from PPS1 to 64. The task is to estimate θ within circular distance π/d. Compare worst-case success over θ, allowing randomized estimates. Each trial spends two electrons.

Elastic class: arbitrary energy-diagonal passive one-body scattering of both rails with vacuum auxiliary ports followed by energy and occupation readout and arbitrary classical processing. Include port loss and coarse graining by granting the full fine record in a dilation. At a fine pair of energies x,y the antisymmetric amplitude for each port pair is a sum of at most two terms, one proportional to ψ_θ(x)h(y), the other to ψ_θ(y)h(x). Thus it has at most two distinct Fourier indices in θ. Its squared modulus is at most twice its uniform phase average by Cauchy–Schwarz, combining equal indices first. The same domination survives classical processing, random settings and unknown phase-independent reference mixtures. Under the uniform prior any estimated arc of fraction 1/d therefore succeeds with probability ≤2/d after integrating the record. Worst-case success is at most this average. This includes the energy-resolving two- and three-port exchange architectures. It does not cover time readout using a further clock or jointly interacting particles. With the signal alone, every time-translation invariant effect on the simple energy spectrum is multiplication by a function, so random guessing at 1/d is optimal.

## EFC2 · PROVED · Exact invariant optimum at ideal alignment

Allow any POVM commuting with total free energy, with invariant outcome labels. Use coordinates E=x+y and x with product measure dE/(2π) dμ(x). By the spectral theorem such effects act within E fibres (commuting with all spectral cuts makes them decomposable). The input at fixed E is a sum of orthogonal cell vectors with phases exp(ijθ) and norms

    a_j(E) = [∫_{cell j} |ψ₀(x)|² |h(E−x)|² dμ(x)]^(1/2).

Integration of Σ a_j² gives one. The sharp minimax success is

    (1/d) ∫ Σ_{j,k} a_j(E)a_k(E) sinc((j−k)/d) dE/(2π),

where sinc(t)=sin(πt)/(πt). Indeed average any estimator over known cell phase rotations with a compensating shift of the guess. This preserves uniform average and makes success constant. In the normalized cell basis a covariant POVM has matrix densities exp(i(j−k)φ) G_jk dφ/(2π) with G positive and diagonal one: multiplying each matrix measure by the opposite harmonic makes it invariant, hence proportional to Haar measure. Positivity and normalization give the stated conditions, omitting zero cells. Integrating the arc gives the formula with factors Re G_jk. All sinc coefficients here are nonnegative, and the all-ones matrix attains their simultaneous maxima. Extend arbitrarily on unoccupied directions. Normalized directions are measurable by the explicit cell formulas. This proof needs no normalized uniform distribution over the real time-translation group.

## EFC3 · PROVED · Finite transfer steps and a simpler lower bound

Avoid measuring E or shaping the normalized cell directions. At fixed E,r let J be the indices j with |E−x_j(r)|≤6π/5. This is a consecutive subset. In these coordinates the state components are the common sine times h(E−x_j(r)) exp(ijθ). Coherently transfer the index to a d-dimensional energy-degenerate label initially in a fixed basis state, leaving both energies at those of the smallest allowed index. Precisely, for j in J copy j into the label by a controlled permutation. For each label j move its occupied component down to min J by descending adjacent swaps. At step k from d−1 down to 1 swap indices k and k−1 when both belong to J and label j≥k. Each swap changes one energy by Δ and the other by −Δ. Controlled blocks are permutations and extend by identity outside the allowed subspace. The frequency interval bounds are respected throughout. This is a measurable direct integral of total-energy-conserving unitaries using at most d−1 transfer layers. Equivalently the label can be a degenerate rail. The swaps require **joint two-particle control conditional on energies**. No passive splitter implementation is inferred.

Read the label by a Fourier basis with uniform random angular offset in [0,2π/d), reporting the corresponding continuous angle. This implements the all-ones covariant seed within each (E,r). We do not read the initial index. Integration over E,r now gives success independent of θ,

    P = 1/d + (2/d²) Σ_{k=1}^{d−1} (d−k) sinc(k/d) R(kΔ),
    R(t)=∫ h(y)h(y+t) dμ(y).

Indeed each pair of indices contributes the common sine squared integral 1/d times the translated reference overlap, with zeros automatically excluding forbidden indices. By nonnegative tapers R(kΔ)≥(1−k/d)/γ from the plateau overlap alone. The [certificate](checks/arc.py) uses the sine series through the negative seventh-degree term (the subsequent alternating tail decreases on [0,π]) and monotonicity of the resulting sinc polynomial in squared argument. Negative lower bounds are replaced by zero.

At d=16 the [receipt](experiments/arc.txt) gives P>.540332 versus elastic success ≤.125. The arc radius is π/16, with no discrete prior on θ. The exact optimum in EFC2 can only be higher. The gap is a gain from access to a larger energy-conserving measurement algebra, not an advantage over all coherent signal and reference measurements.

## EFC4 · CONDITIONAL · Loss and relative launch error

Suppose h(y) acquires a relative phase exp(iτy) with |τ|≤.1 in Nyquist time units. For each cross term the real overlap is multiplied by cos(kΔτ)≥1−(π/5)²/2. Suppose further that both electrons independently survive with probability .8 each, with perfect complete-pair identification and state-independent erasure otherwise. Guess uniformly on erasure. Then success is at least

    1/d + .64 (1−(π/5)²/2)(P−1/d) > .307899.

The ideal elastic ceiling still applies. The certified gap exceeds .182899 even granting that comparator perfect survival. Both devices have the same input bandwidth and one reference electron, and both use stationary operations. Their permitted interaction bandwidth differs: zero individual energy transfer versus steps of Δ. These are assumed loss levels, not a measured efficiency. No finite rise-time, gate selectivity, preparation or decoherence budget for the controlled swaps has been established.

## OPEN

How many distinct energy paths must interfere to close this gap if the interaction can only mix a bounded number of adjacent cells? Can a stationary scattering Hamiltonian realize the transfer with finite aperture and calibrated errors?

