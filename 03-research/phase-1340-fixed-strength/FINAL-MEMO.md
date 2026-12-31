# CLOSED · A cubic duration law at fixed peak strength

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the [RL1339](../phase-1339-repulsive-lanes/FINAL-MEMO.md) independent orbital family and blanks, but fix both bare longitudinal frequencies at one. This changes the trap. Write L for transverse separation and g>0 for a fixed peak coefficient. In scaled units the Hamiltonian is

H(t)=Σ_j (P_j²+X_j²)/2 + b(t) ((L²+Δ²)^(−1/2)−1/L),   Δ=X₁−X₂,   0≤b≤g.

Take prescribed continuously differentiable b. The perturbation is bounded, real and smooth with bounded spatial derivatives at each L>0. On the trap domain it is graph bounded by the product rule (the graph norm controls first derivatives by the oscillator energy form). In the free interaction picture the iterated integral series converges on that domain by the factorial bound on finite intervals, and in Hilbert norm gives a unitary by differentiation and backward evolution. Thus comparison on differentiable Schwartz trial paths uses the integrated norm of their Schrödinger residual.

## FS1340A · PROVED · Necessity at fixed sample count

Let r₁ and r₂ denote minimax root mean square errors for c on the RL1339 box with n independent outputs, observing the first lane or both by unrestricted collective POVMs. At zero coupling they coincide. Indeed at fixed v=14 the spectator is parameter independent and compresses out by RL1339D. The signal input is independent of v, so its optimum applies uniformly. This reasoning is for the first lane, not a receiver forced to discard the signal instead.

Along free motion Δ is a difference of unit quadratures, with variance ≤30. By the tangent bound on inverse square root the absolute interaction is bounded by gΔ²/(2L³). The fourth moment is at most 2700. The free trial path therefore has integrated residual at most 26gT/L³ on a displaced-vacuum purification. As in RL1339C, n aligned products cost at most √n times this distance and clipped root risk at most twice that. Comparing each optimum to its free counterpart gives

0 ≤ r₁−r₂ ≤ 104√n gT/L³.

Thus a fixed positive gap requires duration at least of cubic order at fixed g,n. This does not bound protocols that actively expand the packets or change the trap while interacting.

## FS1340B · PROVED · A smooth pulse with matching duration

For L sufficiently large define δ=1−√(1−2g/L³)≤1/4, T=π/δ, h=sin²(πt/T) on the pulse and zero outside. Put

ω=1−δh,   b=L³(1−ω²)/2.

Peak b is g, endpoint slopes vanish and |b'|≤L³δ²≤2gδ. Since g/L³≤δ≤2g/L³, duration lies between πL³/(2g) and πL³/g. The envelope contains a second harmonic inside the pulse. Compact switching does not give a strict frequency cutoff.

The quadratic Taylor Hamiltonian has sum frequency one and difference frequency ω, as Δ=√2 x for difference coordinate x. Use the exact sum evolution. For the difference coordinate use the trial propagator

S(ω) exp(−i θ H₁),   θ(t)=∫₀ᵗ ω(s) ds,   (S(ω)f)(x)=ω^(1/4) f(√ω x),

where H₁ is the unit oscillator. Direct substitution intertwines the instantaneous difference oscillator with ω H₁. Hence the only quadratic residual is the derivative of S, whose norm on the rotated packet is |ω'|/(2ω) times the norm of D=(xp+px)/2 there. Use the [CR1338A](../phase-1338-correlated-reference/FINAL-MEMO.md) self-adjoint dilation domain. The unsqueezed difference covariance is (S_input+T_input)/2 in RL1339 notation and has operator norm ≤15 even after rotation. For any centered Gaussian with diagonal a,b and cross z, the squared norm of D on a purification is ab+2z²+1/4: integrate xp against the Jordan expression xp W+∂x∂p W/4 from CR1338A and integrate by parts. Thus the norm is below 27. Integrating over the down and up ramps costs at most 27 log(1/(1−δ))≤36δ.

The remaining Coulomb residual is bounded by 3gΔ⁴/(8L⁵) by Taylor remainder. Along the trial path Δ has variance ≤30/ω≤40, hence fourth-power norm ≤√105 · 40²<16400. Integrated cost is below 20000/L² by the duration bound. These estimates apply in the direct integral of the independent displaced vacuum inputs, including blanks, using the same moment bounds. Therefore the single-pair purified distance to the trial output is at most

ε=36δ+20000/L².

At the endpoint S is identity and θ(T)=T−π/2. Undoing a common rotation of angle T leaves the sum unchanged and difference rotated by −π/2. This is precisely the RL1339A harmonic map up to a common sign (its sum was −I and difference a positive quarter turn). The rotation may be undone in software for isotropic balanced meters, preserving the electronics covariance cap and stationarity. No unknown angle is allowed here.

## FS1340C · PROVED · A finite separation certificate

Take g=1 and L=75000, chosen after bounding the residual. With 75000 signal and 25000 blank pairs, RL1339B gives joint root risk ≤0.01+634ε. Even 200000 independent first-lane signal outputs have minimax root risk ≥0.03−896ε by RL1339C's product comparison applied directly to the harmonic target. The [exact check](checks/local.py) uses δ≤2/L³ to verify a squared-risk ratio above four. The separation persists at all larger L with this duration schedule. At equal 100000 preparations the joint protocol can also use all signal pairs and simulate the known ideal blank law with noiseless meters, or simply average the decoded product divided by two with no electronics and known zero offset. The latter has ideal variance ≤(3.5²+2²)/400000, below 0.01². This supplies sufficiency for the unrestricted equal-n comparison of FS1340A.

## FS1340D · NO-GO · Interpretation as a fast device

The exhibited duration exceeds 632812500000000 inverse trap-frequency units by the lower bound on T. In the fixed trap class, any fixed duration cap forces the absolute restriction advantage to vanish as L grows by FS1340A. The large sufficient example does not lower-bound the separation needed for a useful device. Nor does a smooth interaction envelope imply that Coulomb screening can implement it at fixed trap parameters.

## OPEN

Test finite coherence time and timing uncertainty before pursuing smaller separation. Price the initial hot spectator, finite window, screening and meter resources. This is a two-orbital estimation result in a continuum trap. No passive Fermi-sea advantage, strict nonclassical witness or gate closure follows.
