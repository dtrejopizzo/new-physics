# CLOSED · Pricing two mismatch branches with one directional slack

## Record check

[228-1](../phase-228-decoder-deficit/FINAL-MEMO.md) reopens by retaining the simultaneous sender loss of [227](../phase-227-entangled-exclusion/FINAL-MEMO.md). The weak directions can coincide. This proof does not add their losses. [Source scope](bibliography/). Priority OPEN.

## JDP1 · PROVED · A shared scalar for the entire correlation matrix

Use the [ACP1 trial](../phase-226-channel-polar/FINAL-MEMO.md) and EZE1 definitions. Write M for the three-by-three real matrix whose bilinear form on unit vectors n,r is

    nᵀ M r = 2 Re tr(U_n* [F(r)−F(0)]).

Here n selects a receiver Pauli direction with the transpose convention and r selects a sender input Bloch direction. The score units are S0=1/(2√2). In particular c(n)=nᵀ M n. Put δ=1−2 Re tr(U₀* F(0)), ε=1−2‖F(0)‖₁ and h=1−max |〈e,U₀ f〉| over orthonormal message vectors. The latter equals the CDP1 deficit since the traceless marginal is unitarily equivalent up to phase to aX+i dY, a≥d≥0, with largest off-diagonal entry a+d. These three quantities are invariant under the common changes of message basis and phase used below.

For every n,r the average product pairing at (n,r) and (−n,−r) is 1−δ+nᵀM r≤1 by compression and the unassisted bound. Changing r to −r proves ‖M‖≤δ. If δ>0 put

    D=I−(M+Mᵀ)/(2δ),   λ=tr D,   e=ε/δ,   z=h/δ.

Then D is positive, so every direction costs at most the same trace λ. Also ‖I−M/δ‖₂²≤2λ by expanding the Frobenius square and using ‖M/δ‖₂²≤3. Thus small slack constrains even the antisymmetric part. Charging the two distinct mismatch events and bounding double failure by its own bypass optimum gives

    normalized excess ≤ δ [3k−p−m(e+z)−kλ],

where k=2b², p=1/4+k² and m=1/2−p. This is the EZE2 accounting with the late-pass unitary also applied on early failure as in CDP2. For δ=0 the correlation matrix vanishes and there is no positive excess.

## JDP2 · PROVED · A stronger sender obstruction

Set γ=(√5−1)/2 and e₀=γ²/8. We claim

    e ≥ e₀ − (γ/4) λ.

Work in the sender frame F(r)=(v(r)+i w(r))·σ/4, with v(0)=f e₁ and w(0)=g e₂, f≥g≥0. Use a,d for the real X and imaginary Y coefficients of U₀ in this frame, which need not be positive. Then 1−δ=fa+gd and |a|+|d|≤1 by the two off-diagonal block traces. For variations v',w' along any axis EZE1 gives |v'|²+|w'₁|²≤4ε, |w'₂|≤1−g. The following two cases are exhaustive.

* If g≤γ, choose a direction annihilating w'₂,w'₃. Then 1−δ≤|a|+g(1−|a|). The squared norm of all nonlocal Pauli coefficients of U is at most 1−a²≤2δ/(1−g). Cauchy-Schwarz gives c(n)/δ≤√(8e/(1−g))≤√(e/e₀), using 1−γ=γ².
* If g≥γ, independently flip the first two message axes to make a,d nonnegative, adjusting the third for proper orientation. This changes signs of the sender coordinates but preserves all the variation bounds above. In these axes h'=1−|a|−|d|≤δ. Apply the block argument of CDP1 with h' in place of h: the upper off-diagonal block B has real part of its trace equal to 2(1−h'), which suffices for the Frobenius comparison and positivity of I−Re B. Choose n killing the polar direction of the lower block and w'₃. The total normalized squared coefficient weight of U_n is at most 2h' and its imaginary Y coefficient is at most h' in modulus. Consequently c(n)/δ≤√(8e)+1−g≤γ√(e/e₀)+1−γ.

For e≤e₀ either direction yields λ≥1−c(n)/δ≥γ(1−√(e/e₀)). Use 1−√x≥(1−x)/2 to conclude. For e>e₀ the claim is automatic.

## JDP3 · PROVED · Joint price and operational exclusion

Let z₀=5−2√6. CDP1 gives λ≥1−z−√(8z). The tangent lower bound of this convex function at z₀ yields

    z ≥ z₀ − [2z₀/(1+z₀)] λ.

Adding this to JDP2 prices the two mismatch deficits, while the single λ term in JDP1 pays for both relaxations. In the entangled region k≥(3−2√2)/2 the ratio m/k=1/(4k)−k decreases and

    (m/k)[γ/4 + 2z₀/(1+z₀)] < 0.957.

Thus m(e+z)+kλ≥m(e₀+z₀), with positive residual for λ>0. This price is sharp for the scalar relaxation consisting of these two linear inequalities and nonnegative λ,e,z: take λ=0, e=e₀, z=z₀. That formal triple need not come from a channel. A tighter result must exclude such configurations or sharpen a directional estimate.

The unrestricted optimum equals bypass up to the root

    3k−p = m [ (3−√5)/16 + 5−2√6 ].

The difference increases strictly on [0,1/2] and changes sign there. Below the entanglement endpoint use ACP3. The [integer and rational certificate](checks/joint.py) brackets the new sufficient endpoint in b between 0.221903701130 and 0.221903701131 using outward square-root bounds. See the [receipt](experiments/joint.txt). At b=0.22 the double-pass reference has a negative partial transpose, but the best possible score remains S0.

## Next dependency · OPEN

This bound concerns the two-copy trial and its specified one-way link. It leaves the achievable switch of ACP2 untouched. Investigate whether the condition M close to δI forced by JDP1 is compatible with actual completely positive sender maps and the same late unitary. No global onset, hardware validation or priority clearance is claimed.
