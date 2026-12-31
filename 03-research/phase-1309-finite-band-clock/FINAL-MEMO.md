# CLOSED · Finite band and a continuous noise trajectory

## Record check

[Coverage](bibliography/). Use PFBE1's exact finite-reservoir method in reverse. CC1308C used a Markov input law and independent draws of the potential. Both are replaced here. Constants selected during analysis. Results DERIVED. Fresh quantum input lines per use remain an assumption.

## FB1309A · PROVED · Positive-band absorption with return amplitude

Use angular frequency and dimensionless time u=t/T. Each of six independent lines has one-particle space C ⊕ L²([−60,60],dx). The free generator is 62I plus zero on the dot and multiplication by x on the band. Thus the incident physical frequency interval is [2/T,122/T]. During loading the real controlled hopping is κ(u) between the dot and the vector h(x)=1/√(2π). The common carrier is a fixed bare energy of both systems, not a synthesized rapid modulation. No claim of nonnegative instantaneous coupled spectrum is needed. Bounded self-adjoint one-particle generators on the whole space give unitary evolution by the convergent time-ordered series.

Set q=.0003, f(u)=√((1−q)8/3) sin²(πu) on [0,1]. In the free interaction picture start with unit dot amplitude and set

b_u(x)=−i h(x) ∫₀ᵘ f(v) exp(ixv) dv,   c_u=√(1−‖b_u‖²),   κ=f/c_u.

Plancherel gives c_u²≥q+∫ᵤ¹ f². With J(u)=∫₀ᵘ f(v) sin(60(u−v))/(π(u−v)) dv one has (‖b_u‖²)'=2 f J. Therefore c'=−κJ and the continuum return amplitude is −iJ, exactly the coupled equations including reabsorption. The squared emitted norm s=‖b_1‖² exceeds 1−.000341 by the zero-extended weak second derivative estimate ‖f''‖²≤16π⁴/3 and the tail beyond 60.

Use κ(1−u) for absorption. In the Schrödinger picture the reversed real Hamiltonian has propagator equal to the transpose of the forward propagator by reversing the ordered products. Hence the normalized complex conjugate of the emitted Schrödinger-picture band vector has transition amplitude √s into the dot. This does not require reversing the actual dynamics of an unknown packet. It requires preparing this known profile in all lines. All six logical mode amplitudes can be unknown. With initially empty dots and independent gauge-invariant thermal complements as in AT1284A, the final dot operators have signal amplitude √s plus independent identical residuals by unitarity. The residual occupation is between zero and 1−s. Thus the noiseless complementary gain is s³ by SI1300E.

## FB1309B · PROVED · Simultaneous norm and slope

Write y=1−u. Since f≤17y² and ∫ᵤ¹ f²≥yf(u)²/5 by sine concavity, κ^(−2)≥q/(289y⁴)+y/5. The right side has minimum y*/4 with y*=(20q/289)^(1/5)>1/9, so κ≤6. Also 1/c≤58. For y≤.08 use |f'|≤34y. For .08≤y≤.5 use |f'|/f≤2/y. Else c²≥1/2 and |f'|≤6. Thus |f'|/c≤158.

An absolute sinc integral estimate wastes the required slope margin. Instead define F_u(x)=∫₀ᵘ f(v) exp(ix(v−u)) dv. Two integrations by parts using f(0)=f'(0)=0 give |Re F_u(x)|≤(|f'(u)|+∫|f''|)/x² since the first upper endpoint term is purely imaginary. The infinite symmetric inversion at the jump equals f(u)/2. Indeed ∫₀ᵘ f(u−v) sin(Bv)/(πv)dv has this limit by subtracting f(u), applying the Riemann–Lebesgue lemma to the bounded difference quotient, and the Dirichlet integral. The latter follows by exponential damping, giving arctan(1/a) for ∫₀^∞ exp(−at)sin(t)/t dt by differentiating in frequency, with uniform tail O(1/R) by integration by parts. Since ∫|f''|≤4π√(8/3)<24,

|J−f/2|≤30/(60π)<1/6.

