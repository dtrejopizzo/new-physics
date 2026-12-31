# CLOSED · Sharp high-visibility law and a finite variational formula

## Record check

Reopen [1165-2](../phase-1165-slater-variance-latency/FINAL-MEMO.md) with its qubit dephasing model. Use the [1163](../phase-1163-message-basis-law/FINAL-MEMO.md) row notation, arbitrary Alice-first local measurement and unrestricted forward classical control. No encoding before Bob's storage. Normalize central Fisher trace by 4p²t². Factor out independent survival s throughout. Vacuum attenuation only. [Checks](checks/) and [screen](bibliography/).

## DOA1166A · PROVED · Exact row optimization

Use a=3/4,b=1/4. Write the Alice row as (h,√3 z) in head and three Pauli coordinates, T=z·σ and d=|h|², e=||z||². With C=diag(v,v,1), write TT*=eI+r·σ, W=Re(z z*). For z=u+iw with real u,w, r=2u×w by Pauli multiplication. Thus W is positive with eigenvalues l₁≥l₂≥0 and zero, l₁+l₂=e, ||r||²=4l₁l₂. For Bob effects μ(I+n·σ), ||n||≤1, Σμ=1, Σμ n=0, the normalized row contribution is

    Σ μ d nᵀ C W C n / (L+b nᵀ C r),     L=ad+be.

Indeed the induced logical diagonals are μd and μ(e+nᵀCr), and the squared off-diagonal modulus is μ²d |nᵀCz|². With d,e positive set q=be/L. The exact maximum is d/L times

    J = max_{||n||=1} nᵀ C W C n / [1−q²(nᵀ C r/e)²].

The defining inequality extends to the ball by scaling. Divide by 1+q nᵀCr/e and average to cancel the linear term. The maximizing antipodal pair with equal weights attains equality. When de=0 the contribution is zero. In particular J≤e since W annihilates r and ||Cn||≤1 (for r=0 use W≤eI).

For all visibilities the optimum equals twice the maximum average of dJ/L on at most three normalized rows d+e=1 with mean d=1/2 and mean |z₃|²=1/6. Indeed any refined Alice frame gives these averages with weights (d+e)/2. Conversely twirl each row by proper signed coordinate rotations preserving the Z axis up to sign and swapping the transverse axes, and randomize head sign. This preserves J, kills cross terms and equalizes transverse diagonals. Multiplying orbit rows by square roots of twice their probability weights then resolves identity on Alice. Bob uses the row optimum. The graph of the two moments and payoff is compact by J≤e and continuity in the interior. Its highest point at prescribed moments lies on a supporting face of dimension at most two, so three graph points suffice by planar convexity (if the hull itself is lower dimensional use it directly). This is an exact variational reduction, not an evaluated low-visibility formula.

## DOA1166B · PROVED · High-visibility converse

For 24/25≤v≤1 put c=(v,v,1), k=(1+2v)/12. Every row obeys

    dJ/L ≤ d k²/b + Σ_i |z_i|² (c_i−k)²/a.

First suppose q≤v/2. Write E=Tr(CWC). The second eigenvalue of CWC is at least v²l₂ by the min-max principle applied to √W C² √W, which has the same spectrum. Thus for unit n,

    E−nᵀCWCn ≥ v²l₂ ≥ E q² (nᵀCr/e)²,

using E≤e and ||r||²=4l₁l₂. Hence J≤E. For each coordinate use c_i² ≤ k²/q+(c_i−k)²/(1−q) by weighted Cauchy–Schwarz. Multiplication by d|z_i|²/L and summation proves the claim.

If q>v/2, use J≤e. It suffices that k²/q+(v−k)²/(1−q)≥1. The left side increases for q≥12/25 since its minimum is at k/v<12/25. At 12/25 both numerators increase with v, and substitution of v=24/25 gives a value greater than one. Endpoints de=0 are immediate. Summing the row bounds uses Σd=1 and Σ|z_i|²=1/3.

## DOA1166C · PROVED · Allocation and delay

For v≥1/10 take head shares H_i=(b/(3a))(c_i/k−1), nonnegative and summing to one. Alice's four rows per axis have head amplitude √H_i/2 and tail amplitude τ/2 only on axis i, with τ running over fourth roots of unity. Bob reads the corresponding Pauli axis. Each nonzero group has q=k/c_i and J=e c_i². Thus the tangent formula is attained (at zero head share take the continuous limit). Fair phase cycling makes the Fisher matrix isotropic. The normalized optimum including survival for v≥24/25 is exactly

    s (11−4v+20v²)/27.

This exceeds the equal-share value by 2s(1−v)²/27. For 1/10≤v<24/25 this expression is an achievable lower bound. Within the separate Pauli-axis design it is optimal by the same scalar Cauchy inequality since J=e c_i² there. Below 1/10 put all head mass on Z for fraction 2s/5. This is axis-optimal because the tangent inequality on Z uses k=1/10 and the transverse contribution d e v²/L≤d k²/b. General low-visibility optimality remains open except at zero by 1165B.

For s=1, r_aux=0, the crossing with the fixed upper 191/192 occurs at v*=(4+√(16−80(11−27·191/192)))/40, in the proved regime. With v=exp(−τ/T₂) the sufficient comparison is τ/T₂<−log v*. This compares against an upper bound, not the unknown optimum of the fixed network. The construction assumes known visibility, phase control and loss model. Alice's twelve rows require extra vacuum outputs. No measured device parameters are asserted.

## Next decision · OPEN

Resolve whether complex rows outperform the Pauli envelope at intermediate visibility using the three-orbit formula. Then quantify estimation of visibility and switching latency together. Priority and hardware remain open.
