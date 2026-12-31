# CLOSED · Positive finite bands and the coherent control benchmark

## Record check

[889](../phase-889-causal-port-calibration/FINAL-MEMO.md) CMPC1 assumes white outputs. [888](../phase-888-finite-passive-aperture/FINAL-MEMO.md) FPA2 lacks a dynamical source. Here solve the finite reservoir equation directly. [Search](bibliography/), [check](checks/band.py), [receipt](experiments/band.txt). Band and margins chosen after design.

## PFBE1 · PROVED · Controlled finite reservoir

Use dimensionless time s=δt/ℏ and energies in units δ. For each rail j=0,...,3 use C ⊕ L²([−B,B],dx), B=8. On this whole space take the free Hamiltonian (12+j)I plus zero on the discrete state and multiplication by x on the continuum. Add off-diagonal coupling κ(s) times the real vector h(x)=1/√(2π) and its adjoint. The four rails are orthogonal. These bounded self-adjoint Hamiltonians have unique propagators by norm-convergent time ordered series on finite intervals (order n bounded by the nth exponential term), unitary by differentiating inner products.

Take the real pulse f=M sin²(s/8) on [0,L], zero elsewhere, L=8π and M²=0.9/(3π). In the free interaction picture start in the discrete state. Define

    b_s(x)=−i h(x) ∫₀ˢ f(u) exp(ixu) du,
    c_s=√(1−‖b_s‖²),     κ(s)=f(s)/c_s.

Plancherel gives ‖b_s‖²≤∫ f²=0.9. The continuum equation i b'_s=κ h exp(ixs)c_s holds exactly. Set J_s=∫₀ˢ f(u)∫ h² exp(ix(u−s)) dx du, real by band symmetry. Differentiating the emitted norm gives 2 f(s) J_s. Thus c'_s=−κ J_s, precisely the discrete equation since the return amplitude is −iJ_s. This includes reabsorption without assuming monotone survival. It uses a precomputed control and no state feedback. The residual excitation is discarded after L.

As M²<0.1, 0≤κ<1. The coupling operator norm is below √(8/π)<2 so the full instantaneous Hamiltonian is bounded below by 2 in these units. Also |J_s|≤√(8/π)√0.9 and |κ′|≤1/8+√10 |J_s|<6 by differentiation, including the joins. Physical coupling operator slew is below 12δ²/ℏ. The coupling has finite temporal support and the outgoing band amplitude does not have sharp temporal support.

## PFBE2 · PROVED · Restricted record bounds

Use the same independent Haar phases, common β, stationary four-port mixing at fixed total energy, efficiency 4/5, and independent symmetric timing jitter bounded by 1/4 as in CMPC2. Embed the output bands by zero extension in four full positive-energy channels before mixing. At the final time undo the known free phase in the definition of the outgoing Fourier time POVM (equivalently shift its time origin by L). This diagonal operation commutes with total energy. Compress the full-line Fourier POVM to positive energies. Keep only retarded coordinates [0,L], pool all misses. This is a normalized measurement on the final emitted state, not a claim of a point detector operating before emission ends.

The same density as CMPC2 holds with f replaced by F, the detuning projection of f onto [−8,8], since b_L is its inverse Fourier amplitude up to a common phase. The f and f′ joins are continuous, and f″=M cos(s/4)/32 inside. Hence

    ‖F−f‖₂ ≤ ‖f″‖₂/B² = √(1.2)/(32 B²) < 0.00055.

For any θ,β the l¹ change of detected probabilities integrated over time and summed over ports is at most η∫ | |F|²−f² | ≤ 2η ‖F−f‖₂ < 0.00088 by unitarity and Cauchy–Schwarz. Loss adds at most the same amount to l¹. Time alone is still exactly blind. Any port-only estimator has expected cosine at most 0.00176 in absolute value even using all pilot data and other ports across trials. Indeed condition on β and all other independent trials, then replace just the scored trial by its ideal blind law.

For the joint rule use Z of CMPC2, zero on losses. Its conditional mean differs from a exp(i(θ+β)) by at most 0.00088, where a≥0.523125 is the ideal jittered coefficient. This uniform perturbation covers the residual fourth harmonic. With 10000 labelled pilots, the average z is within 0.1 of its actual mean with probability at least 0.99 by the same second moment argument. Thus the direction error relative to exp(iβ) is at most 2(0.1+0.00088)/a. The conditional expected test cosine exceeds

    0.523125 − 2(0.1+0.00088)²/0.523125 − 0.00088 > 0.48.

Use uniform fallback on loss. As in CMPC3 the realized average on 90000 independent tests exceeds 0.44 with probability above 0.98 by Chebyshev. These are predictions for the specified measurement and stable offset, without a calibration model for mixer errors.

## PFBE3 · NO-GO · Unrestricted signal-mode superiority

Each emitted rail has the same nonzero norm. Divide by that norm to obtain four orthonormal vectors defining an isometry V from the four rail labels into the emitted space. Conditional on emission the entire phase family is V applied to the original rail superposition. For any joint output POVM M including gating, timing and stochastic loss, V* M(·) V is positive, normalized and gives exactly the same conditional laws for all phases and offsets. Append the same failure on nonemission. This simulates the entire pilot protocol without access to β. Consequently this architecture cannot strictly outperform all unrestricted POVMs on the four emitted signal modes. Compression need not be stationary or implementable within the same control budget. It is not a passive hardware simulation.

## OPEN

Determine the matched resource frontier for energy-conserving signal controls with a finite reference. Realize the time POVM by local capture with dispersion and finite temperature. Empty bands, reproducible synchronized drives and independently reset trials remain assumptions. No hardware or priority claim. All gates OPEN.
