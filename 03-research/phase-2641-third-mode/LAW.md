# A third captured mode breaks the optimal passive plane
## Record check
[GS comparison](bibliography/), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), sections Reduction to one signed event, A global theorem for two modes and Two certified optima, [NE2640F](../phase-2640-neutral-exchange/LAW.md). Reopen 2640-6 by admitting a correlated spectator. This differs from a common independent ancillary input. Priority open.

## TM2641A · CONDITIONAL · Contract
Take precisely Paper 02's gauge-invariant quasifree hypotheses with post-loss midpoint A=ηC and difference pD, p=ηd>0, D=|e〉〈e|−|v〉〈v| for orthonormal e,v. Assume the paper's conjugation symmetry, 0<η<1, and QCP≠0 for P the signal projector and Q=I−P. Use equal priors. Grant a third orthonormal captured aperture mode with the same independent attenuation before processing. Permit a lossless charge-conserving conditional hopping gate after storage. Read only two output occupations. V is total variation, success (1+V)/2.

By the global theorem choose a maximizing plane L with orthonormal compressed eigenvectors x,y of D and eigenvalues t,−u. Orient the hypotheses or conjugate so the optimal event is x occupied and y empty. This also treats the conjugate optimum by exchanging labels. Put F=V₂/p. Then

    1<F=t(1−A_yy)+u A_xx,     0<t,u<1.

Strict upper bounds follow since neither e nor v belongs to an optimal plane. All entries use inner products linear in the second slot.

## TM2641B · PROVED · A hidden conditional coherence
For any unit z perpendicular to L put a=D_xz, b=D_yz and c=A_xy. Vary x toward z with arbitrary complex phase in the objective D_xx(1−A_yy)+D_yy(−A_xx)+2 Re(D_xy A_yx), then vary y separately. This expression follows by subtracting the two joint occupation determinants. Global maximality of the signed event makes both derivatives zero, hence

    u A_xz = −(1−A_yy)a − c b,
    t A_yz = −A_xx b + conjugate(c) a.

The three-mode D has rank two with invertible leading block, so D_zz=|a|²/t−|b|²/u by Schur elimination. Let W be the difference divided by p of the x,y one-body matrices weighted by the occupation n_z. Wick expansion of the minor gives

    W_xy = c D_zz − a A_zy − A_xz conjugate(b)
         = [A_xx/t + (1−A_yy)/u] a conjugate(b)
         = F a conjugate(b)/(tu).

The unweighted off-diagonal difference vanishes. Thus the two spectator sectors carry opposite coherences. This argument uses only three-mode compressions of the infinite aperture.

Write r=(I−P_L)Dx and s=(I−P_L)Dy. Then ||r||²≥t(1−t), ||s||²≥u(1−u) by D²≥±D. Both are nonzero. Choose z as the normalized sum of their unit directions phased to have nonnegative real overlap. This gives |ab|=(||r|| ||s||+|〈r,s〉|)/2, the maximum since twice the product of the two normalized overlaps is bounded by their squared sum and the sum of the two unit projections has norm one plus their absolute overlap.

## TM2641C · PROVED · A constructive gap
Let w=|W_xy|. Count the rotated x mode and its orthogonal partner, guessing plus for word 10. Rotate x toward y by opposite angles ±θ according as z is occupied or empty, choosing the relative phase for constructive interference. This is one unitary with generator (2n_z−1) times a Hermitian phase-adjusted hopping between x,y. The factors commute. No z readout is required. The event is rotated occupation minus n_x n_y, the latter unchanged in each sector. The common diagonal change divided by p is −(t+u)sin²θ. Each sector supplies w sin(2θ) from its coherence. Thus at tan(2θ)=4w/(t+u), 0<θ<π/4, the signed advantage is

    V₂ + p [ √(q²+4w²) − q ],      q=(t+u)/2.

This is the exact optimum in this opposite-angle event family by sinusoidal maximization. It lower bounds the best three-mode value strictly above V₂. In particular with NE2640F the minimum input support dimension for strict improvement under arbitrary neutral processing is three. This does not assert a global three-mode optimum.

## TM2641D · NUMERICAL · Control
[Checks](checks/) test the complex stationary identity by exact rational components and check the conservative bound below. These formal substitutions do not certify a physical covariance or rerun Paper 02.

## TM2641E · PROVED · A bound from the retained-mode gap
Let g=V₂−V_keep. Rotate x to e up to phase by a single one-particle plane rotation through angle α=arccos |〈e,x〉|, carrying y along. The endpoint plane retains e. On the finite Fock support the second-quantized rotation generator has norm one (one-particle eigenvalues ±1 and zeros). The event probability difference has zero first derivative at the optimum and second derivative bounded by four: subtract half the identity from the event projection, use the double commutator norm bound 4·1/2, then the state difference norm at most two. Therefore g≤2α²≤(π²/2)(1−t)<5(1−t), using sin α≥2α/π. Likewise g<5(1−u) by rotating y to v. Consequently

    w ≥ F/2 √((1−t)(1−u)/(tu)) > g/10.

For the η=4/5 example, Paper 02's table gives g>0.0077 and V₂>0.3374684247372617998. Since F≤2, p>0.16. Since q≤1, the success increment exceeds

    0.08 [√(1+4·0.00077²)−1] > 0.00000009.

This implies success above 0.6687343023 under the contract. It is a deliberately loose lower bound inherited from the paper's enclosures, not an estimate of actual gain. The optimum angle and z require the model. Robustness to calibration error, the extra memory and finite-speed gate cost remain unpriced.

## TM2641F · NO-GO · Reducing case and resource boundary
If QCP=0, both covariances split over signal and complement with identical complement. Wick factorization for even states makes the complement independent. Any finite enlargement therefore induces a measurement on the original pair and cannot improve its optimum by NE2640F. In the coupled case the gain above requires more than a passive rotation followed by two occupations: any such passive rotation still selects just a plane under common loss. The theorem supplies no claim of superconducting necessity or a universal uncertainty violation.