Consequently |κ'|≤158+36(3+58/6)=614 by κ'=f'/c+κ²J/c. Both endpoints have zero amplitude and slope. Each second-quantized hopping has only two nonzero one-body eigenvalues ±‖h‖κ, so its Fock norm is ‖h‖κ; here ‖h‖=√(60/π)<4.5. Summing six lines yields controlled norm ≤162/T and derivative ≤16578/T². With T=.0135T₀ these meet M T₀=12000 and J_cap T₀²=10⁸. These caps price the driven terms. The bare continuum dispersion is not part of the control norm.

## FB1309C · PROVED · Same-run covariance and cross-run dependence

Adopt CC1308C's spatial correlation 1/2, σ²=800/T₀² and exponential temporal covariance with τ_c≤.00002T₀. Use one stationary Ornstein–Uhlenbeck trajectory across all 98000 uses. The potential acts on the occupied device levels, not on incoming band energies. CC1308A applies directly during the finite-band interaction: in the free interaction picture the driven CAR hopping and occupation perturbations are bounded. The insertion estimate holds on arbitrary Hilbert space by the same norm-convergent expansion, or in the CAR algebra by finite subspace approximation of the continuously varying coupling vectors. The orbit u↦h exp(ixu) is norm continuous; projecting onto increasingly fine simple functions converges uniformly on its compact image. Propagators converge by the integrated norm estimate. This addresses a thermal complement without requiring a finite trace on the lead.

The single-window bound remains <.00481 because the occupation operators, clock and noise envelope are unchanged. Each conditional loading law is diagonal across rails and phase covariant even when conditional amplitudes differ, so the same command-independent channel reduction holds. With extra post-mask integrated error ≤.002 the averaged gain exceeds (1−.000341)³−.00481−.004>.99. Use fixed additive mask tables and identical receiver response laws across uses. The time sum for loading, stored-mode control and remaining overhead is .02037T₀ as in CC1308C.

For the transcript compare with independent stationary windows. Assume quantum inputs, thermal complements and classical settings are freshly prepared independently between uses and that the apparatus retains no other memory. Only the noise segment within each active window influences that use. The gap between windows is at least T₀, during which devices reset and the source is insensitive to this field. For each gap g the Markov endpoint transition has whitened correlation a=exp(−g/τ_c). The relative entropy from the joint path law to the product of its window marginals is the sum over gaps of −(22/2) log(1−a²). Indeed the conditional law of a new segment differs from its marginal only in the distribution of its initial endpoint, the subsequent Markov kernel being identical. After whitening, conditional on the previous endpoint x, the initial point has law N(ax,(1−a²)I). Integration of the Gaussian log likelihood cancels the trace and mean terms on averaging ‖x‖²=22. Multiplying conditional likelihood ratios proves the sum formula.

Here a≤exp(−50000)<10^(−12), already using exp(1)>2 and 2^40>10^12. Thus the entropy is below 2·11·98000·10^(−24). TV is below 2·10^(−9) by the binary entropy bound: coarsen to the event of positive density difference by Jensen, then use the Bernoulli divergence second derivative 1/(p(1−p))≥4 in the first argument. Data processing transfers TV to the records. Chord loss lies in [0,4], hence the risk rises by less than 8·10^(−9) from CP1304C's independent-window bound. The resulting risk is below .004355 versus 1/226 for the ideal adaptive Slater benchmark. This conclusion prices neither extra pointer electrons nor the fabrication burden as a resource shared with the benchmark.

## FB1309D · NO-GO · The field reset is distinct

Independent electronic inputs cannot be justified by merely time-shifting the same bounded-band mode and citing the short potential correlation time. For example normalized constant spectral amplitude on [2,122] gives overlap modulus |sin(60d)/(60d)| at dimensionless delay d. It is nonzero at arbitrarily large delays d=(k+1/2)π/60. The corresponding CAR modes then do not anticommute with each other's adjoints. This example is not the matched profile and does not preclude controlled orthogonalization. It rules out automatic exact independence from finite bandwidth and delay alone. A train using the same rails needs a separate joint field estimate.

## OPEN

Replace fresh quantum lines with one explicit train in common chiral channels, including the outgoing reservoir disturbance. The rapid noise time, thermal replacement, pulse preparation and physical caps remain unvalidated. No priority claim.
