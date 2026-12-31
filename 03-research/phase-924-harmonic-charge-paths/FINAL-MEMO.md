# CLOSED · Sharp order of charge span at a prescribed tomography rate

## Record check

[923 CBPX2–3](../phase-923-charge-block-calibration/) supplies invariant block fitting and the collision estimate. [921 SPRX1–2](../phase-921-shared-pair-reference/) supplies orbit lower bounds. Unlike [413](../phase-413-phase-blocks/) the harmonic set is selected from the unknown source. [Search](bibliography/), [path check](checks/paths.py), [receipt](experiments/paths.txt). Priority pending.

## HCPX1 · PROVED · Statement

Keep the uncapped parity class and controls of 923, including one buffered d-mode aperture copy, noiseless neutral registers and arbitrary charge-preserving interactions with fresh copies. One independent phase-aligned reference is supplied initially. Count the width of the entire persistent charge spectrum including this input, in units of two electrons (allow half steps for the copy buffer). Charge degeneracy is not dimension. No other source of asymmetry is available. Put d=floor(c√(log N/log log N)) for sufficiently small fixed c>0.

For worst expected source trace distance O(1/d), necessary and sufficient persistent charge width is Θ(d). More generally with a D-level sine input, 1≤D≤d, the construction uses O(d) width and achieves O(1/d+1/D). The necessity at target 1/d follows from SPRX1–2: translate the reference's lowest occupied charge to zero without changing its orbit statistics, so width W implies effective mean ≤W and risk ≥c_M/(W+1). Equivalently apply the purification overlap proof to the generator minus its spectral minimum. This bounds even unrestricted joint readout. The result prices a prescribed achievable risk, not the optimal sample exponent or memory dimension.

## HCPX2 · PROVED · From scalar witnesses to coherent swaps

Perform the preliminary invariant measurements in CBPX2 without touching the reference. On their success event (failure probability ≤1/d), for each lowering block X_q with q>0 there is a fit Y_q of trace norm b_q≤1 and a phase u_q such that ||X_q−u_q Y_q||₁≤ε=exp(−5d). The neutral block error is ≤ε. Retain S={q:b_q≥d^(−2)}. Discarded blocks together with adjoints cost ≤2d(d^(−2)+ε). If S is empty fit the neutral prediction alone. For each retained q the polar witness has a charge-raising aperture representative A_q with norm ≤L=exp(C d² log(d+1)) and mean ζ_q within 2ε of b_q u_q, by CBPX2. Fix all fits before the next independent samples.

On a pair ladder couple levels j and j+q by

    G=|j+q⟩⟨j| ⊗ A_q* + |j⟩⟨j+q| ⊗ A_q.

Use s fresh samples with interaction exp(−itG/s) each, t=π/(2b_q). Controls on a neutral label are allowed. The ideal mean evolution using b_q u_q sends j upwards with amplitude −i conjugate(u_q) and j+q downwards with amplitude −i u_q. Remove −i by a known diagonal phase on the two levels of the selected branch. For any joint input including spectators, trace norm error per corrected swap is bounded by

    4t² L²/s + 4t ε.

Indeed the partial-trace Taylor estimate of CBPX3 is unchanged on tensoring identity spectators, and replacing the mean Hamiltonian costs at most twice time times the operator error by integrating the unitary difference. These swaps exchange real charge with the incoming copies. None of the effective nonconserving ladder moves is taken as a free primitive.

## HCPX3 · PROVED · Paths and relative phases

Let a=max S and g=gcd S. Construct an upward word W of net charge g staying in [0,2a] with ≤2a steps. If g=a use +a. Otherwise walk on residues modulo a from 0 to g with edges +q for q in S. The reachable set is the subgroup of multiples of g: inverse generators are positive repeats by finite order and integer combinations generate g by Euclidean division. A shortest path has no repeated vertex. Lift each edge by +q followed when necessary by −a. This proves the bounds. Write conjugate(h) for the unit amplitude of W, so its reversal down by g has amplitude h. Translations do not change phases.

For each q use the loop +q then q/g translated reverse words ending at zero. The ladder stays in [0,3a], since a reverse word from x stays in [x−g,x−g+2a]. Its amplitude is conjugate(u_q) h^(q/g). Run the loop controlled on one branch of an equal neutral qubit superposition with ladder initially zero. It returns the ladder to zero ideally. Pauli X,Y means on the qubit give real and imaginary parts of this amplitude. Use d⁴ repetitions per quadrature and conjugate the empirical complex value to estimate v_q=u_q conjugate(h)^(q/g) with expected absolute error ≤√2/d². Projection onto the unit disk cannot increase error. This calibrates all relative phases while the supplied reference remains isolated.

## HCPX4 · PROVED · One final orientation readout

Copy the reference number j coherently into a neutral label (a controlled permutation, not a measurement). On branch j apply floor(j/g) reversed words to that same charged register, leaving r=j mod g and amplitude h^floor(j/g). Capacity through level D+2a suffices. The labels make the branch operations unitary even when residual charges coincide. Trace out r. For initial real sine amplitudes c_j, the neutral label density has entries

    c_j c_k 1_{j=k mod g} h^((j−k)/g).

Take any α with exp(igα)=h for analysis only. Fourier readout with vectors Σ_j exp(ijt)|j⟩ and measure dt/(2π) therefore gives t distributed as α+2πl/g+ξ modulo 2π, where l is uniform on 0,...,g−1 and ξ has density |Σ c_j exp(ijξ)|²/(2π), independently. This follows by summing the finite roots of unity. A finite alternative is to sample the Fourier POVM on an equally spaced grid larger than D+1 and randomly offset it uniformly over a grid step.

Multiply each fitted block by the estimate of v_q times exp(iqt). Since g divides q, the ideal multiplier equals u_q exp(iqξ), independent of the unresolved alias. The same ξ rotates all active blocks. The trace norm discrepancy from the corresponding common rotation of the true marginal is O(1/d) in expectation by summing the fit, loop and discarded errors. The rotation itself costs O_M(1/D) by SPRX1–2 (choose the sign matching lowering blocks). The sine-mode marginal obeys the same number second moment bound as the full source. Fit a nearest parity density, extend by vacuum and add the O_M(1/d) omitted-tail error of 920. Failure of the preliminary fit costs at most its probability.

## HCPX5 · PROVED · Resource audit

There are O(d⁷) swaps, since each loop uses O(d²), on O(d⁵) trials, and even serializing all final label paths costs O(d³). Choose s=ceil(d^14 L²). With t≤πd²/2 the sum of trace errors is O(d^(−3)+d⁹ε). Telescoping channels justifies replacing every actual swap by its ideal counterpart even for a reused ladder and conditional on each successful preliminary record. Thus bounded risk changes by o(1/d). Total sample count including CBPX2 is ≤exp(C' d² log(d+1))≤N for small c and sufficiently large N. The unused reference and loop ladder together span O(d) pairs, as does the aperture buffer. The final number label needs D neutral basis states. Additional classical storage and offline control assumptions are as in 923. No phase is assumed available to perform a noninvariant readout on the charged register.

The construction depends on independent identically prepared copies and arbitrary coherent invariant gates, including high-degree field products. Bandwidth, many-body interaction synthesis, drift and achievable risk at 100000 shots remain open. Next test whether a bounded interaction order can implement the required gates with a controlled time cost.
