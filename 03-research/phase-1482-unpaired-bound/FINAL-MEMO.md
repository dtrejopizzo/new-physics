# CLOSED · Completeness replaces complementary pairing
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1481-4. Post-design improvement uses the exact Fisher denominator instead of a tangent. Retain the 1481 continuum collection, trusted mixed disk, symmetric endpoint sign law of multiplier s, one controlled sign and arbitrary passive input rotation on the four modes. Permit any subsequent POVM whose two-particle effects refine into weighted simple wedges. This includes fresh Slater ancillas added after the gate, orbital rotations, adaptive occupation counting and classical feedback by 1466 A. No assumption of complementary weights, orthogonality or a finite number of outcomes. Integrals may replace sums as all refined weights have total mass six. This excludes encoded bypass modes carrying input information around the gate.

## UB1482A · PROVED · Scalar directional control
Use 1481's signed-complement real form J and E,F split according to even or odd occupation of the two gate endpoints. Let w be one normalized refined output wedge and ξ any real unit vector in the two-particle space. After pulling w back through the controlled sign write its components as u,v on E,F. Let a=〈ξ_E,u〉, b=〈ξ_F,v〉 and β=Re(a conjugate(b)). Define r_s as the expectation along ξ of the pulled-back noisy projector. It is affine in s because the symmetric channel mixes the coherent case and complete pinching by the four endpoint patterns. In particular

    r₁=|a+b|²,    r₀≥(|a|²+|b|²)/2≥|β|.

Indeed each of a,b is a sum of two pattern amplitudes whose individual squared moduli enter r₀. Also |β|≤1/4 by applying the product bound to the two block norms of each unit vector. Since Jξ=ξ and w is simple, w and Jw are orthogonal and have equal squared overlap with ξ. Hence any normalized simple wedge has overlap squared at most 1/2 with ξ. The controlled sign multiplies E by i times a real orthogonal matrix and acts trivially on F. Each separate block overlap is therefore bounded by |a|²≤||ξ_E||²/2 and |b|²≤||ξ_F||²/2, using the original w against a real direction supported in that block. Thus r₁≤1/2+2β.

At s=1/3 the sign channel is uniform mixing over the three equal two-label mixtures containing the zero flip. By 1477 A each mixture pulls a simple projector into a mixture of simple projectors: double flip uses passive phase rotations, and single flip pinches an endpoint, splitting w into its occupied and vacant projections, each simple with only a conditional one-body phase. The weights sum to one. Hence r_{1/3}≤1/2. The same holds at zero by uniform averaging of pair channels.

## UB1482B · PROVED · An affine correction
Set κ=25/199 and define

    f(r)=r(r−1/2)/(1−κ+2κr),
    A(s)=(9s²−1)/[4(1+κ(3s−1)/2)],
    B(s)=(1−s²)/[4(1−κ(1+s)/2)],
    C(s)=s(1−s)/(1−κs).

Take s★ the root A=B in [.45,.48]. Here A increases (factor as (3s−1) times (1+3s)/(1+κ(3s−1)/2), both increasing) and B decreases by differentiation since 2s(1−κ(1+s)/2)>κ(1−s²)/2. Endpoint signs and B<C throughout follow by [rational bounds](experiments/local.txt). In particular .458272<s★<.458273. We claim for s=s★ that

    f(r_s) ≤ A(s) β.

For β≥0 interpolate the bounds at 1/3 and 1. Then r_s≤1/2+(3s−1)β≤(1+3s)/4. When r_s>1/2 use monotonicity of r/(1−κ+2κr) to obtain the claim, and otherwise the left side is nonpositive.

For β=−q<0 we have (1−s)q≤r_s≤1/2−2sq by A and interpolation between zero and one. The function −f is concave since f is a positive multiple of r²/(1−κ+2κr) minus a linear term. Thus −f(r_s)/q is bounded below by the smaller endpoint ratio. At the lower endpoint the ratio is (1−s)(1/2−r)/(1−κ+2κr), decreasing in r. At the upper endpoint it is 2sr/(1−κ+2κr), increasing in r. Both minima over q≤1/4 occur at q=1/4 and equal B(s), C(s) respectively. This proves the claim.

## UB1482C · PROVED · Cancellation on the signal plane
For each w compress the real noisy effect to the real signal plane after input rotation. Its two eigenvalues l,m are directional expectations as in A. Use the two corresponding real orthonormal eigenvectors in B. Their β sum is the trace on that plane of the real off-diagonal part of the coherent projector divided by two (each off-block and its adjoint contribute). It is independent of the chosen eigenbasis. Completeness of the weighted coherent projectors makes the integral of this trace zero. Consequently the weighted sum of f(l)+f(m) is nonpositive. For 0≤s≤s★ the same conclusion follows by convexity in s for each fixed direction between zero and s★, using the eigenvectors at the actual s and f(r₀)≤0.

With Q=87/1250, P=56/625, H=1/25, Δ=P−Q and L=P+Q, the central trace contribution before weight is

    H²(l−m)²/[Q+Δ(l+m)] ≤ H² Σ_{r=l,m} r²/(Q+Δr).

The sum here counts both eigenvalues even when equal. Subtracting r/L from each scalar term r²/(Q+Δr) gives 2(1−κ)f(r)/L. Since the integrated l+m equals two, the total trace is at most 2H²/L=4/199. The argument uses only completeness, including when conditioning on past trials. As in 1481 C, positivity on the full disk bounds off-center trace by the central bound divided by one minus radius. Integration by parts on a shrinking square prior and the passive matching estimator give exact leading minimax constant 199.

## UB1482D · PROVED · Scope of the separation
Throughout 1/3<s≤s★ the sign channel has positive passive distance (3s−1)/4 but no leading improvement even with arbitrary complete Slater readout. At s=.4 the distance is .05 while (.55,.45,0,0) at the same distance admits constant at most 1319825/6683<199. This extends both the measurement class and the certified interval of 1481. It is not a sharp transition proof. The 1480 construction gives gain at s=2/3. No finite-sample impossibility, device feasibility or universal uncertainty claim follows. Next determine whether sending ancillary orbital amplitudes around the interaction invalidates this bound.
