# CLOSED · Correlated detuning from aperture to readout

## Record check

[Coverage](bibliography/). BN1307C assumed a capture gain before the static storage estimate. Include capture in one covariance calculation. All mathematical results DERIVED. Numerical design choices were selected during analysis. No laboratory parameters or novelty are claimed.

## CC1308A · PROVED · Time-resolved score certificate

Use a zero-mean classical Gaussian vector process ξ(t) with continuous sample paths and covariance σ² k(t,s) R, where R is a fixed real positive semidefinite spatial matrix and the scalar kernel is continuous and positive semidefinite. The noise Hamiltonian in angular units is Σ ξ_j(t) A_j(t) with bounded piecewise continuous Hermitian coefficients. Allow arbitrary intervening ideal unitaries, including interactions, and a norm-one terminal score. Put B_l(t)=Σ_j (√R)_{jl} A_j(t) and C(t)=‖Σ_l B_l(t)²‖. Then the operator norm difference of the averaged and noiseless Heisenberg scores is at most

2σ² ∫∫ |k(t,s)| √(C(t) C(s)) dt ds.

For a finite time mesh sample the process and hold each value on its cell. Factor the resulting time covariance and interpolate the independent standard normals as in BN1307A. A pair of time-ordered derivative insertions contracts the time factors back to the sampled k and the spatial factors to Σ_l of the nested commutators in B_l. At two distinct times the common noisy propagator conjugates each family separately. The block-row estimate bounds the four products by 4√(C(t)C(s)) in total. The interpolation factor one half cancels the second derivative factor two, and the ordered triangle gives half the symmetric square integral. Riemann convergence of k and dominated convergence of norm-bounded scores give the stated inequality. This argument uses no factorization of the physical process across receiver stages.

For |k(t,s)|≤exp(−|t−s|/τ_c), use twice the geometric mean bounded by the sum and integrate the exponential over the full line. The bound becomes 4σ²τ_c∫C(t)dt. A process with exactly this exponential covariance can be defined from the stationary convolution of normalized exponential kernels with white Gaussian increments, or by the recursion ξ(t+h)=exp(−h/τ_c)ξ(t)+σ√(1−exp(−2h/τ_c))√R Z for h>0 and fresh standard normal Z. The recursion gives consistent finite laws and Gaussian fourth moments of increments are O(h²), admitting a continuous version.

## CC1308B · PROVED · Passing through a chiral aperture

During capture add −iξ_j(t)d_j to the AT1284A annihilator equation on each independent line. The signal mode and complementary thermal input state are fixed before the draw. The output kernel acquires the phase exp(−i∫_t^T ξ_j) on its input coefficient. This description also follows from finite unitaries to which A applies. On each cell mix the stored mode with the normalized indicator mode of that time bin by a two-mode rotation with cosine exp(−|h|²Δt/2) and sine phase matching h*, using a sampled coupling. Apply the detuning rotation for the cell before mixing. The coefficient of each normalized bin is the sine times all later cosines and accumulated later phases. Dividing by √Δt gives the piecewise constant continuum coefficient. Since √(1−exp(−|h|²Δt))/√Δt converges uniformly to |h| for bounded h, and future Riemann sums converge for each continuous noise path, the coefficients converge in L². The initial level coefficient converges too. CAR annihilator norm is the one-particle norm, so every polynomial in the finitely many outputs converges in norm, hence every stored-mode effect. Treat the noiseless cell rotations as instantaneous insertions in A. This limiting argument is for the ideal linear Markov input model, without a claim about reservoir bandwidth.

Take R=(1−ρ)I+ρ11ᵀ on the six rails and sixteen pointer paths, 0≤ρ≤1. During loading only the six dot occupations matter, since the pointer is absent or localized on a single path. Center each occupation by I/2. Then C_load=1.5(1−ρ)+9ρ, since the centered sum ranges from −3 to 3. After loading all controls preserve register and pointer numbers separately. Replace each register occupation n_j by n_j−N/6 and each pointer occupation p_j by p_j−I/16. This subtracts sector scalars even when correlated with past noise, leaving every number-diagonal score unchanged. Now C_read=(1−ρ)(1.5+15/16) since Σ(n_j−N/6)²=N−N²/6. A common field therefore cancels only in the second expression.

## CC1308C · PROVED · Joint sufficient conditions

Use serial source time T₀ from CP1304C and its 98000-run schedule. Give the matched positive-band FS1286C gate T=.0135T₀ and choose the physical source band [4/T,204/T] in angular frequency. Noiseless squared transfer s>1−26/10⁶. The gate requires the following available control budgets, using upper bounds on the actual demand:

* |h|≤8/√T and |h'|≤1050/T^(3/2), including the carrier.
* Rate Γ=|h|² satisfies Γ T₀<4800 and |Γ'| T₀²<93000000 by |Γ'|≤2|h||h'|.

The rate fits the numerical scale of the stored-mode caps. The complex amplitude and slew have different dimensions and require separate control. Use the BN1307C direct slots totaling .00347T₀ with M T₀=12000 and J T₀²=10⁸. Allow .0034T₀ for all other overhead outside the coherent window, including additional calibration preparation and reset. The sum .02037T₀ is below T₀/49. The thermal bath is independent across lines conditional on the potential draw. Require fresh independent process draws per shot, stable additive command tables as in CP1304B, and any remaining post-mask common instrument perturbation to have integrated generator error ≤.002. No arbitrary unmodeled disturbance of the masked input is included.

Set ρ=1/2, σ²=2/(.05T₀)², τ_c≤.00002T₀. The averaged response error due to the entire correlated draw is bounded by

4σ²τ_c (5.25 T + 1.21875 · .00347T₀) < .00481.

This estimate applies to the unmasked receiver channel: conditional capture remains phase-covariant separately on each line because its linear map is rail diagonal with gauge-invariant independent residuals. The ideal and distorted diagonal commands commute past capture to the input, and detuning during the masks commutes to their end. Thus the effective instrument after the masks is independent of the commands, even when its loading and readout errors are correlated. The gate perturbation costs ≤.004 by Duhamel. For each target coefficient the resulting gain is ≥s³−.00481−.004>.99. Stationarity gives the required gain alignment across schedules. CP1304C therefore yields worst average risk <.004354 versus the adaptive Slater floor 1/226 under this joint model.

The numerical example is deliberately stringent. For T₀=1 ns it means 13.5 ps loading, a correlation-time upper specification of 20 fs, and a band upper edge above 2 THz in cycles per second. The scale .05T₀ normalizes variance, not a measured dephasing time for colored noise. None of these parameters is a measured joint operating point. An independent reset of the noise trajectory between shots is a model assumption even for a short correlation time.

## CC1308D · NO-GO · A common field is not always harmless

During loading take the same constant detuning Z on every dot, relative to unchanged incident channels. Up to a common phase the signal coefficient is the Fourier integral of the product of the capture kernel and incident profile at Z. This product is in L¹ by Cauchy–Schwarz, so the coefficient tends to zero at large |Z| by approximation with finite step functions. For a static common Gaussian Z of growing standard deviation the expected squared transfer tends to zero by coupling to one standard normal and dominated convergence. The complementary coherence gain before further processing then also tends to zero, since conditional transfer scales as the sixth power of coefficient modulus. The same common field applied solely after capture has no effect on number-preserving readout. This distinguishes a fluctuating dot-to-lead energy difference from a change of the energy origin of the whole system.

## OPEN

Test finite reservoir bandwidth, cross-run correlations and measured spectral densities. A colored time envelope alone does not verify the required masks, pulse calibration or gain on a device.
