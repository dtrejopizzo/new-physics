# CLOSED · Uniform flight noise and a finite readout evolution

## Record check

[Coverage](bibliography/). DERIVED throughout. Treat canonical joint noise as established territory. Priority OPEN.

## UF1336A · PROVED · Boundary cost of bias

Take the line in units ℏ=1 with position X and momentum P on their maximal multiplication and Fourier multiplication domains. Free position X_s=X+2sP is defined by conjugating X by free evolution exp(−isP²), with transported domain. Schwartz space is an invariant core. Fix τ>0. Write L=X_{−τ}, H=X_τ. Their commutator on this core is 4iτ.

Any shared POVM with real measurable endpoint estimates has a dilation V with multiplication operators A,B on their maximal square-integrability domains. Indeed complete simple input-valued functions modulo null vectors for the inner product of indicators times vectors given by the POVM of the intersection between those vectors. Refinement to disjoint cells proves positivity. Constant functions give the isometry, indicators give projections countably additive by scalar measure continuity and density. Real multiplication follows by spectral integration.

For D=L,H with corresponding pointer T=A,B put E_D=TV−VD on Schwartz inputs and ε_D its supremum norm on unit inputs. Missing second moments give infinite worst risk. Assume both finite. Each E extends boundedly and V*E is symmetric by subtraction of forms, hence bounded self-adjoint. This error includes bias and differs from comparing marginal distributions.

Use unit packets ψ=exp(−iuL)exp(−ivH)ψ₀ from any Schwartz seed. These translations and modulations preserve Schwartz space. Their generators in u,v are L and H+4τu respectively by the scalar commutator. Set b_D=⟨Vψ,E_Dψ⟩ real. With inner product linear second, differentiating the bounded bias forms gives

∂u b_H=−2 Im⟨VLψ,E_Hψ⟩,   ∂v b_L=2 Im⟨E_Lψ,VHψ⟩.

The scalar generator term vanishes. Joint multiplication makes ⟨AVψ,BVψ⟩ real by Cauchy–Schwarz without a product-domain assumption. Expanding twice its imaginary part gives

0=4τ−∂u b_H+∂v b_L+2 Im⟨E_Lψ,E_Hψ⟩.

Average over the square of radius R in both parameters. Opposite edges contribute at most twice each bias bound times side length divided by area. Thus

4τ ≤ 2 ε_L ε_H + (ε_L+ε_H)/R.

Sending R to infinity yields product at least 2τ and worst squared error at least 2τ. The finite inequality also holds using suprema on the square under the same global boundedness hypothesis.

## UF1336B · PROVED · All times from two positions

Use an independent meter Q,K with the same domains, wavefunction proportional to exp(−q²/(4τ)). Its centered variances are τ and 1/(4τ) by Gaussian integration and differentiation, with zero real cross moment. Set Y=X+Q and Z=P−K. They strongly commute by using sum position and difference momentum. Estimate X_s by Y+2sZ. On the product embedding the error acts only on the meter as Q−2sK, giving squared norm τ+s²/τ. Its maximum is 2τ, proving minimax equality even against arbitrary biased postprocessing of any one record.

## UF1336C · PROVED · Finite duration

In normalized sum and difference coordinates x±=(X±Q)/√2 and similarly p±, evolve for πτ/2 with Hamiltonian

Σ over ± of p±² + ω±² x±²/4,    ω+=2/τ, ω−=1/τ.

Use the self-adjoint diagonal realization on the product Hermite basis with square summable energy-weighted coefficients, energies Σ ω±(n±+1/2). In each coordinate the lowering operator √ω x/2+i p/√ω acquires phase exp(−iωt) by adjacent energy differences. Adding its adjoint gives x(t)=x cos(ωt)+2p sin(ωt)/ω on the finite Hermite span, a core for these linear quadratures by Schwartz convergence of Hermite expansions. Thus x+ becomes −x+ and x− becomes 2τp−. Final positions multiplied by −2 give Y−2τZ and Y+2τZ respectively. Linear interpolation recovers the entire record, including the inputs to phase 1335 rounding. Mean energy is finite on each Schwartz input but unbounded over the input class. This is a single-particle instrument, assuming independent access for replication.

## UF1336D · NO-GO · Finite bins

Any fixed real decoding of finitely many bins has bounded mean. Translating the seed in position shifts both target means without bound, so even absolute bias diverges in supremum. The finite-bin test in phase 1335 controls specified tails and does not attain this uniform guarantee.

## OPEN

Instantaneous switching, unlimited spatial extent and ideal continuous readout remain unpriced. Next compare the reconstructed phase information after finite controls and calibration against matched baselines within the shot cap. No claim about a universal uncertainty principle.
